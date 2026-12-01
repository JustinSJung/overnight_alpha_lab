# Price Candidate Learned Rules Report - 2026-12-01

This report learns diagnostic groups from deduped KIS price-candidate evaluations. It does not change score weights or place trades.

## Summary

- Source CSV: `data/processed/price_candidate_learned_rules_20261201.csv`
- Baseline evaluated count: **29766**
- Baseline success rate: **48.83%**
- Total rule rows: **45**
- Boost rules: **0**
- Penalize rules: **11**
- Watch rules: **2**
- Suspicious rules: **1**

Conservative activation uses at least 50 evaluated rows and +/-3 percentage points lift versus baseline.
Suspicious rules are diagnostic only and are not applied to scoring.

## Learned Rule Table

| rule_group | rule_value | evaluated_count | success_count | failure_count | success_rate | baseline_success_rate | lift_vs_baseline | confidence_level | recommended_action | suspicious_flag | suspicious_reason | date_coverage_count |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| candidate_rank | rank_11_20 | 600 | 275 | 325 | 45.83 | 48.83 | -3.0 | high | penalize | False |  | 72 |
| news_risk_penalty | high | 381 | 173 | 208 | 45.41 | 48.83 | -3.42 | high | penalize | False |  | 67 |
| candidate_rank | rank_21_50 | 1084 | 482 | 602 | 44.46 | 48.83 | -4.37 | high | penalize | False |  | 61 |
| volume_confirmation_score | high | 1246 | 550 | 696 | 44.14 | 48.83 | -4.69 | high | penalize | False |  | 73 |
| selected_pick | selected | 1261 | 556 | 705 | 44.09 | 48.83 | -4.74 | high | penalize | False |  | 75 |
| final_price_signal_score_v2 | score_50_plus | 3038 | 1333 | 1705 | 43.88 | 48.83 | -4.95 | high | penalize | False |  | 75 |
| volume_confirmation_score | none | 4993 | 2171 | 2822 | 43.48 | 48.83 | -5.35 | high | penalize | False |  | 75 |
| candidate_rank | top_10 | 661 | 281 | 380 | 42.51 | 48.83 | -6.32 | high | penalize | False |  | 75 |
| candidate_rank | rank_51_100 | 536 | 215 | 321 | 40.11 | 48.83 | -8.72 | high | penalize | False |  | 31 |
| liquidity_score | none | 681 | 48 | 633 | 7.05 | 48.83 | -41.78 | high | penalize | False |  | 75 |
| news_risk_penalty | medium | 187 | 79 | 108 | 42.25 | 48.83 | -6.58 | medium | penalize | False |  | 64 |
| volume_confirmation_score | negative | 20265 | 10241 | 10024 | 50.54 | 48.83 | 1.71 | high | neutral | False |  | 75 |
| liquidity_score | basic | 22958 | 11534 | 11424 | 50.24 | 48.83 | 1.41 | high | neutral | False |  | 75 |
| final_price_signal_score_v2 | score_30_40 | 16680 | 8364 | 8316 | 50.14 | 48.83 | 1.31 | high | neutral | False |  | 75 |
| overextension_penalty | high | 1485 | 743 | 742 | 50.03 | 48.83 | 1.2 | high | neutral | False |  | 75 |
| reversal_risk_penalty | high | 1184 | 591 | 593 | 49.92 | 48.83 | 1.09 | high | neutral | False |  | 75 |
| candidate_rank | rank_101_plus | 26626 | 13152 | 13474 | 49.4 | 48.83 | 0.57 | high | neutral | False |  | 75 |
| selected_pick | broad_pool | 28505 | 13980 | 14525 | 49.04 | 48.83 | 0.21 | high | neutral | False |  | 80 |
| reversal_risk_penalty | none | 22621 | 11093 | 11528 | 49.04 | 48.83 | 0.21 | high | neutral | False |  | 75 |
| news_risk_penalty | none | 28933 | 14151 | 14782 | 48.91 | 48.83 | 0.08 | high | neutral | False |  | 75 |
| attention_noise_penalty | none | 28294 | 13832 | 14462 | 48.89 | 48.83 | 0.06 | high | neutral | False |  | 75 |
| score_version | v2_conservative_ranker | 29507 | 14405 | 15102 | 48.82 | 48.83 | -0.01 | high | neutral | False |  | 75 |
| overextension_penalty | none | 26965 | 13148 | 13817 | 48.76 | 48.83 | -0.07 | high | neutral | False |  | 75 |
| overextension_penalty | low | 606 | 295 | 311 | 48.68 | 48.83 | -0.15 | high | neutral | False |  | 74 |
| overextension_penalty | medium | 451 | 219 | 232 | 48.56 | 48.83 | -0.27 | high | neutral | False |  | 73 |
| final_price_signal_score_v2 | score_20_30 | 8623 | 4166 | 4457 | 48.31 | 48.83 | -0.52 | high | neutral | False |  | 75 |
| reversal_risk_penalty | medium | 2779 | 1339 | 1440 | 48.18 | 48.83 | -0.65 | high | neutral | False |  | 75 |
| liquidity_score | confirmed | 5868 | 2823 | 3045 | 48.11 | 48.83 | -0.72 | high | neutral | False |  | 75 |
| volume_confirmation_score | moderate | 3003 | 1443 | 1560 | 48.05 | 48.83 | -0.78 | high | neutral | False |  | 75 |
| reversal_risk_penalty | low | 2923 | 1382 | 1541 | 47.28 | 48.83 | -1.55 | high | neutral | False |  | 75 |
| attention_noise_penalty | high | 1056 | 495 | 561 | 46.88 | 48.83 | -1.95 | high | neutral | False |  | 64 |
| final_price_signal_score_v2 | score_lt_20 | 877 | 408 | 469 | 46.52 | 48.83 | -2.31 | high | neutral | False |  | 75 |
| score_version | legacy_or_unknown | 259 | 131 | 128 | 50.58 | 48.83 | 1.75 | medium | neutral | False |  | 5 |
| candidate_rank | missing | 259 | 131 | 128 | 50.58 | 48.83 | 1.75 | medium | neutral | False |  | 5 |
| final_price_signal_score_v2 | missing | 259 | 131 | 128 | 50.58 | 48.83 | 1.75 | medium | neutral | False |  | 5 |
| overextension_penalty | missing | 259 | 131 | 128 | 50.58 | 48.83 | 1.75 | medium | neutral | False |  | 5 |
| reversal_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.83 | 1.75 | medium | neutral | False |  | 5 |
| news_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.83 | 1.75 | medium | neutral | False |  | 5 |
| attention_noise_penalty | missing | 259 | 131 | 128 | 50.58 | 48.83 | 1.75 | medium | neutral | False |  | 5 |
| volume_confirmation_score | missing | 259 | 131 | 128 | 50.58 | 48.83 | 1.75 | medium | neutral | False |  | 5 |
| liquidity_score | missing | 259 | 131 | 128 | 50.58 | 48.83 | 1.75 | medium | neutral | False |  | 5 |
| attention_noise_penalty | low | 113 | 57 | 56 | 50.44 | 48.83 | 1.61 | medium | neutral | False |  | 46 |
| final_price_signal_score_v2 | score_40_50 | 289 | 134 | 155 | 46.37 | 48.83 | -2.46 | medium | neutral | False |  | 8 |
| attention_noise_penalty | medium | 44 | 21 | 23 | 47.73 | 48.83 | -1.1 | insufficient | watch | False |  | 26 |
| news_risk_penalty | low | 6 | 2 | 4 | 33.33 | 48.83 | -15.5 | insufficient | watch | True | large_lift_with_under_100_cases | 3 |