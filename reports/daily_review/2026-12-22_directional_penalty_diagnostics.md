# Directional Penalty Diagnostics - 2026-12-22

Cross-tabulates overextension_penalty and reversal_risk_penalty buckets against base_momentum_score tertiles, split by candidate direction. This report is diagnostic only: it does not change score weights, penalty formulas, or candidate selection.

Cells with fewer than 20 evaluated cases are flagged `insufficient` and should be read conservatively rather than acted on.

## Buy-Type (매수형)

- Evaluated cases (all penalty/momentum buckets): **5078**
- Overall success rate: **43.99%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1622 | 760 | 862 | 46.86 | ok |
| none | T2_mid | 1398 | 625 | 773 | 44.71 | ok |
| none | T3_high | 1001 | 421 | 580 | 42.06 | ok |
| low | T1_low | 52 | 20 | 32 | 38.46 | ok |
| low | T2_mid | 161 | 65 | 96 | 40.37 | ok |
| low | T3_high | 243 | 101 | 142 | 41.56 | ok |
| medium | T1_low | 23 | 12 | 11 | 52.17 | ok |
| medium | T2_mid | 67 | 24 | 43 | 35.82 | ok |
| medium | T3_high | 205 | 89 | 116 | 43.41 | ok |
| high | T1_low | 5 | 2 | 3 | 40.0 | insufficient |
| high | T2_mid | 24 | 11 | 13 | 45.83 | ok |
| high | T3_high | 207 | 85 | 122 | 41.06 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1640 | 762 | 878 | 46.46 | ok |
| none | T2_mid | 1533 | 662 | 871 | 43.18 | ok |
| none | T3_high | 1422 | 587 | 835 | 41.28 | ok |
| low | T1_low | 41 | 20 | 21 | 48.78 | ok |
| low | T2_mid | 81 | 42 | 39 | 51.85 | ok |
| low | T3_high | 148 | 63 | 85 | 42.57 | ok |
| medium | T1_low | 19 | 11 | 8 | 57.89 | insufficient |
| medium | T2_mid | 32 | 18 | 14 | 56.25 | ok |
| medium | T3_high | 61 | 33 | 28 | 54.1 | ok |
| high | T1_low | 2 | 1 | 1 | 50.0 | insufficient |
| high | T2_mid | 4 | 3 | 1 | 75.0 | insufficient |
| high | T3_high | 25 | 13 | 12 | 52.0 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

## Avoid-Type (회피형)

- Evaluated cases (all penalty/momentum buckets): **28554**
- Overall success rate: **49.29%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 9614 | 4606 | 5008 | 47.91 | ok |
| none | T2_mid | 9396 | 4597 | 4799 | 48.93 | ok |
| none | T3_high | 7222 | 3658 | 3564 | 50.65 | ok |
| low | T1_low | 79 | 37 | 42 | 46.84 | ok |
| low | T2_mid | 76 | 41 | 35 | 53.95 | ok |
| low | T3_high | 191 | 104 | 87 | 54.45 | ok |
| medium | T1_low | 34 | 18 | 16 | 52.94 | ok |
| medium | T2_mid | 51 | 29 | 22 | 56.86 | ok |
| medium | T3_high | 228 | 113 | 115 | 49.56 | ok |
| high | T1_low | 30 | 15 | 15 | 50.0 | ok |
| high | T2_mid | 60 | 20 | 40 | 33.33 | ok |
| high | T3_high | 1384 | 723 | 661 | 52.24 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 7888 | 3815 | 4073 | 48.36 | ok |
| none | T2_mid | 7989 | 3976 | 4013 | 49.77 | ok |
| none | T3_high | 5241 | 2686 | 2555 | 51.25 | ok |
| low | T1_low | 1105 | 509 | 596 | 46.06 | ok |
| low | T2_mid | 649 | 309 | 340 | 47.61 | ok |
| low | T3_high | 1293 | 650 | 643 | 50.27 | ok |
| medium | T1_low | 594 | 271 | 323 | 45.62 | ok |
| medium | T2_mid | 749 | 325 | 424 | 43.39 | ok |
| medium | T3_high | 1638 | 821 | 817 | 50.12 | ok |
| high | T1_low | 170 | 81 | 89 | 47.65 | ok |
| high | T2_mid | 196 | 77 | 119 | 39.29 | ok |
| high | T3_high | 853 | 441 | 412 | 51.7 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

## Notes

- `momentum_tertile` is computed within each direction's evaluated subset (T1_low/T2_mid/T3_high by base_momentum_score rank); `insufficient_range` means too few distinct momentum values were available to split into tertiles.
- Buy-type sample sizes are typically much smaller than avoid-type; treat buy-type cells conservatively even when not flagged `insufficient`.
- This report does not feed back into scoring, penalty weights, or candidate selection.