# Price Candidate Learned Rules Report - 2026-12-28

This report learns diagnostic groups from deduped KIS price-candidate evaluations. It does not change score weights or place trades.

## Summary

- Source CSV: `data/processed/price_candidate_learned_rules_20261228.csv`
- Baseline evaluated count: **36027**
- Baseline success rate: **48.95%**
- Total rule rows: **44**
- Boost rules: **0**
- Penalize rules: **10**
- Watch rules: **0**
- Suspicious rules: **0**

Conservative activation uses at least 50 evaluated rows and +/-3 percentage points lift versus baseline.
Suspicious rules are diagnostic only and are not applied to scoring.

## Learned Rule Table

| rule_group | rule_value | evaluated_count | success_count | failure_count | success_rate | baseline_success_rate | lift_vs_baseline | confidence_level | recommended_action | suspicious_flag | suspicious_reason | date_coverage_count |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| volume_confirmation_score | high | 1882 | 863 | 1019 | 45.86 | 48.95 | -3.09 | high | penalize | False |  | 69 |
| selected_pick | selected | 1314 | 598 | 716 | 45.51 | 48.95 | -3.44 | high | penalize | False |  | 70 |
| candidate_rank | rank_21_50 | 1353 | 613 | 740 | 45.31 | 48.95 | -3.64 | high | penalize | False |  | 62 |
| final_price_signal_score_v2 | score_40_50 | 356 | 161 | 195 | 45.22 | 48.95 | -3.73 | high | penalize | False |  | 8 |
| final_price_signal_score_v2 | score_50_plus | 5566 | 2476 | 3090 | 44.48 | 48.95 | -4.47 | high | penalize | False |  | 71 |
| candidate_rank | top_10 | 684 | 302 | 382 | 44.15 | 48.95 | -4.8 | high | penalize | False |  | 70 |
| volume_confirmation_score | none | 6055 | 2631 | 3424 | 43.45 | 48.95 | -5.5 | high | penalize | False |  | 71 |
| candidate_rank | rank_51_100 | 1155 | 499 | 656 | 43.2 | 48.95 | -5.75 | high | penalize | False |  | 38 |
| liquidity_score | none | 760 | 48 | 712 | 6.32 | 48.95 | -42.63 | high | penalize | False |  | 71 |
| news_risk_penalty | medium | 199 | 84 | 115 | 42.21 | 48.95 | -6.74 | medium | penalize | False |  | 62 |
| overextension_penalty | high | 1818 | 924 | 894 | 50.83 | 48.95 | 1.88 | high | neutral | False |  | 71 |
| volume_confirmation_score | negative | 23720 | 12033 | 11687 | 50.73 | 48.95 | 1.78 | high | neutral | False |  | 71 |
| final_price_signal_score_v2 | score_30_40 | 19556 | 9875 | 9681 | 50.5 | 48.95 | 1.55 | high | neutral | False |  | 71 |
| liquidity_score | basic | 26958 | 13581 | 13377 | 50.38 | 48.95 | 1.43 | high | neutral | False |  | 71 |
| reversal_risk_penalty | high | 1323 | 658 | 665 | 49.74 | 48.95 | 0.79 | high | neutral | False |  | 71 |
| candidate_rank | rank_101_plus | 31946 | 15795 | 16151 | 49.44 | 48.95 | 0.49 | high | neutral | False |  | 71 |
| reversal_risk_penalty | low | 3517 | 1728 | 1789 | 49.13 | 48.95 | 0.18 | high | neutral | False |  | 71 |
| selected_pick | broad_pool | 34713 | 17038 | 17675 | 49.08 | 48.95 | 0.13 | high | neutral | False |  | 76 |
| attention_noise_penalty | none | 34230 | 16771 | 17459 | 49.0 | 48.95 | 0.05 | high | neutral | False |  | 71 |
| news_risk_penalty | none | 35155 | 17220 | 17935 | 48.98 | 48.95 | 0.03 | high | neutral | False |  | 71 |
| score_version | v2_conservative_ranker | 35768 | 17505 | 18263 | 48.94 | 48.95 | -0.01 | high | neutral | False |  | 71 |
| overextension_penalty | none | 32455 | 15882 | 16573 | 48.94 | 48.95 | -0.01 | high | neutral | False |  | 71 |
| reversal_risk_penalty | none | 27698 | 13541 | 14157 | 48.89 | 48.95 | -0.06 | high | neutral | False |  | 71 |
| reversal_risk_penalty | medium | 3230 | 1578 | 1652 | 48.85 | 48.95 | -0.1 | high | neutral | False |  | 71 |
| final_price_signal_score_v2 | score_20_30 | 9374 | 4562 | 4812 | 48.67 | 48.95 | -0.28 | high | neutral | False |  | 71 |
| news_risk_penalty | high | 414 | 201 | 213 | 48.55 | 48.95 | -0.4 | high | neutral | False |  | 67 |
| liquidity_score | confirmed | 8050 | 3876 | 4174 | 48.15 | 48.95 | -0.8 | high | neutral | False |  | 71 |
| volume_confirmation_score | moderate | 4111 | 1978 | 2133 | 48.11 | 48.95 | -0.84 | high | neutral | False |  | 71 |
| attention_noise_penalty | high | 1313 | 623 | 690 | 47.45 | 48.95 | -1.5 | high | neutral | False |  | 67 |
| overextension_penalty | medium | 637 | 301 | 336 | 47.25 | 48.95 | -1.7 | high | neutral | False |  | 69 |
| final_price_signal_score_v2 | score_lt_20 | 916 | 431 | 485 | 47.05 | 48.95 | -1.9 | high | neutral | False |  | 71 |
| candidate_rank | rank_11_20 | 630 | 296 | 334 | 46.98 | 48.95 | -1.97 | high | neutral | False |  | 68 |
| overextension_penalty | low | 858 | 398 | 460 | 46.39 | 48.95 | -2.56 | high | neutral | False |  | 71 |
| attention_noise_penalty | medium | 63 | 32 | 31 | 50.79 | 48.95 | 1.84 | low | neutral | False |  | 35 |
| score_version | legacy_or_unknown | 259 | 131 | 128 | 50.58 | 48.95 | 1.63 | medium | neutral | False |  | 5 |
| candidate_rank | missing | 259 | 131 | 128 | 50.58 | 48.95 | 1.63 | medium | neutral | False |  | 5 |
| final_price_signal_score_v2 | missing | 259 | 131 | 128 | 50.58 | 48.95 | 1.63 | medium | neutral | False |  | 5 |
| overextension_penalty | missing | 259 | 131 | 128 | 50.58 | 48.95 | 1.63 | medium | neutral | False |  | 5 |
| reversal_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.95 | 1.63 | medium | neutral | False |  | 5 |
| news_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.95 | 1.63 | medium | neutral | False |  | 5 |
| attention_noise_penalty | missing | 259 | 131 | 128 | 50.58 | 48.95 | 1.63 | medium | neutral | False |  | 5 |
| volume_confirmation_score | missing | 259 | 131 | 128 | 50.58 | 48.95 | 1.63 | medium | neutral | False |  | 5 |
| liquidity_score | missing | 259 | 131 | 128 | 50.58 | 48.95 | 1.63 | medium | neutral | False |  | 5 |
| attention_noise_penalty | low | 162 | 79 | 83 | 48.77 | 48.95 | -0.18 | medium | neutral | False |  | 59 |