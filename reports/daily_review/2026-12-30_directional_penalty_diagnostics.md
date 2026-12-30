# Directional Penalty Diagnostics - 2026-12-30

Cross-tabulates overextension_penalty and reversal_risk_penalty buckets against base_momentum_score tertiles, split by candidate direction. This report is diagnostic only: it does not change score weights, penalty formulas, or candidate selection.

Cells with fewer than 20 evaluated cases are flagged `insufficient` and should be read conservatively rather than acted on.

## Buy-Type (매수형)

- Evaluated cases (all penalty/momentum buckets): **5986**
- Overall success rate: **43.95%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1882 | 872 | 1010 | 46.33 | ok |
| none | T2_mid | 1694 | 764 | 930 | 45.1 | ok |
| none | T3_high | 1217 | 502 | 715 | 41.25 | ok |
| low | T1_low | 58 | 23 | 35 | 39.66 | ok |
| low | T2_mid | 180 | 74 | 106 | 41.11 | ok |
| low | T3_high | 274 | 112 | 162 | 40.88 | ok |
| medium | T1_low | 25 | 12 | 13 | 48.0 | ok |
| medium | T2_mid | 72 | 25 | 47 | 34.72 | ok |
| medium | T3_high | 235 | 104 | 131 | 44.26 | ok |
| high | T1_low | 5 | 2 | 3 | 40.0 | insufficient |
| high | T2_mid | 28 | 14 | 14 | 50.0 | ok |
| high | T3_high | 246 | 108 | 138 | 43.9 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1905 | 877 | 1028 | 46.04 | ok |
| none | T2_mid | 1845 | 805 | 1040 | 43.63 | ok |
| none | T3_high | 1701 | 706 | 995 | 41.5 | ok |
| low | T1_low | 42 | 21 | 21 | 50.0 | ok |
| low | T2_mid | 88 | 49 | 39 | 55.68 | ok |
| low | T3_high | 167 | 69 | 98 | 41.32 | ok |
| medium | T1_low | 21 | 10 | 11 | 47.62 | ok |
| medium | T2_mid | 34 | 18 | 16 | 52.94 | ok |
| medium | T3_high | 75 | 39 | 36 | 52.0 | ok |
| high | T1_low | 2 | 1 | 1 | 50.0 | insufficient |
| high | T2_mid | 7 | 5 | 2 | 71.43 | insufficient |
| high | T3_high | 29 | 12 | 17 | 41.38 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

## Avoid-Type (회피형)

- Evaluated cases (all penalty/momentum buckets): **28617**
- Overall success rate: **49.63%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 9710 | 4684 | 5026 | 48.24 | ok |
| none | T2_mid | 9358 | 4624 | 4734 | 49.41 | ok |
| none | T3_high | 7187 | 3647 | 3540 | 50.74 | ok |
| low | T1_low | 77 | 38 | 39 | 49.35 | ok |
| low | T2_mid | 72 | 39 | 33 | 54.17 | ok |
| low | T3_high | 188 | 102 | 86 | 54.26 | ok |
| medium | T1_low | 36 | 19 | 17 | 52.78 | ok |
| medium | T2_mid | 48 | 26 | 22 | 54.17 | ok |
| medium | T3_high | 220 | 110 | 110 | 50.0 | ok |
| high | T1_low | 35 | 16 | 19 | 45.71 | ok |
| high | T2_mid | 52 | 17 | 35 | 32.69 | ok |
| high | T3_high | 1445 | 770 | 675 | 53.29 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 7882 | 3832 | 4050 | 48.62 | ok |
| none | T2_mid | 8098 | 4066 | 4032 | 50.21 | ok |
| none | T3_high | 5169 | 2653 | 2516 | 51.33 | ok |
| low | T1_low | 1095 | 519 | 576 | 47.4 | ok |
| low | T2_mid | 617 | 288 | 329 | 46.68 | ok |
| low | T3_high | 1343 | 684 | 659 | 50.93 | ok |
| medium | T1_low | 706 | 324 | 382 | 45.89 | ok |
| medium | T2_mid | 637 | 282 | 355 | 44.27 | ok |
| medium | T3_high | 1662 | 827 | 835 | 49.76 | ok |
| high | T1_low | 175 | 82 | 93 | 46.86 | ok |
| high | T2_mid | 178 | 70 | 108 | 39.33 | ok |
| high | T3_high | 866 | 465 | 401 | 53.7 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

## Notes

- `momentum_tertile` is computed within each direction's evaluated subset (T1_low/T2_mid/T3_high by base_momentum_score rank); `insufficient_range` means too few distinct momentum values were available to split into tertiles.
- Buy-type sample sizes are typically much smaller than avoid-type; treat buy-type cells conservatively even when not flagged `insufficient`.
- This report does not feed back into scoring, penalty weights, or candidate selection.