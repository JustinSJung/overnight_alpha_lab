# Confidence Report - 2026-11-30

Generated at: 2026-11-30 05:06:37

ML dataset: `data/processed/ml_dataset_20261130.csv`

## Overall Status

| Metric | Value |
|---|---:|
| Total rows | 944 |
| Pending rows | 0 |
| Success rows | 395 |
| Failure rows | 549 |
| Trainable rows | 944 |
| Overall accuracy | 41.84% |

Current readiness level: **LOW_CONFIDENCE**

## Readiness Interpretation

The model has enough samples to evaluate, but current accuracy is weak.

## Success Rate by Event Type

| event_type | total_rows | success_rows | failure_rows | success_rate |
|---|---|---|---|---|
| supply_contract | 367 | 349 | 18 | 95.10% |
| major_shareholder_change | 189 | 26 | 163 | 13.76% |
| lawsuit | 169 | 4 | 165 | 2.37% |
| paid_in_capital_increase | 132 | 1 | 131 | 0.76% |
| convertible_bond | 76 | 7 | 69 | 9.21% |
| merger | 6 | 6 | 0 | 100.00% |
| investment_decision | 3 | 2 | 1 | 66.67% |
| bond_with_warrant | 1 | 0 | 1 | 0.00% |
| disclosure_violation | 1 | 0 | 1 | 0.00% |

## Success Rate by Prediction Direction

| prediction_direction | total_rows | success_rows | failure_rows | success_rate |
|---|---|---|---|---|
| negative | 379 | 12 | 367 | 3.17% |
| positive | 367 | 349 | 18 | 95.10% |
| volatile | 198 | 34 | 164 | 17.17% |

## Next Step

Continue running the daily pipeline and catch-up script. As pending rows become success/failure rows, the confidence report will become more meaningful.
