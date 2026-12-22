# V2 Performance Monitor - 2026-12-22

This report monitors `v2_conservative_ranker` only. It is diagnostic and does not change scoring or place trades.

## Summary

- V2 evaluated cases: **33373**
- V2 success count: **16176**
- V2 failure count: **17197**
- V2 raw success rate: **48.47%**
- V2 benchmark-adjusted evaluated cases: **22048**
- V2 benchmark-adjusted success rate: **54.58%**
- V2 benchmark coverage rate: **66.07%**
- V2 average close_t1_return: **0.01%**
- V2 average excess_t1_return: **-0.18%**
- Selected-pick evaluated cases: **1275**
- Selected-pick success rate: **45.65%**
- Non-selected evaluated cases: **32098**
- Non-selected success rate: **48.58%**
- V2 diagnosis: **Weak / 약함**
- Benchmark diagnosis: **Positive market-relative signal / 시장 대비 긍정 신호**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate |
|---|---|---|---|---|
| Top 10 | 674 | 301 | 373 | 44.66% |
| Top 20 | 1278 | 585 | 693 | 45.77% |
| Top 50 | 2542 | 1164 | 1378 | 45.79% |
| Top 100 | 3583 | 1613 | 1970 | 45.02% |

## Interpretation

- Improving means selected picks beat non-selected candidates by more than 3 percentage points.
- Weak means selected and non-selected performance are within +/-3 percentage points.
- Inverted means selected picks trail non-selected candidates by more than 3 percentage points.
- Benchmark coverage below 30% should be treated as incomplete market-relative evidence.

## Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits the same v2 population above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return | benchmark_evaluated_cases | benchmark_success_rate |
|---|---|---|---|---|---|---|---|---|---|
| buy | 5008 | 2215 | 2793 | 44.23% | -0.15% | -0.31% | -0.49% | 3732 | 47.59% |
| avoid | 28365 | 13961 | 14404 | 49.22% | 0.03% | 0.01% | 0.12% | 18316 | 56.01% |

Buy-type candidates expect a positive move (BUY_CANDIDATE/WATCHLIST); avoid-type candidates expect a negative move (AVOID). Small buy-type sample sizes should be read conservatively.