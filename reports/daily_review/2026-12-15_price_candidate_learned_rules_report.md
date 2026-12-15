# Price Candidate Learned Rules Report - 2026-12-15

This report learns diagnostic groups from deduped KIS price-candidate evaluations. It does not change score weights or place trades.

## Summary

- Source CSV: `data/processed/price_candidate_learned_rules_20261215.csv`
- Baseline evaluated count: **33270**
- Baseline success rate: **49.0%**
- Total rule rows: **44**
- Boost rules: **0**
- Penalize rules: **8**
- Watch rules: **0**
- Suspicious rules: **0**

Conservative activation uses at least 50 evaluated rows and +/-3 percentage points lift versus baseline.
Suspicious rules are diagnostic only and are not applied to scoring.

## Learned Rule Table

| rule_group | rule_value | evaluated_count | success_count | failure_count | success_rate | baseline_success_rate | lift_vs_baseline | confidence_level | recommended_action | suspicious_flag | suspicious_reason | date_coverage_count |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| selected_pick | selected | 1315 | 602 | 713 | 45.78 | 49.0 | -3.22 | high | penalize | False |  | 73 |
| candidate_rank | rank_21_50 | 1213 | 555 | 658 | 45.75 | 49.0 | -3.25 | high | penalize | False |  | 62 |
| candidate_rank | top_10 | 683 | 309 | 374 | 45.24 | 49.0 | -3.76 | high | penalize | False |  | 73 |
| final_price_signal_score_v2 | score_50_plus | 4732 | 2125 | 2607 | 44.91 | 49.0 | -4.09 | high | penalize | False |  | 74 |
| candidate_rank | rank_51_100 | 906 | 394 | 512 | 43.49 | 49.0 | -5.51 | high | penalize | False |  | 34 |
| volume_confirmation_score | none | 5621 | 2443 | 3178 | 43.46 | 49.0 | -5.54 | high | penalize | False |  | 74 |
| liquidity_score | none | 718 | 48 | 670 | 6.69 | 49.0 | -42.31 | high | penalize | False |  | 74 |
| news_risk_penalty | medium | 189 | 77 | 112 | 40.74 | 49.0 | -8.26 | medium | penalize | False |  | 63 |
| volume_confirmation_score | negative | 22014 | 11166 | 10848 | 50.72 | 49.0 | 1.72 | high | neutral | False |  | 74 |
| reversal_risk_penalty | high | 1302 | 660 | 642 | 50.69 | 49.0 | 1.69 | high | neutral | False |  | 74 |
| final_price_signal_score_v2 | score_30_40 | 18049 | 9098 | 8951 | 50.41 | 49.0 | 1.41 | high | neutral | False |  | 74 |
| liquidity_score | basic | 25015 | 12601 | 12414 | 50.37 | 49.0 | 1.37 | high | neutral | False |  | 74 |
| overextension_penalty | high | 1704 | 851 | 853 | 49.94 | 49.0 | 0.94 | high | neutral | False |  | 74 |
| candidate_rank | rank_101_plus | 29577 | 14620 | 14957 | 49.43 | 49.0 | 0.43 | high | neutral | False |  | 74 |
| selected_pick | broad_pool | 31955 | 15700 | 16255 | 49.13 | 49.0 | 0.13 | high | neutral | False |  | 79 |
| attention_noise_penalty | none | 31631 | 15520 | 16111 | 49.07 | 49.0 | 0.07 | high | neutral | False |  | 74 |
| news_risk_penalty | none | 32414 | 15900 | 16514 | 49.05 | 49.0 | 0.05 | high | neutral | False |  | 74 |
| reversal_risk_penalty | none | 25334 | 12416 | 12918 | 49.01 | 49.0 | 0.01 | high | neutral | False |  | 74 |
| overextension_penalty | none | 29957 | 14679 | 15278 | 49.0 | 49.0 | 0.0 | high | neutral | False |  | 74 |
| score_version | v2_conservative_ranker | 33011 | 16171 | 16840 | 48.99 | 49.0 | -0.01 | high | neutral | False |  | 74 |
| reversal_risk_penalty | medium | 3055 | 1485 | 1570 | 48.61 | 49.0 | -0.39 | high | neutral | False |  | 74 |
| final_price_signal_score_v2 | score_20_30 | 8997 | 4368 | 4629 | 48.55 | 49.0 | -0.45 | high | neutral | False |  | 74 |
| reversal_risk_penalty | low | 3320 | 1610 | 1710 | 48.49 | 49.0 | -0.51 | high | neutral | False |  | 74 |
| liquidity_score | confirmed | 7278 | 3522 | 3756 | 48.39 | 49.0 | -0.61 | high | neutral | False |  | 74 |
| volume_confirmation_score | moderate | 3701 | 1782 | 1919 | 48.15 | 49.0 | -0.85 | high | neutral | False |  | 74 |
| overextension_penalty | medium | 586 | 282 | 304 | 48.12 | 49.0 | -0.88 | high | neutral | False |  | 72 |
| news_risk_penalty | high | 408 | 194 | 214 | 47.55 | 49.0 | -1.45 | high | neutral | False |  | 69 |
| final_price_signal_score_v2 | score_lt_20 | 912 | 431 | 481 | 47.26 | 49.0 | -1.74 | high | neutral | False |  | 74 |
| overextension_penalty | low | 764 | 359 | 405 | 46.99 | 49.0 | -2.01 | high | neutral | False |  | 74 |
| attention_noise_penalty | high | 1199 | 559 | 640 | 46.62 | 49.0 | -2.38 | high | neutral | False |  | 68 |
| volume_confirmation_score | high | 1675 | 780 | 895 | 46.57 | 49.0 | -2.43 | high | neutral | False |  | 72 |
| final_price_signal_score_v2 | score_40_50 | 321 | 149 | 172 | 46.42 | 49.0 | -2.58 | high | neutral | False |  | 8 |
| candidate_rank | rank_11_20 | 632 | 293 | 339 | 46.36 | 49.0 | -2.64 | high | neutral | False |  | 71 |
| attention_noise_penalty | medium | 53 | 26 | 27 | 49.06 | 49.0 | 0.06 | low | neutral | False |  | 30 |
| attention_noise_penalty | low | 128 | 66 | 62 | 51.56 | 49.0 | 2.56 | medium | neutral | False |  | 51 |
| score_version | legacy_or_unknown | 259 | 131 | 128 | 50.58 | 49.0 | 1.58 | medium | neutral | False |  | 5 |
| candidate_rank | missing | 259 | 131 | 128 | 50.58 | 49.0 | 1.58 | medium | neutral | False |  | 5 |
| final_price_signal_score_v2 | missing | 259 | 131 | 128 | 50.58 | 49.0 | 1.58 | medium | neutral | False |  | 5 |
| overextension_penalty | missing | 259 | 131 | 128 | 50.58 | 49.0 | 1.58 | medium | neutral | False |  | 5 |
| reversal_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 49.0 | 1.58 | medium | neutral | False |  | 5 |
| news_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 49.0 | 1.58 | medium | neutral | False |  | 5 |
| attention_noise_penalty | missing | 259 | 131 | 128 | 50.58 | 49.0 | 1.58 | medium | neutral | False |  | 5 |
| volume_confirmation_score | missing | 259 | 131 | 128 | 50.58 | 49.0 | 1.58 | medium | neutral | False |  | 5 |
| liquidity_score | missing | 259 | 131 | 128 | 50.58 | 49.0 | 1.58 | medium | neutral | False |  | 5 |