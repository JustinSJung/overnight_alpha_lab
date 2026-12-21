# Directional Penalty Diagnostics - 2026-12-21

Cross-tabulates overextension_penalty and reversal_risk_penalty buckets against base_momentum_score tertiles, split by candidate direction. This report is diagnostic only: it does not change score weights, penalty formulas, or candidate selection.

Cells with fewer than 20 evaluated cases are flagged `insufficient` and should be read conservatively rather than acted on.

## Buy-Type (매수형)

- Evaluated cases (all penalty/momentum buckets): **4915**
- Overall success rate: **43.64%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1549 | 723 | 826 | 46.68 | ok |
| none | T2_mid | 1372 | 600 | 772 | 43.73 | ok |
| none | T3_high | 977 | 418 | 559 | 42.78 | ok |
| low | T1_low | 49 | 19 | 30 | 38.78 | ok |
| low | T2_mid | 154 | 62 | 92 | 40.26 | ok |
| low | T3_high | 229 | 95 | 134 | 41.48 | ok |
| medium | T1_low | 22 | 10 | 12 | 45.45 | ok |
| medium | T2_mid | 66 | 24 | 42 | 36.36 | ok |
| medium | T3_high | 197 | 85 | 112 | 43.15 | ok |
| high | T1_low | 5 | 2 | 3 | 40.0 | insufficient |
| high | T2_mid | 23 | 10 | 13 | 43.48 | ok |
| high | T3_high | 202 | 78 | 124 | 38.61 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1566 | 725 | 841 | 46.3 | ok |
| none | T2_mid | 1503 | 637 | 866 | 42.38 | ok |
| none | T3_high | 1381 | 573 | 808 | 41.49 | ok |
| low | T1_low | 39 | 18 | 21 | 46.15 | ok |
| low | T2_mid | 77 | 38 | 39 | 49.35 | ok |
| low | T3_high | 146 | 61 | 85 | 41.78 | ok |
| medium | T1_low | 19 | 11 | 8 | 57.89 | insufficient |
| medium | T2_mid | 31 | 18 | 13 | 58.06 | ok |
| medium | T3_high | 54 | 29 | 25 | 53.7 | ok |
| high | T1_low | 1 | 0 | 1 | 0.0 | insufficient |
| high | T2_mid | 4 | 3 | 1 | 75.0 | insufficient |
| high | T3_high | 24 | 13 | 11 | 54.17 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

## Avoid-Type (회피형)

- Evaluated cases (all penalty/momentum buckets): **27901**
- Overall success rate: **49.64%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 9422 | 4530 | 4892 | 48.08 | ok |
| none | T2_mid | 9124 | 4469 | 4655 | 48.98 | ok |
| none | T3_high | 7063 | 3635 | 3428 | 51.47 | ok |
| low | T1_low | 83 | 41 | 42 | 49.4 | ok |
| low | T2_mid | 74 | 41 | 33 | 55.41 | ok |
| low | T3_high | 191 | 106 | 85 | 55.5 | ok |
| medium | T1_low | 36 | 18 | 18 | 50.0 | ok |
| medium | T2_mid | 52 | 31 | 21 | 59.62 | ok |
| medium | T3_high | 225 | 114 | 111 | 50.67 | ok |
| high | T1_low | 26 | 14 | 12 | 53.85 | ok |
| high | T2_mid | 61 | 20 | 41 | 32.79 | ok |
| high | T3_high | 1355 | 719 | 636 | 53.06 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 7654 | 3708 | 3946 | 48.45 | ok |
| none | T2_mid | 7708 | 3835 | 3873 | 49.75 | ok |
| none | T3_high | 5106 | 2646 | 2460 | 51.82 | ok |
| low | T1_low | 1137 | 530 | 607 | 46.61 | ok |
| low | T2_mid | 654 | 316 | 338 | 48.32 | ok |
| low | T3_high | 1292 | 663 | 629 | 51.32 | ok |
| medium | T1_low | 622 | 291 | 331 | 46.78 | ok |
| medium | T2_mid | 737 | 325 | 412 | 44.1 | ok |
| medium | T3_high | 1570 | 809 | 761 | 51.53 | ok |
| high | T1_low | 154 | 74 | 80 | 48.05 | ok |
| high | T2_mid | 212 | 85 | 127 | 40.09 | ok |
| high | T3_high | 866 | 456 | 410 | 52.66 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

## Notes

- `momentum_tertile` is computed within each direction's evaluated subset (T1_low/T2_mid/T3_high by base_momentum_score rank); `insufficient_range` means too few distinct momentum values were available to split into tertiles.
- Buy-type sample sizes are typically much smaller than avoid-type; treat buy-type cells conservatively even when not flagged `insufficient`.
- This report does not feed back into scoring, penalty weights, or candidate selection.