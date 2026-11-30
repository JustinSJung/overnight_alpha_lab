# V2 Performance Monitor - 2026-11-30

This report monitors `v2_conservative_ranker` only. It is diagnostic and does not change scoring or place trades.

## Summary

- V2 evaluated cases: **28710**
- V2 success count: **14284**
- V2 failure count: **14426**
- V2 raw success rate: **49.75%**
- V2 benchmark-adjusted evaluated cases: **21715**
- V2 benchmark-adjusted success rate: **51.65%**
- V2 benchmark coverage rate: **75.64%**
- V2 average close_t1_return: **-0.10%**
- V2 average excess_t1_return: **0.12%**
- Selected-pick evaluated cases: **1271**
- Selected-pick success rate: **43.67%**
- Non-selected evaluated cases: **27439**
- Non-selected success rate: **50.03%**
- V2 diagnosis: **Inverted / 역방향 가능성**
- Benchmark diagnosis: **Neutral / 중립**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate |
|---|---|---|---|---|
| Top 10 | 663 | 282 | 381 | 42.53% |
| Top 20 | 1267 | 555 | 712 | 43.80% |
| Top 50 | 2321 | 1021 | 1300 | 43.99% |
| Top 100 | 2828 | 1213 | 1615 | 42.89% |

## Interpretation

- Improving means selected picks beat non-selected candidates by more than 3 percentage points.
- Weak means selected and non-selected performance are within +/-3 percentage points.
- Inverted means selected picks trail non-selected candidates by more than 3 percentage points.
- Benchmark coverage below 30% should be treated as incomplete market-relative evidence.

## Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits the same v2 population above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return | benchmark_evaluated_cases | benchmark_success_rate |
|---|---|---|---|---|---|---|---|---|---|
| buy | 2909 | 1247 | 1662 | 42.87% | -0.22% | -1.09% | -2.01% | 1814 | 53.75% |
| avoid | 25801 | 13037 | 12764 | 50.53% | -0.08% | -0.79% | -1.54% | 19901 | 51.45% |

Buy-type candidates expect a positive move (BUY_CANDIDATE/WATCHLIST); avoid-type candidates expect a negative move (AVOID). Small buy-type sample sizes should be read conservatively.