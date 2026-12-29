# Confidence Report - 2026-12-29

Generated at: 2026-12-29 06:54:01

ML dataset: `data/processed/ml_dataset_20261229.csv`

## Overall Status

| Metric | Value |
|---|---:|
| Total rows | 1695 |
| Pending rows | 0 |
| Success rows | 1125 |
| Failure rows | 570 |
| Trainable rows | 1695 |
| Overall accuracy | 66.37% |

Current readiness level: **MODERATE_CONFIDENCE**

## Readiness Interpretation

The model is showing moderate confidence, but more data is needed before relying on it.

## Success Rate by Event Type

| event_type | total_rows | success_rows | failure_rows | success_rate |
|---|---|---|---|---|
| merger | 741 | 735 | 6 | 99.19% |
| convertible_bond | 443 | 19 | 424 | 4.29% |
| supply_contract | 244 | 158 | 86 | 64.75% |
| paid_in_capital_increase | 127 | 124 | 3 | 97.64% |
| bonus_issue | 64 | 64 | 0 | 100.00% |
| major_shareholder_change | 49 | 4 | 45 | 8.16% |
| lawsuit | 15 | 13 | 2 | 86.67% |
| investment_decision | 8 | 6 | 2 | 75.00% |
| earnings_guidance | 4 | 2 | 2 | 50.00% |

## Success Rate by Prediction Direction

| prediction_direction | total_rows | success_rows | failure_rows | success_rate |
|---|---|---|---|---|
| volatile | 798 | 745 | 53 | 93.36% |
| negative | 585 | 156 | 429 | 26.67% |
| positive | 308 | 222 | 86 | 72.08% |
| neutral_positive | 4 | 2 | 2 | 50.00% |

## Next Step

Continue running the daily pipeline and catch-up script. As pending rows become success/failure rows, the confidence report will become more meaningful.
