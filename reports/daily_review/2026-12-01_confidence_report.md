# Confidence Report - 2026-12-01

Generated at: 2026-12-01 11:35:07

ML dataset: `data/processed/ml_dataset_20261201.csv`

## Overall Status

| Metric | Value |
|---|---:|
| Total rows | 4046 |
| Pending rows | 0 |
| Success rows | 261 |
| Failure rows | 3785 |
| Trainable rows | 4046 |
| Overall accuracy | 6.45% |

Current readiness level: **LOW_CONFIDENCE**

## Readiness Interpretation

The model has enough samples to evaluate, but current accuracy is weak.

## Success Rate by Event Type

| event_type | total_rows | success_rows | failure_rows | success_rate |
|---|---|---|---|---|
| paid_in_capital_increase | 1754 | 110 | 1644 | 6.27% |
| major_shareholder_change | 1368 | 19 | 1349 | 1.39% |
| lawsuit | 323 | 1 | 322 | 0.31% |
| convertible_bond | 239 | 10 | 229 | 4.18% |
| supply_contract | 199 | 97 | 102 | 48.74% |
| bonus_issue | 96 | 0 | 96 | 0.00% |
| investment_decision | 53 | 24 | 29 | 45.28% |
| bond_with_warrant | 11 | 0 | 11 | 0.00% |
| merger | 3 | 0 | 3 | 0.00% |

## Success Rate by Prediction Direction

| prediction_direction | total_rows | success_rows | failure_rows | success_rate |
|---|---|---|---|---|
| negative | 2327 | 121 | 2206 | 5.20% |
| volatile | 1424 | 43 | 1381 | 3.02% |
| positive | 295 | 97 | 198 | 32.88% |

## Next Step

Continue running the daily pipeline and catch-up script. As pending rows become success/failure rows, the confidence report will become more meaningful.
