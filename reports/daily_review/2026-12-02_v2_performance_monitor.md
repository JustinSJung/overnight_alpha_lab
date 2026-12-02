# V2 Performance Monitor - 2026-12-02

This report monitors `v2_conservative_ranker` only. It is diagnostic and does not change scoring or place trades.

## Summary

- V2 evaluated cases: **30850**
- V2 success count: **15097**
- V2 failure count: **15753**
- V2 raw success rate: **48.94%**
- V2 benchmark-adjusted evaluated cases: **23316**
- V2 benchmark-adjusted success rate: **52.03%**
- V2 benchmark coverage rate: **75.58%**
- V2 average close_t1_return: **-0.01%**
- V2 average excess_t1_return: **0.06%**
- Selected-pick evaluated cases: **1324**
- Selected-pick success rate: **43.58%**
- Non-selected evaluated cases: **29526**
- Non-selected success rate: **49.18%**
- V2 diagnosis: **Inverted / 역방향 가능성**
- Benchmark diagnosis: **Neutral / 중립**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate |
|---|---|---|---|---|
| Top 10 | 689 | 287 | 402 | 41.65% |
| Top 20 | 1320 | 577 | 743 | 43.71% |
| Top 50 | 2484 | 1095 | 1389 | 44.08% |
| Top 100 | 3078 | 1334 | 1744 | 43.34% |

## Interpretation

- Improving means selected picks beat non-selected candidates by more than 3 percentage points.
- Weak means selected and non-selected performance are within +/-3 percentage points.
- Inverted means selected picks trail non-selected candidates by more than 3 percentage points.
- Benchmark coverage below 30% should be treated as incomplete market-relative evidence.

## Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits the same v2 population above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return | benchmark_evaluated_cases | benchmark_success_rate |
|---|---|---|---|---|---|---|---|---|---|
| buy | 3338 | 1435 | 1903 | 42.99% | -0.19% | -0.90% | -1.77% | 2118 | 50.05% |
| avoid | 27512 | 13662 | 13850 | 49.66% | 0.01% | -0.06% | -0.51% | 21198 | 52.23% |

Buy-type candidates expect a positive move (BUY_CANDIDATE/WATCHLIST); avoid-type candidates expect a negative move (AVOID). Small buy-type sample sizes should be read conservatively.