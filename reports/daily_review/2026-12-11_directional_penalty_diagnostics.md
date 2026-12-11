# Directional Penalty Diagnostics - 2026-12-11

Cross-tabulates overextension_penalty and reversal_risk_penalty buckets against base_momentum_score tertiles, split by candidate direction. This report is diagnostic only: it does not change score weights, penalty formulas, or candidate selection.

Cells with fewer than 20 evaluated cases are flagged `insufficient` and should be read conservatively rather than acted on.

## Buy-Type (매수형)

- Evaluated cases (all penalty/momentum buckets): **4407**
- Overall success rate: **43.59%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1381 | 660 | 721 | 47.79 | ok |
| none | T2_mid | 1219 | 529 | 690 | 43.4 | ok |
| none | T3_high | 862 | 361 | 501 | 41.88 | ok |
| low | T1_low | 51 | 20 | 31 | 39.22 | ok |
| low | T2_mid | 124 | 50 | 74 | 40.32 | ok |
| low | T3_high | 230 | 97 | 133 | 42.17 | ok |
| medium | T1_low | 20 | 9 | 11 | 45.0 | ok |
| medium | T2_mid | 58 | 23 | 35 | 39.66 | ok |
| medium | T3_high | 176 | 75 | 101 | 42.61 | ok |
| high | T1_low | 5 | 2 | 3 | 40.0 | insufficient |
| high | T2_mid | 22 | 9 | 13 | 40.91 | ok |
| high | T3_high | 189 | 67 | 122 | 35.45 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1398 | 665 | 733 | 47.57 | ok |
| none | T2_mid | 1321 | 559 | 762 | 42.32 | ok |
| none | T3_high | 1260 | 511 | 749 | 40.56 | ok |
| low | T1_low | 41 | 19 | 22 | 46.34 | ok |
| low | T2_mid | 67 | 32 | 35 | 47.76 | ok |
| low | T3_high | 121 | 46 | 75 | 38.02 | ok |
| medium | T1_low | 17 | 7 | 10 | 41.18 | insufficient |
| medium | T2_mid | 29 | 15 | 14 | 51.72 | ok |
| medium | T3_high | 54 | 30 | 24 | 55.56 | ok |
| high | T1_low | 1 | 0 | 1 | 0.0 | insufficient |
| high | T2_mid | 6 | 5 | 1 | 83.33 | insufficient |
| high | T3_high | 22 | 13 | 9 | 59.09 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

## Avoid-Type (회피형)

- Evaluated cases (all penalty/momentum buckets): **28128**
- Overall success rate: **49.92%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 9370 | 4521 | 4849 | 48.25 | ok |
| none | T2_mid | 9183 | 4543 | 4640 | 49.47 | ok |
| none | T3_high | 7305 | 3775 | 3530 | 51.68 | ok |
| low | T1_low | 79 | 39 | 40 | 49.37 | ok |
| low | T2_mid | 73 | 38 | 35 | 52.05 | ok |
| low | T3_high | 185 | 101 | 84 | 54.59 | ok |
| medium | T1_low | 35 | 18 | 17 | 51.43 | ok |
| medium | T2_mid | 53 | 29 | 24 | 54.72 | ok |
| medium | T3_high | 219 | 113 | 106 | 51.6 | ok |
| high | T1_low | 24 | 14 | 10 | 58.33 | ok |
| high | T2_mid | 65 | 24 | 41 | 36.92 | ok |
| high | T3_high | 1348 | 715 | 633 | 53.04 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 7696 | 3744 | 3952 | 48.65 | ok |
| none | T2_mid | 7766 | 3897 | 3869 | 50.18 | ok |
| none | T3_high | 5383 | 2798 | 2585 | 51.98 | ok |
| low | T1_low | 1095 | 512 | 583 | 46.76 | ok |
| low | T2_mid | 643 | 310 | 333 | 48.21 | ok |
| low | T3_high | 1231 | 635 | 596 | 51.58 | ok |
| medium | T1_low | 573 | 269 | 304 | 46.95 | ok |
| medium | T2_mid | 747 | 334 | 413 | 44.71 | ok |
| medium | T3_high | 1576 | 808 | 768 | 51.27 | ok |
| high | T1_low | 144 | 67 | 77 | 46.53 | ok |
| high | T2_mid | 218 | 93 | 125 | 42.66 | ok |
| high | T3_high | 867 | 463 | 404 | 53.4 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

## Notes

- `momentum_tertile` is computed within each direction's evaluated subset (T1_low/T2_mid/T3_high by base_momentum_score rank); `insufficient_range` means too few distinct momentum values were available to split into tertiles.
- Buy-type sample sizes are typically much smaller than avoid-type; treat buy-type cells conservatively even when not flagged `insufficient`.
- This report does not feed back into scoring, penalty weights, or candidate selection.