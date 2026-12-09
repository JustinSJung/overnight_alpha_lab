# V2 Performance Monitor - 2026-12-09

This report monitors `v2_conservative_ranker` only. It is diagnostic and does not change scoring or place trades.

## Summary

- V2 evaluated cases: **31729**
- V2 success count: **15514**
- V2 failure count: **16215**
- V2 raw success rate: **48.90%**
- V2 benchmark-adjusted evaluated cases: **23516**
- V2 benchmark-adjusted success rate: **52.94%**
- V2 benchmark coverage rate: **74.12%**
- V2 average close_t1_return: **-0.01%**
- V2 average excess_t1_return: **0.01%**
- Selected-pick evaluated cases: **1342**
- Selected-pick success rate: **44.49%**
- Non-selected evaluated cases: **30387**
- Non-selected success rate: **49.09%**
- V2 diagnosis: **Inverted / 역방향 가능성**
- Benchmark diagnosis: **Neutral / 중립**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate |
|---|---|---|---|---|
| Top 10 | 699 | 301 | 398 | 43.06% |
| Top 20 | 1339 | 597 | 742 | 44.59% |
| Top 50 | 2567 | 1154 | 1413 | 44.96% |
| Top 100 | 3315 | 1465 | 1850 | 44.19% |

## Interpretation

- Improving means selected picks beat non-selected candidates by more than 3 percentage points.
- Weak means selected and non-selected performance are within +/-3 percentage points.
- Inverted means selected picks trail non-selected candidates by more than 3 percentage points.
- Benchmark coverage below 30% should be treated as incomplete market-relative evidence.

## Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits the same v2 population above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return | benchmark_evaluated_cases | benchmark_success_rate |
|---|---|---|---|---|---|---|---|---|---|
| buy | 4045 | 1800 | 2245 | 44.50% | -0.16% | -0.56% | -1.25% | 2568 | 49.69% |
| avoid | 27684 | 13714 | 13970 | 49.54% | 0.01% | -0.05% | 0.05% | 20948 | 53.34% |

Buy-type candidates expect a positive move (BUY_CANDIDATE/WATCHLIST); avoid-type candidates expect a negative move (AVOID). Small buy-type sample sizes should be read conservatively.