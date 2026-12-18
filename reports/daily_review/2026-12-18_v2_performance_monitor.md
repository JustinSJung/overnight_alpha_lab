# V2 Performance Monitor - 2026-12-18

This report monitors `v2_conservative_ranker` only. It is diagnostic and does not change scoring or place trades.

## Summary

- V2 evaluated cases: **33206**
- V2 success count: **16244**
- V2 failure count: **16962**
- V2 raw success rate: **48.92%**
- V2 benchmark-adjusted evaluated cases: **23062**
- V2 benchmark-adjusted success rate: **54.08%**
- V2 benchmark coverage rate: **69.45%**
- V2 average close_t1_return: **-0.03%**
- V2 average excess_t1_return: **-0.11%**
- Selected-pick evaluated cases: **1298**
- Selected-pick success rate: **45.61%**
- Non-selected evaluated cases: **31908**
- Non-selected success rate: **49.05%**
- V2 diagnosis: **Inverted / 역방향 가능성**
- Benchmark diagnosis: **Positive market-relative signal / 시장 대비 긍정 신호**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate |
|---|---|---|---|---|
| Top 10 | 685 | 305 | 380 | 44.53% |
| Top 20 | 1302 | 595 | 707 | 45.70% |
| Top 50 | 2527 | 1143 | 1384 | 45.23% |
| Top 100 | 3489 | 1552 | 1937 | 44.48% |

## Interpretation

- Improving means selected picks beat non-selected candidates by more than 3 percentage points.
- Weak means selected and non-selected performance are within +/-3 percentage points.
- Inverted means selected picks trail non-selected candidates by more than 3 percentage points.
- Benchmark coverage below 30% should be treated as incomplete market-relative evidence.

## Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits the same v2 population above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return | benchmark_evaluated_cases | benchmark_success_rate |
|---|---|---|---|---|---|---|---|---|---|
| buy | 4811 | 2107 | 2704 | 43.80% | -0.19% | -0.38% | -0.72% | 3544 | 49.04% |
| avoid | 28395 | 14137 | 14258 | 49.79% | 0.00% | -0.01% | 0.10% | 19518 | 55.00% |

Buy-type candidates expect a positive move (BUY_CANDIDATE/WATCHLIST); avoid-type candidates expect a negative move (AVOID). Small buy-type sample sizes should be read conservatively.