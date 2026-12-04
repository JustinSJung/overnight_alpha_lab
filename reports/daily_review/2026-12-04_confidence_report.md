# Confidence Report - 2026-12-04

Generated at: 2026-12-04 11:58:43

ML dataset: `data/processed/ml_dataset_20261204.csv`

## Overall Status

| Metric | Value |
|---|---:|
| Total rows | 1242 |
| Pending rows | 0 |
| Success rows | 235 |
| Failure rows | 1007 |
| Trainable rows | 1242 |
| Overall accuracy | 18.92% |

Current readiness level: **LOW_CONFIDENCE**

## Readiness Interpretation

The model has enough samples to evaluate, but current accuracy is weak.

## Success Rate by Event Type

| event_type | total_rows | success_rows | failure_rows | success_rate |
|---|---|---|---|---|
| merger | 862 | 1 | 861 | 0.12% |
| paid_in_capital_increase | 137 | 114 | 23 | 83.21% |
| supply_contract | 95 | 1 | 94 | 1.05% |
| major_shareholder_change | 92 | 73 | 19 | 79.35% |
| convertible_bond | 32 | 32 | 0 | 100.00% |
| lawsuit | 7 | 3 | 4 | 42.86% |
| earnings_guidance | 6 | 0 | 6 | 0.00% |
| bonus_issue | 4 | 4 | 0 | 100.00% |
| disclosure_violation | 4 | 4 | 0 | 100.00% |
| investment_decision | 3 | 3 | 0 | 100.00% |

## Success Rate by Prediction Direction

| prediction_direction | total_rows | success_rows | failure_rows | success_rate |
|---|---|---|---|---|
| volatile | 957 | 77 | 880 | 8.05% |
| negative | 180 | 153 | 27 | 85.00% |
| positive | 99 | 5 | 94 | 5.05% |
| neutral_positive | 6 | 0 | 6 | 0.00% |

## Next Step

Continue running the daily pipeline and catch-up script. As pending rows become success/failure rows, the confidence report will become more meaningful.
