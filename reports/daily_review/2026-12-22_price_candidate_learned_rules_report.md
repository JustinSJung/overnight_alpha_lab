# Price Candidate Learned Rules Report - 2026-12-22

This report learns diagnostic groups from deduped KIS price-candidate evaluations. It does not change score weights or place trades.

## Summary

- Source CSV: `data/processed/price_candidate_learned_rules_20261222.csv`
- Baseline evaluated count: **33632**
- Baseline success rate: **48.49%**
- Total rule rows: **44**
- Boost rules: **1**
- Penalize rules: **7**
- Watch rules: **0**
- Suspicious rules: **0**

Conservative activation uses at least 50 evaluated rows and +/-3 percentage points lift versus baseline.
Suspicious rules are diagnostic only and are not applied to scoring.

## Learned Rule Table

| rule_group | rule_value | evaluated_count | success_count | failure_count | success_rate | baseline_success_rate | lift_vs_baseline | confidence_level | recommended_action | suspicious_flag | suspicious_reason | date_coverage_count |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| attention_noise_penalty | medium | 58 | 30 | 28 | 51.72 | 48.49 | 3.23 | low | boost | False |  | 34 |
| volume_confirmation_score | high | 1736 | 787 | 949 | 45.33 | 48.49 | -3.16 | high | penalize | False |  | 72 |
| candidate_rank | top_10 | 669 | 299 | 370 | 44.69 | 48.49 | -3.8 | high | penalize | False |  | 73 |
| final_price_signal_score_v2 | score_50_plus | 5038 | 2231 | 2807 | 44.28 | 48.49 | -4.21 | high | penalize | False |  | 74 |
| volume_confirmation_score | none | 5710 | 2468 | 3242 | 43.22 | 48.49 | -5.27 | high | penalize | False |  | 74 |
| candidate_rank | rank_51_100 | 1032 | 444 | 588 | 43.02 | 48.49 | -5.47 | high | penalize | False |  | 38 |
| liquidity_score | none | 772 | 50 | 722 | 6.48 | 48.49 | -42.01 | high | penalize | False |  | 74 |
| news_risk_penalty | medium | 186 | 75 | 111 | 40.32 | 48.49 | -8.17 | medium | penalize | False |  | 62 |
| volume_confirmation_score | negative | 22096 | 11090 | 11006 | 50.19 | 48.49 | 1.7 | high | neutral | False |  | 74 |
| overextension_penalty | high | 1710 | 856 | 854 | 50.06 | 48.49 | 1.57 | high | neutral | False |  | 74 |
| liquidity_score | basic | 25104 | 12539 | 12565 | 49.95 | 48.49 | 1.46 | high | neutral | False |  | 74 |
| final_price_signal_score_v2 | score_30_40 | 18266 | 9124 | 9142 | 49.95 | 48.49 | 1.46 | high | neutral | False |  | 74 |
| reversal_risk_penalty | high | 1250 | 616 | 634 | 49.28 | 48.49 | 0.79 | high | neutral | False |  | 74 |
| candidate_rank | rank_101_plus | 29807 | 14572 | 15235 | 48.89 | 48.49 | 0.4 | high | neutral | False |  | 74 |
| selected_pick | broad_pool | 32357 | 15725 | 16632 | 48.6 | 48.49 | 0.11 | high | neutral | False |  | 79 |
| reversal_risk_penalty | none | 25713 | 12488 | 13225 | 48.57 | 48.49 | 0.08 | high | neutral | False |  | 74 |
| news_risk_penalty | none | 32774 | 15903 | 16871 | 48.52 | 48.49 | 0.03 | high | neutral | False |  | 74 |
| attention_noise_penalty | none | 31974 | 15505 | 16469 | 48.49 | 48.49 | 0.0 | high | neutral | False |  | 74 |
| overextension_penalty | none | 30253 | 14667 | 15586 | 48.48 | 48.49 | -0.01 | high | neutral | False |  | 74 |
| score_version | v2_conservative_ranker | 33373 | 16176 | 17197 | 48.47 | 48.49 | -0.02 | high | neutral | False |  | 74 |
| final_price_signal_score_v2 | score_20_30 | 8863 | 4266 | 4597 | 48.13 | 48.49 | -0.36 | high | neutral | False |  | 74 |
| reversal_risk_penalty | low | 3317 | 1593 | 1724 | 48.03 | 48.49 | -0.46 | high | neutral | False |  | 74 |
| news_risk_penalty | high | 413 | 198 | 215 | 47.94 | 48.49 | -0.55 | high | neutral | False |  | 70 |
| liquidity_score | confirmed | 7497 | 3587 | 3910 | 47.85 | 48.49 | -0.64 | high | neutral | False |  | 74 |
| reversal_risk_penalty | medium | 3093 | 1479 | 1614 | 47.82 | 48.49 | -0.67 | high | neutral | False |  | 74 |
| volume_confirmation_score | moderate | 3831 | 1831 | 2000 | 47.79 | 48.49 | -0.7 | high | neutral | False |  | 74 |
| attention_noise_penalty | high | 1207 | 575 | 632 | 47.64 | 48.49 | -0.85 | high | neutral | False |  | 68 |
| overextension_penalty | medium | 608 | 285 | 323 | 46.88 | 48.49 | -1.61 | high | neutral | False |  | 72 |
| candidate_rank | rank_11_20 | 606 | 283 | 323 | 46.7 | 48.49 | -1.79 | high | neutral | False |  | 71 |
| final_price_signal_score_v2 | score_40_50 | 336 | 156 | 180 | 46.43 | 48.49 | -2.06 | high | neutral | False |  | 9 |
| candidate_rank | rank_21_50 | 1259 | 578 | 681 | 45.91 | 48.49 | -2.58 | high | neutral | False |  | 63 |
| overextension_penalty | low | 802 | 368 | 434 | 45.89 | 48.49 | -2.6 | high | neutral | False |  | 73 |
| final_price_signal_score_v2 | score_lt_20 | 870 | 399 | 471 | 45.86 | 48.49 | -2.63 | high | neutral | False |  | 73 |
| selected_pick | selected | 1275 | 582 | 693 | 45.65 | 48.49 | -2.84 | high | neutral | False |  | 73 |
| score_version | legacy_or_unknown | 259 | 131 | 128 | 50.58 | 48.49 | 2.09 | medium | neutral | False |  | 5 |
| candidate_rank | missing | 259 | 131 | 128 | 50.58 | 48.49 | 2.09 | medium | neutral | False |  | 5 |
| final_price_signal_score_v2 | missing | 259 | 131 | 128 | 50.58 | 48.49 | 2.09 | medium | neutral | False |  | 5 |
| overextension_penalty | missing | 259 | 131 | 128 | 50.58 | 48.49 | 2.09 | medium | neutral | False |  | 5 |
| reversal_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.49 | 2.09 | medium | neutral | False |  | 5 |
| news_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.49 | 2.09 | medium | neutral | False |  | 5 |
| attention_noise_penalty | missing | 259 | 131 | 128 | 50.58 | 48.49 | 2.09 | medium | neutral | False |  | 5 |
| volume_confirmation_score | missing | 259 | 131 | 128 | 50.58 | 48.49 | 2.09 | medium | neutral | False |  | 5 |
| liquidity_score | missing | 259 | 131 | 128 | 50.58 | 48.49 | 2.09 | medium | neutral | False |  | 5 |
| attention_noise_penalty | low | 134 | 66 | 68 | 49.25 | 48.49 | 0.76 | medium | neutral | False |  | 57 |