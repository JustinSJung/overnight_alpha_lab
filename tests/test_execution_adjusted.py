import unittest

import pandas as pd

from src.evaluation.execution_adjusted import (
    ROUND_TRIP_COST, add_open_entry_columns, open_entry_summary,
)


def legacy_rows():
    # base close 100; next open 102; closes t1 101, t3 105, t5 99.
    return pd.DataFrame([
        dict(stock_code='000001', candidate_direction='buy', next_open_return=.02,
             close_t1_return=.01, close_t3_return=.05, close_t5_return=-.01, next_close_return=.01),
        dict(stock_code='000002', candidate_direction='avoid', next_open_return=.02,
             close_t1_return=.01, close_t3_return=.05, close_t5_return=-.01, next_close_return=.01),
        # no next open -> never estimated
        dict(stock_code='000003', candidate_direction='buy', next_open_return=None,
             close_t1_return=.03, close_t3_return=None, close_t5_return=None, next_close_return=.03),
        # limit-like moves are only flagged
        dict(stock_code='000004', candidate_direction='buy', next_open_return=.30,
             close_t1_return=.30, close_t3_return=.40, close_t5_return=.50, next_close_return=.30),
        dict(stock_code='000005', candidate_direction='buy', next_open_return=-.10,
             close_t1_return=-.30, close_t3_return=-.40, close_t5_return=-.40, next_close_return=-.30),
    ])


class ExecutionAdjustedTests(unittest.TestCase):
    def test_open_entry_return_is_derived_from_shared_close_base(self):
        out = add_open_entry_columns(legacy_rows())
        self.assertAlmostEqual(out.open_entry_return_t1[0], 101 / 102 - 1)
        self.assertAlmostEqual(out.open_entry_return_t3[0], 105 / 102 - 1)
        self.assertAlmostEqual(out.open_entry_net_return_t5[0], 99 / 102 - 1 - ROUND_TRIP_COST)

    def test_legacy_close_entry_success_can_become_failure(self):
        out = add_open_entry_columns(legacy_rows())
        # close-to-close t1 was +1% (legacy success); from the open it is -1% - cost.
        self.assertEqual(out.success_open_net_t1[0], 'failure')
        self.assertEqual(out.success_open_net_t1[1], 'success')  # avoid: buying lost after cost
        self.assertEqual(out.success_open_net_t3[0], 'success')

    def test_missing_next_open_stays_pending(self):
        out = add_open_entry_columns(legacy_rows())
        self.assertTrue(pd.isna(out.open_entry_return_t1[2]))
        self.assertEqual(out.success_open_net_t1[2], 'pending')

    def test_existing_columns_are_not_modified_and_exact_values_win(self):
        rows = legacy_rows()
        rows['open_entry_return_t1'] = [.5, None, None, None, None]
        out = add_open_entry_columns(rows)
        pd.testing.assert_series_equal(out.close_t1_return, rows.close_t1_return)
        self.assertEqual(out.open_entry_return_t1[0], .5)
        self.assertAlmostEqual(out.open_entry_return_t1[1], 101 / 102 - 1)

    def test_limit_flags_and_summary(self):
        summary = open_entry_summary(legacy_rows(), 1)
        self.assertEqual(summary['evaluated_count'], 4)
        self.assertEqual(summary['pending_count'], 1)
        self.assertEqual(summary['entry_limit_up_flags'], 1)
        self.assertEqual(summary['day1_limit_down_flags'], 1)

    def test_not_scored_hold_rows_stay_unscored(self):
        rows = legacy_rows()
        rows['evaluation_state'] = ['evaluated', 'evaluated', 'waiting_for_outcome', 'evaluated', 'not_scored']
        out = add_open_entry_columns(rows)
        self.assertEqual(out.success_open_net_t1[4], 'pending')

    def test_cost_must_be_valid(self):
        with self.assertRaises(ValueError):
            add_open_entry_columns(legacy_rows(), cost=1.5)


if __name__ == '__main__':
    unittest.main()
