# Confidence Report - 2026-12-22

Generated at: 2026-12-22 06:05:32

ML dataset: `data/processed/ml_dataset_20261222.csv`

## Overall Status

| Metric | Value |
|---|---:|
| Total rows | 1010 |
| Pending rows | 0 |
| Success rows | 562 |
| Failure rows | 448 |
| Trainable rows | 1010 |
| Overall accuracy | 55.64% |

Current readiness level: **WATCHLIST**

## Readiness Interpretation

The model is showing some predictive signal, but it still needs monitoring.

## Success Rate by Event Type

| event_type | total_rows | success_rows | failure_rows | success_rate |
|---|---|---|---|---|
| convertible_bond | 436 | 433 | 3 | 99.31% |
| merger | 259 | 0 | 259 | 0.00% |
| supply_contract | 125 | 17 | 108 | 13.60% |
| paid_in_capital_increase | 79 | 75 | 4 | 94.94% |
| major_shareholder_change | 60 | 12 | 48 | 20.00% |
| investment_decision | 22 | 1 | 21 | 4.55% |
| bond_with_warrant | 15 | 15 | 0 | 100.00% |
| lawsuit | 8 | 6 | 2 | 75.00% |
| spin_off | 4 | 3 | 1 | 75.00% |
| disclosure_violation | 2 | 0 | 2 | 0.00% |

## Success Rate by Prediction Direction

| prediction_direction | total_rows | success_rows | failure_rows | success_rate |
|---|---|---|---|---|
| negative | 540 | 529 | 11 | 97.96% |
| volatile | 345 | 16 | 329 | 4.64% |
| positive | 125 | 17 | 108 | 13.60% |

## Next Step

Continue running the daily pipeline and catch-up script. As pending rows become success/failure rows, the confidence report will become more meaningful.
