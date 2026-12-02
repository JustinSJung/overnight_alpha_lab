# Price Candidate Learned Rules Report - 2026-12-02

This report learns diagnostic groups from deduped KIS price-candidate evaluations. It does not change score weights or place trades.

## Summary

- Source CSV: `data/processed/price_candidate_learned_rules_20261202.csv`
- Baseline evaluated count: **31109**
- Baseline success rate: **48.95%**
- Total rule rows: **45**
- Boost rules: **2**
- Penalize rules: **12**
- Watch rules: **1**
- Suspicious rules: **1**

Conservative activation uses at least 50 evaluated rows and +/-3 percentage points lift versus baseline.
Suspicious rules are diagnostic only and are not applied to scoring.

## Learned Rule Table

| rule_group | rule_value | evaluated_count | success_count | failure_count | success_rate | baseline_success_rate | lift_vs_baseline | confidence_level | recommended_action | suspicious_flag | suspicious_reason | date_coverage_count |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| attention_noise_penalty | medium | 50 | 28 | 22 | 56.0 | 48.95 | 7.05 | low | boost | False |  | 29 |
| attention_noise_penalty | low | 127 | 67 | 60 | 52.76 | 48.95 | 3.81 | medium | boost | False |  | 48 |
| candidate_rank | rank_11_20 | 632 | 289 | 343 | 45.73 | 48.95 | -3.22 | high | penalize | False |  | 73 |
| final_price_signal_score_v2 | score_40_50 | 305 | 139 | 166 | 45.57 | 48.95 | -3.38 | high | penalize | False |  | 8 |
| news_risk_penalty | high | 412 | 187 | 225 | 45.39 | 48.95 | -3.56 | high | penalize | False |  | 70 |
| candidate_rank | rank_21_50 | 1163 | 519 | 644 | 44.63 | 48.95 | -4.32 | high | penalize | False |  | 62 |
| volume_confirmation_score | none | 5136 | 2240 | 2896 | 43.61 | 48.95 | -5.34 | high | penalize | False |  | 75 |
| selected_pick | selected | 1324 | 577 | 747 | 43.58 | 48.95 | -5.37 | high | penalize | False |  | 75 |
| final_price_signal_score_v2 | score_50_plus | 3376 | 1455 | 1921 | 43.1 | 48.95 | -5.85 | high | penalize | False |  | 75 |
| volume_confirmation_score | high | 1326 | 570 | 756 | 42.99 | 48.95 | -5.96 | high | penalize | False |  | 72 |
| candidate_rank | top_10 | 692 | 288 | 404 | 41.62 | 48.95 | -7.33 | high | penalize | False |  | 75 |
| candidate_rank | rank_51_100 | 595 | 238 | 357 | 40.0 | 48.95 | -8.95 | high | penalize | False |  | 31 |
| liquidity_score | none | 697 | 48 | 649 | 6.89 | 48.95 | -42.06 | high | penalize | False |  | 75 |
| news_risk_penalty | medium | 196 | 83 | 113 | 42.35 | 48.95 | -6.6 | medium | penalize | False |  | 64 |
| reversal_risk_penalty | high | 1189 | 609 | 580 | 51.22 | 48.95 | 2.27 | high | neutral | False |  | 75 |
| overextension_penalty | high | 1533 | 783 | 750 | 51.08 | 48.95 | 2.13 | high | neutral | False |  | 75 |
| volume_confirmation_score | negative | 21247 | 10778 | 10469 | 50.73 | 48.95 | 1.78 | high | neutral | False |  | 75 |
| liquidity_score | basic | 24014 | 12112 | 11902 | 50.44 | 48.95 | 1.49 | high | neutral | False |  | 75 |
| final_price_signal_score_v2 | score_30_40 | 17533 | 8841 | 8692 | 50.42 | 48.95 | 1.47 | high | neutral | False |  | 75 |
| candidate_rank | rank_101_plus | 27768 | 13763 | 14005 | 49.56 | 48.95 | 0.61 | high | neutral | False |  | 75 |
| selected_pick | broad_pool | 29785 | 14651 | 15134 | 49.19 | 48.95 | 0.24 | high | neutral | False |  | 80 |
| reversal_risk_penalty | none | 23831 | 11693 | 12138 | 49.07 | 48.95 | 0.12 | high | neutral | False |  | 75 |
| news_risk_penalty | none | 30237 | 14826 | 15411 | 49.03 | 48.95 | 0.08 | high | neutral | False |  | 75 |
| reversal_risk_penalty | medium | 2814 | 1379 | 1435 | 49.0 | 48.95 | 0.05 | high | neutral | False |  | 75 |
| score_version | v2_conservative_ranker | 30850 | 15097 | 15753 | 48.94 | 48.95 | -0.01 | high | neutral | False |  | 75 |
| attention_noise_penalty | none | 29552 | 14463 | 15089 | 48.94 | 48.95 | -0.01 | high | neutral | False |  | 75 |
| overextension_penalty | none | 28204 | 13783 | 14421 | 48.87 | 48.95 | -0.08 | high | neutral | False |  | 75 |
| final_price_signal_score_v2 | score_20_30 | 8808 | 4265 | 4543 | 48.42 | 48.95 | -0.53 | high | neutral | False |  | 75 |
| overextension_penalty | medium | 472 | 227 | 245 | 48.09 | 48.95 | -0.86 | high | neutral | False |  | 73 |
| attention_noise_penalty | high | 1121 | 539 | 582 | 48.08 | 48.95 | -0.87 | high | neutral | False |  | 66 |
| volume_confirmation_score | moderate | 3141 | 1509 | 1632 | 48.04 | 48.95 | -0.91 | high | neutral | False |  | 75 |
| final_price_signal_score_v2 | score_lt_20 | 828 | 397 | 431 | 47.95 | 48.95 | -1.0 | high | neutral | False |  | 75 |
| liquidity_score | confirmed | 6139 | 2937 | 3202 | 47.84 | 48.95 | -1.11 | high | neutral | False |  | 75 |
| overextension_penalty | low | 641 | 304 | 337 | 47.43 | 48.95 | -1.52 | high | neutral | False |  | 74 |
| reversal_risk_penalty | low | 3016 | 1416 | 1600 | 46.95 | 48.95 | -2.0 | high | neutral | False |  | 75 |
| score_version | legacy_or_unknown | 259 | 131 | 128 | 50.58 | 48.95 | 1.63 | medium | neutral | False |  | 5 |
| candidate_rank | missing | 259 | 131 | 128 | 50.58 | 48.95 | 1.63 | medium | neutral | False |  | 5 |
| final_price_signal_score_v2 | missing | 259 | 131 | 128 | 50.58 | 48.95 | 1.63 | medium | neutral | False |  | 5 |
| overextension_penalty | missing | 259 | 131 | 128 | 50.58 | 48.95 | 1.63 | medium | neutral | False |  | 5 |
| reversal_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.95 | 1.63 | medium | neutral | False |  | 5 |
| news_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.95 | 1.63 | medium | neutral | False |  | 5 |
| attention_noise_penalty | missing | 259 | 131 | 128 | 50.58 | 48.95 | 1.63 | medium | neutral | False |  | 5 |
| volume_confirmation_score | missing | 259 | 131 | 128 | 50.58 | 48.95 | 1.63 | medium | neutral | False |  | 5 |
| liquidity_score | missing | 259 | 131 | 128 | 50.58 | 48.95 | 1.63 | medium | neutral | False |  | 5 |
| news_risk_penalty | low | 5 | 1 | 4 | 20.0 | 48.95 | -28.95 | insufficient | watch | True | large_lift_with_under_100_cases; only_one_or_two_signal_dates | 2 |