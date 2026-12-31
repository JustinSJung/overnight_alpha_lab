# V2 Performance Monitor - 2026-12-31

This report monitors `v2_conservative_ranker` only. It is diagnostic and does not change scoring or place trades.

## Summary

- V2 evaluated cases: **34418**
- V2 success count: **16588**
- V2 failure count: **17830**
- V2 raw success rate: **48.20%**
- V2 benchmark-adjusted evaluated cases: **21509**
- V2 benchmark-adjusted success rate: **52.02%**
- V2 benchmark coverage rate: **62.49%**
- V2 average close_t1_return: **0.04%**
- V2 average excess_t1_return: **0.12%**
- Selected-pick evaluated cases: **1259**
- Selected-pick success rate: **45.59%**
- Non-selected evaluated cases: **33159**
- Non-selected success rate: **48.29%**
- V2 diagnosis: **Weak / 약함**
- Benchmark diagnosis: **Neutral / 중립**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate |
|---|---|---|---|---|
| Top 10 | 657 | 282 | 375 | 42.92% |
| Top 20 | 1262 | 577 | 685 | 45.72% |
| Top 50 | 2632 | 1191 | 1441 | 45.25% |
| Top 100 | 3895 | 1746 | 2149 | 44.83% |

## Interpretation

- Improving means selected picks beat non-selected candidates by more than 3 percentage points.
- Weak means selected and non-selected performance are within +/-3 percentage points.
- Inverted means selected picks trail non-selected candidates by more than 3 percentage points.
- Benchmark coverage below 30% should be treated as incomplete market-relative evidence.

## Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits the same v2 population above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return | benchmark_evaluated_cases | benchmark_success_rate |
|---|---|---|---|---|---|---|---|---|---|
| buy | 6095 | 2728 | 3367 | 44.76% | -0.10% | -0.18% | -0.21% | 4932 | 49.41% |
| avoid | 28323 | 13860 | 14463 | 48.94% | 0.07% | -0.03% | 0.03% | 16577 | 52.80% |

Buy-type candidates expect a positive move (BUY_CANDIDATE/WATCHLIST); avoid-type candidates expect a negative move (AVOID). Small buy-type sample sizes should be read conservatively.