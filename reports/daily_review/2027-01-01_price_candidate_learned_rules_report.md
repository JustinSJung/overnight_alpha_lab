# Price Candidate Learned Rules Report - 2027-01-01

This report learns diagnostic groups from deduped KIS price-candidate evaluations. It does not change score weights or place trades.

## Summary

- Source CSV: `data/processed/price_candidate_learned_rules_20270101.csv`
- Baseline evaluated count: **35657**
- Baseline success rate: **48.37%**
- Total rule rows: **44**
- Boost rules: **0**
- Penalize rules: **7**
- Watch rules: **0**
- Suspicious rules: **0**

Conservative activation uses at least 50 evaluated rows and +/-3 percentage points lift versus baseline.
Suspicious rules are diagnostic only and are not applied to scoring.

## Learned Rule Table

| rule_group | rule_value | evaluated_count | success_count | failure_count | success_rate | baseline_success_rate | lift_vs_baseline | confidence_level | recommended_action | suspicious_flag | suspicious_reason | date_coverage_count |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| final_price_signal_score_v2 | score_40_50 | 347 | 157 | 190 | 45.24 | 48.37 | -3.13 | high | penalize | False |  | 9 |
| final_price_signal_score_v2 | score_50_plus | 6159 | 2777 | 3382 | 45.09 | 48.37 | -3.28 | high | penalize | False |  | 72 |
| candidate_rank | top_10 | 654 | 291 | 363 | 44.5 | 48.37 | -3.87 | high | penalize | False |  | 71 |
| candidate_rank | rank_51_100 | 1267 | 550 | 717 | 43.41 | 48.37 | -4.96 | high | penalize | False |  | 41 |
| volume_confirmation_score | none | 6113 | 2650 | 3463 | 43.35 | 48.37 | -5.02 | high | penalize | False |  | 72 |
| liquidity_score | none | 752 | 44 | 708 | 5.85 | 48.37 | -42.52 | high | penalize | False |  | 72 |
| news_risk_penalty | medium | 196 | 83 | 113 | 42.35 | 48.37 | -6.02 | medium | penalize | False |  | 64 |
| overextension_penalty | high | 1839 | 929 | 910 | 50.52 | 48.37 | 2.15 | high | neutral | False |  | 72 |
| volume_confirmation_score | negative | 23115 | 11539 | 11576 | 49.92 | 48.37 | 1.55 | high | neutral | False |  | 72 |
| liquidity_score | basic | 26391 | 13106 | 13285 | 49.66 | 48.37 | 1.29 | high | neutral | False |  | 72 |
| final_price_signal_score_v2 | score_30_40 | 19028 | 9446 | 9582 | 49.64 | 48.37 | 1.27 | high | neutral | False |  | 72 |
| candidate_rank | rank_11_20 | 601 | 296 | 305 | 49.25 | 48.37 | 0.88 | high | neutral | False |  | 69 |
| reversal_risk_penalty | high | 1299 | 637 | 662 | 49.04 | 48.37 | 0.67 | high | neutral | False |  | 72 |
| candidate_rank | rank_101_plus | 31490 | 15350 | 16140 | 48.75 | 48.37 | 0.38 | high | neutral | False |  | 72 |
| news_risk_penalty | high | 411 | 200 | 211 | 48.66 | 48.37 | 0.29 | high | neutral | False |  | 67 |
| selected_pick | broad_pool | 34402 | 16662 | 17740 | 48.43 | 48.37 | 0.06 | high | neutral | False |  | 77 |
| attention_noise_penalty | none | 33965 | 16443 | 17522 | 48.41 | 48.37 | 0.04 | high | neutral | False |  | 72 |
| reversal_risk_penalty | none | 27351 | 13240 | 14111 | 48.41 | 48.37 | 0.04 | high | neutral | False |  | 72 |
| news_risk_penalty | none | 34791 | 16835 | 17956 | 48.39 | 48.37 | 0.02 | high | neutral | False |  | 72 |
| score_version | v2_conservative_ranker | 35398 | 17118 | 18280 | 48.36 | 48.37 | -0.01 | high | neutral | False |  | 72 |
| overextension_penalty | none | 32034 | 15478 | 16556 | 48.32 | 48.37 | -0.05 | high | neutral | False |  | 72 |
| final_price_signal_score_v2 | score_20_30 | 8967 | 4319 | 4648 | 48.17 | 48.37 | -0.2 | high | neutral | False |  | 72 |
| reversal_risk_penalty | low | 3509 | 1687 | 1822 | 48.08 | 48.37 | -0.29 | high | neutral | False |  | 72 |
| liquidity_score | confirmed | 8255 | 3968 | 4287 | 48.07 | 48.37 | -0.3 | high | neutral | False |  | 72 |
| volume_confirmation_score | moderate | 4192 | 2013 | 2179 | 48.02 | 48.37 | -0.35 | high | neutral | False |  | 72 |
| reversal_risk_penalty | medium | 3239 | 1554 | 1685 | 47.98 | 48.37 | -0.39 | high | neutral | False |  | 72 |
| attention_noise_penalty | high | 1212 | 572 | 640 | 47.19 | 48.37 | -1.18 | high | neutral | False |  | 67 |
| overextension_penalty | medium | 655 | 308 | 347 | 47.02 | 48.37 | -1.35 | high | neutral | False |  | 69 |
| selected_pick | selected | 1255 | 587 | 668 | 46.77 | 48.37 | -1.6 | high | neutral | False |  | 71 |
| final_price_signal_score_v2 | score_lt_20 | 897 | 419 | 478 | 46.71 | 48.37 | -1.66 | high | neutral | False |  | 72 |
| overextension_penalty | low | 870 | 403 | 467 | 46.32 | 48.37 | -2.05 | high | neutral | False |  | 72 |
| volume_confirmation_score | high | 1978 | 916 | 1062 | 46.31 | 48.37 | -2.06 | high | neutral | False |  | 70 |
| candidate_rank | rank_21_50 | 1386 | 631 | 755 | 45.53 | 48.37 | -2.84 | high | neutral | False |  | 63 |
| attention_noise_penalty | medium | 65 | 31 | 34 | 47.69 | 48.37 | -0.68 | low | neutral | False |  | 36 |
| score_version | legacy_or_unknown | 259 | 131 | 128 | 50.58 | 48.37 | 2.21 | medium | neutral | False |  | 5 |
| candidate_rank | missing | 259 | 131 | 128 | 50.58 | 48.37 | 2.21 | medium | neutral | False |  | 5 |
| final_price_signal_score_v2 | missing | 259 | 131 | 128 | 50.58 | 48.37 | 2.21 | medium | neutral | False |  | 5 |
| overextension_penalty | missing | 259 | 131 | 128 | 50.58 | 48.37 | 2.21 | medium | neutral | False |  | 5 |
| reversal_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.37 | 2.21 | medium | neutral | False |  | 5 |
| news_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.37 | 2.21 | medium | neutral | False |  | 5 |
| attention_noise_penalty | missing | 259 | 131 | 128 | 50.58 | 48.37 | 2.21 | medium | neutral | False |  | 5 |
| volume_confirmation_score | missing | 259 | 131 | 128 | 50.58 | 48.37 | 2.21 | medium | neutral | False |  | 5 |
| liquidity_score | missing | 259 | 131 | 128 | 50.58 | 48.37 | 2.21 | medium | neutral | False |  | 5 |
| attention_noise_penalty | low | 156 | 72 | 84 | 46.15 | 48.37 | -2.22 | medium | neutral | False |  | 57 |