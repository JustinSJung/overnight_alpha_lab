# Directional Penalty Diagnostics - 2026-12-29

Cross-tabulates overextension_penalty and reversal_risk_penalty buckets against base_momentum_score tertiles, split by candidate direction. This report is diagnostic only: it does not change score weights, penalty formulas, or candidate selection.

Cells with fewer than 20 evaluated cases are flagged `insufficient` and should be read conservatively rather than acted on.

## Buy-Type (매수형)

- Evaluated cases (all penalty/momentum buckets): **5787**
- Overall success rate: **43.58%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1836 | 855 | 981 | 46.57 | ok |
| none | T2_mid | 1620 | 719 | 901 | 44.38 | ok |
| none | T3_high | 1172 | 473 | 699 | 40.36 | ok |
| low | T1_low | 57 | 24 | 33 | 42.11 | ok |
| low | T2_mid | 176 | 71 | 105 | 40.34 | ok |
| low | T3_high | 264 | 106 | 158 | 40.15 | ok |
| medium | T1_low | 25 | 12 | 13 | 48.0 | ok |
| medium | T2_mid | 72 | 25 | 47 | 34.72 | ok |
| medium | T3_high | 229 | 102 | 127 | 44.54 | ok |
| high | T1_low | 5 | 2 | 3 | 40.0 | insufficient |
| high | T2_mid | 26 | 12 | 14 | 46.15 | ok |
| high | T3_high | 235 | 102 | 133 | 43.4 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1856 | 859 | 997 | 46.28 | ok |
| none | T2_mid | 1765 | 756 | 1009 | 42.83 | ok |
| none | T3_high | 1636 | 664 | 972 | 40.59 | ok |
| low | T1_low | 44 | 22 | 22 | 50.0 | ok |
| low | T2_mid | 88 | 47 | 41 | 53.41 | ok |
| low | T3_high | 164 | 68 | 96 | 41.46 | ok |
| medium | T1_low | 21 | 11 | 10 | 52.38 | ok |
| medium | T2_mid | 34 | 19 | 15 | 55.88 | ok |
| medium | T3_high | 72 | 38 | 34 | 52.78 | ok |
| high | T1_low | 2 | 1 | 1 | 50.0 | insufficient |
| high | T2_mid | 7 | 5 | 2 | 71.43 | insufficient |
| high | T3_high | 28 | 13 | 15 | 46.43 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

## Avoid-Type (회피형)

- Evaluated cases (all penalty/momentum buckets): **28624**
- Overall success rate: **49.86%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 9698 | 4684 | 5014 | 48.3 | ok |
| none | T2_mid | 9368 | 4619 | 4749 | 49.31 | ok |
| none | T3_high | 7211 | 3717 | 3494 | 51.55 | ok |
| low | T1_low | 77 | 39 | 38 | 50.65 | ok |
| low | T2_mid | 77 | 44 | 33 | 57.14 | ok |
| low | T3_high | 193 | 107 | 86 | 55.44 | ok |
| medium | T1_low | 37 | 20 | 17 | 54.05 | ok |
| medium | T2_mid | 47 | 24 | 23 | 51.06 | ok |
| medium | T3_high | 221 | 113 | 108 | 51.13 | ok |
| high | T1_low | 32 | 16 | 16 | 50.0 | ok |
| high | T2_mid | 49 | 16 | 33 | 32.65 | ok |
| high | T3_high | 1425 | 760 | 665 | 53.33 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 7890 | 3816 | 4074 | 48.37 | ok |
| none | T2_mid | 8104 | 4055 | 4049 | 50.04 | ok |
| none | T3_high | 5238 | 2729 | 2509 | 52.1 | ok |
| low | T1_low | 1109 | 529 | 580 | 47.7 | ok |
| low | T2_mid | 623 | 301 | 322 | 48.31 | ok |
| low | T3_high | 1317 | 677 | 640 | 51.4 | ok |
| medium | T1_low | 685 | 334 | 351 | 48.76 | ok |
| medium | T2_mid | 640 | 280 | 360 | 43.75 | ok |
| medium | T3_high | 1629 | 836 | 793 | 51.32 | ok |
| high | T1_low | 160 | 80 | 80 | 50.0 | ok |
| high | T2_mid | 174 | 67 | 107 | 38.51 | ok |
| high | T3_high | 866 | 455 | 411 | 52.54 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

## Notes

- `momentum_tertile` is computed within each direction's evaluated subset (T1_low/T2_mid/T3_high by base_momentum_score rank); `insufficient_range` means too few distinct momentum values were available to split into tertiles.
- Buy-type sample sizes are typically much smaller than avoid-type; treat buy-type cells conservatively even when not flagged `insufficient`.
- This report does not feed back into scoring, penalty weights, or candidate selection.