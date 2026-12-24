# Directional Penalty Diagnostics - 2026-12-24

Cross-tabulates overextension_penalty and reversal_risk_penalty buckets against base_momentum_score tertiles, split by candidate direction. This report is diagnostic only: it does not change score weights, penalty formulas, or candidate selection.

Cells with fewer than 20 evaluated cases are flagged `insufficient` and should be read conservatively rather than acted on.

## Buy-Type (매수형)

- Evaluated cases (all penalty/momentum buckets): **5545**
- Overall success rate: **44.47%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1802 | 852 | 950 | 47.28 | ok |
| none | T2_mid | 1528 | 673 | 855 | 44.04 | ok |
| none | T3_high | 1073 | 470 | 603 | 43.8 | ok |
| low | T1_low | 59 | 24 | 35 | 40.68 | ok |
| low | T2_mid | 174 | 70 | 104 | 40.23 | ok |
| low | T3_high | 255 | 105 | 150 | 41.18 | ok |
| medium | T1_low | 25 | 13 | 12 | 52.0 | ok |
| medium | T2_mid | 72 | 28 | 44 | 38.89 | ok |
| medium | T3_high | 222 | 98 | 124 | 44.14 | ok |
| high | T1_low | 5 | 2 | 3 | 40.0 | insufficient |
| high | T2_mid | 29 | 13 | 16 | 44.83 | ok |
| high | T3_high | 231 | 99 | 132 | 42.86 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1823 | 857 | 966 | 47.01 | ok |
| none | T2_mid | 1674 | 715 | 959 | 42.71 | ok |
| none | T3_high | 1522 | 653 | 869 | 42.9 | ok |
| low | T1_low | 45 | 22 | 23 | 48.89 | ok |
| low | T2_mid | 89 | 47 | 42 | 52.81 | ok |
| low | T3_high | 161 | 66 | 95 | 40.99 | ok |
| medium | T1_low | 21 | 11 | 10 | 52.38 | ok |
| medium | T2_mid | 36 | 19 | 17 | 52.78 | ok |
| medium | T3_high | 69 | 39 | 30 | 56.52 | ok |
| high | T1_low | 2 | 1 | 1 | 50.0 | insufficient |
| high | T2_mid | 4 | 3 | 1 | 75.0 | insufficient |
| high | T3_high | 29 | 14 | 15 | 48.28 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

## Avoid-Type (회피형)

- Evaluated cases (all penalty/momentum buckets): **29207**
- Overall success rate: **49.54%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 9739 | 4642 | 5097 | 47.66 | ok |
| none | T2_mid | 9605 | 4738 | 4867 | 49.33 | ok |
| none | T3_high | 7445 | 3803 | 3642 | 51.08 | ok |
| low | T1_low | 80 | 40 | 40 | 50.0 | ok |
| low | T2_mid | 77 | 40 | 37 | 51.95 | ok |
| low | T3_high | 200 | 110 | 90 | 55.0 | ok |
| medium | T1_low | 34 | 18 | 16 | 52.94 | ok |
| medium | T2_mid | 52 | 28 | 24 | 53.85 | ok |
| medium | T3_high | 233 | 119 | 114 | 51.07 | ok |
| high | T1_low | 30 | 15 | 15 | 50.0 | ok |
| high | T2_mid | 59 | 20 | 39 | 33.9 | ok |
| high | T3_high | 1464 | 783 | 681 | 53.48 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 7934 | 3812 | 4122 | 48.05 | ok |
| none | T2_mid | 8211 | 4106 | 4105 | 50.01 | ok |
| none | T3_high | 5388 | 2769 | 2619 | 51.39 | ok |
| low | T1_low | 1148 | 529 | 619 | 46.08 | ok |
| low | T2_mid | 658 | 324 | 334 | 49.24 | ok |
| low | T3_high | 1367 | 712 | 655 | 52.08 | ok |
| medium | T1_low | 635 | 294 | 341 | 46.3 | ok |
| medium | T2_mid | 730 | 319 | 411 | 43.7 | ok |
| medium | T3_high | 1702 | 869 | 833 | 51.06 | ok |
| high | T1_low | 166 | 80 | 86 | 48.19 | ok |
| high | T2_mid | 194 | 77 | 117 | 39.69 | ok |
| high | T3_high | 885 | 465 | 420 | 52.54 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

## Notes

- `momentum_tertile` is computed within each direction's evaluated subset (T1_low/T2_mid/T3_high by base_momentum_score rank); `insufficient_range` means too few distinct momentum values were available to split into tertiles.
- Buy-type sample sizes are typically much smaller than avoid-type; treat buy-type cells conservatively even when not flagged `insufficient`.
- This report does not feed back into scoring, penalty weights, or candidate selection.