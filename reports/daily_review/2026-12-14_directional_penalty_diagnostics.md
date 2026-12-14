# Directional Penalty Diagnostics - 2026-12-14

Cross-tabulates overextension_penalty and reversal_risk_penalty buckets against base_momentum_score tertiles, split by candidate direction. This report is diagnostic only: it does not change score weights, penalty formulas, or candidate selection.

Cells with fewer than 20 evaluated cases are flagged `insufficient` and should be read conservatively rather than acted on.

## Buy-Type (매수형)

- Evaluated cases (all penalty/momentum buckets): **4526**
- Overall success rate: **44.26%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1427 | 685 | 742 | 48.0 | ok |
| none | T2_mid | 1248 | 553 | 695 | 44.31 | ok |
| none | T3_high | 897 | 381 | 516 | 42.47 | ok |
| low | T1_low | 50 | 20 | 30 | 40.0 | ok |
| low | T2_mid | 136 | 56 | 80 | 41.18 | ok |
| low | T3_high | 227 | 97 | 130 | 42.73 | ok |
| medium | T1_low | 20 | 9 | 11 | 45.0 | ok |
| medium | T2_mid | 56 | 22 | 34 | 39.29 | ok |
| medium | T3_high | 179 | 79 | 100 | 44.13 | ok |
| high | T1_low | 4 | 1 | 3 | 25.0 | insufficient |
| high | T2_mid | 23 | 10 | 13 | 43.48 | ok |
| high | T3_high | 189 | 71 | 118 | 37.57 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1447 | 689 | 758 | 47.62 | ok |
| none | T2_mid | 1356 | 584 | 772 | 43.07 | ok |
| none | T3_high | 1297 | 536 | 761 | 41.33 | ok |
| low | T1_low | 36 | 17 | 19 | 47.22 | ok |
| low | T2_mid | 71 | 36 | 35 | 50.7 | ok |
| low | T3_high | 119 | 51 | 68 | 42.86 | ok |
| medium | T1_low | 17 | 9 | 8 | 52.94 | insufficient |
| medium | T2_mid | 31 | 17 | 14 | 54.84 | ok |
| medium | T3_high | 54 | 29 | 25 | 53.7 | ok |
| high | T1_low | 1 | 0 | 1 | 0.0 | insufficient |
| high | T2_mid | 5 | 4 | 1 | 80.0 | insufficient |
| high | T3_high | 22 | 12 | 10 | 54.55 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

## Avoid-Type (회피형)

- Evaluated cases (all penalty/momentum buckets): **28180**
- Overall success rate: **49.77%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 9386 | 4514 | 4872 | 48.09 | ok |
| none | T2_mid | 9223 | 4564 | 4659 | 49.48 | ok |
| none | T3_high | 7328 | 3764 | 3564 | 51.36 | ok |
| low | T1_low | 76 | 38 | 38 | 50.0 | ok |
| low | T2_mid | 72 | 37 | 35 | 51.39 | ok |
| low | T3_high | 186 | 103 | 83 | 55.38 | ok |
| medium | T1_low | 35 | 18 | 17 | 51.43 | ok |
| medium | T2_mid | 51 | 29 | 22 | 56.86 | ok |
| medium | T3_high | 219 | 112 | 107 | 51.14 | ok |
| high | T1_low | 22 | 13 | 9 | 59.09 | ok |
| high | T2_mid | 63 | 24 | 39 | 38.1 | ok |
| high | T3_high | 1330 | 697 | 633 | 52.41 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 7668 | 3712 | 3956 | 48.41 | ok |
| none | T2_mid | 7798 | 3917 | 3881 | 50.23 | ok |
| none | T3_high | 5380 | 2771 | 2609 | 51.51 | ok |
| low | T1_low | 1118 | 522 | 596 | 46.69 | ok |
| low | T2_mid | 654 | 312 | 342 | 47.71 | ok |
| low | T3_high | 1273 | 655 | 618 | 51.45 | ok |
| medium | T1_low | 583 | 276 | 307 | 47.34 | ok |
| medium | T2_mid | 731 | 328 | 403 | 44.87 | ok |
| medium | T3_high | 1543 | 788 | 755 | 51.07 | ok |
| high | T1_low | 150 | 73 | 77 | 48.67 | ok |
| high | T2_mid | 226 | 97 | 129 | 42.92 | ok |
| high | T3_high | 867 | 462 | 405 | 53.29 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

## Notes

- `momentum_tertile` is computed within each direction's evaluated subset (T1_low/T2_mid/T3_high by base_momentum_score rank); `insufficient_range` means too few distinct momentum values were available to split into tertiles.
- Buy-type sample sizes are typically much smaller than avoid-type; treat buy-type cells conservatively even when not flagged `insufficient`.
- This report does not feed back into scoring, penalty weights, or candidate selection.