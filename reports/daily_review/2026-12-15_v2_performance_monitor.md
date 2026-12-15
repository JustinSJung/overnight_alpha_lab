# V2 Performance Monitor - 2026-12-15

This report monitors `v2_conservative_ranker` only. It is diagnostic and does not change scoring or place trades.

## Summary

- V2 evaluated cases: **33011**
- V2 success count: **16171**
- V2 failure count: **16840**
- V2 raw success rate: **48.99%**
- V2 benchmark-adjusted evaluated cases: **23227**
- V2 benchmark-adjusted success rate: **54.29%**
- V2 benchmark coverage rate: **70.36%**
- V2 average close_t1_return: **-0.02%**
- V2 average excess_t1_return: **-0.11%**
- Selected-pick evaluated cases: **1315**
- Selected-pick success rate: **45.78%**
- Non-selected evaluated cases: **31696**
- Non-selected success rate: **49.12%**
- V2 diagnosis: **Inverted / 역방향 가능성**
- Benchmark diagnosis: **Positive market-relative signal / 시장 대비 긍정 신호**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate |
|---|---|---|---|---|
| Top 10 | 688 | 311 | 377 | 45.20% |
| Top 20 | 1318 | 605 | 713 | 45.90% |
| Top 50 | 2535 | 1161 | 1374 | 45.80% |
| Top 100 | 3452 | 1561 | 1891 | 45.22% |

## Interpretation

- Improving means selected picks beat non-selected candidates by more than 3 percentage points.
- Weak means selected and non-selected performance are within +/-3 percentage points.
- Inverted means selected picks trail non-selected candidates by more than 3 percentage points.
- Benchmark coverage below 30% should be treated as incomplete market-relative evidence.

## Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits the same v2 population above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return | benchmark_evaluated_cases | benchmark_success_rate |
|---|---|---|---|---|---|---|---|---|---|
| buy | 4695 | 2107 | 2588 | 44.88% | -0.14% | -0.32% | -0.41% | 3386 | 49.41% |
| avoid | 28316 | 14064 | 14252 | 49.67% | 0.00% | -0.07% | 0.02% | 19841 | 55.12% |

Buy-type candidates expect a positive move (BUY_CANDIDATE/WATCHLIST); avoid-type candidates expect a negative move (AVOID). Small buy-type sample sizes should be read conservatively.