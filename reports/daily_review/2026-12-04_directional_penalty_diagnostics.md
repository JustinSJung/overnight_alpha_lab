# Directional Penalty Diagnostics - 2026-12-04

Cross-tabulates overextension_penalty and reversal_risk_penalty buckets against base_momentum_score tertiles, split by candidate direction. This report is diagnostic only: it does not change score weights, penalty formulas, or candidate selection.

Cells with fewer than 20 evaluated cases are flagged `insufficient` and should be read conservatively rather than acted on.

## Buy-Type (매수형)

- Evaluated cases (all penalty/momentum buckets): **3847**
- Overall success rate: **41.85%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1158 | 513 | 645 | 44.3 | ok |
| none | T2_mid | 1058 | 452 | 606 | 42.72 | ok |
| none | T3_high | 788 | 328 | 460 | 41.62 | ok |
| low | T1_low | 43 | 15 | 28 | 34.88 | ok |
| low | T2_mid | 117 | 46 | 71 | 39.32 | ok |
| low | T3_high | 192 | 78 | 114 | 40.62 | ok |
| medium | T1_low | 18 | 8 | 10 | 44.44 | insufficient |
| medium | T2_mid | 48 | 20 | 28 | 41.67 | ok |
| medium | T3_high | 154 | 60 | 94 | 38.96 | ok |
| high | T1_low | 5 | 2 | 3 | 40.0 | insufficient |
| high | T2_mid | 24 | 10 | 14 | 41.67 | ok |
| high | T3_high | 172 | 59 | 113 | 34.3 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1176 | 520 | 656 | 44.22 | ok |
| none | T2_mid | 1174 | 496 | 678 | 42.25 | ok |
| none | T3_high | 1142 | 455 | 687 | 39.84 | ok |
| low | T1_low | 33 | 13 | 20 | 39.39 | ok |
| low | T2_mid | 43 | 18 | 25 | 41.86 | ok |
| low | T3_high | 109 | 42 | 67 | 38.53 | ok |
| medium | T1_low | 14 | 4 | 10 | 28.57 | insufficient |
| medium | T2_mid | 25 | 11 | 14 | 44.0 | ok |
| medium | T3_high | 36 | 19 | 17 | 52.78 | ok |
| high | T1_low | 1 | 1 | 0 | 100.0 | insufficient |
| high | T2_mid | 5 | 3 | 2 | 60.0 | insufficient |
| high | T3_high | 19 | 9 | 10 | 47.37 | insufficient |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

## Avoid-Type (회피형)

- Evaluated cases (all penalty/momentum buckets): **27771**
- Overall success rate: **49.67%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 9227 | 4445 | 4782 | 48.17 | ok |
| none | T2_mid | 9026 | 4467 | 4559 | 49.49 | ok |
| none | T3_high | 7238 | 3679 | 3559 | 50.83 | ok |
| low | T1_low | 75 | 37 | 38 | 49.33 | ok |
| low | T2_mid | 78 | 40 | 38 | 51.28 | ok |
| low | T3_high | 175 | 94 | 81 | 53.71 | ok |
| medium | T1_low | 34 | 17 | 17 | 50.0 | ok |
| medium | T2_mid | 49 | 27 | 22 | 55.1 | ok |
| medium | T3_high | 204 | 103 | 101 | 50.49 | ok |
| high | T1_low | 24 | 14 | 10 | 58.33 | ok |
| high | T2_mid | 64 | 24 | 40 | 37.5 | ok |
| high | T3_high | 1388 | 734 | 654 | 52.88 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 7544 | 3661 | 3883 | 48.53 | ok |
| none | T2_mid | 7655 | 3852 | 3803 | 50.32 | ok |
| none | T3_high | 5407 | 2765 | 2642 | 51.14 | ok |
| low | T1_low | 1082 | 502 | 580 | 46.4 | ok |
| low | T2_mid | 624 | 287 | 337 | 45.99 | ok |
| low | T3_high | 1152 | 578 | 574 | 50.17 | ok |
| medium | T1_low | 585 | 279 | 306 | 47.69 | ok |
| medium | T2_mid | 720 | 326 | 394 | 45.28 | ok |
| medium | T3_high | 1530 | 784 | 746 | 51.24 | ok |
| high | T1_low | 149 | 71 | 78 | 47.65 | ok |
| high | T2_mid | 218 | 93 | 125 | 42.66 | ok |
| high | T3_high | 916 | 483 | 433 | 52.73 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

## Notes

- `momentum_tertile` is computed within each direction's evaluated subset (T1_low/T2_mid/T3_high by base_momentum_score rank); `insufficient_range` means too few distinct momentum values were available to split into tertiles.
- Buy-type sample sizes are typically much smaller than avoid-type; treat buy-type cells conservatively even when not flagged `insufficient`.
- This report does not feed back into scoring, penalty weights, or candidate selection.