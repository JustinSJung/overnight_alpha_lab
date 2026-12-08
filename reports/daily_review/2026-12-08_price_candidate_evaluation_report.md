# 2026-12-08 Price Candidate Evaluation

Source CSV: `data/predictions/price_candidate_evaluation_20261208.csv`

## Summary

- Absolute close T1 evaluated cases: 31113
- Absolute close T1 success rate: 48.78%
- Benchmark-adjusted T1 evaluated cases: 23199
- Benchmark-adjusted T1 success rate: 52.95%
- Pending cases: 34085
- Skipped cases: 0
- T3 return available: 56924
- T5 return available: 54370

Small samples should be interpreted conservatively; dashboard reliability uses Wilson lower bound.

## Top Success Examples

| Stock | Candidate Date | T1 Return | Excess T1 |
|---|---|---:|---:|
| 082270 | 2026-11-27 | 31.31% | 29.56% |
| 042370 | 2026-09-16 | 30.00% | 0.00% |
| 011330 | 2026-10-13 | 30.00% | 30.47% |
| 475400 | 2026-11-26 | 29.98% | 26.25% |
| 128940 | 2026-08-21 | 29.96% | 0.00% |

## Top Failure Examples

| Stock | Candidate Date | T1 Return | Excess T1 |
|---|---|---:|---:|
| 288980 | 2026-08-19 | -29.98% | 0.00% |
| 054220 | 2026-11-16 | -27.61% | -29.69% |
| 096870 | 2026-11-19 | -22.95% | -19.75% |
| 006740 | 2026-10-07 | -22.25% | 0.00% |
| 418420 | 2026-11-13 | -21.69% | -19.47% |