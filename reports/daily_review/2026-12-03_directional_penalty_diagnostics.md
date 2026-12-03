# Directional Penalty Diagnostics - 2026-12-03

Cross-tabulates overextension_penalty and reversal_risk_penalty buckets against base_momentum_score tertiles, split by candidate direction. This report is diagnostic only: it does not change score weights, penalty formulas, or candidate selection.

Cells with fewer than 20 evaluated cases are flagged `insufficient` and should be read conservatively rather than acted on.

## Buy-Type (매수형)

- Evaluated cases (all penalty/momentum buckets): **3540**
- Overall success rate: **44.49%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1100 | 513 | 587 | 46.64 | ok |
| none | T2_mid | 986 | 436 | 550 | 44.22 | ok |
| none | T3_high | 695 | 309 | 386 | 44.46 | ok |
| low | T1_low | 40 | 16 | 24 | 40.0 | ok |
| low | T2_mid | 108 | 47 | 61 | 43.52 | ok |
| low | T3_high | 172 | 76 | 96 | 44.19 | ok |
| medium | T1_low | 18 | 9 | 9 | 50.0 | insufficient |
| medium | T2_mid | 44 | 21 | 23 | 47.73 | ok |
| medium | T3_high | 134 | 58 | 76 | 43.28 | ok |
| high | T1_low | 5 | 2 | 3 | 40.0 | insufficient |
| high | T2_mid | 23 | 11 | 12 | 47.83 | ok |
| high | T3_high | 145 | 58 | 87 | 40.0 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1115 | 522 | 593 | 46.82 | ok |
| none | T2_mid | 1094 | 483 | 611 | 44.15 | ok |
| none | T3_high | 1000 | 435 | 565 | 43.5 | ok |
| low | T1_low | 33 | 13 | 20 | 39.39 | ok |
| low | T2_mid | 39 | 17 | 22 | 43.59 | ok |
| low | T3_high | 93 | 37 | 56 | 39.78 | ok |
| medium | T1_low | 14 | 4 | 10 | 28.57 | insufficient |
| medium | T2_mid | 23 | 11 | 12 | 47.83 | ok |
| medium | T3_high | 34 | 19 | 15 | 55.88 | ok |
| high | T1_low | 1 | 1 | 0 | 100.0 | insufficient |
| high | T2_mid | 5 | 4 | 1 | 80.0 | insufficient |
| high | T3_high | 19 | 10 | 9 | 52.63 | insufficient |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

## Avoid-Type (회피형)

- Evaluated cases (all penalty/momentum buckets): **27695**
- Overall success rate: **49.62%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 9173 | 4420 | 4753 | 48.18 | ok |
| none | T2_mid | 9014 | 4443 | 4571 | 49.29 | ok |
| none | T3_high | 7256 | 3700 | 3556 | 50.99 | ok |
| low | T1_low | 74 | 36 | 38 | 48.65 | ok |
| low | T2_mid | 78 | 41 | 37 | 52.56 | ok |
| low | T3_high | 176 | 94 | 82 | 53.41 | ok |
| medium | T1_low | 34 | 17 | 17 | 50.0 | ok |
| medium | T2_mid | 49 | 28 | 21 | 57.14 | ok |
| medium | T3_high | 200 | 99 | 101 | 49.5 | ok |
| high | T1_low | 24 | 14 | 10 | 58.33 | ok |
| high | T2_mid | 63 | 24 | 39 | 38.1 | ok |
| high | T3_high | 1365 | 713 | 652 | 52.23 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 7497 | 3637 | 3860 | 48.51 | ok |
| none | T2_mid | 7650 | 3837 | 3813 | 50.16 | ok |
| none | T3_high | 5430 | 2795 | 2635 | 51.47 | ok |
| low | T1_low | 1079 | 503 | 576 | 46.62 | ok |
| low | T2_mid | 627 | 286 | 341 | 45.61 | ok |
| low | T3_high | 1146 | 567 | 579 | 49.48 | ok |
| medium | T1_low | 583 | 278 | 305 | 47.68 | ok |
| medium | T2_mid | 707 | 319 | 388 | 45.12 | ok |
| medium | T3_high | 1526 | 774 | 752 | 50.72 | ok |
| high | T1_low | 146 | 69 | 77 | 47.26 | ok |
| high | T2_mid | 220 | 94 | 126 | 42.73 | ok |
| high | T3_high | 895 | 470 | 425 | 52.51 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

## Notes

- `momentum_tertile` is computed within each direction's evaluated subset (T1_low/T2_mid/T3_high by base_momentum_score rank); `insufficient_range` means too few distinct momentum values were available to split into tertiles.
- Buy-type sample sizes are typically much smaller than avoid-type; treat buy-type cells conservatively even when not flagged `insufficient`.
- This report does not feed back into scoring, penalty weights, or candidate selection.