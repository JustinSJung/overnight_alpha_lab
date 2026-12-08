# Directional Penalty Diagnostics - 2026-12-08

Cross-tabulates overextension_penalty and reversal_risk_penalty buckets against base_momentum_score tertiles, split by candidate direction. This report is diagnostic only: it does not change score weights, penalty formulas, or candidate selection.

Cells with fewer than 20 evaluated cases are flagged `insufficient` and should be read conservatively rather than acted on.

## Buy-Type (매수형)

- Evaluated cases (all penalty/momentum buckets): **4006**
- Overall success rate: **44.68%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1265 | 621 | 644 | 49.09 | ok |
| none | T2_mid | 1115 | 499 | 616 | 44.75 | ok |
| none | T3_high | 786 | 335 | 451 | 42.62 | ok |
| low | T1_low | 42 | 15 | 27 | 35.71 | ok |
| low | T2_mid | 119 | 48 | 71 | 40.34 | ok |
| low | T3_high | 190 | 84 | 106 | 44.21 | ok |
| medium | T1_low | 18 | 9 | 9 | 50.0 | insufficient |
| medium | T2_mid | 51 | 23 | 28 | 45.1 | ok |
| medium | T3_high | 157 | 62 | 95 | 39.49 | ok |
| high | T1_low | 5 | 2 | 3 | 40.0 | insufficient |
| high | T2_mid | 24 | 11 | 13 | 45.83 | ok |
| high | T3_high | 164 | 62 | 102 | 37.8 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1273 | 619 | 654 | 48.63 | ok |
| none | T2_mid | 1216 | 532 | 684 | 43.75 | ok |
| none | T3_high | 1118 | 461 | 657 | 41.23 | ok |
| low | T1_low | 36 | 17 | 19 | 47.22 | ok |
| low | T2_mid | 62 | 32 | 30 | 51.61 | ok |
| low | T3_high | 116 | 46 | 70 | 39.66 | ok |
| medium | T1_low | 19 | 9 | 10 | 47.37 | insufficient |
| medium | T2_mid | 26 | 13 | 13 | 50.0 | ok |
| medium | T3_high | 42 | 24 | 18 | 57.14 | ok |
| high | T1_low | 2 | 2 | 0 | 100.0 | insufficient |
| high | T2_mid | 5 | 4 | 1 | 80.0 | insufficient |
| high | T3_high | 21 | 12 | 9 | 57.14 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

## Avoid-Type (회피형)

- Evaluated cases (all penalty/momentum buckets): **27366**
- Overall success rate: **49.39%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 9099 | 4343 | 4756 | 47.73 | ok |
| none | T2_mid | 8918 | 4369 | 4549 | 48.99 | ok |
| none | T3_high | 7111 | 3617 | 3494 | 50.86 | ok |
| low | T1_low | 75 | 36 | 39 | 48.0 | ok |
| low | T2_mid | 76 | 41 | 35 | 53.95 | ok |
| low | T3_high | 173 | 96 | 77 | 55.49 | ok |
| medium | T1_low | 33 | 16 | 17 | 48.48 | ok |
| medium | T2_mid | 48 | 27 | 21 | 56.25 | ok |
| medium | T3_high | 212 | 106 | 106 | 50.0 | ok |
| high | T1_low | 24 | 14 | 10 | 58.33 | ok |
| high | T2_mid | 63 | 24 | 39 | 38.1 | ok |
| high | T3_high | 1345 | 716 | 629 | 53.23 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 7443 | 3575 | 3868 | 48.03 | ok |
| none | T2_mid | 7581 | 3777 | 3804 | 49.82 | ok |
| none | T3_high | 5285 | 2713 | 2572 | 51.33 | ok |
| low | T1_low | 1070 | 495 | 575 | 46.26 | ok |
| low | T2_mid | 592 | 271 | 321 | 45.78 | ok |
| low | T3_high | 1154 | 591 | 563 | 51.21 | ok |
| medium | T1_low | 571 | 271 | 300 | 47.46 | ok |
| medium | T2_mid | 722 | 323 | 399 | 44.74 | ok |
| medium | T3_high | 1517 | 766 | 751 | 50.49 | ok |
| high | T1_low | 147 | 68 | 79 | 46.26 | ok |
| high | T2_mid | 210 | 90 | 120 | 42.86 | ok |
| high | T3_high | 885 | 465 | 420 | 52.54 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

## Notes

- `momentum_tertile` is computed within each direction's evaluated subset (T1_low/T2_mid/T3_high by base_momentum_score rank); `insufficient_range` means too few distinct momentum values were available to split into tertiles.
- Buy-type sample sizes are typically much smaller than avoid-type; treat buy-type cells conservatively even when not flagged `insufficient`.
- This report does not feed back into scoring, penalty weights, or candidate selection.