# Confidence Report - 2026-12-09

Generated at: 2026-12-09 07:28:17

ML dataset: `data/processed/ml_dataset_20261209.csv`

## Overall Status

| Metric | Value |
|---|---:|
| Total rows | 1657 |
| Pending rows | 0 |
| Success rows | 1402 |
| Failure rows | 255 |
| Trainable rows | 1657 |
| Overall accuracy | 84.61% |

Current readiness level: **HIGH_CONFIDENCE**

## Readiness Interpretation

The model is showing high confidence based on current data. Continue monitoring for stability.

## Success Rate by Event Type

| event_type | total_rows | success_rows | failure_rows | success_rate |
|---|---|---|---|---|
| paid_in_capital_increase | 476 | 461 | 15 | 96.85% |
| lawsuit | 453 | 453 | 0 | 100.00% |
| convertible_bond | 326 | 317 | 9 | 97.24% |
| merger | 216 | 66 | 150 | 30.56% |
| bonus_issue | 96 | 96 | 0 | 100.00% |
| major_shareholder_change | 22 | 4 | 18 | 18.18% |
| supply_contract | 21 | 5 | 16 | 23.81% |
| investment_decision | 20 | 0 | 20 | 0.00% |
| spin_off | 20 | 0 | 20 | 0.00% |
| disclosure_violation | 7 | 0 | 7 | 0.00% |

## Success Rate by Prediction Direction

| prediction_direction | total_rows | success_rows | failure_rows | success_rate |
|---|---|---|---|---|
| negative | 1262 | 1231 | 31 | 97.54% |
| volatile | 278 | 70 | 208 | 25.18% |
| positive | 117 | 101 | 16 | 86.32% |

## Next Step

Continue running the daily pipeline and catch-up script. As pending rows become success/failure rows, the confidence report will become more meaningful.
