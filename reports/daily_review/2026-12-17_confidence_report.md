# Confidence Report - 2026-12-17

Generated at: 2026-12-17 04:17:51

ML dataset: `data/processed/ml_dataset_20261217.csv`

## Overall Status

| Metric | Value |
|---|---:|
| Total rows | 1306 |
| Pending rows | 0 |
| Success rows | 577 |
| Failure rows | 729 |
| Trainable rows | 1306 |
| Overall accuracy | 44.18% |

Current readiness level: **LOW_CONFIDENCE**

## Readiness Interpretation

The model has enough samples to evaluate, but current accuracy is weak.

## Success Rate by Event Type

| event_type | total_rows | success_rows | failure_rows | success_rate |
|---|---|---|---|---|
| paid_in_capital_increase | 410 | 271 | 139 | 66.10% |
| bonus_issue | 336 | 0 | 336 | 0.00% |
| major_shareholder_change | 320 | 273 | 47 | 85.31% |
| supply_contract | 203 | 18 | 185 | 8.87% |
| convertible_bond | 14 | 5 | 9 | 35.71% |
| lawsuit | 10 | 6 | 4 | 60.00% |
| merger | 8 | 3 | 5 | 37.50% |
| disclosure_violation | 3 | 1 | 2 | 33.33% |
| investment_decision | 2 | 0 | 2 | 0.00% |

## Success Rate by Prediction Direction

| prediction_direction | total_rows | success_rows | failure_rows | success_rate |
|---|---|---|---|---|
| positive | 539 | 18 | 521 | 3.34% |
| negative | 437 | 283 | 154 | 64.76% |
| volatile | 330 | 276 | 54 | 83.64% |

## Next Step

Continue running the daily pipeline and catch-up script. As pending rows become success/failure rows, the confidence report will become more meaningful.
