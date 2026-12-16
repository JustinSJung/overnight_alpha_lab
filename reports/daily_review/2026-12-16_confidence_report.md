# Confidence Report - 2026-12-16

Generated at: 2026-12-16 10:33:42

ML dataset: `data/processed/ml_dataset_20261216.csv`

## Overall Status

| Metric | Value |
|---|---:|
| Total rows | 352 |
| Pending rows | 0 |
| Success rows | 82 |
| Failure rows | 270 |
| Trainable rows | 352 |
| Overall accuracy | 23.30% |

Current readiness level: **LOW_CONFIDENCE**

## Readiness Interpretation

The model has enough samples to evaluate, but current accuracy is weak.

## Success Rate by Event Type

| event_type | total_rows | success_rows | failure_rows | success_rate |
|---|---|---|---|---|
| merger | 163 | 3 | 160 | 1.84% |
| supply_contract | 83 | 31 | 52 | 37.35% |
| major_shareholder_change | 47 | 22 | 25 | 46.81% |
| paid_in_capital_increase | 35 | 9 | 26 | 25.71% |
| convertible_bond | 18 | 14 | 4 | 77.78% |
| investment_decision | 4 | 3 | 1 | 75.00% |
| bond_with_warrant | 1 | 0 | 1 | 0.00% |
| lawsuit | 1 | 0 | 1 | 0.00% |

## Success Rate by Prediction Direction

| prediction_direction | total_rows | success_rows | failure_rows | success_rate |
|---|---|---|---|---|
| volatile | 214 | 28 | 186 | 13.08% |
| positive | 83 | 31 | 52 | 37.35% |
| negative | 55 | 23 | 32 | 41.82% |

## Next Step

Continue running the daily pipeline and catch-up script. As pending rows become success/failure rows, the confidence report will become more meaningful.
