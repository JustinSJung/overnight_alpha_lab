# V2 Performance Monitor - 2026-12-04

This report monitors `v2_conservative_ranker` only. It is diagnostic and does not change scoring or place trades.

## Summary

- V2 evaluated cases: **31359**
- V2 success count: **15272**
- V2 failure count: **16087**
- V2 raw success rate: **48.70%**
- V2 benchmark-adjusted evaluated cases: **24018**
- V2 benchmark-adjusted success rate: **52.34%**
- V2 benchmark coverage rate: **76.59%**
- V2 average close_t1_return: **-0.03%**
- V2 average excess_t1_return: **0.12%**
- Selected-pick evaluated cases: **1328**
- Selected-pick success rate: **44.13%**
- Non-selected evaluated cases: **30031**
- Non-selected success rate: **48.90%**
- V2 diagnosis: **Inverted / 역방향 가능성**
- Benchmark diagnosis: **Neutral / 중립**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate |
|---|---|---|---|---|
| Top 10 | 694 | 296 | 398 | 42.65% |
| Top 20 | 1324 | 586 | 738 | 44.26% |
| Top 50 | 2525 | 1120 | 1405 | 44.36% |
| Top 100 | 3220 | 1392 | 1828 | 43.23% |

## Interpretation

- Improving means selected picks beat non-selected candidates by more than 3 percentage points.
- Weak means selected and non-selected performance are within +/-3 percentage points.
- Inverted means selected picks trail non-selected candidates by more than 3 percentage points.
- Benchmark coverage below 30% should be treated as incomplete market-relative evidence.

## Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits the same v2 population above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return | benchmark_evaluated_cases | benchmark_success_rate |
|---|---|---|---|---|---|---|---|---|---|
| buy | 3777 | 1591 | 2186 | 42.12% | -0.32% | -0.72% | -1.63% | 2621 | 53.11% |
| avoid | 27582 | 13681 | 13901 | 49.60% | 0.01% | -0.03% | 0.07% | 21397 | 52.25% |

Buy-type candidates expect a positive move (BUY_CANDIDATE/WATCHLIST); avoid-type candidates expect a negative move (AVOID). Small buy-type sample sizes should be read conservatively.