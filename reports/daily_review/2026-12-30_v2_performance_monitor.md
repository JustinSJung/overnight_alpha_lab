# V2 Performance Monitor - 2026-12-30

This report monitors `v2_conservative_ranker` only. It is diagnostic and does not change scoring or place trades.

## Summary

- V2 evaluated cases: **34344**
- V2 success count: **16704**
- V2 failure count: **17640**
- V2 raw success rate: **48.64%**
- V2 benchmark-adjusted evaluated cases: **21089**
- V2 benchmark-adjusted success rate: **51.84%**
- V2 benchmark coverage rate: **61.41%**
- V2 average close_t1_return: **-0.00%**
- V2 average excess_t1_return: **0.10%**
- Selected-pick evaluated cases: **1270**
- Selected-pick success rate: **45.51%**
- Non-selected evaluated cases: **33074**
- Non-selected success rate: **48.76%**
- V2 diagnosis: **Inverted / 역방향 가능성**
- Benchmark diagnosis: **Neutral / 중립**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate |
|---|---|---|---|---|
| Top 10 | 671 | 289 | 382 | 43.07% |
| Top 20 | 1273 | 581 | 692 | 45.64% |
| Top 50 | 2609 | 1183 | 1426 | 45.34% |
| Top 100 | 3832 | 1707 | 2125 | 44.55% |

## Interpretation

- Improving means selected picks beat non-selected candidates by more than 3 percentage points.
- Weak means selected and non-selected performance are within +/-3 percentage points.
- Inverted means selected picks trail non-selected candidates by more than 3 percentage points.
- Benchmark coverage below 30% should be treated as incomplete market-relative evidence.

## Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits the same v2 population above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return | benchmark_evaluated_cases | benchmark_success_rate |
|---|---|---|---|---|---|---|---|---|---|
| buy | 5916 | 2612 | 3304 | 44.15% | -0.13% | -0.24% | -0.27% | 4724 | 48.43% |
| avoid | 28428 | 14092 | 14336 | 49.57% | 0.03% | -0.10% | -0.06% | 16365 | 52.83% |

Buy-type candidates expect a positive move (BUY_CANDIDATE/WATCHLIST); avoid-type candidates expect a negative move (AVOID). Small buy-type sample sizes should be read conservatively.