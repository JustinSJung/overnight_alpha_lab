# Price Candidate Learned Rules Report - 2026-12-17

This report learns diagnostic groups from deduped KIS price-candidate evaluations. It does not change score weights or place trades.

## Summary

- Source CSV: `data/processed/price_candidate_learned_rules_20261217.csv`
- Baseline evaluated count: **33783**
- Baseline success rate: **48.96%**
- Total rule rows: **44**
- Boost rules: **1**
- Penalize rules: **10**
- Watch rules: **0**
- Suspicious rules: **0**

Conservative activation uses at least 50 evaluated rows and +/-3 percentage points lift versus baseline.
Suspicious rules are diagnostic only and are not applied to scoring.

## Learned Rule Table

| rule_group | rule_value | evaluated_count | success_count | failure_count | success_rate | baseline_success_rate | lift_vs_baseline | confidence_level | recommended_action | suspicious_flag | suspicious_reason | date_coverage_count |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| attention_noise_penalty | medium | 57 | 30 | 27 | 52.63 | 48.96 | 3.67 | low | boost | False |  | 32 |
| selected_pick | selected | 1325 | 607 | 718 | 45.81 | 48.96 | -3.15 | high | penalize | False |  | 74 |
| volume_confirmation_score | high | 1702 | 775 | 927 | 45.53 | 48.96 | -3.43 | high | penalize | False |  | 72 |
| final_price_signal_score_v2 | score_40_50 | 328 | 149 | 179 | 45.43 | 48.96 | -3.53 | high | penalize | False |  | 8 |
| candidate_rank | rank_21_50 | 1237 | 561 | 676 | 45.35 | 48.96 | -3.61 | high | penalize | False |  | 63 |
| candidate_rank | top_10 | 691 | 310 | 381 | 44.86 | 48.96 | -4.1 | high | penalize | False |  | 74 |
| final_price_signal_score_v2 | score_50_plus | 4892 | 2155 | 2737 | 44.05 | 48.96 | -4.91 | high | penalize | False |  | 75 |
| volume_confirmation_score | none | 5683 | 2462 | 3221 | 43.32 | 48.96 | -5.64 | high | penalize | False |  | 75 |
| candidate_rank | rank_51_100 | 955 | 400 | 555 | 41.88 | 48.96 | -7.08 | high | penalize | False |  | 35 |
| liquidity_score | none | 737 | 46 | 691 | 6.24 | 48.96 | -42.72 | high | penalize | False |  | 75 |
| news_risk_penalty | medium | 190 | 78 | 112 | 41.05 | 48.96 | -7.91 | medium | penalize | False |  | 64 |
| volume_confirmation_score | negative | 22314 | 11345 | 10969 | 50.84 | 48.96 | 1.88 | high | neutral | False |  | 75 |
| overextension_penalty | high | 1713 | 870 | 843 | 50.79 | 48.96 | 1.83 | high | neutral | False |  | 75 |
| reversal_risk_penalty | high | 1292 | 656 | 636 | 50.77 | 48.96 | 1.81 | high | neutral | False |  | 75 |
| final_price_signal_score_v2 | score_30_40 | 18386 | 9303 | 9083 | 50.6 | 48.96 | 1.64 | high | neutral | False |  | 75 |
| liquidity_score | basic | 25348 | 12798 | 12550 | 50.49 | 48.96 | 1.53 | high | neutral | False |  | 75 |
| candidate_rank | rank_101_plus | 30007 | 14842 | 15165 | 49.46 | 48.96 | 0.5 | high | neutral | False |  | 75 |
| selected_pick | broad_pool | 32458 | 15934 | 16524 | 49.09 | 48.96 | 0.13 | high | neutral | False |  | 80 |
| news_risk_penalty | none | 32920 | 16131 | 16789 | 49.0 | 48.96 | 0.04 | high | neutral | False |  | 75 |
| attention_noise_penalty | none | 32117 | 15737 | 16380 | 49.0 | 48.96 | 0.04 | high | neutral | False |  | 75 |
| reversal_risk_penalty | none | 25720 | 12596 | 13124 | 48.97 | 48.96 | 0.01 | high | neutral | False |  | 75 |
| score_version | v2_conservative_ranker | 33524 | 16410 | 17114 | 48.95 | 48.96 | -0.01 | high | neutral | False |  | 75 |
| overextension_penalty | none | 30419 | 14890 | 15529 | 48.95 | 48.96 | -0.01 | high | neutral | False |  | 75 |
| reversal_risk_penalty | medium | 3098 | 1508 | 1590 | 48.68 | 48.96 | -0.28 | high | neutral | False |  | 75 |
| final_price_signal_score_v2 | score_20_30 | 9016 | 4381 | 4635 | 48.59 | 48.96 | -0.37 | high | neutral | False |  | 75 |
| news_risk_penalty | high | 414 | 201 | 213 | 48.55 | 48.96 | -0.41 | high | neutral | False |  | 70 |
| reversal_risk_penalty | low | 3414 | 1650 | 1764 | 48.33 | 48.96 | -0.63 | high | neutral | False |  | 75 |
| liquidity_score | confirmed | 7439 | 3566 | 3873 | 47.94 | 48.96 | -1.02 | high | neutral | False |  | 75 |
| volume_confirmation_score | moderate | 3825 | 1828 | 1997 | 47.79 | 48.96 | -1.17 | high | neutral | False |  | 75 |
| attention_noise_penalty | high | 1212 | 576 | 636 | 47.52 | 48.96 | -1.44 | high | neutral | False |  | 69 |
| overextension_penalty | medium | 602 | 284 | 318 | 47.18 | 48.96 | -1.78 | high | neutral | False |  | 73 |
| candidate_rank | rank_11_20 | 634 | 297 | 337 | 46.85 | 48.96 | -2.11 | high | neutral | False |  | 72 |
| final_price_signal_score_v2 | score_lt_20 | 902 | 422 | 480 | 46.78 | 48.96 | -2.18 | high | neutral | False |  | 75 |
| overextension_penalty | low | 790 | 366 | 424 | 46.33 | 48.96 | -2.63 | high | neutral | False |  | 75 |
| score_version | legacy_or_unknown | 259 | 131 | 128 | 50.58 | 48.96 | 1.62 | medium | neutral | False |  | 5 |
| candidate_rank | missing | 259 | 131 | 128 | 50.58 | 48.96 | 1.62 | medium | neutral | False |  | 5 |
| final_price_signal_score_v2 | missing | 259 | 131 | 128 | 50.58 | 48.96 | 1.62 | medium | neutral | False |  | 5 |
| overextension_penalty | missing | 259 | 131 | 128 | 50.58 | 48.96 | 1.62 | medium | neutral | False |  | 5 |
| reversal_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.96 | 1.62 | medium | neutral | False |  | 5 |
| news_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.96 | 1.62 | medium | neutral | False |  | 5 |
| attention_noise_penalty | missing | 259 | 131 | 128 | 50.58 | 48.96 | 1.62 | medium | neutral | False |  | 5 |
| volume_confirmation_score | missing | 259 | 131 | 128 | 50.58 | 48.96 | 1.62 | medium | neutral | False |  | 5 |
| liquidity_score | missing | 259 | 131 | 128 | 50.58 | 48.96 | 1.62 | medium | neutral | False |  | 5 |
| attention_noise_penalty | low | 138 | 67 | 71 | 48.55 | 48.96 | -0.41 | medium | neutral | False |  | 55 |