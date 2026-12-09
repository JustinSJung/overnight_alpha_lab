# Directional Penalty Diagnostics - 2026-12-09

Cross-tabulates overextension_penalty and reversal_risk_penalty buckets against base_momentum_score tertiles, split by candidate direction. This report is diagnostic only: it does not change score weights, penalty formulas, or candidate selection.

Cells with fewer than 20 evaluated cases are flagged `insufficient` and should be read conservatively rather than acted on.

## Buy-Type (매수형)

- Evaluated cases (all penalty/momentum buckets): **4115**
- Overall success rate: **44.2%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1283 | 630 | 653 | 49.1 | ok |
| none | T2_mid | 1170 | 514 | 656 | 43.93 | ok |
| none | T3_high | 801 | 340 | 461 | 42.45 | ok |
| low | T1_low | 44 | 17 | 27 | 38.64 | ok |
| low | T2_mid | 122 | 50 | 72 | 40.98 | ok |
| low | T3_high | 201 | 84 | 117 | 41.79 | ok |
| medium | T1_low | 18 | 9 | 9 | 50.0 | insufficient |
| medium | T2_mid | 50 | 22 | 28 | 44.0 | ok |
| medium | T3_high | 160 | 61 | 99 | 38.12 | ok |
| high | T1_low | 5 | 2 | 3 | 40.0 | insufficient |
| high | T2_mid | 24 | 11 | 13 | 45.83 | ok |
| high | T3_high | 167 | 60 | 107 | 35.93 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1293 | 630 | 663 | 48.72 | ok |
| none | T2_mid | 1272 | 548 | 724 | 43.08 | ok |
| none | T3_high | 1149 | 463 | 686 | 40.3 | ok |
| low | T1_low | 36 | 18 | 18 | 50.0 | ok |
| low | T2_mid | 62 | 32 | 30 | 51.61 | ok |
| low | T3_high | 116 | 45 | 71 | 38.79 | ok |
| medium | T1_low | 19 | 9 | 10 | 47.37 | insufficient |
| medium | T2_mid | 27 | 13 | 14 | 48.15 | ok |
| medium | T3_high | 44 | 26 | 18 | 59.09 | ok |
| high | T1_low | 2 | 1 | 1 | 50.0 | insufficient |
| high | T2_mid | 5 | 4 | 1 | 80.0 | insufficient |
| high | T3_high | 20 | 11 | 9 | 55.0 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

## Avoid-Type (회피형)

- Evaluated cases (all penalty/momentum buckets): **27873**
- Overall success rate: **49.6%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 9312 | 4463 | 4849 | 47.93 | ok |
| none | T2_mid | 9073 | 4470 | 4603 | 49.27 | ok |
| none | T3_high | 7261 | 3712 | 3549 | 51.12 | ok |
| low | T1_low | 75 | 37 | 38 | 49.33 | ok |
| low | T2_mid | 74 | 40 | 34 | 54.05 | ok |
| low | T3_high | 175 | 97 | 78 | 55.43 | ok |
| medium | T1_low | 35 | 18 | 17 | 51.43 | ok |
| medium | T2_mid | 49 | 27 | 22 | 55.1 | ok |
| medium | T3_high | 212 | 107 | 105 | 50.47 | ok |
| high | T1_low | 24 | 14 | 10 | 58.33 | ok |
| high | T2_mid | 62 | 24 | 38 | 38.71 | ok |
| high | T3_high | 1332 | 705 | 627 | 52.93 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 7645 | 3691 | 3954 | 48.28 | ok |
| none | T2_mid | 7736 | 3870 | 3866 | 50.03 | ok |
| none | T3_high | 5408 | 2794 | 2614 | 51.66 | ok |
| low | T1_low | 1085 | 502 | 583 | 46.27 | ok |
| low | T2_mid | 615 | 281 | 334 | 45.69 | ok |
| low | T3_high | 1182 | 597 | 585 | 50.51 | ok |
| medium | T1_low | 576 | 273 | 303 | 47.4 | ok |
| medium | T2_mid | 715 | 319 | 396 | 44.62 | ok |
| medium | T3_high | 1511 | 769 | 742 | 50.89 | ok |
| high | T1_low | 140 | 66 | 74 | 47.14 | ok |
| high | T2_mid | 192 | 91 | 101 | 47.4 | ok |
| high | T3_high | 879 | 461 | 418 | 52.45 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

## Notes

- `momentum_tertile` is computed within each direction's evaluated subset (T1_low/T2_mid/T3_high by base_momentum_score rank); `insufficient_range` means too few distinct momentum values were available to split into tertiles.
- Buy-type sample sizes are typically much smaller than avoid-type; treat buy-type cells conservatively even when not flagged `insufficient`.
- This report does not feed back into scoring, penalty weights, or candidate selection.