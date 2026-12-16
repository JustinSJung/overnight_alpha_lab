# V2 Performance Monitor - 2026-12-16

This report monitors `v2_conservative_ranker` only. It is diagnostic and does not change scoring or place trades.

## Summary

- V2 evaluated cases: **33493**
- V2 success count: **16407**
- V2 failure count: **17086**
- V2 raw success rate: **48.99%**
- V2 benchmark-adjusted evaluated cases: **23114**
- V2 benchmark-adjusted success rate: **54.11%**
- V2 benchmark coverage rate: **69.01%**
- V2 average close_t1_return: **-0.02%**
- V2 average excess_t1_return: **-0.11%**
- Selected-pick evaluated cases: **1335**
- Selected-pick success rate: **45.62%**
- Non-selected evaluated cases: **32158**
- Non-selected success rate: **49.13%**
- V2 diagnosis: **Inverted / 역방향 가능성**
- Benchmark diagnosis: **Positive market-relative signal / 시장 대비 긍정 신호**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate |
|---|---|---|---|---|
| Top 10 | 698 | 314 | 384 | 44.99% |
| Top 20 | 1338 | 612 | 726 | 45.74% |
| Top 50 | 2585 | 1177 | 1408 | 45.53% |
| Top 100 | 3552 | 1595 | 1957 | 44.90% |

## Interpretation

- Improving means selected picks beat non-selected candidates by more than 3 percentage points.
- Weak means selected and non-selected performance are within +/-3 percentage points.
- Inverted means selected picks trail non-selected candidates by more than 3 percentage points.
- Benchmark coverage below 30% should be treated as incomplete market-relative evidence.

## Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits the same v2 population above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return | benchmark_evaluated_cases | benchmark_success_rate |
|---|---|---|---|---|---|---|---|---|---|
| buy | 4870 | 2158 | 2712 | 44.31% | -0.15% | -0.30% | -0.51% | 3538 | 48.84% |
| avoid | 28623 | 14249 | 14374 | 49.78% | -0.00% | -0.05% | 0.03% | 19576 | 55.06% |

Buy-type candidates expect a positive move (BUY_CANDIDATE/WATCHLIST); avoid-type candidates expect a negative move (AVOID). Small buy-type sample sizes should be read conservatively.