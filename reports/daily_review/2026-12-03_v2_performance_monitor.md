# V2 Performance Monitor - 2026-12-03

This report monitors `v2_conservative_ranker` only. It is diagnostic and does not change scoring or place trades.

## Summary

- V2 evaluated cases: **30976**
- V2 success count: **15185**
- V2 failure count: **15791**
- V2 raw success rate: **49.02%**
- V2 benchmark-adjusted evaluated cases: **23564**
- V2 benchmark-adjusted success rate: **52.10%**
- V2 benchmark coverage rate: **76.07%**
- V2 average close_t1_return: **0.00%**
- V2 average excess_t1_return: **0.04%**
- Selected-pick evaluated cases: **1327**
- Selected-pick success rate: **44.39%**
- Non-selected evaluated cases: **29649**
- Non-selected success rate: **49.23%**
- V2 diagnosis: **Inverted / 역방향 가능성**
- Benchmark diagnosis: **Neutral / 중립**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate |
|---|---|---|---|---|
| Top 10 | 694 | 296 | 398 | 42.65% |
| Top 20 | 1323 | 589 | 734 | 44.52% |
| Top 50 | 2498 | 1119 | 1379 | 44.80% |
| Top 100 | 3143 | 1392 | 1751 | 44.29% |

## Interpretation

- Improving means selected picks beat non-selected candidates by more than 3 percentage points.
- Weak means selected and non-selected performance are within +/-3 percentage points.
- Inverted means selected picks trail non-selected candidates by more than 3 percentage points.
- Benchmark coverage below 30% should be treated as incomplete market-relative evidence.

## Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits the same v2 population above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return | benchmark_evaluated_cases | benchmark_success_rate |
|---|---|---|---|---|---|---|---|---|---|
| buy | 3470 | 1556 | 1914 | 44.84% | -0.10% | -0.72% | -1.62% | 2292 | 48.25% |
| avoid | 27506 | 13629 | 13877 | 49.55% | 0.01% | -0.03% | -0.08% | 21272 | 52.52% |

Buy-type candidates expect a positive move (BUY_CANDIDATE/WATCHLIST); avoid-type candidates expect a negative move (AVOID). Small buy-type sample sizes should be read conservatively.