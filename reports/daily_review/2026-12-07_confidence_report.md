# Confidence Report - 2026-12-07

Generated at: 2026-12-07 05:17:11

ML dataset: `data/processed/ml_dataset_20261207.csv`

## Overall Status

| Metric | Value |
|---|---:|
| Total rows | 435 |
| Pending rows | 0 |
| Success rows | 51 |
| Failure rows | 384 |
| Trainable rows | 435 |
| Overall accuracy | 11.72% |

Current readiness level: **LOW_CONFIDENCE**

## Readiness Interpretation

The model has enough samples to evaluate, but current accuracy is weak.

## Success Rate by Event Type

| event_type | total_rows | success_rows | failure_rows | success_rate |
|---|---|---|---|---|
| paid_in_capital_increase | 204 | 4 | 200 | 1.96% |
| convertible_bond | 67 | 0 | 67 | 0.00% |
| investment_decision | 66 | 1 | 65 | 1.52% |
| supply_contract | 43 | 23 | 20 | 53.49% |
| major_shareholder_change | 35 | 17 | 18 | 48.57% |
| lawsuit | 9 | 1 | 8 | 11.11% |
| disclosure_violation | 7 | 4 | 3 | 57.14% |
| spin_off | 2 | 1 | 1 | 50.00% |
| merger | 2 | 0 | 2 | 0.00% |

## Success Rate by Prediction Direction

| prediction_direction | total_rows | success_rows | failure_rows | success_rate |
|---|---|---|---|---|
| negative | 287 | 9 | 278 | 3.14% |
| volatile | 105 | 19 | 86 | 18.10% |
| positive | 43 | 23 | 20 | 53.49% |

## Next Step

Continue running the daily pipeline and catch-up script. As pending rows become success/failure rows, the confidence report will become more meaningful.
