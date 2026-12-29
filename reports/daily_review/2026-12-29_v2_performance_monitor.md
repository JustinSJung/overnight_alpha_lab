# V2 Performance Monitor - 2026-12-29

This report monitors `v2_conservative_ranker` only. It is diagnostic and does not change scoring or place trades.

## Summary

- V2 evaluated cases: **34152**
- V2 success count: **16662**
- V2 failure count: **17490**
- V2 raw success rate: **48.79%**
- V2 benchmark-adjusted evaluated cases: **21395**
- V2 benchmark-adjusted success rate: **52.67%**
- V2 benchmark coverage rate: **62.65%**
- V2 average close_t1_return: **-0.02%**
- V2 average excess_t1_return: **0.12%**
- Selected-pick evaluated cases: **1266**
- Selected-pick success rate: **45.18%**
- Non-selected evaluated cases: **32886**
- Non-selected success rate: **48.93%**
- V2 diagnosis: **Inverted / 역방향 가능성**
- Benchmark diagnosis: **Neutral / 중립**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate |
|---|---|---|---|---|
| Top 10 | 663 | 288 | 375 | 43.44% |
| Top 20 | 1269 | 576 | 693 | 45.39% |
| Top 50 | 2613 | 1187 | 1426 | 45.43% |
| Top 100 | 3804 | 1698 | 2106 | 44.64% |

## Interpretation

- Improving means selected picks beat non-selected candidates by more than 3 percentage points.
- Weak means selected and non-selected performance are within +/-3 percentage points.
- Inverted means selected picks trail non-selected candidates by more than 3 percentage points.
- Benchmark coverage below 30% should be treated as incomplete market-relative evidence.

## Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits the same v2 population above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return | benchmark_evaluated_cases | benchmark_success_rate |
|---|---|---|---|---|---|---|---|---|---|
| buy | 5717 | 2503 | 3214 | 43.78% | -0.14% | -0.25% | -0.37% | 4503 | 50.83% |
| avoid | 28435 | 14159 | 14276 | 49.79% | 0.01% | -0.08% | -0.02% | 16892 | 53.16% |

Buy-type candidates expect a positive move (BUY_CANDIDATE/WATCHLIST); avoid-type candidates expect a negative move (AVOID). Small buy-type sample sizes should be read conservatively.