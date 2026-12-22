# 2026-12-22 Price Candidate Evaluation

Source CSV: `data/predictions/price_candidate_evaluation_20261222.csv`

## Summary

- Absolute close T1 evaluated cases: 33373
- Absolute close T1 success rate: 48.47%
- Benchmark-adjusted T1 evaluated cases: 22048
- Benchmark-adjusted T1 success rate: 54.58%
- Pending cases: 42453
- Skipped cases: 0
- T3 return available: 61453
- T5 return available: 60126

Small samples should be interpreted conservatively; dashboard reliability uses Wilson lower bound.

## Top Success Examples

| Stock | Candidate Date | T1 Return | Excess T1 |
|---|---|---:|---:|
| 082270 | 2026-11-27 | 31.31% | 29.56% |
| 042370 | 2026-09-16 | 30.00% | 0.00% |
| 011330 | 2026-10-13 | 30.00% | 0.00% |
| 038290 | 2026-12-17 | 29.98% | 27.06% |
| 220100 | 2026-10-22 | 29.91% | 0.00% |

## Top Failure Examples

| Stock | Candidate Date | T1 Return | Excess T1 |
|---|---|---:|---:|
| 216080 | 2026-12-10 | -28.81% | -23.87% |
| 054220 | 2026-11-16 | -27.61% | -29.69% |
| 096870 | 2026-11-19 | -22.95% | -19.75% |
| 418420 | 2026-11-13 | -21.69% | -19.47% |
| 192410 | 2026-11-03 | -19.80% | -13.82% |