# Confidence Report - 2026-12-08

Generated at: 2026-12-08 08:27:35

ML dataset: `data/processed/ml_dataset_20261208.csv`

## Overall Status

| Metric | Value |
|---|---:|
| Total rows | 469 |
| Pending rows | 0 |
| Success rows | 147 |
| Failure rows | 322 |
| Trainable rows | 469 |
| Overall accuracy | 31.34% |

Current readiness level: **LOW_CONFIDENCE**

## Readiness Interpretation

The model has enough samples to evaluate, but current accuracy is weak.

## Success Rate by Event Type

| event_type | total_rows | success_rows | failure_rows | success_rate |
|---|---|---|---|---|
| paid_in_capital_increase | 162 | 77 | 85 | 47.53% |
| major_shareholder_change | 136 | 24 | 112 | 17.65% |
| merger | 91 | 5 | 86 | 5.49% |
| supply_contract | 30 | 24 | 6 | 80.00% |
| investment_decision | 23 | 4 | 19 | 17.39% |
| convertible_bond | 12 | 5 | 7 | 41.67% |
| spin_off | 7 | 4 | 3 | 57.14% |
| lawsuit | 5 | 1 | 4 | 20.00% |
| bonus_issue | 2 | 2 | 0 | 100.00% |
| bond_with_warrant | 1 | 1 | 0 | 100.00% |

## Success Rate by Prediction Direction

| prediction_direction | total_rows | success_rows | failure_rows | success_rate |
|---|---|---|---|---|
| volatile | 257 | 37 | 220 | 14.40% |
| negative | 180 | 84 | 96 | 46.67% |
| positive | 32 | 26 | 6 | 81.25% |

## Next Step

Continue running the daily pipeline and catch-up script. As pending rows become success/failure rows, the confidence report will become more meaningful.
