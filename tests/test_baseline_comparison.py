import unittest

import numpy as np
import pandas as pd

from src.evaluation.baseline_comparison import compare_selectors, daily_selector_outcomes
from src.report_generator.baseline_comparison_report import ml_comparison


def pool(dates=30, names=12, seed=5):
    rng = np.random.default_rng(seed)
    rows = []
    for day in pd.bdate_range('2026-09-01', periods=dates):
        for s in range(names):
            rows.append(dict(signal_date=day.strftime('%Y-%m-%d'), stock_code=str(s).zfill(6),
                             score=s, return_20d=-s, volatility_20d=1 + s % 4,
                             net=.01 * s - .05 + rng.normal(0, .001)))
    return pd.DataFrame(rows)


class BaselineComparisonTests(unittest.TestCase):
    def test_selectors_pick_as_defined(self):
        daily, skipped = daily_selector_outcomes(pool(), 'net', 'score', 3)
        self.assertEqual(skipped, 0)
        first = daily.iloc[0]
        self.assertAlmostEqual(first.model, np.mean([.06, .05, .04]), places=2)     # highest score
        self.assertAlmostEqual(first.momentum, np.mean([-.05, -.04, -.03]), places=2)  # highest return_20d
        self.assertAlmostEqual(first.pool, .01 * 5.5 - .05, places=2)
        self.assertGreater(first.model, first.random)

    def test_model_ascending_order_and_difference_interval(self):
        result = compare_selectors(pool(), 'net', 'score', 3, score_ascending=True)
        self.assertEqual(result['dates'], 30)
        self.assertLess(result['model_minus']['random']['upper_95'], 0)  # ascending picks the worst names here
        self.assertEqual(set(result['selectors']), {'model', 'random', 'momentum', 'low_vol', 'pool'})

    def test_same_pool_for_every_selector_and_small_dates_skipped(self):
        frame = pool(dates=25)
        frame.loc[frame.stock_code.eq('000011'), 'return_20d'] = None  # excluded for everyone
        frame = frame[~((frame.signal_date == '2026-09-01') & (frame.stock_code > '000001'))]
        daily, skipped = daily_selector_outcomes(frame, 'net', 'score', 3)
        self.assertEqual(skipped, 1)
        self.assertTrue(daily.pool_size.eq(11).all())

    def test_random_draws_are_fixed_in_advance(self):
        a, _ = daily_selector_outcomes(pool(), 'net', 'score', 3)
        b, _ = daily_selector_outcomes(pool(), 'net', 'score', 3)
        pd.testing.assert_series_equal(a.random, b.random)

    def test_ml_comparison_joins_features_one_to_one(self):
        frame = pool(dates=22).rename(columns={'score': 'probability_above_cost', 'net': 'net_return_proxy'})
        features = frame[['stock_code', 'signal_date', 'return_20d', 'volatility_20d']]
        graded = frame.drop(columns=['return_20d', 'volatility_20d'])
        payload = ml_comparison(graded, features)
        self.assertEqual(payload['results']['top5']['dates'], 22)
        with self.assertRaises(Exception):
            ml_comparison(graded, pd.concat([features, features]))

    def test_flat_price_names_are_excluded_for_every_selector(self):
        frame = pool(dates=22)
        frame.loc[frame.stock_code.eq('000000'), 'volatility_20d'] = 0
        daily, _ = daily_selector_outcomes(frame, 'net', 'score', 3)
        self.assertTrue(daily.pool_size.eq(11).all())
        raw, _ = daily_selector_outcomes(frame, 'net', 'score', 3, require_traded=False)
        self.assertTrue(raw.pool_size.eq(12).all())

    def test_missing_columns_are_refused(self):
        with self.assertRaises(ValueError):
            compare_selectors(pool().drop(columns='volatility_20d'), 'net', 'score', 3)


if __name__ == '__main__':
    unittest.main()
