# V2 Performance Monitor - 2026-12-21

This report monitors `v2_conservative_ranker` only. It is diagnostic and does not change scoring or place trades.

## Summary

- V2 evaluated cases: **32557**
- V2 success count: **15864**
- V2 failure count: **16693**
- V2 raw success rate: **48.73%**
- V2 benchmark-adjusted evaluated cases: **21607**
- V2 benchmark-adjusted success rate: **54.65%**
- V2 benchmark coverage rate: **66.37%**
- V2 average close_t1_return: **-0.01%**
- V2 average excess_t1_return: **-0.16%**
- Selected-pick evaluated cases: **1243**
- Selected-pick success rate: **45.45%**
- Non-selected evaluated cases: **31314**
- Non-selected success rate: **48.86%**
- V2 diagnosis: **Inverted / 역방향 가능성**
- Benchmark diagnosis: **Positive market-relative signal / 시장 대비 긍정 신호**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate |
|---|---|---|---|---|
| Top 10 | 652 | 291 | 361 | 44.63% |
| Top 20 | 1247 | 568 | 679 | 45.55% |
| Top 50 | 2474 | 1126 | 1348 | 45.51% |
| Top 100 | 3472 | 1554 | 1918 | 44.76% |

## Interpretation

- Improving means selected picks beat non-selected candidates by more than 3 percentage points.
- Weak means selected and non-selected performance are within +/-3 percentage points.
- Inverted means selected picks trail non-selected candidates by more than 3 percentage points.
- Benchmark coverage below 30% should be treated as incomplete market-relative evidence.

## Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits the same v2 population above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return | benchmark_evaluated_cases | benchmark_success_rate |
|---|---|---|---|---|---|---|---|---|---|
| buy | 4845 | 2126 | 2719 | 43.88% | -0.19% | -0.38% | -0.72% | 3588 | 48.24% |
| avoid | 27712 | 13738 | 13974 | 49.57% | 0.02% | 0.02% | 0.13% | 18019 | 55.92% |

Buy-type candidates expect a positive move (BUY_CANDIDATE/WATCHLIST); avoid-type candidates expect a negative move (AVOID). Small buy-type sample sizes should be read conservatively.