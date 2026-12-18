# Directional Penalty Diagnostics - 2026-12-18

Cross-tabulates overextension_penalty and reversal_risk_penalty buckets against base_momentum_score tertiles, split by candidate direction. This report is diagnostic only: it does not change score weights, penalty formulas, or candidate selection.

Cells with fewer than 20 evaluated cases are flagged `insufficient` and should be read conservatively rather than acted on.

## Buy-Type (매수형)

- Evaluated cases (all penalty/momentum buckets): **4881**
- Overall success rate: **43.56%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1536 | 722 | 814 | 47.01 | ok |
| none | T2_mid | 1369 | 595 | 774 | 43.46 | ok |
| none | T3_high | 960 | 409 | 551 | 42.6 | ok |
| low | T1_low | 51 | 20 | 31 | 39.22 | ok |
| low | T2_mid | 148 | 58 | 90 | 39.19 | ok |
| low | T3_high | 236 | 98 | 138 | 41.53 | ok |
| medium | T1_low | 21 | 10 | 11 | 47.62 | ok |
| medium | T2_mid | 64 | 24 | 40 | 37.5 | ok |
| medium | T3_high | 199 | 87 | 112 | 43.72 | ok |
| high | T1_low | 4 | 2 | 2 | 50.0 | insufficient |
| high | T2_mid | 25 | 11 | 14 | 44.0 | ok |
| high | T3_high | 198 | 71 | 127 | 35.86 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1555 | 725 | 830 | 46.62 | ok |
| none | T2_mid | 1494 | 629 | 865 | 42.1 | ok |
| none | T3_high | 1371 | 562 | 809 | 40.99 | ok |
| low | T1_low | 39 | 20 | 19 | 51.28 | ok |
| low | T2_mid | 72 | 36 | 36 | 50.0 | ok |
| low | T3_high | 143 | 60 | 83 | 41.96 | ok |
| medium | T1_low | 17 | 9 | 8 | 52.94 | insufficient |
| medium | T2_mid | 34 | 18 | 16 | 52.94 | ok |
| medium | T3_high | 56 | 29 | 27 | 51.79 | ok |
| high | T1_low | 1 | 0 | 1 | 0.0 | insufficient |
| high | T2_mid | 6 | 5 | 1 | 83.33 | insufficient |
| high | T3_high | 23 | 14 | 9 | 60.87 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

## Avoid-Type (회피형)

- Evaluated cases (all penalty/momentum buckets): **28584**
- Overall success rate: **49.85%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 9617 | 4639 | 4978 | 48.24 | ok |
| none | T2_mid | 9381 | 4641 | 4740 | 49.47 | ok |
| none | T3_high | 7339 | 3778 | 3561 | 51.48 | ok |
| low | T1_low | 82 | 40 | 42 | 48.78 | ok |
| low | T2_mid | 71 | 40 | 31 | 56.34 | ok |
| low | T3_high | 189 | 101 | 88 | 53.44 | ok |
| medium | T1_low | 35 | 16 | 19 | 45.71 | ok |
| medium | T2_mid | 53 | 31 | 22 | 58.49 | ok |
| medium | T3_high | 217 | 107 | 110 | 49.31 | ok |
| high | T1_low | 23 | 13 | 10 | 56.52 | ok |
| high | T2_mid | 69 | 24 | 45 | 34.78 | ok |
| high | T3_high | 1319 | 707 | 612 | 53.6 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 7913 | 3842 | 4071 | 48.55 | ok |
| none | T2_mid | 7924 | 3983 | 3941 | 50.27 | ok |
| none | T3_high | 5325 | 2760 | 2565 | 51.83 | ok |
| low | T1_low | 1107 | 513 | 594 | 46.34 | ok |
| low | T2_mid | 673 | 317 | 356 | 47.1 | ok |
| low | T3_high | 1324 | 674 | 650 | 50.91 | ok |
| medium | T1_low | 601 | 289 | 312 | 48.09 | ok |
| medium | T2_mid | 743 | 337 | 406 | 45.36 | ok |
| medium | T3_high | 1580 | 807 | 773 | 51.08 | ok |
| high | T1_low | 136 | 64 | 72 | 47.06 | ok |
| high | T2_mid | 234 | 99 | 135 | 42.31 | ok |
| high | T3_high | 835 | 452 | 383 | 54.13 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

## Notes

- `momentum_tertile` is computed within each direction's evaluated subset (T1_low/T2_mid/T3_high by base_momentum_score rank); `insufficient_range` means too few distinct momentum values were available to split into tertiles.
- Buy-type sample sizes are typically much smaller than avoid-type; treat buy-type cells conservatively even when not flagged `insufficient`.
- This report does not feed back into scoring, penalty weights, or candidate selection.