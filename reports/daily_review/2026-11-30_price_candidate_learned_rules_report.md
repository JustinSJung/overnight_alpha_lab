# Price Candidate Learned Rules Report - 2026-11-30

This report learns diagnostic groups from deduped KIS price-candidate evaluations. It does not change score weights or place trades.

## Summary

- Source CSV: `data/processed/price_candidate_learned_rules_20261130.csv`
- Baseline evaluated count: **28969**
- Baseline success rate: **49.76%**
- Total rule rows: **45**
- Boost rules: **0**
- Penalize rules: **12**
- Watch rules: **2**
- Suspicious rules: **1**

Conservative activation uses at least 50 evaluated rows and +/-3 percentage points lift versus baseline.
Suspicious rules are diagnostic only and are not applied to scoring.

## Learned Rule Table

| rule_group | rule_value | evaluated_count | success_count | failure_count | success_rate | baseline_success_rate | lift_vs_baseline | confidence_level | recommended_action | suspicious_flag | suspicious_reason | date_coverage_count |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| final_price_signal_score_v2 | score_40_50 | 303 | 139 | 164 | 45.87 | 49.76 | -3.89 | high | penalize | False |  | 8 |
| candidate_rank | rank_11_20 | 605 | 272 | 333 | 44.96 | 49.76 | -4.8 | high | penalize | False |  | 71 |
| volume_confirmation_score | none | 4740 | 2117 | 2623 | 44.66 | 49.76 | -5.1 | high | penalize | False |  | 74 |
| news_risk_penalty | high | 390 | 174 | 216 | 44.62 | 49.76 | -5.14 | high | penalize | False |  | 67 |
| candidate_rank | rank_21_50 | 1053 | 467 | 586 | 44.35 | 49.76 | -5.41 | high | penalize | False |  | 60 |
| selected_pick | selected | 1271 | 555 | 716 | 43.67 | 49.76 | -6.09 | high | penalize | False |  | 74 |
| volume_confirmation_score | high | 1173 | 510 | 663 | 43.48 | 49.76 | -6.28 | high | penalize | False |  | 71 |
| final_price_signal_score_v2 | score_50_plus | 2946 | 1265 | 1681 | 42.94 | 49.76 | -6.82 | high | penalize | False |  | 74 |
| candidate_rank | top_10 | 666 | 283 | 383 | 42.49 | 49.76 | -7.27 | high | penalize | False |  | 73 |
| candidate_rank | rank_51_100 | 507 | 191 | 316 | 37.67 | 49.76 | -12.09 | high | penalize | False |  | 30 |
| liquidity_score | none | 642 | 44 | 598 | 6.85 | 49.76 | -42.91 | high | penalize | False |  | 74 |
| news_risk_penalty | medium | 182 | 82 | 100 | 45.05 | 49.76 | -4.71 | medium | penalize | False |  | 62 |
| overextension_penalty | high | 1319 | 685 | 634 | 51.93 | 49.76 | 2.17 | high | neutral | False |  | 74 |
| volume_confirmation_score | negative | 19930 | 10268 | 9662 | 51.52 | 49.76 | 1.76 | high | neutral | False |  | 74 |
| final_price_signal_score_v2 | score_30_40 | 16389 | 8407 | 7982 | 51.3 | 49.76 | 1.54 | high | neutral | False |  | 74 |
| liquidity_score | basic | 22503 | 11540 | 10963 | 51.28 | 49.76 | 1.52 | high | neutral | False |  | 74 |
| reversal_risk_penalty | high | 1095 | 559 | 536 | 51.05 | 49.76 | 1.29 | high | neutral | False |  | 74 |
| candidate_rank | rank_101_plus | 25879 | 13071 | 12808 | 50.51 | 49.76 | 0.75 | high | neutral | False |  | 74 |
| selected_pick | broad_pool | 27698 | 13860 | 13838 | 50.04 | 49.76 | 0.28 | high | neutral | False |  | 79 |
| overextension_penalty | low | 550 | 275 | 275 | 50.0 | 49.76 | 0.24 | high | neutral | False |  | 74 |
| reversal_risk_penalty | none | 22319 | 11133 | 11186 | 49.88 | 49.76 | 0.12 | high | neutral | False |  | 74 |
| news_risk_penalty | none | 28132 | 14026 | 14106 | 49.86 | 49.76 | 0.1 | high | neutral | False |  | 74 |
| attention_noise_penalty | none | 27530 | 13719 | 13811 | 49.83 | 49.76 | 0.07 | high | neutral | False |  | 74 |
| reversal_risk_penalty | medium | 2541 | 1265 | 1276 | 49.78 | 49.76 | 0.02 | high | neutral | False |  | 74 |
| score_version | v2_conservative_ranker | 28710 | 14284 | 14426 | 49.75 | 49.76 | -0.01 | high | neutral | False |  | 74 |
| overextension_penalty | none | 26445 | 13131 | 13314 | 49.65 | 49.76 | -0.11 | high | neutral | False |  | 74 |
| final_price_signal_score_v2 | score_20_30 | 8264 | 4088 | 4176 | 49.47 | 49.76 | -0.29 | high | neutral | False |  | 74 |
| overextension_penalty | medium | 396 | 193 | 203 | 48.74 | 49.76 | -1.02 | high | neutral | False |  | 71 |
| liquidity_score | confirmed | 5565 | 2700 | 2865 | 48.52 | 49.76 | -1.24 | high | neutral | False |  | 74 |
| volume_confirmation_score | moderate | 2867 | 1389 | 1478 | 48.45 | 49.76 | -1.31 | high | neutral | False |  | 74 |
| reversal_risk_penalty | low | 2755 | 1327 | 1428 | 48.17 | 49.76 | -1.59 | high | neutral | False |  | 74 |
| final_price_signal_score_v2 | score_lt_20 | 808 | 385 | 423 | 47.65 | 49.76 | -2.11 | high | neutral | False |  | 74 |
| attention_noise_penalty | high | 1028 | 487 | 541 | 47.37 | 49.76 | -2.39 | high | neutral | False |  | 64 |
| attention_noise_penalty | low | 113 | 58 | 55 | 51.33 | 49.76 | 1.57 | medium | neutral | False |  | 45 |
| score_version | legacy_or_unknown | 259 | 131 | 128 | 50.58 | 49.76 | 0.82 | medium | neutral | False |  | 5 |
| candidate_rank | missing | 259 | 131 | 128 | 50.58 | 49.76 | 0.82 | medium | neutral | False |  | 5 |
| final_price_signal_score_v2 | missing | 259 | 131 | 128 | 50.58 | 49.76 | 0.82 | medium | neutral | False |  | 5 |
| overextension_penalty | missing | 259 | 131 | 128 | 50.58 | 49.76 | 0.82 | medium | neutral | False |  | 5 |
| reversal_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 49.76 | 0.82 | medium | neutral | False |  | 5 |
| news_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 49.76 | 0.82 | medium | neutral | False |  | 5 |
| attention_noise_penalty | missing | 259 | 131 | 128 | 50.58 | 49.76 | 0.82 | medium | neutral | False |  | 5 |
| volume_confirmation_score | missing | 259 | 131 | 128 | 50.58 | 49.76 | 0.82 | medium | neutral | False |  | 5 |
| liquidity_score | missing | 259 | 131 | 128 | 50.58 | 49.76 | 0.82 | medium | neutral | False |  | 5 |
| attention_noise_penalty | medium | 39 | 20 | 19 | 51.28 | 49.76 | 1.52 | insufficient | watch | False |  | 27 |
| news_risk_penalty | low | 6 | 2 | 4 | 33.33 | 49.76 | -16.43 | insufficient | watch | True | large_lift_with_under_100_cases | 3 |