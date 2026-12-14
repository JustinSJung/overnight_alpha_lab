# V2 Performance Monitor - 2026-12-14

This report monitors `v2_conservative_ranker` only. It is diagnostic and does not change scoring or place trades.

## Summary

- V2 evaluated cases: **32447**
- V2 success count: **15897**
- V2 failure count: **16550**
- V2 raw success rate: **48.99%**
- V2 benchmark-adjusted evaluated cases: **23377**
- V2 benchmark-adjusted success rate: **54.21%**
- V2 benchmark coverage rate: **72.05%**
- V2 average close_t1_return: **-0.03%**
- V2 average excess_t1_return: **-0.13%**
- Selected-pick evaluated cases: **1298**
- Selected-pick success rate: **45.30%**
- Non-selected evaluated cases: **31149**
- Non-selected success rate: **49.15%**
- V2 diagnosis: **Inverted / 역방향 가능성**
- Benchmark diagnosis: **Positive market-relative signal / 시장 대비 긍정 신호**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate |
|---|---|---|---|---|
| Top 10 | 693 | 310 | 383 | 44.73% |
| Top 20 | 1301 | 591 | 710 | 45.43% |
| Top 50 | 2473 | 1128 | 1345 | 45.61% |
| Top 100 | 3337 | 1493 | 1844 | 44.74% |

## Interpretation

- Improving means selected picks beat non-selected candidates by more than 3 percentage points.
- Weak means selected and non-selected performance are within +/-3 percentage points.
- Inverted means selected picks trail non-selected candidates by more than 3 percentage points.
- Benchmark coverage below 30% should be treated as incomplete market-relative evidence.

## Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits the same v2 population above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return | benchmark_evaluated_cases | benchmark_success_rate |
|---|---|---|---|---|---|---|---|---|---|
| buy | 4456 | 1984 | 2472 | 44.52% | -0.18% | -0.28% | -0.50% | 3170 | 48.55% |
| avoid | 27991 | 13913 | 14078 | 49.71% | -0.00% | -0.08% | 0.04% | 20207 | 55.09% |

Buy-type candidates expect a positive move (BUY_CANDIDATE/WATCHLIST); avoid-type candidates expect a negative move (AVOID). Small buy-type sample sizes should be read conservatively.