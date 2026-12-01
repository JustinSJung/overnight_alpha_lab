# V2 Performance Monitor - 2026-12-01

This report monitors `v2_conservative_ranker` only. It is diagnostic and does not change scoring or place trades.

## Summary

- V2 evaluated cases: **29507**
- V2 success count: **14405**
- V2 failure count: **15102**
- V2 raw success rate: **48.82%**
- V2 benchmark-adjusted evaluated cases: **22664**
- V2 benchmark-adjusted success rate: **51.99%**
- V2 benchmark coverage rate: **76.81%**
- V2 average close_t1_return: **0.02%**
- V2 average excess_t1_return: **0.08%**
- Selected-pick evaluated cases: **1261**
- Selected-pick success rate: **44.09%**
- Non-selected evaluated cases: **28246**
- Non-selected success rate: **49.03%**
- V2 diagnosis: **Inverted / 역방향 가능성**
- Benchmark diagnosis: **Neutral / 중립**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate |
|---|---|---|---|---|
| Top 10 | 658 | 280 | 378 | 42.55% |
| Top 20 | 1257 | 556 | 701 | 44.23% |
| Top 50 | 2344 | 1038 | 1306 | 44.28% |
| Top 100 | 2879 | 1253 | 1626 | 43.52% |

## Interpretation

- Improving means selected picks beat non-selected candidates by more than 3 percentage points.
- Weak means selected and non-selected performance are within +/-3 percentage points.
- Inverted means selected picks trail non-selected candidates by more than 3 percentage points.
- Benchmark coverage below 30% should be treated as incomplete market-relative evidence.

## Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits the same v2 population above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return | benchmark_evaluated_cases | benchmark_success_rate |
|---|---|---|---|---|---|---|---|---|---|
| buy | 3002 | 1315 | 1687 | 43.80% | -0.13% | -0.83% | -1.76% | 1966 | 52.29% |
| avoid | 26505 | 13090 | 13415 | 49.39% | 0.04% | -0.15% | -0.76% | 20698 | 51.97% |

Buy-type candidates expect a positive move (BUY_CANDIDATE/WATCHLIST); avoid-type candidates expect a negative move (AVOID). Small buy-type sample sizes should be read conservatively.