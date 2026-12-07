# Directional Penalty Diagnostics - 2026-12-07

Cross-tabulates overextension_penalty and reversal_risk_penalty buckets against base_momentum_score tertiles, split by candidate direction. This report is diagnostic only: it does not change score weights, penalty formulas, or candidate selection.

Cells with fewer than 20 evaluated cases are flagged `insufficient` and should be read conservatively rather than acted on.

## Buy-Type (매수형)

- Evaluated cases (all penalty/momentum buckets): **3784**
- Overall success rate: **42.34%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1119 | 511 | 608 | 45.67 | ok |
| none | T2_mid | 1059 | 453 | 606 | 42.78 | ok |
| none | T3_high | 780 | 317 | 463 | 40.64 | ok |
| low | T1_low | 43 | 17 | 26 | 39.53 | ok |
| low | T2_mid | 113 | 44 | 69 | 38.94 | ok |
| low | T3_high | 188 | 81 | 107 | 43.09 | ok |
| medium | T1_low | 17 | 8 | 9 | 47.06 | insufficient |
| medium | T2_mid | 50 | 21 | 29 | 42.0 | ok |
| medium | T3_high | 152 | 57 | 95 | 37.5 | ok |
| high | T1_low | 5 | 2 | 3 | 40.0 | insufficient |
| high | T2_mid | 20 | 10 | 10 | 50.0 | ok |
| high | T3_high | 168 | 62 | 106 | 36.9 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1140 | 522 | 618 | 45.79 | ok |
| none | T2_mid | 1171 | 494 | 677 | 42.19 | ok |
| none | T3_high | 1129 | 450 | 679 | 39.86 | ok |
| low | T1_low | 30 | 12 | 18 | 40.0 | ok |
| low | T2_mid | 41 | 17 | 24 | 41.46 | ok |
| low | T3_high | 111 | 41 | 70 | 36.94 | ok |
| medium | T1_low | 14 | 4 | 10 | 28.57 | insufficient |
| medium | T2_mid | 24 | 12 | 12 | 50.0 | ok |
| medium | T3_high | 32 | 16 | 16 | 50.0 | ok |
| high | T2_mid | 6 | 5 | 1 | 83.33 | insufficient |
| high | T3_high | 16 | 10 | 6 | 62.5 | insufficient |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

## Avoid-Type (회피형)

- Evaluated cases (all penalty/momentum buckets): **27540**
- Overall success rate: **49.66%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 9161 | 4380 | 4781 | 47.81 | ok |
| none | T2_mid | 8963 | 4431 | 4532 | 49.44 | ok |
| none | T3_high | 7200 | 3695 | 3505 | 51.32 | ok |
| low | T1_low | 75 | 36 | 39 | 48.0 | ok |
| low | T2_mid | 75 | 39 | 36 | 52.0 | ok |
| low | T3_high | 170 | 90 | 80 | 52.94 | ok |
| medium | T1_low | 35 | 19 | 16 | 54.29 | ok |
| medium | T2_mid | 49 | 27 | 22 | 55.1 | ok |
| medium | T3_high | 208 | 104 | 104 | 50.0 | ok |
| high | T1_low | 24 | 15 | 9 | 62.5 | ok |
| high | T2_mid | 64 | 24 | 40 | 37.5 | ok |
| high | T3_high | 1327 | 703 | 624 | 52.98 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 7494 | 3608 | 3886 | 48.15 | ok |
| none | T2_mid | 7611 | 3827 | 3784 | 50.28 | ok |
| none | T3_high | 5336 | 2766 | 2570 | 51.84 | ok |
| low | T1_low | 1083 | 501 | 582 | 46.26 | ok |
| low | T2_mid | 616 | 283 | 333 | 45.94 | ok |
| low | T3_high | 1174 | 587 | 587 | 50.0 | ok |
| medium | T1_low | 571 | 271 | 300 | 47.46 | ok |
| medium | T2_mid | 711 | 319 | 392 | 44.87 | ok |
| medium | T3_high | 1533 | 788 | 745 | 51.4 | ok |
| high | T1_low | 147 | 70 | 77 | 47.62 | ok |
| high | T2_mid | 213 | 92 | 121 | 43.19 | ok |
| high | T3_high | 862 | 451 | 411 | 52.32 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

## Notes

- `momentum_tertile` is computed within each direction's evaluated subset (T1_low/T2_mid/T3_high by base_momentum_score rank); `insufficient_range` means too few distinct momentum values were available to split into tertiles.
- Buy-type sample sizes are typically much smaller than avoid-type; treat buy-type cells conservatively even when not flagged `insufficient`.
- This report does not feed back into scoring, penalty weights, or candidate selection.