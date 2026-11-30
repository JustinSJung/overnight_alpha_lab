# Directional Penalty Diagnostics - 2026-11-30

Cross-tabulates overextension_penalty and reversal_risk_penalty buckets against base_momentum_score tertiles, split by candidate direction. This report is diagnostic only: it does not change score weights, penalty formulas, or candidate selection.

Cells with fewer than 20 evaluated cases are flagged `insufficient` and should be read conservatively rather than acted on.

## Buy-Type (매수형)

- Evaluated cases (all penalty/momentum buckets): **2979**
- Overall success rate: **42.5%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 899 | 395 | 504 | 43.94 | ok |
| none | T2_mid | 852 | 364 | 488 | 42.72 | ok |
| none | T3_high | 614 | 253 | 361 | 41.21 | ok |
| low | T1_low | 31 | 11 | 20 | 35.48 | ok |
| low | T2_mid | 87 | 37 | 50 | 42.53 | ok |
| low | T3_high | 136 | 66 | 70 | 48.53 | ok |
| medium | T1_low | 8 | 4 | 4 | 50.0 | insufficient |
| medium | T2_mid | 33 | 15 | 18 | 45.45 | ok |
| medium | T3_high | 116 | 46 | 70 | 39.66 | ok |
| high | T1_low | 4 | 2 | 2 | 50.0 | insufficient |
| high | T2_mid | 14 | 5 | 9 | 35.71 | insufficient |
| high | T3_high | 115 | 49 | 66 | 42.61 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 903 | 398 | 505 | 44.08 | ok |
| none | T2_mid | 931 | 399 | 532 | 42.86 | ok |
| none | T3_high | 871 | 363 | 508 | 41.68 | ok |
| low | T1_low | 27 | 10 | 17 | 37.04 | ok |
| low | T2_mid | 29 | 9 | 20 | 31.03 | ok |
| low | T3_high | 67 | 26 | 41 | 38.81 | ok |
| medium | T1_low | 12 | 4 | 8 | 33.33 | insufficient |
| medium | T2_mid | 21 | 9 | 12 | 42.86 | ok |
| medium | T3_high | 26 | 16 | 10 | 61.54 | ok |
| high | T2_mid | 5 | 4 | 1 | 80.0 | insufficient |
| high | T3_high | 17 | 9 | 8 | 52.94 | insufficient |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

## Avoid-Type (회피형)

- Evaluated cases (all penalty/momentum buckets): **25990**
- Overall success rate: **50.59%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 8576 | 4232 | 4344 | 49.35 | ok |
| none | T2_mid | 8509 | 4270 | 4239 | 50.18 | ok |
| none | T3_high | 6995 | 3617 | 3378 | 51.71 | ok |
| low | T1_low | 67 | 31 | 36 | 46.27 | ok |
| low | T2_mid | 75 | 41 | 34 | 54.67 | ok |
| low | T3_high | 154 | 89 | 65 | 57.79 | ok |
| medium | T1_low | 34 | 17 | 17 | 50.0 | ok |
| medium | T2_mid | 45 | 25 | 20 | 55.56 | ok |
| medium | T3_high | 160 | 86 | 74 | 53.75 | ok |
| high | T1_low | 19 | 11 | 8 | 57.89 | insufficient |
| high | T2_mid | 51 | 20 | 31 | 39.22 | ok |
| high | T3_high | 1116 | 598 | 518 | 53.58 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 7029 | 3488 | 3541 | 49.62 | ok |
| none | T2_mid | 7250 | 3701 | 3549 | 51.05 | ok |
| none | T3_high | 5335 | 2784 | 2551 | 52.18 | ok |
| low | T1_low | 1012 | 491 | 521 | 48.52 | ok |
| low | T2_mid | 580 | 267 | 313 | 46.03 | ok |
| low | T3_high | 1040 | 524 | 516 | 50.38 | ok |
| medium | T1_low | 518 | 252 | 266 | 48.65 | ok |
| medium | T2_mid | 648 | 305 | 343 | 47.07 | ok |
| medium | T3_high | 1316 | 679 | 637 | 51.6 | ok |
| high | T1_low | 137 | 60 | 77 | 43.8 | ok |
| high | T2_mid | 202 | 83 | 119 | 41.09 | ok |
| high | T3_high | 734 | 403 | 331 | 54.9 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

## Notes

- `momentum_tertile` is computed within each direction's evaluated subset (T1_low/T2_mid/T3_high by base_momentum_score rank); `insufficient_range` means too few distinct momentum values were available to split into tertiles.
- Buy-type sample sizes are typically much smaller than avoid-type; treat buy-type cells conservatively even when not flagged `insufficient`.
- This report does not feed back into scoring, penalty weights, or candidate selection.