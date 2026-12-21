# 2026-12-21 Price Candidate Evaluation

Source CSV: `data/predictions/price_candidate_evaluation_20261221.csv`

## Summary

- Absolute close T1 evaluated cases: 32557
- Absolute close T1 success rate: 48.73%
- Benchmark-adjusted T1 evaluated cases: 21607
- Benchmark-adjusted T1 success rate: 54.65%
- Pending cases: 41917
- Skipped cases: 0
- T3 return available: 60887
- T5 return available: 58360

Small samples should be interpreted conservatively; dashboard reliability uses Wilson lower bound.

## Top Success Examples

| Stock | Candidate Date | T1 Return | Excess T1 |
|---|---|---:|---:|
| 011330 | 2026-10-13 | 30.00% | 0.00% |
| 475400 | 2026-11-26 | 29.98% | 26.25% |
| 082270 | 2026-11-27 | 29.93% | 28.18% |
| 002720 | 2026-10-06 | 29.91% | 0.00% |
| 220100 | 2026-10-22 | 29.91% | 32.15% |

## Top Failure Examples

| Stock | Candidate Date | T1 Return | Excess T1 |
|---|---|---:|---:|
| 216080 | 2026-12-10 | -28.81% | -23.87% |
| 054220 | 2026-11-16 | -27.61% | -29.69% |
| 096870 | 2026-11-19 | -22.95% | -19.75% |
| 006740 | 2026-10-07 | -22.25% | 0.00% |
| 418420 | 2026-11-13 | -21.69% | -19.47% |