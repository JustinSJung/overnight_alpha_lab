# 2026-12-25 Price Candidate Evaluation

Source CSV: `data/predictions/price_candidate_evaluation_20261225.csv`

## Summary

- Absolute close T1 evaluated cases: 33656
- Absolute close T1 success rate: 48.81%
- Benchmark-adjusted T1 evaluated cases: 22125
- Benchmark-adjusted T1 success rate: 54.48%
- Pending cases: 44908
- Skipped cases: 0
- T3 return available: 63929
- T5 return available: 61249

Small samples should be interpreted conservatively; dashboard reliability uses Wilson lower bound.

## Top Success Examples

| Stock | Candidate Date | T1 Return | Excess T1 |
|---|---|---:|---:|
| 011330 | 2026-10-13 | 30.00% | 0.00% |
| 042370 | 2026-09-16 | 30.00% | 0.00% |
| 475400 | 2026-11-26 | 29.98% | 26.25% |
| 038290 | 2026-12-17 | 29.98% | 27.06% |
| 082270 | 2026-11-27 | 29.93% | 28.18% |

## Top Failure Examples

| Stock | Candidate Date | T1 Return | Excess T1 |
|---|---|---:|---:|
| 216080 | 2026-12-10 | -29.89% | -24.95% |
| 054220 | 2026-11-16 | -27.61% | -29.69% |
| 096870 | 2026-11-19 | -22.95% | -19.75% |
| 006740 | 2026-10-07 | -22.25% | 0.00% |
| 418420 | 2026-11-13 | -21.69% | -19.47% |