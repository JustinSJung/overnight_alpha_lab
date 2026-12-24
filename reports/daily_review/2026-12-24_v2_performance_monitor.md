# V2 Performance Monitor - 2026-12-24

This report monitors `v2_conservative_ranker` only. It is diagnostic and does not change scoring or place trades.

## Summary

- V2 evaluated cases: **34493**
- V2 success count: **16803**
- V2 failure count: **17690**
- V2 raw success rate: **48.71%**
- V2 benchmark-adjusted evaluated cases: **22445**
- V2 benchmark-adjusted success rate: **54.35%**
- V2 benchmark coverage rate: **65.07%**
- V2 average close_t1_return: **0.00%**
- V2 average excess_t1_return: **-0.09%**
- Selected-pick evaluated cases: **1293**
- Selected-pick success rate: **45.94%**
- Non-selected evaluated cases: **33200**
- Non-selected success rate: **48.82%**
- V2 diagnosis: **Weak / 약함**
- Benchmark diagnosis: **Positive market-relative signal / 시장 대비 긍정 신호**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate |
|---|---|---|---|---|
| Top 10 | 683 | 312 | 371 | 45.68% |
| Top 20 | 1296 | 597 | 699 | 46.06% |
| Top 50 | 2636 | 1208 | 1428 | 45.83% |
| Top 100 | 3786 | 1707 | 2079 | 45.09% |

## Interpretation

- Improving means selected picks beat non-selected candidates by more than 3 percentage points.
- Weak means selected and non-selected performance are within +/-3 percentage points.
- Inverted means selected picks trail non-selected candidates by more than 3 percentage points.
- Benchmark coverage below 30% should be treated as incomplete market-relative evidence.

## Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits the same v2 population above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return | benchmark_evaluated_cases | benchmark_success_rate |
|---|---|---|---|---|---|---|---|---|---|
| buy | 5475 | 2447 | 3028 | 44.69% | -0.13% | -0.27% | -0.48% | 4206 | 50.02% |
| avoid | 29018 | 14356 | 14662 | 49.47% | 0.03% | 0.03% | 0.13% | 18239 | 55.35% |

Buy-type candidates expect a positive move (BUY_CANDIDATE/WATCHLIST); avoid-type candidates expect a negative move (AVOID). Small buy-type sample sizes should be read conservatively.