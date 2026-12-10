# Directional Penalty Diagnostics - 2026-12-10

Cross-tabulates overextension_penalty and reversal_risk_penalty buckets against base_momentum_score tertiles, split by candidate direction. This report is diagnostic only: it does not change score weights, penalty formulas, or candidate selection.

Cells with fewer than 20 evaluated cases are flagged `insufficient` and should be read conservatively rather than acted on.

## Buy-Type (매수형)

- Evaluated cases (all penalty/momentum buckets): **4248**
- Overall success rate: **44.44%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1316 | 639 | 677 | 48.56 | ok |
| none | T2_mid | 1175 | 519 | 656 | 44.17 | ok |
| none | T3_high | 846 | 363 | 483 | 42.91 | ok |
| low | T1_low | 46 | 19 | 27 | 41.3 | ok |
| low | T2_mid | 125 | 52 | 73 | 41.6 | ok |
| low | T3_high | 218 | 97 | 121 | 44.5 | ok |
| medium | T1_low | 19 | 9 | 10 | 47.37 | insufficient |
| medium | T2_mid | 53 | 23 | 30 | 43.4 | ok |
| medium | T3_high | 172 | 68 | 104 | 39.53 | ok |
| high | T1_low | 5 | 2 | 3 | 40.0 | insufficient |
| high | T2_mid | 25 | 12 | 13 | 48.0 | ok |
| high | T3_high | 178 | 66 | 112 | 37.08 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1328 | 642 | 686 | 48.34 | ok |
| none | T2_mid | 1279 | 555 | 724 | 43.39 | ok |
| none | T3_high | 1222 | 506 | 716 | 41.41 | ok |
| low | T1_low | 40 | 19 | 21 | 47.5 | ok |
| low | T2_mid | 64 | 32 | 32 | 50.0 | ok |
| low | T3_high | 118 | 46 | 72 | 38.98 | ok |
| medium | T1_low | 17 | 8 | 9 | 47.06 | insufficient |
| medium | T2_mid | 29 | 14 | 15 | 48.28 | ok |
| medium | T3_high | 52 | 29 | 23 | 55.77 | ok |
| high | T1_low | 1 | 0 | 1 | 0.0 | insufficient |
| high | T2_mid | 6 | 5 | 1 | 83.33 | insufficient |
| high | T3_high | 22 | 13 | 9 | 59.09 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

## Avoid-Type (회피형)

- Evaluated cases (all penalty/momentum buckets): **28065**
- Overall success rate: **49.41%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 9337 | 4474 | 4863 | 47.92 | ok |
| none | T2_mid | 9154 | 4494 | 4660 | 49.09 | ok |
| none | T3_high | 7309 | 3711 | 3598 | 50.77 | ok |
| low | T1_low | 76 | 38 | 38 | 50.0 | ok |
| low | T2_mid | 75 | 40 | 35 | 53.33 | ok |
| low | T3_high | 177 | 98 | 79 | 55.37 | ok |
| medium | T1_low | 37 | 19 | 18 | 51.35 | ok |
| medium | T2_mid | 50 | 28 | 22 | 56.0 | ok |
| medium | T3_high | 211 | 105 | 106 | 49.76 | ok |
| high | T1_low | 24 | 14 | 10 | 58.33 | ok |
| high | T2_mid | 65 | 25 | 40 | 38.46 | ok |
| high | T3_high | 1361 | 710 | 651 | 52.17 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 7637 | 3686 | 3951 | 48.27 | ok |
| none | T2_mid | 7766 | 3873 | 3893 | 49.87 | ok |
| none | T3_high | 5407 | 2770 | 2637 | 51.23 | ok |
| low | T1_low | 1106 | 514 | 592 | 46.47 | ok |
| low | T2_mid | 635 | 299 | 336 | 47.09 | ok |
| low | T3_high | 1220 | 612 | 608 | 50.16 | ok |
| medium | T1_low | 578 | 272 | 306 | 47.06 | ok |
| medium | T2_mid | 737 | 330 | 407 | 44.78 | ok |
| medium | T3_high | 1554 | 782 | 772 | 50.32 | ok |
| high | T1_low | 153 | 73 | 80 | 47.71 | ok |
| high | T2_mid | 206 | 85 | 121 | 41.26 | ok |
| high | T3_high | 877 | 460 | 417 | 52.45 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

## Notes

- `momentum_tertile` is computed within each direction's evaluated subset (T1_low/T2_mid/T3_high by base_momentum_score rank); `insufficient_range` means too few distinct momentum values were available to split into tertiles.
- Buy-type sample sizes are typically much smaller than avoid-type; treat buy-type cells conservatively even when not flagged `insufficient`.
- This report does not feed back into scoring, penalty weights, or candidate selection.