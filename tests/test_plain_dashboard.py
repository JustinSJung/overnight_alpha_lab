import re
import unittest
from unittest.mock import patch

from src.report_generator import dashboard_generator as g
from src.report_generator.price_model_panel import render_model_panel, render_observed_performance, render_trust_section


def forecast(enabled=False, selected=7):
    row = dict(stock_code='005930', stock_name='삼성전자', aliases=[], signal_date='2026-12-30', probability=.43,
               predicted_return=None, stale=False, recommended=False)
    return dict(
        price_date='2026-12-30', generated_at='2027-01-01T00:51:10+09:00', horizon_sessions=5, cost_assumption=.003,
        recommendation_enabled=enabled, recommendations=[], watchlist=['005930'], stocks=[row], model_state='research',
        prediction_target='next_open_to_fifth_close_v1', learned_labels_through='2026-12-30',
        forward=dict(recorded=100, resolved=90, pending=10, unavailable=0, signal_dates=31, integrity_issues=0),
        observed_performance=dict(
            evaluated_cases=90, success_count=40, failure_count=50, success_rate=40 / 90, signal_dates=31,
            selected_cases=selected, selected_evaluated_cases=selected, selected_pending_or_unavailable=0,
            selected_success_count=4, selected_failure_count=selected - 4, selected_success_rate=4 / selected,
            selected_signal_dates=2))


def metrics():
    rate = dict(success_rate=40.0, evaluated_count=10)
    values = dict.fromkeys([
        'v2_monitor_selected_success_rate', 'top_20_success_rate', 'benchmark_success_rate', 'rolling_7d_success_rate',
        'rolling_30d_success_rate', 'buy_success_rate', 'avoid_success_rate', 'price_success_rate',
        'integrity_benchmark_coverage', 'integrity_duplicate_rate', 'integrity_total_rows'])
    values.update(dict.fromkeys([
        'price_evaluated_count', 'waiting_for_outcome_count', 'data_unavailable_count', 'not_scored_count',
        'price_candidate_rows', 'news_provider_available_count', 'news_rumor_noise_keyword_count',
        'news_risk_keyword_count', 'evaluated_count', 'pending_count'], 0))
    values.update(
        reliability_score=46.1, reliability_score_wilson_reference=47.7, legacy_execution_note_ko='참고용',
        baseline_comparison_line='무작위 대비 구분 안 됨', unavailable_footnote='', market_noise_ko='양호', generated_at='N/A',
        open_entry_by_direction={key: rate for key in [
            'buy_t1', 'buy_t5', 'avoid_t1', 'avoid_t5', 'avoid_t1_no_cost', 'avoid_t5_no_cost']})
    return values


class PlainDashboardTests(unittest.TestCase):
    def test_share_of_risen_stocks_is_not_called_accuracy(self):
        self.assertIn('모델 적중률이 아닙니다', render_observed_performance(forecast()))
        trust = render_trust_section(forecast())
        self.assertIn('100개 중 약 44개', trust)
        self.assertNotIn('성공률', trust)

    def test_small_selected_sample_is_flagged(self):
        self.assertIn('우연인지 알 수 없습니다', render_trust_section(forecast()))
        self.assertNotIn('우연인지 알 수 없습니다', render_trust_section(forecast(selected=300)))

    def test_result_always_states_when_it_is_not_a_recommendation(self):
        html, script = render_model_panel(forecast())
        self.assertIn('매수 추천이 아닙니다.', script)
        self.assertIn('추천 아님', html)
        self.assertNotIn('innerHTML', script)
        for target in set(re.findall(r"byId\('([\w-]+)'\)", script)) - {'ml-trust-verdict', 'ml-hero-state'}:
            self.assertIn(f'id="{target}"', html)

    def test_baseline_line_is_translated_without_overclaiming(self):
        self.assertIn('차이가 확인되지 않았습니다', g.plain_baseline_line('무작위 대비 구분 안 됨 (x)'))
        self.assertIn('비용을 뺀 수익과는 다른', g.plain_baseline_line('무작위 대비 우위 (x)'))
        self.assertIsNone(g.plain_baseline_line('단순 기준 비교 결과가 아직 없습니다.'))

    def test_page_renders_with_and_without_a_forecast(self):
        for data in [forecast(), None]:
            with patch('src.report_generator.price_model_panel.load_public_forecast', return_value=data), patch(
                    'src.report_generator.stock_lookup_data.load_lookup', return_value=None):
                html = g.build_html(metrics(), [])
            self.assertEqual(html.count('<details'), html.count('</details>'))
            self.assertEqual(html.count('<div'), html.count('</div>'))
            self.assertIn('투자 조언이 아니며', html)
            self.assertIn('<details class="more">', html)
            self.assertNotIn('None%', html)


if __name__ == '__main__':
    unittest.main()
