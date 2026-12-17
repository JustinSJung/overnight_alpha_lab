# V2 Performance Monitor - 2026-12-17

This report monitors `v2_conservative_ranker` only. It is diagnostic and does not change scoring or place trades.

## Summary

- V2 evaluated cases: **33524**
- V2 success count: **16410**
- V2 failure count: **17114**
- V2 raw success rate: **48.95%**
- V2 benchmark-adjusted evaluated cases: **23152**
- V2 benchmark-adjusted success rate: **54.13%**
- V2 benchmark coverage rate: **69.06%**
- V2 average close_t1_return: **-0.02%**
- V2 average excess_t1_return: **-0.11%**
- Selected-pick evaluated cases: **1325**
- Selected-pick success rate: **45.81%**
- Non-selected evaluated cases: **32199**
- Non-selected success rate: **49.08%**
- V2 diagnosis: **Inverted / 역방향 가능성**
- Benchmark diagnosis: **Positive market-relative signal / 시장 대비 긍정 신호**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate |
|---|---|---|---|---|
| Top 10 | 696 | 312 | 384 | 44.83% |
| Top 20 | 1328 | 610 | 718 | 45.93% |
| Top 50 | 2569 | 1172 | 1397 | 45.62% |
| Top 100 | 3534 | 1577 | 1957 | 44.62% |

## Interpretation

- Improving means selected picks beat non-selected candidates by more than 3 percentage points.
- Weak means selected and non-selected performance are within +/-3 percentage points.
- Inverted means selected picks trail non-selected candidates by more than 3 percentage points.
- Benchmark coverage below 30% should be treated as incomplete market-relative evidence.

## Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits the same v2 population above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return | benchmark_evaluated_cases | benchmark_success_rate |
|---|---|---|---|---|---|---|---|---|---|
| buy | 4854 | 2136 | 2718 | 44.00% | -0.18% | -0.38% | -0.59% | 3531 | 48.94% |
| avoid | 28670 | 14274 | 14396 | 49.79% | 0.00% | -0.02% | 0.09% | 19621 | 55.06% |

Buy-type candidates expect a positive move (BUY_CANDIDATE/WATCHLIST); avoid-type candidates expect a negative move (AVOID). Small buy-type sample sizes should be read conservatively.