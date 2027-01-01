import json
from pathlib import Path
import tempfile
import unittest

import pandas as pd

from src.evaluation.execution_adjusted import open_entry_summary
from src.report_generator.baseline_comparison_report import latest_legacy_line, summary_line, verdict
from src.report_generator.dashboard_generator import open_entry_cards, unavailable_footnote


def rows():
    # base close 100, next open 100; t1 close 99.8 -> gross -0.2%, net -0.5%
    return pd.DataFrame([
        dict(stock_code='000001', candidate_direction='buy', next_open_return=0., close_t1_return=-.002,
             close_t3_return=0., close_t5_return=.01, next_close_return=-.002),
        dict(stock_code='000002', candidate_direction='avoid', next_open_return=0., close_t1_return=.002,
             close_t3_return=0., close_t5_return=.01, next_close_return=.002),
    ])


def payload(lower, upper):
    diff = dict(mean=(lower + upper) / 2, lower_95=lower, upper_95=upper)
    return {'results': {'t1_top10': {'dates': 73, 'model_minus': {'random': diff, 'low_vol': diff, 'momentum': diff}}}}


class DirectionalDashboardTests(unittest.TestCase):
    def test_avoid_success_with_and_without_cost(self):
        # avoid: gross +0.2% -> with 0.3% cost buying loses (success); without cost buying gains (failure)
        self.assertEqual(open_entry_summary(rows(), 1, 'avoid')['success_rate'], 100.0)
        self.assertEqual(open_entry_summary(rows(), 1, 'avoid', cost=0.0)['success_rate'], 0.0)
        self.assertEqual(open_entry_summary(rows(), 1, 'buy')['evaluated_count'], 1)

    def test_cards_show_directions_and_cost_note_not_a_blend(self):
        d = {f'{side}_t{h}': dict(success_rate=50.0, evaluated_count=10) for side in ('buy', 'avoid') for h in (1, 5)}
        d.update({f'avoid_t{h}_no_cost': dict(success_rate=45.0, evaluated_count=10) for h in (1, 5)})
        html = open_entry_cards({'open_entry_by_direction': d})
        self.assertIn('매수형', html)
        self.assertIn('비용 때문에 성공 판정이 유리해짐', html)
        self.assertIn('45.0%', html)
        self.assertNotIn('합산', html)

    def test_reliability_score_is_labelled_blended_reference(self):
        import inspect
        from src.report_generator import dashboard_generator as g
        source = inspect.getsource(g.build_html) + inspect.getsource(g.build_diagnostics_html)
        self.assertEqual(source.count('매수형+회피형 혼합, 참고용'), 2)

    def test_footnote_lists_both_rates_and_reasons(self):
        text = unavailable_footnote({'buy': dict(success_rate_excluding_unavailable=.5, success_rate_unavailable_as_failure=.4,
                                                 unavailable_cases=3, unavailable_by_reason={'price_file_missing': 1, 'insufficient_price_history': 2})})
        self.assertIn('매수형 50.00% → 가격 없음을 실패로 치면 40.00%', text)
        self.assertIn('insufficient_price_history 2, price_file_missing 1', text)
        self.assertEqual(unavailable_footnote({}), '')

    def test_one_line_comparison_verdicts(self):
        self.assertEqual(verdict(dict(lower_95=-.1, upper_95=.2)), '구분 안 됨')
        self.assertEqual(verdict(dict(lower_95=.001, upper_95=.2)), '우위')
        self.assertEqual(verdict(dict(lower_95=-.3, upper_95=-.01)), '열위')
        line = summary_line(payload(-.0038, .0017))
        self.assertIn('무작위 대비 구분 안 됨', line)
        self.assertIn('73개 신호일', line)
        self.assertIsNone(summary_line({}))

    def test_latest_comparison_file_is_read(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertIsNone(latest_legacy_line(Path(tmp)))
            Path(tmp, '2027-01-02_legacy_baseline_comparison.json').write_text(json.dumps(payload(.002, .01)))
            self.assertIn('우위', latest_legacy_line(Path(tmp)))


if __name__ == '__main__':
    unittest.main()
