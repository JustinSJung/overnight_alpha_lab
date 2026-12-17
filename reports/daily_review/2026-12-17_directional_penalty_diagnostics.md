# Directional Penalty Diagnostics - 2026-12-17

Cross-tabulates overextension_penalty and reversal_risk_penalty buckets against base_momentum_score tertiles, split by candidate direction. This report is diagnostic only: it does not change score weights, penalty formulas, or candidate selection.

Cells with fewer than 20 evaluated cases are flagged `insufficient` and should be read conservatively rather than acted on.

## Buy-Type (매수형)

- Evaluated cases (all penalty/momentum buckets): **4924**
- Overall success rate: **43.77%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1550 | 727 | 823 | 46.9 | ok |
| none | T2_mid | 1372 | 601 | 771 | 43.8 | ok |
| none | T3_high | 973 | 418 | 555 | 42.96 | ok |
| low | T1_low | 52 | 21 | 31 | 40.38 | ok |
| low | T2_mid | 157 | 62 | 95 | 39.49 | ok |
| low | T3_high | 233 | 98 | 135 | 42.06 | ok |
| medium | T1_low | 21 | 10 | 11 | 47.62 | ok |
| medium | T2_mid | 62 | 23 | 39 | 37.1 | ok |
| medium | T3_high | 203 | 87 | 116 | 42.86 | ok |
| high | T1_low | 5 | 2 | 3 | 40.0 | insufficient |
| high | T2_mid | 24 | 10 | 14 | 41.67 | ok |
| high | T3_high | 202 | 77 | 125 | 38.12 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1569 | 731 | 838 | 46.59 | ok |
| none | T2_mid | 1503 | 640 | 863 | 42.58 | ok |
| none | T3_high | 1389 | 578 | 811 | 41.61 | ok |
| low | T1_low | 41 | 20 | 21 | 48.78 | ok |
| low | T2_mid | 75 | 35 | 40 | 46.67 | ok |
| low | T3_high | 140 | 57 | 83 | 40.71 | ok |
| medium | T1_low | 17 | 9 | 8 | 52.94 | insufficient |
| medium | T2_mid | 32 | 17 | 15 | 53.12 | ok |
| medium | T3_high | 58 | 31 | 27 | 53.45 | ok |
| high | T1_low | 1 | 0 | 1 | 0.0 | insufficient |
| high | T2_mid | 5 | 4 | 1 | 80.0 | insufficient |
| high | T3_high | 24 | 14 | 10 | 58.33 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

## Avoid-Type (회피형)

- Evaluated cases (all penalty/momentum buckets): **28859**
- Overall success rate: **49.85%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 9643 | 4646 | 4997 | 48.18 | ok |
| none | T2_mid | 9430 | 4668 | 4762 | 49.5 | ok |
| none | T3_high | 7451 | 3830 | 3621 | 51.4 | ok |
| low | T1_low | 80 | 39 | 41 | 48.75 | ok |
| low | T2_mid | 73 | 41 | 32 | 56.16 | ok |
| low | T3_high | 195 | 105 | 90 | 53.85 | ok |
| medium | T1_low | 35 | 17 | 18 | 48.57 | ok |
| medium | T2_mid | 53 | 29 | 24 | 54.72 | ok |
| medium | T3_high | 228 | 118 | 110 | 51.75 | ok |
| high | T1_low | 25 | 14 | 11 | 56.0 | ok |
| high | T2_mid | 68 | 24 | 44 | 35.29 | ok |
| high | T3_high | 1389 | 743 | 646 | 53.49 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 7907 | 3843 | 4064 | 48.6 | ok |
| none | T2_mid | 7953 | 4003 | 3950 | 50.33 | ok |
| none | T3_high | 5399 | 2801 | 2598 | 51.88 | ok |
| low | T1_low | 1128 | 521 | 607 | 46.19 | ok |
| low | T2_mid | 672 | 320 | 352 | 47.62 | ok |
| low | T3_high | 1358 | 697 | 661 | 51.33 | ok |
| medium | T1_low | 602 | 283 | 319 | 47.01 | ok |
| medium | T2_mid | 762 | 338 | 424 | 44.36 | ok |
| medium | T3_high | 1627 | 830 | 797 | 51.01 | ok |
| high | T1_low | 146 | 69 | 77 | 47.26 | ok |
| high | T2_mid | 237 | 101 | 136 | 42.62 | ok |
| high | T3_high | 879 | 468 | 411 | 53.24 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

## Notes

- `momentum_tertile` is computed within each direction's evaluated subset (T1_low/T2_mid/T3_high by base_momentum_score rank); `insufficient_range` means too few distinct momentum values were available to split into tertiles.
- Buy-type sample sizes are typically much smaller than avoid-type; treat buy-type cells conservatively even when not flagged `insufficient`.
- This report does not feed back into scoring, penalty weights, or candidate selection.