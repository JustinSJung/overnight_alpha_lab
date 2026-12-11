# Price Candidate Learned Rules Report - 2026-12-11

This report learns diagnostic groups from deduped KIS price-candidate evaluations. It does not change score weights or place trades.

## Summary

- Source CSV: `data/processed/price_candidate_learned_rules_20261211.csv`
- Baseline evaluated count: **32535**
- Baseline success rate: **49.06%**
- Total rule rows: **44**
- Boost rules: **2**
- Penalize rules: **10**
- Watch rules: **0**
- Suspicious rules: **0**

Conservative activation uses at least 50 evaluated rows and +/-3 percentage points lift versus baseline.
Suspicious rules are diagnostic only and are not applied to scoring.

## Learned Rule Table

| rule_group | rule_value | evaluated_count | success_count | failure_count | success_rate | baseline_success_rate | lift_vs_baseline | confidence_level | recommended_action | suspicious_flag | suspicious_reason | date_coverage_count |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| attention_noise_penalty | medium | 52 | 28 | 24 | 53.85 | 49.06 | 4.79 | low | boost | False |  | 29 |
| attention_noise_penalty | low | 135 | 71 | 64 | 52.59 | 49.06 | 3.53 | medium | boost | False |  | 52 |
| news_risk_penalty | high | 405 | 186 | 219 | 45.93 | 49.06 | -3.13 | high | penalize | False |  | 70 |
| candidate_rank | rank_21_50 | 1180 | 536 | 644 | 45.42 | 49.06 | -3.64 | high | penalize | False |  | 62 |
| final_price_signal_score_v2 | score_40_50 | 327 | 148 | 179 | 45.26 | 49.06 | -3.8 | high | penalize | False |  | 9 |
| selected_pick | selected | 1297 | 583 | 714 | 44.95 | 49.06 | -4.11 | high | penalize | False |  | 73 |
| final_price_signal_score_v2 | score_50_plus | 4375 | 1921 | 2454 | 43.91 | 49.06 | -5.15 | high | penalize | False |  | 74 |
| candidate_rank | top_10 | 677 | 297 | 380 | 43.87 | 49.06 | -5.19 | high | penalize | False |  | 73 |
| volume_confirmation_score | none | 5504 | 2376 | 3128 | 43.17 | 49.06 | -5.89 | high | penalize | False |  | 74 |
| candidate_rank | rank_51_100 | 816 | 340 | 476 | 41.67 | 49.06 | -7.39 | high | penalize | False |  | 33 |
| liquidity_score | none | 741 | 50 | 691 | 6.75 | 49.06 | -42.31 | high | penalize | False |  | 74 |
| news_risk_penalty | medium | 186 | 75 | 111 | 40.32 | 49.06 | -8.74 | medium | penalize | False |  | 63 |
| reversal_risk_penalty | high | 1258 | 641 | 617 | 50.95 | 49.06 | 1.89 | high | neutral | False |  | 74 |
| volume_confirmation_score | negative | 21569 | 10988 | 10581 | 50.94 | 49.06 | 1.88 | high | neutral | False |  | 74 |
| final_price_signal_score_v2 | score_30_40 | 17859 | 9049 | 8810 | 50.67 | 49.06 | 1.61 | high | neutral | False |  | 74 |
| liquidity_score | basic | 24495 | 12386 | 12109 | 50.57 | 49.06 | 1.51 | high | neutral | False |  | 74 |
| overextension_penalty | high | 1653 | 831 | 822 | 50.27 | 49.06 | 1.21 | high | neutral | False |  | 74 |
| candidate_rank | rank_101_plus | 28983 | 14373 | 14610 | 49.59 | 49.06 | 0.53 | high | neutral | False |  | 74 |
| selected_pick | broad_pool | 31238 | 15380 | 15858 | 49.23 | 49.06 | 0.17 | high | neutral | False |  | 79 |
| news_risk_penalty | none | 31685 | 15571 | 16114 | 49.14 | 49.06 | 0.08 | high | neutral | False |  | 74 |
| attention_noise_penalty | none | 30942 | 15194 | 15748 | 49.1 | 49.06 | 0.04 | high | neutral | False |  | 74 |
| overextension_penalty | none | 29320 | 14389 | 14931 | 49.08 | 49.06 | 0.02 | high | neutral | False |  | 74 |
| score_version | v2_conservative_ranker | 32276 | 15832 | 16444 | 49.05 | 49.06 | -0.01 | high | neutral | False |  | 74 |
| reversal_risk_penalty | none | 24824 | 12174 | 12650 | 49.04 | 49.06 | -0.02 | high | neutral | False |  | 74 |
| reversal_risk_penalty | medium | 2996 | 1463 | 1533 | 48.83 | 49.06 | -0.23 | high | neutral | False |  | 74 |
| final_price_signal_score_v2 | score_20_30 | 8856 | 4308 | 4548 | 48.64 | 49.06 | -0.42 | high | neutral | False |  | 74 |
| reversal_risk_penalty | low | 3198 | 1554 | 1644 | 48.59 | 49.06 | -0.47 | high | neutral | False |  | 74 |
| liquidity_score | confirmed | 7040 | 3396 | 3644 | 48.24 | 49.06 | -0.82 | high | neutral | False |  | 74 |
| volume_confirmation_score | moderate | 3583 | 1717 | 1866 | 47.92 | 49.06 | -1.14 | high | neutral | False |  | 74 |
| overextension_penalty | medium | 561 | 267 | 294 | 47.59 | 49.06 | -1.47 | high | neutral | False |  | 72 |
| final_price_signal_score_v2 | score_lt_20 | 859 | 406 | 453 | 47.26 | 49.06 | -1.8 | high | neutral | False |  | 74 |
| attention_noise_penalty | high | 1147 | 539 | 608 | 46.99 | 49.06 | -2.07 | high | neutral | False |  | 67 |
| overextension_penalty | low | 742 | 345 | 397 | 46.5 | 49.06 | -2.56 | high | neutral | False |  | 74 |
| volume_confirmation_score | high | 1620 | 751 | 869 | 46.36 | 49.06 | -2.7 | high | neutral | False |  | 71 |
| candidate_rank | rank_11_20 | 620 | 286 | 334 | 46.13 | 49.06 | -2.93 | high | neutral | False |  | 71 |
| score_version | legacy_or_unknown | 259 | 131 | 128 | 50.58 | 49.06 | 1.52 | medium | neutral | False |  | 5 |
| candidate_rank | missing | 259 | 131 | 128 | 50.58 | 49.06 | 1.52 | medium | neutral | False |  | 5 |
| final_price_signal_score_v2 | missing | 259 | 131 | 128 | 50.58 | 49.06 | 1.52 | medium | neutral | False |  | 5 |
| overextension_penalty | missing | 259 | 131 | 128 | 50.58 | 49.06 | 1.52 | medium | neutral | False |  | 5 |
| reversal_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 49.06 | 1.52 | medium | neutral | False |  | 5 |
| news_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 49.06 | 1.52 | medium | neutral | False |  | 5 |
| attention_noise_penalty | missing | 259 | 131 | 128 | 50.58 | 49.06 | 1.52 | medium | neutral | False |  | 5 |
| volume_confirmation_score | missing | 259 | 131 | 128 | 50.58 | 49.06 | 1.52 | medium | neutral | False |  | 5 |
| liquidity_score | missing | 259 | 131 | 128 | 50.58 | 49.06 | 1.52 | medium | neutral | False |  | 5 |