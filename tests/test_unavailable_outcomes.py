import unittest

import pandas as pd

from src.evaluation.unavailable_outcomes import legacy_availability_summary, ml_availability_summary
from src.report_generator.next_open_forecast_report import observed_performance
from src.report_generator.price_model_panel import render_observed_performance


def graded():
    return pd.DataFrame(dict(
        stock_code=[f'00000{i}' for i in range(7)], signal_date=['2026-10-21'] * 7,
        target=[1., 1., 0., float('nan'), float('nan'), float('nan'), float('nan')],
        label_status=['resolved', 'resolved', 'resolved', 'exit_price_unavailable',
                      'missing_original_signal_prices', 'awaiting_future_sessions', 'entry_price_unavailable'],
        probability_above_cost=[.5] * 7, fixed_policy_selected=[False] * 7))


class UnavailableOutcomeTests(unittest.TestCase):
    def test_ml_rates_excluding_and_as_failure(self):
        m = ml_availability_summary(graded())
        self.assertEqual((m['resolved_cases'], m['unavailable_cases'], m['pending_cases']), (3, 3, 1))
        self.assertAlmostEqual(m['success_rate_excluding_unavailable'], 2 / 3)
        self.assertAlmostEqual(m['success_rate_unavailable_as_failure'], 2 / 6)
        self.assertEqual(m['unavailable_by_reason'], {'exit_price_unavailable': 1, 'missing_original_signal_prices': 1,
                                                      'entry_price_unavailable': 1})

    def test_pending_is_never_a_failure(self):
        frame = graded()
        frame.loc[:, 'label_status'] = frame.label_status.where(frame.target.notna(), 'awaiting_future_sessions')
        m = ml_availability_summary(frame)
        self.assertEqual(m['unavailable_cases'], 0)
        self.assertAlmostEqual(m['success_rate_unavailable_as_failure'], 2 / 3)

    def test_public_payload_keeps_old_rate_and_adds_failure_reading(self):
        m = observed_performance(graded())
        self.assertAlmostEqual(m['success_rate'], 2 / 3)
        self.assertAlmostEqual(m['success_rate_unavailable_as_failure'], 2 / 6)
        self.assertEqual(m['unavailable_cases'], 3)
        html = render_observed_performance(dict(observed_performance=m))
        self.assertIn('실패로 계산 33.3%', html)
        self.assertIn('exit_price_unavailable 1', html)

    def test_payload_without_label_status_still_renders(self):
        m = observed_performance(graded().drop(columns='label_status'))
        self.assertIsNone(m['success_rate_unavailable_as_failure'])
        self.assertNotIn('실패로 계산', render_observed_performance(dict(observed_performance=m)))

    def test_legacy_unavailable_requires_a_direction(self):
        df = pd.DataFrame(dict(
            stock_code=['000001', '000002', '000003', '000004'],
            candidate_direction=['buy', 'avoid', 'buy', 'buy'],
            success_close_t1=['success', 'failure', 'pending', 'pending'],
            evaluation_state=['evaluated', 'evaluated', 'data_unavailable', 'waiting_for_outcome'],
            reason_code=[None, None, 'price_history_gap_timeout', 't1_not_available']))
        m = legacy_availability_summary(df)
        self.assertEqual((m['resolved_cases'], m['unavailable_cases']), (2, 1))
        self.assertAlmostEqual(m['success_rate_excluding_unavailable'], .5)
        self.assertAlmostEqual(m['success_rate_unavailable_as_failure'], 1 / 3)
        self.assertEqual(m['unavailable_by_reason'], {'price_history_gap_timeout': 1})


if __name__ == '__main__':
    unittest.main()
