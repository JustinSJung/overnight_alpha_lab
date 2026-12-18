# Confidence Report - 2026-12-18

Generated at: 2026-12-18 03:40:15

ML dataset: `data/processed/ml_dataset_20261218.csv`

## Overall Status

| Metric | Value |
|---|---:|
| Total rows | 862 |
| Pending rows | 0 |
| Success rows | 365 |
| Failure rows | 497 |
| Trainable rows | 862 |
| Overall accuracy | 42.34% |

Current readiness level: **LOW_CONFIDENCE**

## Readiness Interpretation

The model has enough samples to evaluate, but current accuracy is weak.

## Success Rate by Event Type

| event_type | total_rows | success_rows | failure_rows | success_rate |
|---|---|---|---|---|
| supply_contract | 427 | 13 | 414 | 3.04% |
| major_shareholder_change | 243 | 196 | 47 | 80.66% |
| convertible_bond | 67 | 65 | 2 | 97.01% |
| bond_with_warrant | 65 | 65 | 0 | 100.00% |
| paid_in_capital_increase | 24 | 15 | 9 | 62.50% |
| investment_decision | 22 | 9 | 13 | 40.91% |
| merger | 6 | 0 | 6 | 0.00% |
| disclosure_violation | 4 | 2 | 2 | 50.00% |
| lawsuit | 4 | 0 | 4 | 0.00% |

## Success Rate by Prediction Direction

| prediction_direction | total_rows | success_rows | failure_rows | success_rate |
|---|---|---|---|---|
| positive | 427 | 13 | 414 | 3.04% |
| volatile | 271 | 205 | 66 | 75.65% |
| negative | 164 | 147 | 17 | 89.63% |

## Next Step

Continue running the daily pipeline and catch-up script. As pending rows become success/failure rows, the confidence report will become more meaningful.
