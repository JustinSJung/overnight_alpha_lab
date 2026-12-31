# Directional Penalty Diagnostics - 2026-12-31

Cross-tabulates overextension_penalty and reversal_risk_penalty buckets against base_momentum_score tertiles, split by candidate direction. This report is diagnostic only: it does not change score weights, penalty formulas, or candidate selection.

Cells with fewer than 20 evaluated cases are flagged `insufficient` and should be read conservatively rather than acted on.

## Buy-Type (매수형)

- Evaluated cases (all penalty/momentum buckets): **6165**
- Overall success rate: **44.56%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1985 | 924 | 1061 | 46.55 | ok |
| none | T2_mid | 1754 | 795 | 959 | 45.32 | ok |
| none | T3_high | 1226 | 519 | 707 | 42.33 | ok |
| low | T1_low | 55 | 24 | 31 | 43.64 | ok |
| low | T2_mid | 186 | 79 | 107 | 42.47 | ok |
| low | T3_high | 273 | 113 | 160 | 41.39 | ok |
| medium | T1_low | 26 | 14 | 12 | 53.85 | ok |
| medium | T2_mid | 72 | 25 | 47 | 34.72 | ok |
| medium | T3_high | 237 | 107 | 130 | 45.15 | ok |
| high | T1_low | 4 | 2 | 2 | 50.0 | insufficient |
| high | T2_mid | 28 | 15 | 13 | 53.57 | ok |
| high | T3_high | 249 | 111 | 138 | 44.58 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 1999 | 930 | 1069 | 46.52 | ok |
| none | T2_mid | 1906 | 840 | 1066 | 44.07 | ok |
| none | T3_high | 1708 | 723 | 985 | 42.33 | ok |
| low | T1_low | 46 | 22 | 24 | 47.83 | ok |
| low | T2_mid | 91 | 48 | 43 | 52.75 | ok |
| low | T3_high | 172 | 72 | 100 | 41.86 | ok |
| medium | T1_low | 24 | 12 | 12 | 50.0 | ok |
| medium | T2_mid | 36 | 21 | 15 | 58.33 | ok |
| medium | T3_high | 75 | 42 | 33 | 56.0 | ok |
| high | T1_low | 1 | 0 | 1 | 0.0 | insufficient |
| high | T2_mid | 7 | 5 | 2 | 71.43 | insufficient |
| high | T3_high | 30 | 13 | 17 | 43.33 | ok |
| missing | missing | 70 | 19 | 51 | 27.14 | ok |

## Avoid-Type (회피형)

- Evaluated cases (all penalty/momentum buckets): **28512**
- Overall success rate: **49.0%**

### overextension_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 9688 | 4627 | 5061 | 47.76 | ok |
| none | T2_mid | 9365 | 4604 | 4761 | 49.16 | ok |
| none | T3_high | 7134 | 3537 | 3597 | 49.58 | ok |
| low | T1_low | 78 | 41 | 37 | 52.56 | ok |
| low | T2_mid | 62 | 35 | 27 | 56.45 | ok |
| low | T3_high | 185 | 101 | 84 | 54.59 | ok |
| medium | T1_low | 36 | 18 | 18 | 50.0 | ok |
| medium | T2_mid | 52 | 26 | 26 | 50.0 | ok |
| medium | T3_high | 225 | 116 | 109 | 51.56 | ok |
| high | T1_low | 37 | 16 | 21 | 43.24 | ok |
| high | T2_mid | 49 | 16 | 33 | 32.65 | ok |
| high | T3_high | 1412 | 723 | 689 | 51.2 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

### reversal_risk_penalty x base_momentum_score tertile

| penalty_bucket | momentum_tertile | evaluated_count | success_count | failure_count | success_rate | confidence_flag |
|---|---|---|---|---|---|---|
| none | T1_low | 7835 | 3778 | 4057 | 48.22 | ok |
| none | T2_mid | 8115 | 4052 | 4063 | 49.93 | ok |
| none | T3_high | 5124 | 2580 | 2544 | 50.35 | ok |
| low | T1_low | 1122 | 516 | 606 | 45.99 | ok |
| low | T2_mid | 625 | 299 | 326 | 47.84 | ok |
| low | T3_high | 1353 | 668 | 685 | 49.37 | ok |
| medium | T1_low | 703 | 325 | 378 | 46.23 | ok |
| medium | T2_mid | 609 | 263 | 346 | 43.19 | ok |
| medium | T3_high | 1644 | 802 | 842 | 48.78 | ok |
| high | T1_low | 179 | 83 | 96 | 46.37 | ok |
| high | T2_mid | 179 | 67 | 112 | 37.43 | ok |
| high | T3_high | 835 | 427 | 408 | 51.14 | ok |
| missing | missing | 189 | 112 | 77 | 59.26 | ok |

## Notes

- `momentum_tertile` is computed within each direction's evaluated subset (T1_low/T2_mid/T3_high by base_momentum_score rank); `insufficient_range` means too few distinct momentum values were available to split into tertiles.
- Buy-type sample sizes are typically much smaller than avoid-type; treat buy-type cells conservatively even when not flagged `insufficient`.
- This report does not feed back into scoring, penalty weights, or candidate selection.