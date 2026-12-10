# Price Candidate Learned Rules Report - 2026-12-10

This report learns diagnostic groups from deduped KIS price-candidate evaluations. It does not change score weights or place trades.

## Summary

- Source CSV: `data/processed/price_candidate_learned_rules_20261210.csv`
- Baseline evaluated count: **32313**
- Baseline success rate: **48.76%**
- Total rule rows: **44**
- Boost rules: **2**
- Penalize rules: **8**
- Watch rules: **0**
- Suspicious rules: **0**

Conservative activation uses at least 50 evaluated rows and +/-3 percentage points lift versus baseline.
Suspicious rules are diagnostic only and are not applied to scoring.

## Learned Rule Table

| rule_group | rule_value | evaluated_count | success_count | failure_count | success_rate | baseline_success_rate | lift_vs_baseline | confidence_level | recommended_action | suspicious_flag | suspicious_reason | date_coverage_count |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| attention_noise_penalty | medium | 56 | 30 | 26 | 53.57 | 48.76 | 4.81 | low | boost | False |  | 30 |
| attention_noise_penalty | low | 131 | 68 | 63 | 51.91 | 48.76 | 3.15 | medium | boost | False |  | 52 |
| final_price_signal_score_v2 | score_40_50 | 329 | 148 | 181 | 44.98 | 48.76 | -3.78 | high | penalize | False |  | 9 |
| final_price_signal_score_v2 | score_50_plus | 4212 | 1887 | 2325 | 44.8 | 48.76 | -3.96 | high | penalize | False |  | 74 |
| selected_pick | selected | 1323 | 591 | 732 | 44.67 | 48.76 | -4.09 | high | penalize | False |  | 73 |
| volume_confirmation_score | none | 5442 | 2358 | 3084 | 43.33 | 48.76 | -5.43 | high | penalize | False |  | 74 |
| candidate_rank | top_10 | 703 | 304 | 399 | 43.24 | 48.76 | -5.52 | high | penalize | False |  | 73 |
| candidate_rank | rank_51_100 | 774 | 330 | 444 | 42.64 | 48.76 | -6.12 | high | penalize | False |  | 33 |
| liquidity_score | none | 721 | 50 | 671 | 6.93 | 48.76 | -41.83 | high | penalize | False |  | 74 |
| news_risk_penalty | medium | 194 | 80 | 114 | 41.24 | 48.76 | -7.52 | medium | penalize | False |  | 64 |
| volume_confirmation_score | negative | 21552 | 10863 | 10689 | 50.4 | 48.76 | 1.64 | high | neutral | False |  | 74 |
| reversal_risk_penalty | high | 1265 | 636 | 629 | 50.28 | 48.76 | 1.52 | high | neutral | False |  | 74 |
| liquidity_score | basic | 24457 | 12251 | 12206 | 50.09 | 48.76 | 1.33 | high | neutral | False |  | 74 |
| final_price_signal_score_v2 | score_30_40 | 17779 | 8903 | 8876 | 50.08 | 48.76 | 1.32 | high | neutral | False |  | 74 |
| overextension_penalty | high | 1658 | 829 | 829 | 50.0 | 48.76 | 1.24 | high | neutral | False |  | 74 |
| candidate_rank | rank_101_plus | 28759 | 14155 | 14604 | 49.22 | 48.76 | 0.46 | high | neutral | False |  | 74 |
| selected_pick | broad_pool | 30990 | 15165 | 15825 | 48.94 | 48.76 | 0.18 | high | neutral | False |  | 79 |
| news_risk_penalty | none | 31443 | 15354 | 16089 | 48.83 | 48.76 | 0.07 | high | neutral | False |  | 74 |
| reversal_risk_penalty | none | 24639 | 12032 | 12607 | 48.83 | 48.76 | 0.07 | high | neutral | False |  | 74 |
| attention_noise_penalty | none | 30694 | 14974 | 15720 | 48.78 | 48.76 | 0.02 | high | neutral | False |  | 74 |
| score_version | v2_conservative_ranker | 32054 | 15625 | 16429 | 48.75 | 48.76 | -0.01 | high | neutral | False |  | 74 |
| overextension_penalty | none | 29137 | 14200 | 14937 | 48.74 | 48.76 | -0.02 | high | neutral | False |  | 74 |
| reversal_risk_penalty | medium | 2967 | 1435 | 1532 | 48.37 | 48.76 | -0.39 | high | neutral | False |  | 74 |
| liquidity_score | confirmed | 6876 | 3324 | 3552 | 48.34 | 48.76 | -0.42 | high | neutral | False |  | 74 |
| final_price_signal_score_v2 | score_20_30 | 8839 | 4264 | 4575 | 48.24 | 48.76 | -0.52 | high | neutral | False |  | 74 |
| overextension_penalty | low | 717 | 344 | 373 | 47.98 | 48.76 | -0.78 | high | neutral | False |  | 73 |
| reversal_risk_penalty | low | 3183 | 1522 | 1661 | 47.82 | 48.76 | -0.94 | high | neutral | False |  | 74 |
| volume_confirmation_score | moderate | 3504 | 1675 | 1829 | 47.8 | 48.76 | -0.96 | high | neutral | False |  | 74 |
| final_price_signal_score_v2 | score_lt_20 | 895 | 423 | 472 | 47.26 | 48.76 | -1.5 | high | neutral | False |  | 74 |
| attention_noise_penalty | high | 1173 | 553 | 620 | 47.14 | 48.76 | -1.62 | high | neutral | False |  | 67 |
| volume_confirmation_score | high | 1556 | 729 | 827 | 46.85 | 48.76 | -1.91 | high | neutral | False |  | 72 |
| overextension_penalty | medium | 542 | 252 | 290 | 46.49 | 48.76 | -2.27 | high | neutral | False |  | 72 |
| candidate_rank | rank_11_20 | 620 | 287 | 333 | 46.29 | 48.76 | -2.47 | high | neutral | False |  | 71 |
| candidate_rank | rank_21_50 | 1198 | 549 | 649 | 45.83 | 48.76 | -2.93 | high | neutral | False |  | 62 |
| news_risk_penalty | high | 417 | 191 | 226 | 45.8 | 48.76 | -2.96 | high | neutral | False |  | 70 |
| score_version | legacy_or_unknown | 259 | 131 | 128 | 50.58 | 48.76 | 1.82 | medium | neutral | False |  | 5 |
| candidate_rank | missing | 259 | 131 | 128 | 50.58 | 48.76 | 1.82 | medium | neutral | False |  | 5 |
| final_price_signal_score_v2 | missing | 259 | 131 | 128 | 50.58 | 48.76 | 1.82 | medium | neutral | False |  | 5 |
| overextension_penalty | missing | 259 | 131 | 128 | 50.58 | 48.76 | 1.82 | medium | neutral | False |  | 5 |
| reversal_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.76 | 1.82 | medium | neutral | False |  | 5 |
| news_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.76 | 1.82 | medium | neutral | False |  | 5 |
| attention_noise_penalty | missing | 259 | 131 | 128 | 50.58 | 48.76 | 1.82 | medium | neutral | False |  | 5 |
| volume_confirmation_score | missing | 259 | 131 | 128 | 50.58 | 48.76 | 1.82 | medium | neutral | False |  | 5 |
| liquidity_score | missing | 259 | 131 | 128 | 50.58 | 48.76 | 1.82 | medium | neutral | False |  | 5 |