# Directional Penalty Diagnostics - 2026-12-15

Cross-tabulates overextension_penalty and reversal_risk_penalty buckets against base_momentum_score tertiles, split by candidate direction. This report is diagnostic only: it does not change score weights, penalty formulas, or candidate selection.

Cells with fewer than 20 evaluated cases are flagged `insufficient` and should be read conservatively rather than acted on.

## Buy-Type (매수형)

- Evaluated cases (all penalty/momentum buckets): **4765**
- Overall success rate: **44.62%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1513 | 723 | 790 | 47.79 | ok |
| none | T2_mid | 1333 | 594 | 739 | 44.56 | ok |
| none | T3_high | 923 | 397 | 526 | 43.01 | ok |
| low | T1_low | 52 | 19 | 33 | 36.54 | ok |
| low | T2_mid | 144 | 62 | 82 | 43.06 | ok |
| low | T3_high | 231 | 100 | 131 | 43.29 | ok |
| medium | T1_low | 22 | 10 | 12 | 45.45 | ok |
| medium | T2_mid | 59 | 26 | 33 | 44.07 | ok |
| medium | T3_high | 192 | 86 | 106 | 44.79 | ok |
| high | T1_low | 5 | 2 | 3 | 40.0 | insufficient |
| high | T2_mid | 24 | 11 | 13 | 45.83 | ok |
| high | T3_high | 197 | 77 | 120 | 39.09 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1534 | 724 | 810 | 47.2 | ok |
| none | T2_mid | 1453 | 637 | 816 | 43.84 | ok |
| none | T3_high | 1339 | 566 | 773 | 42.27 | ok |
| low | T1_low | 40 | 20 | 20 | 50.0 | ok |
| low | T2_mid | 72 | 36 | 36 | 50.0 | ok |
| low | T3_high | 126 | 53 | 73 | 42.06 | ok |
| medium | T1_low | 17 | 10 | 7 | 58.82 | insufficient |
| medium | T2_mid | 30 | 16 | 14 | 53.33 | ok |
| medium | T3_high | 56 | 29 | 27 | 51.79 | ok |
| high | T1_low | 1 | 0 | 1 | 0.0 | insufficient |
| high | T2_mid | 5 | 4 | 1 | 80.0 | insufficient |
| high | T3_high | 22 | 12 | 10 | 54.55 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

## Avoid-Type (회피형)

- Evaluated cases (all penalty/momentum buckets): **28505**
- Overall success rate: **49.73%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 9566 | 4604 | 4962 | 48.13 | ok |
| none | T2_mid | 9260 | 4585 | 4675 | 49.51 | ok |
| none | T3_high | 7362 | 3776 | 3586 | 51.29 | ok |
| low | T1_low | 77 | 37 | 40 | 48.05 | ok |
| low | T2_mid | 72 | 39 | 33 | 54.17 | ok |
| low | T3_high | 188 | 102 | 86 | 54.26 | ok |
| medium | T1_low | 34 | 17 | 17 | 50.0 | ok |
| medium | T2_mid | 55 | 31 | 24 | 56.36 | ok |
| medium | T3_high | 224 | 112 | 112 | 50.0 | ok |
| high | T1_low | 25 | 15 | 10 | 60.0 | ok |
| high | T2_mid | 66 | 23 | 43 | 34.85 | ok |
| high | T3_high | 1387 | 723 | 664 | 52.13 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 7829 | 3791 | 4038 | 48.42 | ok |
| none | T2_mid | 7831 | 3932 | 3899 | 50.21 | ok |
| none | T3_high | 5348 | 2766 | 2582 | 51.72 | ok |
| low | T1_low | 1128 | 528 | 600 | 46.81 | ok |
| low | T2_mid | 652 | 313 | 339 | 48.01 | ok |
| low | T3_high | 1302 | 660 | 642 | 50.69 | ok |
| medium | T1_low | 597 | 280 | 317 | 46.9 | ok |
| medium | T2_mid | 747 | 336 | 411 | 44.98 | ok |
| medium | T3_high | 1608 | 814 | 794 | 50.62 | ok |
| high | T1_low | 148 | 74 | 74 | 50.0 | ok |
| high | T2_mid | 223 | 97 | 126 | 43.5 | ok |
| high | T3_high | 903 | 473 | 430 | 52.38 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

## Notes

- `momentum_tertile` is computed within each direction's evaluated subset (T1_low/T2_mid/T3_high by base_momentum_score rank); `insufficient_range` means too few distinct momentum values were available to split into tertiles.
- Buy-type sample sizes are typically much smaller than avoid-type; treat buy-type cells conservatively even when not flagged `insufficient`.
- This report does not feed back into scoring, penalty weights, or candidate selection.