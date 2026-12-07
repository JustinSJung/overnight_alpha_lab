# V2 Performance Monitor - 2026-12-07

This report monitors `v2_conservative_ranker` only. It is diagnostic and does not change scoring or place trades.

## Summary

- V2 evaluated cases: **31065**
- V2 success count: **15146**
- V2 failure count: **15919**
- V2 raw success rate: **48.76%**
- V2 benchmark-adjusted evaluated cases: **23212**
- V2 benchmark-adjusted success rate: **52.69%**
- V2 benchmark coverage rate: **74.72%**
- V2 average close_t1_return: **-0.03%**
- V2 average excess_t1_return: **0.06%**
- Selected-pick evaluated cases: **1297**
- Selected-pick success rate: **44.41%**
- Non-selected evaluated cases: **29768**
- Non-selected success rate: **48.95%**
- V2 diagnosis: **Inverted / 역방향 가능성**
- Benchmark diagnosis: **Neutral / 중립**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate |
|---|---|---|---|---|
| Top 10 | 675 | 285 | 390 | 42.22% |
| Top 20 | 1293 | 576 | 717 | 44.55% |
| Top 50 | 2477 | 1109 | 1368 | 44.77% |
| Top 100 | 3158 | 1381 | 1777 | 43.73% |

## Interpretation

- Improving means selected picks beat non-selected candidates by more than 3 percentage points.
- Weak means selected and non-selected performance are within +/-3 percentage points.
- Inverted means selected picks trail non-selected candidates by more than 3 percentage points.
- Benchmark coverage below 30% should be treated as incomplete market-relative evidence.

## Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits the same v2 population above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return | benchmark_evaluated_cases | benchmark_success_rate |
|---|---|---|---|---|---|---|---|---|---|
| buy | 3714 | 1583 | 2131 | 42.62% | -0.34% | -0.77% | -1.65% | 2365 | 51.21% |
| avoid | 27351 | 13563 | 13788 | 49.59% | 0.01% | -0.05% | 0.01% | 20847 | 52.86% |

Buy-type candidates expect a positive move (BUY_CANDIDATE/WATCHLIST); avoid-type candidates expect a negative move (AVOID). Small buy-type sample sizes should be read conservatively.