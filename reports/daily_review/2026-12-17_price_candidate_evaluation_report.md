# 2026-12-17 Price Candidate Evaluation

Source CSV: `data/predictions/price_candidate_evaluation_20261217.csv`

## Summary

- Absolute close T1 evaluated cases: 33524
- Absolute close T1 success rate: 48.95%
- Benchmark-adjusted T1 evaluated cases: 23152
- Benchmark-adjusted T1 success rate: 54.13%
- Pending cases: 38280
- Skipped cases: 0
- T3 return available: 61322
- T5 return available: 58710

Small samples should be interpreted conservatively; dashboard reliability uses Wilson lower bound.

## Top Success Examples

| Stock | Candidate Date | T1 Return | Excess T1 |
|---|---|---:|---:|
| 011330 | 2026-10-13 | 30.00% | 0.00% |
| 042370 | 2026-09-16 | 30.00% | 0.00% |
| 475400 | 2026-11-26 | 29.98% | 26.25% |
| 128940 | 2026-08-21 | 29.96% | 0.00% |
| 351320 | 2026-08-21 | 29.95% | 0.00% |

## Top Failure Examples

| Stock | Candidate Date | T1 Return | Excess T1 |
|---|---|---:|---:|
| 288980 | 2026-08-19 | -29.98% | 0.00% |
| 216080 | 2026-12-10 | -29.89% | -24.95% |
| 054220 | 2026-11-16 | -27.61% | -29.69% |
| 096870 | 2026-11-19 | -22.95% | -19.75% |
| 006740 | 2026-10-07 | -22.25% | 0.00% |