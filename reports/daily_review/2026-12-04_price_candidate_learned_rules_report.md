# Price Candidate Learned Rules Report - 2026-12-04

This report learns diagnostic groups from deduped KIS price-candidate evaluations. It does not change score weights or place trades.

## Summary

- Source CSV: `data/processed/price_candidate_learned_rules_20261204.csv`
- Baseline evaluated count: **31618**
- Baseline success rate: **48.72%**
- Total rule rows: **44**
- Boost rules: **1**
- Penalize rules: **12**
- Watch rules: **0**
- Suspicious rules: **0**

Conservative activation uses at least 50 evaluated rows and +/-3 percentage points lift versus baseline.
Suspicious rules are diagnostic only and are not applied to scoring.

## Learned Rule Table

| rule_group | rule_value | evaluated_count | success_count | failure_count | success_rate | baseline_success_rate | lift_vs_baseline | confidence_level | recommended_action | suspicious_flag | suspicious_reason | date_coverage_count |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| attention_noise_penalty | medium | 53 | 29 | 24 | 54.72 | 48.72 | 6.0 | low | boost | False |  | 30 |
| overextension_penalty | low | 680 | 310 | 370 | 45.59 | 48.72 | -3.13 | high | penalize | False |  | 74 |
| news_risk_penalty | high | 417 | 188 | 229 | 45.08 | 48.72 | -3.64 | high | penalize | False |  | 71 |
| candidate_rank | rank_21_50 | 1200 | 535 | 665 | 44.58 | 48.72 | -4.14 | high | penalize | False |  | 63 |
| final_price_signal_score_v2 | score_40_50 | 300 | 133 | 167 | 44.33 | 48.72 | -4.39 | high | penalize | False |  | 8 |
| selected_pick | selected | 1328 | 586 | 742 | 44.13 | 48.72 | -4.59 | high | penalize | False |  | 75 |
| volume_confirmation_score | high | 1439 | 631 | 808 | 43.85 | 48.72 | -4.87 | high | penalize | False |  | 73 |
| volume_confirmation_score | none | 5359 | 2312 | 3047 | 43.14 | 48.72 | -5.58 | high | penalize | False |  | 75 |
| candidate_rank | top_10 | 697 | 297 | 400 | 42.61 | 48.72 | -6.11 | high | penalize | False |  | 75 |
| final_price_signal_score_v2 | score_50_plus | 3816 | 1611 | 2205 | 42.22 | 48.72 | -6.5 | high | penalize | False |  | 75 |
| candidate_rank | rank_51_100 | 696 | 271 | 425 | 38.94 | 48.72 | -9.78 | high | penalize | False |  | 33 |
| liquidity_score | none | 746 | 49 | 697 | 6.57 | 48.72 | -42.15 | high | penalize | False |  | 75 |
| news_risk_penalty | medium | 199 | 84 | 115 | 42.21 | 48.72 | -6.51 | medium | penalize | False |  | 65 |
| volume_confirmation_score | negative | 21253 | 10760 | 10493 | 50.63 | 48.72 | 1.91 | high | neutral | False |  | 75 |
| reversal_risk_penalty | high | 1308 | 660 | 648 | 50.46 | 48.72 | 1.74 | high | neutral | False |  | 75 |
| liquidity_score | basic | 24100 | 12134 | 11966 | 50.35 | 48.72 | 1.63 | high | neutral | False |  | 75 |
| final_price_signal_score_v2 | score_30_40 | 17511 | 8814 | 8697 | 50.33 | 48.72 | 1.61 | high | neutral | False |  | 75 |
| overextension_penalty | high | 1677 | 843 | 834 | 50.27 | 48.72 | 1.55 | high | neutral | False |  | 75 |
| candidate_rank | rank_101_plus | 28135 | 13880 | 14255 | 49.33 | 48.72 | 0.61 | high | neutral | False |  | 75 |
| selected_pick | broad_pool | 30290 | 14817 | 15473 | 48.92 | 48.72 | 0.2 | high | neutral | False |  | 80 |
| reversal_risk_penalty | medium | 2910 | 1423 | 1487 | 48.9 | 48.72 | 0.18 | high | neutral | False |  | 75 |
| news_risk_penalty | none | 30743 | 15000 | 15743 | 48.79 | 48.72 | 0.07 | high | neutral | False |  | 75 |
| reversal_risk_penalty | none | 24098 | 11749 | 12349 | 48.76 | 48.72 | 0.04 | high | neutral | False |  | 75 |
| attention_noise_penalty | none | 30024 | 14635 | 15389 | 48.74 | 48.72 | 0.02 | high | neutral | False |  | 75 |
| overextension_penalty | none | 28495 | 13884 | 14611 | 48.72 | 48.72 | 0.0 | high | neutral | False |  | 75 |
| score_version | v2_conservative_ranker | 31359 | 15272 | 16087 | 48.7 | 48.72 | -0.02 | high | neutral | False |  | 75 |
| final_price_signal_score_v2 | score_20_30 | 8823 | 4283 | 4540 | 48.54 | 48.72 | -0.18 | high | neutral | False |  | 75 |
| liquidity_score | confirmed | 6513 | 3089 | 3424 | 47.43 | 48.72 | -1.29 | high | neutral | False |  | 75 |
| volume_confirmation_score | moderate | 3308 | 1569 | 1739 | 47.43 | 48.72 | -1.29 | high | neutral | False |  | 75 |
| final_price_signal_score_v2 | score_lt_20 | 909 | 431 | 478 | 47.41 | 48.72 | -1.31 | high | neutral | False |  | 75 |
| reversal_risk_penalty | low | 3043 | 1440 | 1603 | 47.32 | 48.72 | -1.4 | high | neutral | False |  | 75 |
| attention_noise_penalty | high | 1152 | 542 | 610 | 47.05 | 48.72 | -1.67 | high | neutral | False |  | 66 |
| overextension_penalty | medium | 507 | 235 | 272 | 46.35 | 48.72 | -2.37 | high | neutral | False |  | 73 |
| candidate_rank | rank_11_20 | 631 | 289 | 342 | 45.8 | 48.72 | -2.92 | high | neutral | False |  | 73 |
| attention_noise_penalty | low | 130 | 66 | 64 | 50.77 | 48.72 | 2.05 | medium | neutral | False |  | 48 |
| score_version | legacy_or_unknown | 259 | 131 | 128 | 50.58 | 48.72 | 1.86 | medium | neutral | False |  | 5 |
| candidate_rank | missing | 259 | 131 | 128 | 50.58 | 48.72 | 1.86 | medium | neutral | False |  | 5 |
| final_price_signal_score_v2 | missing | 259 | 131 | 128 | 50.58 | 48.72 | 1.86 | medium | neutral | False |  | 5 |
| overextension_penalty | missing | 259 | 131 | 128 | 50.58 | 48.72 | 1.86 | medium | neutral | False |  | 5 |
| reversal_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.72 | 1.86 | medium | neutral | False |  | 5 |
| news_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.72 | 1.86 | medium | neutral | False |  | 5 |
| attention_noise_penalty | missing | 259 | 131 | 128 | 50.58 | 48.72 | 1.86 | medium | neutral | False |  | 5 |
| volume_confirmation_score | missing | 259 | 131 | 128 | 50.58 | 48.72 | 1.86 | medium | neutral | False |  | 5 |
| liquidity_score | missing | 259 | 131 | 128 | 50.58 | 48.72 | 1.86 | medium | neutral | False |  | 5 |