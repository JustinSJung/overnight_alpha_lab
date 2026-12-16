# Directional Penalty Diagnostics - 2026-12-16

Cross-tabulates overextension_penalty and reversal_risk_penalty buckets against base_momentum_score tertiles, split by candidate direction. This report is diagnostic only: it does not change score weights, penalty formulas, or candidate selection.

Cells with fewer than 20 evaluated cases are flagged `insufficient` and should be read conservatively rather than acted on.

## Buy-Type (매수형)

- Evaluated cases (all penalty/momentum buckets): **4940**
- Overall success rate: **44.07%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1567 | 739 | 828 | 47.16 | ok |
| none | T2_mid | 1387 | 609 | 778 | 43.91 | ok |
| none | T3_high | 957 | 412 | 545 | 43.05 | ok |
| low | T1_low | 53 | 20 | 33 | 37.74 | ok |
| low | T2_mid | 150 | 62 | 88 | 41.33 | ok |
| low | T3_high | 236 | 102 | 134 | 43.22 | ok |
| medium | T1_low | 22 | 10 | 12 | 45.45 | ok |
| medium | T2_mid | 63 | 26 | 37 | 41.27 | ok |
| medium | T3_high | 202 | 87 | 115 | 43.07 | ok |
| high | T1_low | 5 | 2 | 3 | 40.0 | insufficient |
| high | T2_mid | 25 | 11 | 14 | 44.0 | ok |
| high | T3_high | 203 | 78 | 125 | 38.42 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1587 | 740 | 847 | 46.63 | ok |
| none | T2_mid | 1514 | 651 | 863 | 43.0 | ok |
| none | T3_high | 1376 | 578 | 798 | 42.01 | ok |
| low | T1_low | 41 | 20 | 21 | 48.78 | ok |
| low | T2_mid | 76 | 38 | 38 | 50.0 | ok |
| low | T3_high | 140 | 58 | 82 | 41.43 | ok |
| medium | T1_low | 18 | 11 | 7 | 61.11 | insufficient |
| medium | T2_mid | 30 | 15 | 15 | 50.0 | ok |
| medium | T3_high | 59 | 30 | 29 | 50.85 | ok |
| high | T1_low | 1 | 0 | 1 | 0.0 | insufficient |
| high | T2_mid | 5 | 4 | 1 | 80.0 | insufficient |
| high | T3_high | 23 | 13 | 10 | 56.52 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

## Avoid-Type (회피형)

- Evaluated cases (all penalty/momentum buckets): **28812**
- Overall success rate: **49.84%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 9678 | 4667 | 5011 | 48.22 | ok |
| none | T2_mid | 9376 | 4647 | 4729 | 49.56 | ok |
| none | T3_high | 7406 | 3813 | 3593 | 51.49 | ok |
| low | T1_low | 78 | 38 | 40 | 48.72 | ok |
| low | T2_mid | 74 | 40 | 34 | 54.05 | ok |
| low | T3_high | 191 | 103 | 88 | 53.93 | ok |
| medium | T1_low | 35 | 17 | 18 | 48.57 | ok |
| medium | T2_mid | 54 | 31 | 23 | 57.41 | ok |
| medium | T3_high | 226 | 114 | 112 | 50.44 | ok |
| high | T1_low | 25 | 15 | 10 | 60.0 | ok |
| high | T2_mid | 67 | 23 | 44 | 34.33 | ok |
| high | T3_high | 1413 | 741 | 672 | 52.44 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 7925 | 3847 | 4078 | 48.54 | ok |
| none | T2_mid | 7914 | 3979 | 3935 | 50.28 | ok |
| none | T3_high | 5351 | 2776 | 2575 | 51.88 | ok |
| low | T1_low | 1135 | 530 | 605 | 46.7 | ok |
| low | T2_mid | 668 | 321 | 347 | 48.05 | ok |
| low | T3_high | 1333 | 682 | 651 | 51.16 | ok |
| medium | T1_low | 608 | 286 | 322 | 47.04 | ok |
| medium | T2_mid | 759 | 340 | 419 | 44.8 | ok |
| medium | T3_high | 1638 | 836 | 802 | 51.04 | ok |
| high | T1_low | 148 | 74 | 74 | 50.0 | ok |
| high | T2_mid | 230 | 101 | 129 | 43.91 | ok |
| high | T3_high | 914 | 477 | 437 | 52.19 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

## Notes

- `momentum_tertile` is computed within each direction's evaluated subset (T1_low/T2_mid/T3_high by base_momentum_score rank); `insufficient_range` means too few distinct momentum values were available to split into tertiles.
- Buy-type sample sizes are typically much smaller than avoid-type; treat buy-type cells conservatively even when not flagged `insufficient`.
- This report does not feed back into scoring, penalty weights, or candidate selection.