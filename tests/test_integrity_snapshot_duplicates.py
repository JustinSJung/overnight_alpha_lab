import unittest

import pandas as pd

from src.report_generator.dashboard_generator import data_status_label
from src.report_generator.evaluation_integrity_audit import candidate_key_series, snapshot_duplicate_audit


def snapshots(extra_duplicate=False):
    frames = []
    for day, n in [('20261229', 2), ('20261230', 3), ('20261231', 4)]:
        rows = [dict(stock_code=str(i).zfill(6), signal_date='2026-12-0' + str(i + 1), candidate_id=f'c{i}',
                     source_file=f'data/predictions/price_candidate_evaluation_{day}.csv') for i in range(n)]
        if extra_duplicate and day == '20261231':
            rows.append(dict(rows[0]))
        frames.append(pd.DataFrame(rows))
    frame = pd.concat(frames, ignore_index=True)
    frame['integrity_candidate_key'] = candidate_key_series(frame)
    return frame


class SnapshotDuplicateTests(unittest.TestCase):
    def test_cumulative_snapshots_are_not_duplicates(self):
        audit = snapshot_duplicate_audit(snapshots())
        self.assertEqual((audit['rows'], audit['duplicate_rows'], audit['duplicate_rate']), (4, 0, 0.0))
        self.assertEqual(audit['basis_file'], 'price_candidate_evaluation_20261231.csv')
        self.assertEqual(audit['concatenated_rows'], 9)
        self.assertAlmostEqual(audit['concatenated_duplicate_rate'], round(5 / 9 * 100, 2), places=1)

    def test_a_real_repeat_in_the_latest_snapshot_is_counted(self):
        audit = snapshot_duplicate_audit(snapshots(extra_duplicate=True))
        self.assertEqual((audit['rows'], audit['duplicate_rows']), (5, 1))
        self.assertAlmostEqual(audit['duplicate_rate'], 20.0)

    def test_empty_input(self):
        empty = pd.DataFrame(columns=['integrity_candidate_key', 'source_file'])
        self.assertEqual(snapshot_duplicate_audit(empty)['duplicate_rate'], 0.0)

    def test_dashboard_badge_follows_the_corrected_rate(self):
        self.assertEqual(data_status_label({'integrity_duplicate_rate': 0.0, 'integrity_total_rows': 4})[1], '양호')
        self.assertEqual(data_status_label({'integrity_duplicate_rate': 97.61, 'integrity_total_rows': 4})[1], '점검 필요')
        self.assertEqual(data_status_label({'integrity_duplicate_rate': 0.0, 'integrity_total_rows': None})[1], '점검 필요')


if __name__ == '__main__':
    unittest.main()
