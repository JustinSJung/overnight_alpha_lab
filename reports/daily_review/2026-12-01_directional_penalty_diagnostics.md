# Directional Penalty Diagnostics - 2026-12-01

Cross-tabulates overextension_penalty and reversal_risk_penalty buckets against base_momentum_score tertiles, split by candidate direction. This report is diagnostic only: it does not change score weights, penalty formulas, or candidate selection.

Cells with fewer than 20 evaluated cases are flagged `insufficient` and should be read conservatively rather than acted on.

## Buy-Type (매수형)

- Evaluated cases (all penalty/momentum buckets): **3072**
- Overall success rate: **43.42%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 943 | 433 | 510 | 45.92 | ok |
| none | T2_mid | 848 | 367 | 481 | 43.28 | ok |
| none | T3_high | 610 | 253 | 357 | 41.48 | ok |
| low | T1_low | 36 | 14 | 22 | 38.89 | ok |
| low | T2_mid | 90 | 38 | 52 | 42.22 | ok |
| low | T3_high | 149 | 72 | 77 | 48.32 | ok |
| medium | T1_low | 14 | 7 | 7 | 50.0 | insufficient |
| medium | T2_mid | 35 | 15 | 20 | 42.86 | ok |
| medium | T3_high | 125 | 54 | 71 | 43.2 | ok |
| high | T1_low | 5 | 2 | 3 | 40.0 | insufficient |
| high | T2_mid | 18 | 7 | 11 | 38.89 | insufficient |
| high | T3_high | 129 | 53 | 76 | 41.09 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 960 | 439 | 521 | 45.73 | ok |
| none | T2_mid | 934 | 404 | 530 | 43.25 | ok |
| none | T3_high | 889 | 374 | 515 | 42.07 | ok |
| low | T1_low | 25 | 12 | 13 | 48.0 | ok |
| low | T2_mid | 29 | 8 | 21 | 27.59 | ok |
| low | T3_high | 78 | 31 | 47 | 39.74 | ok |
| medium | T1_low | 13 | 5 | 8 | 38.46 | insufficient |
| medium | T2_mid | 22 | 10 | 12 | 45.45 | ok |
| medium | T3_high | 28 | 16 | 12 | 57.14 | ok |
| high | T2_mid | 6 | 5 | 1 | 83.33 | insufficient |
| high | T3_high | 18 | 11 | 7 | 61.11 | insufficient |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

## Avoid-Type (회피형)

- Evaluated cases (all penalty/momentum buckets): **26694**
- Overall success rate: **49.46%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 8918 | 4274 | 4644 | 47.93 | ok |
| none | T2_mid | 8673 | 4256 | 4417 | 49.07 | ok |
| none | T3_high | 6973 | 3565 | 3408 | 51.13 | ok |
| low | T1_low | 76 | 36 | 40 | 47.37 | ok |
| low | T2_mid | 77 | 40 | 37 | 51.95 | ok |
| low | T3_high | 178 | 95 | 83 | 53.37 | ok |
| medium | T1_low | 35 | 17 | 18 | 48.57 | ok |
| medium | T2_mid | 50 | 27 | 23 | 54.0 | ok |
| medium | T3_high | 192 | 99 | 93 | 51.56 | ok |
| high | T1_low | 24 | 14 | 10 | 58.33 | ok |
| high | T2_mid | 61 | 22 | 39 | 36.07 | ok |
| high | T3_high | 1248 | 645 | 603 | 51.68 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 7249 | 3504 | 3745 | 48.34 | ok |
| none | T2_mid | 7350 | 3670 | 3680 | 49.93 | ok |
| none | T3_high | 5239 | 2702 | 2537 | 51.57 | ok |
| low | T1_low | 1086 | 506 | 580 | 46.59 | ok |
| low | T2_mid | 609 | 280 | 329 | 45.98 | ok |
| low | T3_high | 1096 | 545 | 551 | 49.73 | ok |
| medium | T1_low | 576 | 267 | 309 | 46.35 | ok |
| medium | T2_mid | 699 | 316 | 383 | 45.21 | ok |
| medium | T3_high | 1441 | 725 | 716 | 50.31 | ok |
| high | T1_low | 142 | 64 | 78 | 45.07 | ok |
| high | T2_mid | 203 | 79 | 124 | 38.92 | ok |
| high | T3_high | 815 | 432 | 383 | 53.01 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

## Notes

- `momentum_tertile` is computed within each direction's evaluated subset (T1_low/T2_mid/T3_high by base_momentum_score rank); `insufficient_range` means too few distinct momentum values were available to split into tertiles.
- Buy-type sample sizes are typically much smaller than avoid-type; treat buy-type cells conservatively even when not flagged `insufficient`.
- This report does not feed back into scoring, penalty weights, or candidate selection.