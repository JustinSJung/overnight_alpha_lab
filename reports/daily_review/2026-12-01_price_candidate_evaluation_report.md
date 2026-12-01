# 2026-12-01 Price Candidate Evaluation

Source CSV: `data/predictions/price_candidate_evaluation_20261201.csv`

## Summary

- Absolute close T1 evaluated cases: 29507
- Absolute close T1 success rate: 48.82%
- Benchmark-adjusted T1 evaluated cases: 22664
- Benchmark-adjusted T1 success rate: 51.99%
- Pending cases: 30584
- Skipped cases: 0
- T3 return available: 50909
- T5 return available: 48436

Small samples should be interpreted conservatively; dashboard reliability uses Wilson lower bound.

## Top Success Examples

| Stock | Candidate Date | T1 Return | Excess T1 |
|---|---|---:|---:|
| 011330 | 2026-10-13 | 30.00% | 30.47% |
| 042370 | 2026-09-16 | 30.00% | 0.00% |
| 475400 | 2026-11-26 | 29.98% | 26.25% |
| 128940 | 2026-08-21 | 29.96% | 0.00% |
| 351320 | 2026-08-21 | 29.95% | 0.00% |

## Top Failure Examples

| Stock | Candidate Date | T1 Return | Excess T1 |
|---|---|---:|---:|
| 054220 | 2026-11-16 | -28.63% | -30.71% |
| 096870 | 2026-11-19 | -22.95% | -19.75% |
| 418420 | 2026-11-13 | -21.69% | -19.47% |
| 192410 | 2026-11-03 | -19.80% | -13.82% |
| 278470 | 2026-10-12 | -19.60% | -18.49% |