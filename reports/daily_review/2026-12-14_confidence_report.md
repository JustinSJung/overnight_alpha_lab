# Confidence Report - 2026-12-14

Generated at: 2026-12-14 10:37:46

ML dataset: `data/processed/ml_dataset_20261214.csv`

## Overall Status

| Metric | Value |
|---|---:|
| Total rows | 1858 |
| Pending rows | 0 |
| Success rows | 1632 |
| Failure rows | 226 |
| Trainable rows | 1858 |
| Overall accuracy | 87.84% |

Current readiness level: **HIGH_CONFIDENCE**

## Readiness Interpretation

The model is showing high confidence based on current data. Continue monitoring for stability.

## Success Rate by Event Type

| event_type | total_rows | success_rows | failure_rows | success_rate |
|---|---|---|---|---|
| major_shareholder_change | 880 | 851 | 29 | 96.70% |
| convertible_bond | 744 | 691 | 53 | 92.88% |
| paid_in_capital_increase | 139 | 32 | 107 | 23.02% |
| supply_contract | 39 | 29 | 10 | 74.36% |
| investment_decision | 25 | 19 | 6 | 76.00% |
| lawsuit | 11 | 4 | 7 | 36.36% |
| merger | 10 | 1 | 9 | 10.00% |
| spin_off | 7 | 4 | 3 | 57.14% |
| disclosure_violation | 2 | 0 | 2 | 0.00% |
| bonus_issue | 1 | 1 | 0 | 100.00% |

## Success Rate by Prediction Direction

| prediction_direction | total_rows | success_rows | failure_rows | success_rate |
|---|---|---|---|---|
| volatile | 922 | 875 | 47 | 94.90% |
| negative | 896 | 727 | 169 | 81.14% |
| positive | 40 | 30 | 10 | 75.00% |

## Next Step

Continue running the daily pipeline and catch-up script. As pending rows become success/failure rows, the confidence report will become more meaningful.
