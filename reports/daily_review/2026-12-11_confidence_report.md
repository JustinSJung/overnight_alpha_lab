# Confidence Report - 2026-12-11

Generated at: 2026-12-11 12:19:26

ML dataset: `data/processed/ml_dataset_20261211.csv`

## Overall Status

| Metric | Value |
|---|---:|
| Total rows | 2433 |
| Pending rows | 0 |
| Success rows | 2254 |
| Failure rows | 179 |
| Trainable rows | 2433 |
| Overall accuracy | 92.64% |

Current readiness level: **HIGH_CONFIDENCE**

## Readiness Interpretation

The model is showing high confidence based on current data. Continue monitoring for stability.

## Success Rate by Event Type

| event_type | total_rows | success_rows | failure_rows | success_rate |
|---|---|---|---|---|
| paid_in_capital_increase | 1472 | 1455 | 17 | 98.85% |
| merger | 793 | 729 | 64 | 91.93% |
| supply_contract | 66 | 7 | 59 | 10.61% |
| major_shareholder_change | 39 | 19 | 20 | 48.72% |
| convertible_bond | 27 | 19 | 8 | 70.37% |
| investment_decision | 21 | 16 | 5 | 76.19% |
| lawsuit | 6 | 4 | 2 | 66.67% |
| bond_with_warrant | 4 | 4 | 0 | 100.00% |
| disclosure_violation | 4 | 0 | 4 | 0.00% |
| spin_off | 1 | 1 | 0 | 100.00% |

## Success Rate by Prediction Direction

| prediction_direction | total_rows | success_rows | failure_rows | success_rate |
|---|---|---|---|---|
| negative | 1513 | 1482 | 31 | 97.95% |
| volatile | 854 | 765 | 89 | 89.58% |
| positive | 66 | 7 | 59 | 10.61% |

## Next Step

Continue running the daily pipeline and catch-up script. As pending rows become success/failure rows, the confidence report will become more meaningful.
