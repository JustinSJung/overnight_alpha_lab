# Directional Penalty Diagnostics - 2027-01-01

Cross-tabulates overextension_penalty and reversal_risk_penalty buckets against base_momentum_score tertiles, split by candidate direction. This report is diagnostic only: it does not change score weights, penalty formulas, or candidate selection.

Cells with fewer than 20 evaluated cases are flagged `insufficient` and should be read conservatively rather than acted on.

## Buy-Type (매수형)

- Evaluated cases (all penalty/momentum buckets): **6201**
- Overall success rate: **44.88%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 2010 | 948 | 1062 | 47.16 | ok |
| none | T2_mid | 1751 | 803 | 948 | 45.86 | ok |
| none | T3_high | 1229 | 524 | 705 | 42.64 | ok |
| low | T1_low | 60 | 26 | 34 | 43.33 | ok |
| low | T2_mid | 187 | 76 | 111 | 40.64 | ok |
| low | T3_high | 276 | 112 | 164 | 40.58 | ok |
| medium | T1_low | 26 | 13 | 13 | 50.0 | ok |
| medium | T2_mid | 72 | 25 | 47 | 34.72 | ok |
| medium | T3_high | 242 | 109 | 133 | 45.04 | ok |
| high | T1_low | 5 | 2 | 3 | 40.0 | insufficient |
| high | T2_mid | 29 | 15 | 14 | 51.72 | ok |
| high | T3_high | 244 | 111 | 133 | 45.49 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 2029 | 954 | 1075 | 47.02 | ok |
| none | T2_mid | 1906 | 847 | 1059 | 44.44 | ok |
| none | T3_high | 1712 | 729 | 983 | 42.58 | ok |
| low | T1_low | 46 | 22 | 24 | 47.83 | ok |
| low | T2_mid | 90 | 47 | 43 | 52.22 | ok |
| low | T3_high | 172 | 73 | 99 | 42.44 | ok |
| medium | T1_low | 24 | 12 | 12 | 50.0 | ok |
| medium | T2_mid | 37 | 21 | 16 | 56.76 | ok |
| medium | T3_high | 76 | 41 | 35 | 53.95 | ok |
| high | T1_low | 2 | 1 | 1 | 50.0 | insufficient |
| high | T2_mid | 6 | 4 | 2 | 66.67 | insufficient |
| high | T3_high | 31 | 13 | 18 | 41.94 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

## Avoid-Type (회피형)

- Evaluated cases (all penalty/momentum buckets): **29456**
- Overall success rate: **49.11%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 10053 | 4816 | 5237 | 47.91 | ok |
| none | T2_mid | 9653 | 4723 | 4930 | 48.93 | ok |
| none | T3_high | 7338 | 3664 | 3674 | 49.93 | ok |
| low | T1_low | 81 | 42 | 39 | 51.85 | ok |
| low | T2_mid | 77 | 43 | 34 | 55.84 | ok |
| low | T3_high | 189 | 104 | 85 | 55.03 | ok |
| medium | T1_low | 36 | 20 | 16 | 55.56 | ok |
| medium | T2_mid | 52 | 24 | 28 | 46.15 | ok |
| medium | T3_high | 227 | 117 | 110 | 51.54 | ok |
| high | T1_low | 38 | 17 | 21 | 44.74 | ok |
| high | T2_mid | 51 | 17 | 34 | 33.33 | ok |
| high | T3_high | 1472 | 767 | 705 | 52.11 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 8090 | 3898 | 4192 | 48.18 | ok |
| none | T2_mid | 8362 | 4154 | 4208 | 49.68 | ok |
| none | T3_high | 5252 | 2658 | 2594 | 50.61 | ok |
| low | T1_low | 1172 | 547 | 625 | 46.67 | ok |
| low | T2_mid | 650 | 313 | 337 | 48.15 | ok |
| low | T3_high | 1379 | 685 | 694 | 49.67 | ok |
| medium | T1_low | 757 | 362 | 395 | 47.82 | ok |
| medium | T2_mid | 640 | 272 | 368 | 42.5 | ok |
| medium | T3_high | 1705 | 846 | 859 | 49.62 | ok |
| high | T1_low | 189 | 88 | 101 | 46.56 | ok |
| high | T2_mid | 181 | 68 | 113 | 37.57 | ok |
| high | T3_high | 890 | 463 | 427 | 52.02 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

## Notes

- `momentum_tertile` is computed within each direction's evaluated subset (T1_low/T2_mid/T3_high by base_momentum_score rank); `insufficient_range` means too few distinct momentum values were available to split into tertiles.
- Buy-type sample sizes are typically much smaller than avoid-type; treat buy-type cells conservatively even when not flagged `insufficient`.
- This report does not feed back into scoring, penalty weights, or candidate selection.