# V2 Performance Monitor - 2026-12-08

This report monitors `v2_conservative_ranker` only. It is diagnostic and does not change scoring or place trades.

## Summary

- V2 evaluated cases: **31113**
- V2 success count: **15176**
- V2 failure count: **15937**
- V2 raw success rate: **48.78%**
- V2 benchmark-adjusted evaluated cases: **23199**
- V2 benchmark-adjusted success rate: **52.95%**
- V2 benchmark coverage rate: **74.56%**
- V2 average close_t1_return: **0.00%**
- V2 average excess_t1_return: **-0.01%**
- Selected-pick evaluated cases: **1298**
- Selected-pick success rate: **44.53%**
- Non-selected evaluated cases: **29815**
- Non-selected success rate: **48.96%**
- V2 diagnosis: **Inverted / 역방향 가능성**
- Benchmark diagnosis: **Neutral / 중립**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate |
|---|---|---|---|---|
| Top 10 | 675 | 288 | 387 | 42.67% |
| Top 20 | 1294 | 578 | 716 | 44.67% |
| Top 50 | 2495 | 1127 | 1368 | 45.17% |
| Top 100 | 3219 | 1439 | 1780 | 44.70% |

## Interpretation

- Improving means selected picks beat non-selected candidates by more than 3 percentage points.
- Weak means selected and non-selected performance are within +/-3 percentage points.
- Inverted means selected picks trail non-selected candidates by more than 3 percentage points.
- Benchmark coverage below 30% should be treated as incomplete market-relative evidence.

## Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits the same v2 population above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return | benchmark_evaluated_cases | benchmark_success_rate |
|---|---|---|---|---|---|---|---|---|---|
| buy | 3936 | 1771 | 2165 | 44.99% | -0.15% | -0.53% | -1.19% | 2533 | 49.03% |
| avoid | 27177 | 13405 | 13772 | 49.32% | 0.02% | -0.05% | 0.06% | 20666 | 53.43% |

Buy-type candidates expect a positive move (BUY_CANDIDATE/WATCHLIST); avoid-type candidates expect a negative move (AVOID). Small buy-type sample sizes should be read conservatively.