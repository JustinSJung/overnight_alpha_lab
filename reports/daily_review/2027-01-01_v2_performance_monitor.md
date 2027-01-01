# V2 Performance Monitor - 2027-01-01

This report monitors `v2_conservative_ranker` only. It is diagnostic and does not change scoring or place trades.

## Summary

- V2 evaluated cases: **35398**
- V2 success count: **17118**
- V2 failure count: **18280**
- V2 raw success rate: **48.36%**
- V2 benchmark-adjusted evaluated cases: **22007**
- V2 benchmark-adjusted success rate: **52.02%**
- V2 benchmark coverage rate: **62.17%**
- V2 average close_t1_return: **0.05%**
- V2 average excess_t1_return: **0.12%**
- Selected-pick evaluated cases: **1255**
- Selected-pick success rate: **46.77%**
- Non-selected evaluated cases: **34143**
- Non-selected success rate: **48.42%**
- V2 diagnosis: **Weak / 약함**
- Benchmark diagnosis: **Neutral / 중립**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate |
|---|---|---|---|---|
| Top 10 | 659 | 293 | 366 | 44.46% |
| Top 20 | 1258 | 590 | 668 | 46.90% |
| Top 50 | 2648 | 1222 | 1426 | 46.15% |
| Top 100 | 3925 | 1777 | 2148 | 45.27% |

## Interpretation

- Improving means selected picks beat non-selected candidates by more than 3 percentage points.
- Weak means selected and non-selected performance are within +/-3 percentage points.
- Inverted means selected picks trail non-selected candidates by more than 3 percentage points.
- Benchmark coverage below 30% should be treated as incomplete market-relative evidence.

## Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits the same v2 population above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return | benchmark_evaluated_cases | benchmark_success_rate |
|---|---|---|---|---|---|---|---|---|---|
| buy | 6131 | 2764 | 3367 | 45.08% | -0.08% | -0.17% | -0.22% | 4947 | 49.40% |
| avoid | 29267 | 14354 | 14913 | 49.04% | 0.07% | -0.01% | 0.05% | 17060 | 52.78% |

Buy-type candidates expect a positive move (BUY_CANDIDATE/WATCHLIST); avoid-type candidates expect a negative move (AVOID). Small buy-type sample sizes should be read conservatively.