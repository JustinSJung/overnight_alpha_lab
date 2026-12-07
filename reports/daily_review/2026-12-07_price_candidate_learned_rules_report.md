# Price Candidate Learned Rules Report - 2026-12-07

This report learns diagnostic groups from deduped KIS price-candidate evaluations. It does not change score weights or place trades.

## Summary

- Source CSV: `data/processed/price_candidate_learned_rules_20261207.csv`
- Baseline evaluated count: **31324**
- Baseline success rate: **48.77%**
- Total rule rows: **44**
- Boost rules: **1**
- Penalize rules: **10**
- Watch rules: **1**
- Suspicious rules: **0**

Conservative activation uses at least 50 evaluated rows and +/-3 percentage points lift versus baseline.
Suspicious rules are diagnostic only and are not applied to scoring.

## Learned Rule Table

| rule_group | rule_value | evaluated_count | success_count | failure_count | success_rate | baseline_success_rate | lift_vs_baseline | confidence_level | recommended_action | suspicious_flag | suspicious_reason | date_coverage_count |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| attention_noise_penalty | low | 131 | 70 | 61 | 53.44 | 48.77 | 4.67 | medium | boost | False |  | 50 |
| candidate_rank | rank_21_50 | 1183 | 534 | 649 | 45.14 | 48.77 | -3.63 | high | penalize | False |  | 61 |
| news_risk_penalty | high | 411 | 185 | 226 | 45.01 | 48.77 | -3.76 | high | penalize | False |  | 70 |
| selected_pick | selected | 1297 | 576 | 721 | 44.41 | 48.77 | -4.36 | high | penalize | False |  | 73 |
| volume_confirmation_score | high | 1404 | 620 | 784 | 44.16 | 48.77 | -4.61 | high | penalize | False |  | 71 |
| volume_confirmation_score | none | 5276 | 2261 | 3015 | 42.85 | 48.77 | -5.92 | high | penalize | False |  | 73 |
| final_price_signal_score_v2 | score_50_plus | 3748 | 1600 | 2148 | 42.69 | 48.77 | -6.08 | high | penalize | False |  | 73 |
| candidate_rank | top_10 | 678 | 286 | 392 | 42.18 | 48.77 | -6.59 | high | penalize | False |  | 73 |
| candidate_rank | rank_51_100 | 681 | 271 | 410 | 39.79 | 48.77 | -8.98 | high | penalize | False |  | 32 |
| liquidity_score | none | 737 | 50 | 687 | 6.78 | 48.77 | -41.99 | high | penalize | False |  | 73 |
| news_risk_penalty | medium | 183 | 75 | 108 | 40.98 | 48.77 | -7.79 | medium | penalize | False |  | 62 |
| overextension_penalty | high | 1608 | 816 | 792 | 50.75 | 48.77 | 1.98 | high | neutral | False |  | 73 |
| volume_confirmation_score | negative | 21123 | 10717 | 10406 | 50.74 | 48.77 | 1.97 | high | neutral | False |  | 73 |
| reversal_risk_penalty | high | 1244 | 628 | 616 | 50.48 | 48.77 | 1.71 | high | neutral | False |  | 73 |
| liquidity_score | basic | 23931 | 12056 | 11875 | 50.38 | 48.77 | 1.61 | high | neutral | False |  | 73 |
| final_price_signal_score_v2 | score_30_40 | 17393 | 8760 | 8633 | 50.37 | 48.77 | 1.6 | high | neutral | False |  | 73 |
| candidate_rank | rank_101_plus | 27904 | 13765 | 14139 | 49.33 | 48.77 | 0.56 | high | neutral | False |  | 73 |
| selected_pick | broad_pool | 30027 | 14701 | 15326 | 48.96 | 48.77 | 0.19 | high | neutral | False |  | 78 |
| reversal_risk_penalty | medium | 2885 | 1410 | 1475 | 48.87 | 48.77 | 0.1 | high | neutral | False |  | 73 |
| news_risk_penalty | none | 30471 | 14886 | 15585 | 48.85 | 48.77 | 0.08 | high | neutral | False |  | 73 |
| reversal_risk_penalty | none | 23881 | 11667 | 12214 | 48.85 | 48.77 | 0.08 | high | neutral | False |  | 73 |
| attention_noise_penalty | none | 29757 | 14513 | 15244 | 48.77 | 48.77 | 0.0 | high | neutral | False |  | 73 |
| score_version | v2_conservative_ranker | 31065 | 15146 | 15919 | 48.76 | 48.77 | -0.01 | high | neutral | False |  | 73 |
| overextension_penalty | none | 28282 | 13787 | 14495 | 48.75 | 48.77 | -0.02 | high | neutral | False |  | 73 |
| final_price_signal_score_v2 | score_20_30 | 8745 | 4224 | 4521 | 48.3 | 48.77 | -0.47 | high | neutral | False |  | 73 |
| final_price_signal_score_v2 | score_lt_20 | 885 | 422 | 463 | 47.68 | 48.77 | -1.09 | high | neutral | False |  | 73 |
| attention_noise_penalty | high | 1129 | 537 | 592 | 47.56 | 48.77 | -1.21 | high | neutral | False |  | 65 |
| liquidity_score | confirmed | 6397 | 3040 | 3357 | 47.52 | 48.77 | -1.25 | high | neutral | False |  | 73 |
| volume_confirmation_score | moderate | 3262 | 1548 | 1714 | 47.46 | 48.77 | -1.31 | high | neutral | False |  | 73 |
| reversal_risk_penalty | low | 3055 | 1441 | 1614 | 47.17 | 48.77 | -1.6 | high | neutral | False |  | 73 |
| candidate_rank | rank_11_20 | 619 | 290 | 329 | 46.85 | 48.77 | -1.92 | high | neutral | False |  | 71 |
| overextension_penalty | low | 664 | 307 | 357 | 46.23 | 48.77 | -2.54 | high | neutral | False |  | 73 |
| overextension_penalty | medium | 511 | 236 | 275 | 46.18 | 48.77 | -2.59 | high | neutral | False |  | 71 |
| score_version | legacy_or_unknown | 259 | 131 | 128 | 50.58 | 48.77 | 1.81 | medium | neutral | False |  | 5 |
| candidate_rank | missing | 259 | 131 | 128 | 50.58 | 48.77 | 1.81 | medium | neutral | False |  | 5 |
| final_price_signal_score_v2 | missing | 259 | 131 | 128 | 50.58 | 48.77 | 1.81 | medium | neutral | False |  | 5 |
| overextension_penalty | missing | 259 | 131 | 128 | 50.58 | 48.77 | 1.81 | medium | neutral | False |  | 5 |
| reversal_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.77 | 1.81 | medium | neutral | False |  | 5 |
| news_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.77 | 1.81 | medium | neutral | False |  | 5 |
| attention_noise_penalty | missing | 259 | 131 | 128 | 50.58 | 48.77 | 1.81 | medium | neutral | False |  | 5 |
| volume_confirmation_score | missing | 259 | 131 | 128 | 50.58 | 48.77 | 1.81 | medium | neutral | False |  | 5 |
| liquidity_score | missing | 259 | 131 | 128 | 50.58 | 48.77 | 1.81 | medium | neutral | False |  | 5 |
| final_price_signal_score_v2 | score_40_50 | 294 | 140 | 154 | 47.62 | 48.77 | -1.15 | medium | neutral | False |  | 7 |
| attention_noise_penalty | medium | 48 | 26 | 22 | 54.17 | 48.77 | 5.4 | insufficient | watch | False |  | 28 |