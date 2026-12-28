# Directional Penalty Diagnostics - 2026-12-28

Cross-tabulates overextension_penalty and reversal_risk_penalty buckets against base_momentum_score tertiles, split by candidate direction. This report is diagnostic only: it does not change score weights, penalty formulas, or candidate selection.

Cells with fewer than 20 evaluated cases are flagged `insufficient` and should be read conservatively rather than acted on.

## Buy-Type (매수형)

- Evaluated cases (all penalty/momentum buckets): **5602**
- Overall success rate: **44.23%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1819 | 857 | 962 | 47.11 | ok |
| none | T2_mid | 1550 | 690 | 860 | 44.52 | ok |
| none | T3_high | 1086 | 462 | 624 | 42.54 | ok |
| low | T1_low | 59 | 24 | 35 | 40.68 | ok |
| low | T2_mid | 173 | 70 | 103 | 40.46 | ok |
| low | T3_high | 265 | 108 | 157 | 40.75 | ok |
| medium | T1_low | 24 | 12 | 12 | 50.0 | ok |
| medium | T2_mid | 73 | 26 | 47 | 35.62 | ok |
| medium | T3_high | 222 | 98 | 124 | 44.14 | ok |
| high | T1_low | 5 | 2 | 3 | 40.0 | insufficient |
| high | T2_mid | 28 | 13 | 15 | 46.43 | ok |
| high | T3_high | 228 | 97 | 131 | 42.54 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1839 | 861 | 978 | 46.82 | ok |
| none | T2_mid | 1695 | 729 | 966 | 43.01 | ok |
| none | T3_high | 1546 | 647 | 899 | 41.85 | ok |
| low | T1_low | 45 | 22 | 23 | 48.89 | ok |
| low | T2_mid | 88 | 47 | 41 | 53.41 | ok |
| low | T3_high | 159 | 67 | 92 | 42.14 | ok |
| medium | T1_low | 21 | 11 | 10 | 52.38 | ok |
| medium | T2_mid | 36 | 19 | 17 | 52.78 | ok |
| medium | T3_high | 68 | 38 | 30 | 55.88 | ok |
| high | T1_low | 2 | 1 | 1 | 50.0 | insufficient |
| high | T2_mid | 5 | 4 | 1 | 80.0 | insufficient |
| high | T3_high | 28 | 13 | 15 | 46.43 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

## Avoid-Type (회피형)

- Evaluated cases (all penalty/momentum buckets): **30425**
- Overall success rate: **49.82%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 10353 | 4985 | 5368 | 48.15 | ok |
| none | T2_mid | 10052 | 4988 | 5064 | 49.62 | ok |
| none | T3_high | 7595 | 3900 | 3695 | 51.35 | ok |
| low | T1_low | 83 | 42 | 41 | 50.6 | ok |
| low | T2_mid | 80 | 45 | 35 | 56.25 | ok |
| low | T3_high | 198 | 109 | 89 | 55.05 | ok |
| medium | T1_low | 39 | 20 | 19 | 51.28 | ok |
| medium | T2_mid | 51 | 27 | 24 | 52.94 | ok |
| medium | T3_high | 228 | 118 | 110 | 51.75 | ok |
| high | T1_low | 34 | 18 | 16 | 52.94 | ok |
| high | T2_mid | 54 | 17 | 37 | 31.48 | ok |
| high | T3_high | 1469 | 777 | 692 | 52.89 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 8432 | 4082 | 4350 | 48.41 | ok |
| none | T2_mid | 8661 | 4362 | 4299 | 50.36 | ok |
| none | T3_high | 5525 | 2860 | 2665 | 51.76 | ok |
| low | T1_low | 1193 | 557 | 636 | 46.69 | ok |
| low | T2_mid | 664 | 326 | 338 | 49.1 | ok |
| low | T3_high | 1368 | 709 | 659 | 51.83 | ok |
| medium | T1_low | 705 | 338 | 367 | 47.94 | ok |
| medium | T2_mid | 720 | 314 | 406 | 43.61 | ok |
| medium | T3_high | 1680 | 858 | 822 | 51.07 | ok |
| high | T1_low | 179 | 88 | 91 | 49.16 | ok |
| high | T2_mid | 192 | 75 | 117 | 39.06 | ok |
| high | T3_high | 917 | 477 | 440 | 52.02 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

## Notes

- `momentum_tertile` is computed within each direction's evaluated subset (T1_low/T2_mid/T3_high by base_momentum_score rank); `insufficient_range` means too few distinct momentum values were available to split into tertiles.
- Buy-type sample sizes are typically much smaller than avoid-type; treat buy-type cells conservatively even when not flagged `insufficient`.
- This report does not feed back into scoring, penalty weights, or candidate selection.