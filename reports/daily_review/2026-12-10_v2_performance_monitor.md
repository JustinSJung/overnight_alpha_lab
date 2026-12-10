# V2 Performance Monitor - 2026-12-10

This report monitors `v2_conservative_ranker` only. It is diagnostic and does not change scoring or place trades.

## Summary

- V2 evaluated cases: **32054**
- V2 success count: **15625**
- V2 failure count: **16429**
- V2 raw success rate: **48.75%**
- V2 benchmark-adjusted evaluated cases: **23991**
- V2 benchmark-adjusted success rate: **52.77%**
- V2 benchmark coverage rate: **74.85%**
- V2 average close_t1_return: **0.00%**
- V2 average excess_t1_return: **-0.01%**
- Selected-pick evaluated cases: **1323**
- Selected-pick success rate: **44.67%**
- Non-selected evaluated cases: **30731**
- Non-selected success rate: **48.92%**
- V2 diagnosis: **Inverted / 역방향 가능성**
- Benchmark diagnosis: **Neutral / 중립**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate |
|---|---|---|---|---|
| Top 10 | 708 | 306 | 402 | 43.22% |
| Top 20 | 1327 | 593 | 734 | 44.69% |
| Top 50 | 2528 | 1146 | 1382 | 45.33% |
| Top 100 | 3312 | 1482 | 1830 | 44.75% |

## Interpretation

- Improving means selected picks beat non-selected candidates by more than 3 percentage points.
- Weak means selected and non-selected performance are within +/-3 percentage points.
- Inverted means selected picks trail non-selected candidates by more than 3 percentage points.
- Benchmark coverage below 30% should be treated as incomplete market-relative evidence.

## Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits the same v2 population above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return | benchmark_evaluated_cases | benchmark_success_rate |
|---|---|---|---|---|---|---|---|---|---|
| buy | 4178 | 1869 | 2309 | 44.73% | -0.14% | -0.31% | -0.81% | 2829 | 46.69% |
| avoid | 27876 | 13756 | 14120 | 49.35% | 0.02% | -0.04% | 0.06% | 21162 | 53.59% |

Buy-type candidates expect a positive move (BUY_CANDIDATE/WATCHLIST); avoid-type candidates expect a negative move (AVOID). Small buy-type sample sizes should be read conservatively.