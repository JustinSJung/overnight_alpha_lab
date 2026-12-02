# Directional Penalty Diagnostics - 2026-12-02

Cross-tabulates overextension_penalty and reversal_risk_penalty buckets against base_momentum_score tertiles, split by candidate direction. This report is diagnostic only: it does not change score weights, penalty formulas, or candidate selection.

Cells with fewer than 20 evaluated cases are flagged `insufficient` and should be read conservatively rather than acted on.

## Buy-Type (매수형)

- Evaluated cases (all penalty/momentum buckets): **3408**
- Overall success rate: **42.66%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1024 | 454 | 570 | 44.34 | ok |
| none | T2_mid | 944 | 408 | 536 | 43.22 | ok |
| none | T3_high | 690 | 286 | 404 | 41.45 | ok |
| low | T1_low | 41 | 15 | 26 | 36.59 | ok |
| low | T2_mid | 104 | 44 | 60 | 42.31 | ok |
| low | T3_high | 172 | 77 | 95 | 44.77 | ok |
| medium | T1_low | 15 | 6 | 9 | 40.0 | insufficient |
| medium | T2_mid | 40 | 15 | 25 | 37.5 | ok |
| medium | T3_high | 138 | 60 | 78 | 43.48 | ok |
| high | T1_low | 5 | 2 | 3 | 40.0 | insufficient |
| high | T2_mid | 18 | 8 | 10 | 44.44 | insufficient |
| high | T3_high | 147 | 60 | 87 | 40.82 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1040 | 461 | 579 | 44.33 | ok |
| none | T2_mid | 1045 | 449 | 596 | 42.97 | ok |
| none | T3_high | 1002 | 420 | 582 | 41.92 | ok |
| low | T1_low | 32 | 12 | 20 | 37.5 | ok |
| low | T2_mid | 32 | 10 | 22 | 31.25 | ok |
| low | T3_high | 95 | 36 | 59 | 37.89 | ok |
| medium | T1_low | 13 | 4 | 9 | 30.77 | insufficient |
| medium | T2_mid | 23 | 11 | 12 | 47.83 | ok |
| medium | T3_high | 30 | 17 | 13 | 56.67 | ok |
| high | T2_mid | 6 | 5 | 1 | 83.33 | insufficient |
| high | T3_high | 20 | 10 | 10 | 50.0 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

## Avoid-Type (회피형)

- Evaluated cases (all penalty/momentum buckets): **27701**
- Overall success rate: **49.72%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 9134 | 4391 | 4743 | 48.07 | ok |
| none | T2_mid | 9027 | 4458 | 4569 | 49.39 | ok |
| none | T3_high | 7385 | 3786 | 3599 | 51.27 | ok |
| low | T1_low | 73 | 35 | 38 | 47.95 | ok |
| low | T2_mid | 78 | 41 | 37 | 52.56 | ok |
| low | T3_high | 173 | 92 | 81 | 53.18 | ok |
| medium | T1_low | 34 | 17 | 17 | 50.0 | ok |
| medium | T2_mid | 49 | 27 | 22 | 55.1 | ok |
| medium | T3_high | 196 | 102 | 94 | 52.04 | ok |
| high | T1_low | 24 | 15 | 9 | 62.5 | ok |
| high | T2_mid | 62 | 24 | 38 | 38.71 | ok |
| high | T3_high | 1277 | 674 | 603 | 52.78 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 7518 | 3639 | 3879 | 48.4 | ok |
| none | T2_mid | 7696 | 3864 | 3832 | 50.21 | ok |
| none | T3_high | 5530 | 2860 | 2670 | 51.72 | ok |
| low | T1_low | 1073 | 499 | 574 | 46.51 | ok |
| low | T2_mid | 617 | 278 | 339 | 45.06 | ok |
| low | T3_high | 1167 | 581 | 586 | 49.79 | ok |
| medium | T1_low | 545 | 260 | 285 | 47.71 | ok |
| medium | T2_mid | 690 | 316 | 374 | 45.8 | ok |
| medium | T3_high | 1513 | 771 | 742 | 50.96 | ok |
| high | T1_low | 129 | 60 | 69 | 46.51 | ok |
| high | T2_mid | 213 | 92 | 121 | 43.19 | ok |
| high | T3_high | 821 | 442 | 379 | 53.84 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

## Notes

- `momentum_tertile` is computed within each direction's evaluated subset (T1_low/T2_mid/T3_high by base_momentum_score rank); `insufficient_range` means too few distinct momentum values were available to split into tertiles.
- Buy-type sample sizes are typically much smaller than avoid-type; treat buy-type cells conservatively even when not flagged `insufficient`.
- This report does not feed back into scoring, penalty weights, or candidate selection.