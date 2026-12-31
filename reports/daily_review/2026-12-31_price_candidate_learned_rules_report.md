# Price Candidate Learned Rules Report - 2026-12-31

This report learns diagnostic groups from deduped KIS price-candidate evaluations. It does not change score weights or place trades.

## Summary

- Source CSV: `data/processed/price_candidate_learned_rules_20261231.csv`
- Baseline evaluated count: **34677**
- Baseline success rate: **48.21%**
- Total rule rows: **44**
- Boost rules: **1**
- Penalize rules: **8**
- Watch rules: **0**
- Suspicious rules: **0**

Conservative activation uses at least 50 evaluated rows and +/-3 percentage points lift versus baseline.
Suspicious rules are diagnostic only and are not applied to scoring.

## Learned Rule Table

| rule_group | rule_value | evaluated_count | success_count | failure_count | success_rate | baseline_success_rate | lift_vs_baseline | confidence_level | recommended_action | suspicious_flag | suspicious_reason | date_coverage_count |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| attention_noise_penalty | medium | 64 | 33 | 31 | 51.56 | 48.21 | 3.35 | low | boost | False |  | 35 |
| candidate_rank | rank_21_50 | 1366 | 613 | 753 | 44.88 | 48.21 | -3.33 | high | penalize | False |  | 64 |
| final_price_signal_score_v2 | score_50_plus | 6123 | 2742 | 3381 | 44.78 | 48.21 | -3.43 | high | penalize | False |  | 73 |
| candidate_rank | rank_51_100 | 1253 | 550 | 703 | 43.89 | 48.21 | -4.32 | high | penalize | False |  | 41 |
| final_price_signal_score_v2 | score_40_50 | 340 | 148 | 192 | 43.53 | 48.21 | -4.68 | high | penalize | False |  | 9 |
| candidate_rank | top_10 | 652 | 280 | 372 | 42.94 | 48.21 | -5.27 | high | penalize | False |  | 72 |
| volume_confirmation_score | none | 5996 | 2561 | 3435 | 42.71 | 48.21 | -5.5 | high | penalize | False |  | 73 |
| liquidity_score | none | 780 | 45 | 735 | 5.77 | 48.21 | -42.44 | high | penalize | False |  | 73 |
| news_risk_penalty | medium | 194 | 83 | 111 | 42.78 | 48.21 | -5.43 | medium | penalize | False |  | 62 |
| volume_confirmation_score | negative | 22370 | 11165 | 11205 | 49.91 | 48.21 | 1.7 | high | neutral | False |  | 73 |
| overextension_penalty | high | 1779 | 883 | 896 | 49.63 | 48.21 | 1.42 | high | neutral | False |  | 73 |
| liquidity_score | basic | 25548 | 12670 | 12878 | 49.59 | 48.21 | 1.38 | high | neutral | False |  | 73 |
| final_price_signal_score_v2 | score_30_40 | 18490 | 9160 | 9330 | 49.54 | 48.21 | 1.33 | high | neutral | False |  | 73 |
| candidate_rank | rank_101_plus | 30540 | 14851 | 15689 | 48.63 | 48.21 | 0.42 | high | neutral | False |  | 73 |
| news_risk_penalty | high | 412 | 200 | 212 | 48.54 | 48.21 | 0.33 | high | neutral | False |  | 69 |
| candidate_rank | rank_11_20 | 607 | 294 | 313 | 48.43 | 48.21 | 0.22 | high | neutral | False |  | 70 |
| reversal_risk_penalty | none | 26687 | 12903 | 13784 | 48.35 | 48.21 | 0.14 | high | neutral | False |  | 73 |
| reversal_risk_penalty | high | 1231 | 595 | 636 | 48.33 | 48.21 | 0.12 | high | neutral | False |  | 73 |
| selected_pick | broad_pool | 33418 | 16145 | 17273 | 48.31 | 48.21 | 0.1 | high | neutral | False |  | 78 |
| news_risk_penalty | none | 33812 | 16305 | 17507 | 48.22 | 48.21 | 0.01 | high | neutral | False |  | 73 |
| attention_noise_penalty | none | 33046 | 15933 | 17113 | 48.21 | 48.21 | 0.0 | high | neutral | False |  | 73 |
| score_version | v2_conservative_ranker | 34418 | 16588 | 17830 | 48.2 | 48.21 | -0.01 | high | neutral | False |  | 73 |
| overextension_penalty | none | 31152 | 15006 | 16146 | 48.17 | 48.21 | -0.04 | high | neutral | False |  | 73 |
| final_price_signal_score_v2 | score_20_30 | 8648 | 4162 | 4486 | 48.13 | 48.21 | -0.08 | high | neutral | False |  | 73 |
| liquidity_score | confirmed | 8090 | 3873 | 4217 | 47.87 | 48.21 | -0.34 | high | neutral | False |  | 73 |
| reversal_risk_penalty | low | 3409 | 1625 | 1784 | 47.67 | 48.21 | -0.54 | high | neutral | False |  | 73 |
| volume_confirmation_score | moderate | 4095 | 1950 | 2145 | 47.62 | 48.21 | -0.59 | high | neutral | False |  | 73 |
| attention_noise_penalty | high | 1160 | 550 | 610 | 47.41 | 48.21 | -0.8 | high | neutral | False |  | 68 |
| reversal_risk_penalty | medium | 3091 | 1465 | 1626 | 47.4 | 48.21 | -0.81 | high | neutral | False |  | 73 |
| overextension_penalty | medium | 648 | 306 | 342 | 47.22 | 48.21 | -0.99 | high | neutral | False |  | 71 |
| overextension_penalty | low | 839 | 393 | 446 | 46.84 | 48.21 | -1.37 | high | neutral | False |  | 72 |
| volume_confirmation_score | high | 1957 | 912 | 1045 | 46.6 | 48.21 | -1.61 | high | neutral | False |  | 71 |
| final_price_signal_score_v2 | score_lt_20 | 817 | 376 | 441 | 46.02 | 48.21 | -2.19 | high | neutral | False |  | 73 |
| selected_pick | selected | 1259 | 574 | 685 | 45.59 | 48.21 | -2.62 | high | neutral | False |  | 72 |
| score_version | legacy_or_unknown | 259 | 131 | 128 | 50.58 | 48.21 | 2.37 | medium | neutral | False |  | 5 |
| candidate_rank | missing | 259 | 131 | 128 | 50.58 | 48.21 | 2.37 | medium | neutral | False |  | 5 |
| final_price_signal_score_v2 | missing | 259 | 131 | 128 | 50.58 | 48.21 | 2.37 | medium | neutral | False |  | 5 |
| overextension_penalty | missing | 259 | 131 | 128 | 50.58 | 48.21 | 2.37 | medium | neutral | False |  | 5 |
| reversal_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.21 | 2.37 | medium | neutral | False |  | 5 |
| news_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.21 | 2.37 | medium | neutral | False |  | 5 |
| attention_noise_penalty | missing | 259 | 131 | 128 | 50.58 | 48.21 | 2.37 | medium | neutral | False |  | 5 |
| volume_confirmation_score | missing | 259 | 131 | 128 | 50.58 | 48.21 | 2.37 | medium | neutral | False |  | 5 |
| liquidity_score | missing | 259 | 131 | 128 | 50.58 | 48.21 | 2.37 | medium | neutral | False |  | 5 |
| attention_noise_penalty | low | 148 | 72 | 76 | 48.65 | 48.21 | 0.44 | medium | neutral | False |  | 59 |