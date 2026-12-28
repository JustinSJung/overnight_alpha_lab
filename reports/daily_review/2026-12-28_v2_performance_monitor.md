# V2 Performance Monitor - 2026-12-28

This report monitors `v2_conservative_ranker` only. It is diagnostic and does not change scoring or place trades.

## Summary

- V2 evaluated cases: **35768**
- V2 success count: **17505**
- V2 failure count: **18263**
- V2 raw success rate: **48.94%**
- V2 benchmark-adjusted evaluated cases: **21819**
- V2 benchmark-adjusted success rate: **52.55%**
- V2 benchmark coverage rate: **61.00%**
- V2 average close_t1_return: **-0.03%**
- V2 average excess_t1_return: **0.10%**
- Selected-pick evaluated cases: **1314**
- Selected-pick success rate: **45.51%**
- Non-selected evaluated cases: **34454**
- Non-selected success rate: **49.07%**
- V2 diagnosis: **Inverted / 역방향 가능성**
- Benchmark diagnosis: **Neutral / 중립**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate |
|---|---|---|---|---|
| Top 10 | 689 | 304 | 385 | 44.12% |
| Top 20 | 1317 | 601 | 716 | 45.63% |
| Top 50 | 2674 | 1215 | 1459 | 45.44% |
| Top 100 | 3839 | 1719 | 2120 | 44.78% |

## Interpretation

- Improving means selected picks beat non-selected candidates by more than 3 percentage points.
- Weak means selected and non-selected performance are within +/-3 percentage points.
- Inverted means selected picks trail non-selected candidates by more than 3 percentage points.
- Benchmark coverage below 30% should be treated as incomplete market-relative evidence.

## Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits the same v2 population above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return | benchmark_evaluated_cases | benchmark_success_rate |
|---|---|---|---|---|---|---|---|---|---|
| buy | 5532 | 2459 | 3073 | 44.45% | -0.15% | -0.29% | -0.48% | 4223 | 50.22% |
| avoid | 30236 | 15046 | 15190 | 49.76% | -0.00% | -0.08% | -0.02% | 17596 | 53.11% |

Buy-type candidates expect a positive move (BUY_CANDIDATE/WATCHLIST); avoid-type candidates expect a negative move (AVOID). Small buy-type sample sizes should be read conservatively.