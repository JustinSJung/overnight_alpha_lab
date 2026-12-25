# Directional Penalty Diagnostics - 2026-12-25

Cross-tabulates overextension_penalty and reversal_risk_penalty buckets against base_momentum_score tertiles, split by candidate direction. This report is diagnostic only: it does not change score weights, penalty formulas, or candidate selection.

Cells with fewer than 20 evaluated cases are flagged `insufficient` and should be read conservatively rather than acted on.

## Buy-Type (매수형)

- Evaluated cases (all penalty/momentum buckets): **5443**
- Overall success rate: **44.57%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1772 | 843 | 929 | 47.57 | ok |
| none | T2_mid | 1505 | 664 | 841 | 44.12 | ok |
| none | T3_high | 1043 | 456 | 587 | 43.72 | ok |
| low | T1_low | 54 | 23 | 31 | 42.59 | ok |
| low | T2_mid | 170 | 68 | 102 | 40.0 | ok |
| low | T3_high | 256 | 106 | 150 | 41.41 | ok |
| medium | T1_low | 23 | 12 | 11 | 52.17 | ok |
| medium | T2_mid | 73 | 26 | 47 | 35.62 | ok |
| medium | T3_high | 218 | 96 | 122 | 44.04 | ok |
| high | T1_low | 5 | 2 | 3 | 40.0 | insufficient |
| high | T2_mid | 28 | 13 | 15 | 46.43 | ok |
| high | T3_high | 226 | 98 | 128 | 43.36 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1789 | 847 | 942 | 47.34 | ok |
| none | T2_mid | 1650 | 702 | 948 | 42.55 | ok |
| none | T3_high | 1488 | 637 | 851 | 42.81 | ok |
| low | T1_low | 45 | 21 | 24 | 46.67 | ok |
| low | T2_mid | 88 | 47 | 41 | 53.41 | ok |
| low | T3_high | 158 | 66 | 92 | 41.77 | ok |
| medium | T1_low | 18 | 11 | 7 | 61.11 | insufficient |
| medium | T2_mid | 34 | 19 | 15 | 55.88 | ok |
| medium | T3_high | 69 | 39 | 30 | 56.52 | ok |
| high | T1_low | 2 | 1 | 1 | 50.0 | insufficient |
| high | T2_mid | 4 | 3 | 1 | 75.0 | insufficient |
| high | T3_high | 28 | 14 | 14 | 50.0 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

## Avoid-Type (회피형)

- Evaluated cases (all penalty/momentum buckets): **28472**
- Overall success rate: **49.64%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 9600 | 4585 | 5015 | 47.76 | ok |
| none | T2_mid | 9412 | 4671 | 4741 | 49.63 | ok |
| none | T3_high | 7132 | 3643 | 3489 | 51.08 | ok |
| low | T1_low | 74 | 37 | 37 | 50.0 | ok |
| low | T2_mid | 71 | 36 | 35 | 50.7 | ok |
| low | T3_high | 192 | 104 | 88 | 54.17 | ok |
| medium | T1_low | 34 | 17 | 17 | 50.0 | ok |
| medium | T2_mid | 51 | 24 | 27 | 47.06 | ok |
| medium | T3_high | 225 | 116 | 109 | 51.56 | ok |
| high | T1_low | 28 | 14 | 14 | 50.0 | ok |
| high | T2_mid | 55 | 16 | 39 | 29.09 | ok |
| high | T3_high | 1409 | 758 | 651 | 53.8 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 7773 | 3742 | 4031 | 48.14 | ok |
| none | T2_mid | 8072 | 4056 | 4016 | 50.25 | ok |
| none | T3_high | 5164 | 2658 | 2506 | 51.47 | ok |
| low | T1_low | 1115 | 511 | 604 | 45.83 | ok |
| low | T2_mid | 634 | 310 | 324 | 48.9 | ok |
| low | T3_high | 1301 | 675 | 626 | 51.88 | ok |
| medium | T1_low | 675 | 317 | 358 | 46.96 | ok |
| medium | T2_mid | 690 | 306 | 384 | 44.35 | ok |
| medium | T3_high | 1614 | 826 | 788 | 51.18 | ok |
| high | T1_low | 173 | 83 | 90 | 47.98 | ok |
| high | T2_mid | 193 | 75 | 118 | 38.86 | ok |
| high | T3_high | 879 | 462 | 417 | 52.56 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

## Notes

- `momentum_tertile` is computed within each direction's evaluated subset (T1_low/T2_mid/T3_high by base_momentum_score rank); `insufficient_range` means too few distinct momentum values were available to split into tertiles.
- Buy-type sample sizes are typically much smaller than avoid-type; treat buy-type cells conservatively even when not flagged `insufficient`.
- This report does not feed back into scoring, penalty weights, or candidate selection.