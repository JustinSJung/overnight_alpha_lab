# 2026-12-04 Price Candidate Evaluation

Source CSV: `data/predictions/price_candidate_evaluation_20261204.csv`

## Summary

- Absolute close T1 evaluated cases: 31359
- Absolute close T1 success rate: 48.70%
- Benchmark-adjusted T1 evaluated cases: 24018
- Benchmark-adjusted T1 success rate: 52.34%
- Pending cases: 32549
- Skipped cases: 0
- T3 return available: 55757
- T5 return available: 53235

Small samples should be interpreted conservatively; dashboard reliability uses Wilson lower bound.

## Top Success Examples

| Stock | Candidate Date | T1 Return | Excess T1 |
|---|---|---:|---:|
| 011330 | 2026-10-13 | 30.00% | 30.47% |
| 475400 | 2026-11-26 | 29.98% | 26.25% |
| 128940 | 2026-08-21 | 29.96% | 0.00% |
| 351320 | 2026-08-21 | 29.95% | 0.00% |
| 082270 | 2026-11-27 | 29.93% | 28.18% |

## Top Failure Examples

| Stock | Candidate Date | T1 Return | Excess T1 |
|---|---|---:|---:|
| 288980 | 2026-08-19 | -29.98% | 0.00% |
| 054220 | 2026-11-16 | -27.61% | -29.69% |
| 096870 | 2026-11-19 | -22.95% | -19.75% |
| 006740 | 2026-10-07 | -22.25% | -19.58% |
| 418420 | 2026-11-13 | -21.69% | -19.47% |