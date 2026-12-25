# V2 Performance Monitor - 2026-12-25

This report monitors `v2_conservative_ranker` only. It is diagnostic and does not change scoring or place trades.

## Summary

- V2 evaluated cases: **33656**
- V2 success count: **16428**
- V2 failure count: **17228**
- V2 raw success rate: **48.81%**
- V2 benchmark-adjusted evaluated cases: **22125**
- V2 benchmark-adjusted success rate: **54.48%**
- V2 benchmark coverage rate: **65.74%**
- V2 average close_t1_return: **0.01%**
- V2 average excess_t1_return: **-0.10%**
- Selected-pick evaluated cases: **1244**
- Selected-pick success rate: **46.22%**
- Non-selected evaluated cases: **32412**
- Non-selected success rate: **48.91%**
- V2 diagnosis: **Weak / 약함**
- Benchmark diagnosis: **Positive market-relative signal / 시장 대비 긍정 신호**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate |
|---|---|---|---|---|
| Top 10 | 653 | 296 | 357 | 45.33% |
| Top 20 | 1247 | 578 | 669 | 46.35% |
| Top 50 | 2556 | 1179 | 1377 | 46.13% |
| Top 100 | 3688 | 1669 | 2019 | 45.25% |

## Interpretation

- Improving means selected picks beat non-selected candidates by more than 3 percentage points.
- Weak means selected and non-selected performance are within +/-3 percentage points.
- Inverted means selected picks trail non-selected candidates by more than 3 percentage points.
- Benchmark coverage below 30% should be treated as incomplete market-relative evidence.

## Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits the same v2 population above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return | benchmark_evaluated_cases | benchmark_success_rate |
|---|---|---|---|---|---|---|---|---|---|
| buy | 5373 | 2407 | 2966 | 44.80% | -0.13% | -0.23% | -0.40% | 4141 | 50.08% |
| avoid | 28283 | 14021 | 14262 | 49.57% | 0.04% | -0.00% | 0.05% | 17984 | 55.49% |

Buy-type candidates expect a positive move (BUY_CANDIDATE/WATCHLIST); avoid-type candidates expect a negative move (AVOID). Small buy-type sample sizes should be read conservatively.