# V2 Performance Monitor - 2026-12-11

This report monitors `v2_conservative_ranker` only. It is diagnostic and does not change scoring or place trades.

## Summary

- V2 evaluated cases: **32276**
- V2 success count: **15832**
- V2 failure count: **16444**
- V2 raw success rate: **49.05%**
- V2 benchmark-adjusted evaluated cases: **24434**
- V2 benchmark-adjusted success rate: **52.53%**
- V2 benchmark coverage rate: **75.70%**
- V2 average close_t1_return: **-0.04%**
- V2 average excess_t1_return: **0.08%**
- Selected-pick evaluated cases: **1297**
- Selected-pick success rate: **44.95%**
- Non-selected evaluated cases: **30979**
- Non-selected success rate: **49.22%**
- V2 diagnosis: **Inverted / 역방향 가능성**
- Benchmark diagnosis: **Neutral / 중립**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate |
|---|---|---|---|---|
| Top 10 | 682 | 299 | 383 | 43.84% |
| Top 20 | 1300 | 587 | 713 | 45.15% |
| Top 50 | 2484 | 1123 | 1361 | 45.21% |
| Top 100 | 3310 | 1468 | 1842 | 44.35% |

## Interpretation

- Improving means selected picks beat non-selected candidates by more than 3 percentage points.
- Weak means selected and non-selected performance are within +/-3 percentage points.
- Inverted means selected picks trail non-selected candidates by more than 3 percentage points.
- Benchmark coverage below 30% should be treated as incomplete market-relative evidence.

## Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits the same v2 population above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return | benchmark_evaluated_cases | benchmark_success_rate |
|---|---|---|---|---|---|---|---|---|---|
| buy | 4337 | 1902 | 2435 | 43.86% | -0.22% | -0.28% | -0.74% | 3069 | 50.77% |
| avoid | 27939 | 13930 | 14009 | 49.86% | -0.02% | -0.07% | 0.04% | 21365 | 52.79% |

Buy-type candidates expect a positive move (BUY_CANDIDATE/WATCHLIST); avoid-type candidates expect a negative move (AVOID). Small buy-type sample sizes should be read conservatively.