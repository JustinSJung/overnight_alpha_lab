import json
from pathlib import Path
import tempfile
import unittest

import numpy as np
import pandas as pd

from src.crawler.market_clock import KST
from src.evaluator.forecast_grade_archive import (
    FIELDS, archive_final_dates, calibration_summary, calibration_table, read_archive, update_archive,
)


def graded(days=25, pending_last=True):
    rng = np.random.default_rng(7)
    rows = []
    for i, day in enumerate(pd.bdate_range('2026-10-21', periods=days)):
        for s in range(10):
            p = .3 + .04 * (s % 6)
            last = pending_last and i == days - 1
            rows.append(dict(prediction_id=f'{i}-{s}', stock_code=str(s).zfill(6), signal_date=day.strftime('%Y-%m-%d'),
                             recorded_at='x', model_trained_at='y', model_dataset_sha256='z',
                             target_version='next_open_to_fifth_close_v1', probability_above_cost=p,
                             validation_base_rate=.4, fixed_policy_selected=False, entry_date=None, target_date=None,
                             label_status='awaiting_future_sessions' if last else 'resolved',
                             target_return=None, net_return_proxy=None,
                             target=float('nan') if last else float(rng.random() < p)))
    return pd.DataFrame(rows)[FIELDS]


class ForecastGradeArchiveTests(unittest.TestCase):
    def test_only_final_dates_are_archived_and_never_overwritten(self):
        with tempfile.TemporaryDirectory() as tmp:
            frame = graded()
            written, unchanged, changed = archive_final_dates(frame, tmp)
            self.assertEqual(len(written), 24)
            self.assertFalse((Path(tmp) / 'ml_next_open_graded_20261124.csv').exists())
            before = (Path(tmp) / written[0]).read_bytes()
            frame.loc[frame.prediction_id.eq('0-0'), 'target'] = 1 - frame.loc[frame.prediction_id.eq('0-0'), 'target']
            written2, unchanged2, changed2 = archive_final_dates(frame, tmp)
            self.assertEqual((written2, unchanged2, changed2), ([], 23, 1))
            self.assertEqual((Path(tmp) / written[0]).read_bytes(), before)
            self.assertEqual(len(read_archive(tmp)), 240)

    def test_missing_columns_are_refused(self):
        with tempfile.TemporaryDirectory() as tmp, self.assertRaises(ValueError):
            archive_final_dates(graded().drop(columns='label_status'), tmp)

    def test_calibration_table_uses_fixed_bins_and_date_blocks(self):
        table = calibration_table(graded(pending_last=False))
        self.assertEqual(len(table), 8)
        self.assertEqual(int(table.cases.sum()), 250)
        filled = table[table.cases > 0]
        self.assertTrue(filled.observed_lower_95.notna().all())
        self.assertTrue((filled.observed_lower_95 <= filled.observed_rate).all())
        summary = calibration_summary(graded(pending_last=False))
        self.assertAlmostEqual(summary['observed_minus_predicted'],
                               summary['observed_rate'] - summary['mean_probability'])
        self.assertGreaterEqual(summary['expected_calibration_error'], 0)

    def test_update_archive_end_to_end(self):
        with tempfile.TemporaryDirectory() as tmp:
            ledger, out, reports = Path(tmp, 'ledger'), Path(tmp, 'grades'), Path(tmp, 'reports')
            ledger.mkdir(), reports.mkdir()
            graded().to_csv(ledger / 'ml_next_open_system_evaluation_20261125.csv', index=False)
            now = pd.Timestamp('2026-11-25 20:00', tz=KST).to_pydatetime()
            status = update_archive(ledger, out, reports, now)
            self.assertEqual(status['archived_dates'], 24)
            self.assertEqual(status['calibration']['resolved_cases'], 240)
            self.assertTrue((reports / '2026-11-25_ml_next_open_calibration.csv').exists())
            saved = json.loads((reports / '2026-11-25_ml_next_open_calibration.json').read_text())
            self.assertEqual(saved['source'], 'ml_next_open_system_evaluation_20261125.csv')

    def test_update_archive_without_grades_is_harmless(self):
        with tempfile.TemporaryDirectory() as tmp:
            status = update_archive(tmp, Path(tmp, 'g'), Path(tmp), pd.Timestamp('2026-11-25', tz=KST).to_pydatetime())
            self.assertEqual(status['archived_dates'], 0)


if __name__ == '__main__':
    unittest.main()
