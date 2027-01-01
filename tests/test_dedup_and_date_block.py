from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import numpy as np
import pandas as pd

from src.evaluation.date_block_reliability import date_block_reliability
from src.evaluation.metrics import reliability_score_from_wilson
from src.features import ml_dataset_builder as builder


def write(df, folder, name):
    path = Path(folder) / name
    df.to_csv(path, index=False)
    return str(path)


class MlDatasetDedupTests(unittest.TestCase):
    def test_repeated_side_rows_no_longer_multiply_events(self):
        key = dict(stock_code='5930', event_type='supply_contract', event_date='20261230')
        scored = pd.DataFrame([dict(key, corp_name='A', report_nm='단일판매ㆍ공급계약체결', rcept_no='20261230000001'),
                               dict(key, corp_name='A', report_nm='단일판매ㆍ공급계약체결(자회사)', rcept_no='20261230000002'),
                               dict(key, corp_name='A', report_nm='단일판매ㆍ공급계약체결', rcept_no='20261230000001')])
        news = pd.DataFrame([dict(key, news_count=3)] * 4)
        notes = pd.DataFrame([dict(key, prediction_result='pending')] * 3)
        reaction = pd.DataFrame([dict(key, next_open_return=.01)] * 5)
        with tempfile.TemporaryDirectory() as tmp:
            files = {'scored_key_events_': write(scored, tmp, 's.csv'), 'event_news_features_': write(news, tmp, 'n.csv'),
                     'error_notes_': write(notes, tmp, 'e.csv')}
            with patch.object(builder, 'get_latest_file', side_effect=lambda directory, prefix: files[prefix]), \
                    patch.object(builder, 'load_reaction_results', return_value=reaction):
                dataset = builder.build_ml_dataset()
        self.assertEqual(len(dataset), 2)  # 2 distinct filings; was 2 x 4 x 5 x 3 + exact repeat
        self.assertEqual(sorted(dataset.rcept_no.astype(str)), ['20261230000001', '20261230000002'])
        self.assertTrue(dataset.news_count.eq(3).all())

    def test_one_row_per_key_keeps_latest(self):
        frame = pd.DataFrame(dict(stock_code=['1', '1'], event_type=['x', 'x'], event_date=['d', 'd'], v=[1, 2]))
        out = builder.one_row_per_key(frame, ['stock_code', 'event_type', 'event_date'])
        self.assertEqual(out.v.tolist(), [2])


class DateBlockReliabilityTests(unittest.TestCase):
    def frame(self, dates=60, per_day=30, seed=3):
        rng = np.random.default_rng(seed)
        rows = []
        for day in pd.bdate_range('2026-07-01', periods=dates):
            common = rng.random() < .5  # whole day moves together
            for s in range(per_day):
                win = rng.random() < (.8 if common else .2)
                rows.append(dict(signal_date=day.strftime('%Y-%m-%d'), result='success' if win else 'failure'))
        return pd.DataFrame(rows)

    def test_correlated_days_give_a_lower_bound_below_wilson(self):
        df = self.frame()
        block = date_block_reliability(df, df.result)
        wilson = reliability_score_from_wilson(int(df.result.eq('success').sum()), len(df))
        self.assertEqual(block['dates'], 60)
        self.assertLess(block['score'], wilson)
        self.assertLess(block['score'], block['daily_mean_rate'])

    def test_too_few_dates_give_no_bound(self):
        df = self.frame(dates=10)
        self.assertIsNone(date_block_reliability(df, df.result)['score'])

    def test_pending_and_undated_cases_are_not_counted(self):
        df = self.frame(dates=25)
        df.loc[0, 'result'] = 'pending'
        df.loc[1, 'signal_date'] = None
        block = date_block_reliability(df, df.result)
        self.assertEqual(block['cases'], len(df) - 2)
        self.assertEqual(block['cases_without_date'], 1)

    def test_candidate_date_is_the_fallback(self):
        df = self.frame(dates=25).rename(columns={'signal_date': 'candidate_date'})
        self.assertEqual(date_block_reliability(df, df.result)['dates'], 25)


if __name__ == '__main__':
    unittest.main()
