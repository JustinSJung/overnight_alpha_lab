# Price Candidate Learned Rules Report - 2026-12-08

This report learns diagnostic groups from deduped KIS price-candidate evaluations. It does not change score weights or place trades.

## Summary

- Source CSV: `data/processed/price_candidate_learned_rules_20261208.csv`
- Baseline evaluated count: **31372**
- Baseline success rate: **48.79%**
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
| attention_noise_penalty | medium | 50 | 27 | 23 | 54.0 | 48.79 | 5.21 | low | boost | False |  | 30 |
| attention_noise_penalty | low | 127 | 69 | 58 | 54.33 | 48.79 | 5.54 | medium | boost | False |  | 47 |
| volume_confirmation_score | high | 1488 | 678 | 810 | 45.56 | 48.79 | -3.23 | high | penalize | False |  | 71 |
| final_price_signal_score_v2 | score_50_plus | 3969 | 1787 | 2182 | 45.02 | 48.79 | -3.77 | high | penalize | False |  | 74 |
| selected_pick | selected | 1298 | 578 | 720 | 44.53 | 48.79 | -4.26 | high | penalize | False |  | 74 |
| volume_confirmation_score | none | 5359 | 2306 | 3053 | 43.03 | 48.79 | -5.76 | high | penalize | False |  | 74 |
| candidate_rank | rank_51_100 | 723 | 311 | 412 | 43.02 | 48.79 | -5.77 | high | penalize | False |  | 33 |
| candidate_rank | top_10 | 678 | 289 | 389 | 42.63 | 48.79 | -6.16 | high | penalize | False |  | 74 |
| liquidity_score | none | 729 | 49 | 680 | 6.72 | 48.79 | -42.07 | high | penalize | False |  | 74 |
| news_risk_penalty | medium | 185 | 75 | 110 | 40.54 | 48.79 | -8.25 | medium | penalize | False |  | 63 |
| overextension_penalty | high | 1625 | 829 | 796 | 51.02 | 48.79 | 2.23 | high | neutral | False |  | 74 |
| volume_confirmation_score | negative | 20891 | 10554 | 10337 | 50.52 | 48.79 | 1.73 | high | neutral | False |  | 74 |
| reversal_risk_penalty | high | 1270 | 641 | 629 | 50.47 | 48.79 | 1.68 | high | neutral | False |  | 74 |
| liquidity_score | basic | 23741 | 11905 | 11836 | 50.15 | 48.79 | 1.36 | high | neutral | False |  | 74 |
| final_price_signal_score_v2 | score_30_40 | 17346 | 8685 | 8661 | 50.07 | 48.79 | 1.28 | high | neutral | False |  | 74 |
| candidate_rank | rank_101_plus | 27892 | 13737 | 14155 | 49.25 | 48.79 | 0.46 | high | neutral | False |  | 74 |
| selected_pick | broad_pool | 30074 | 14729 | 15345 | 48.98 | 48.79 | 0.19 | high | neutral | False |  | 79 |
| news_risk_penalty | none | 30514 | 14907 | 15607 | 48.85 | 48.79 | 0.06 | high | neutral | False |  | 74 |
| attention_noise_penalty | none | 29825 | 14570 | 15255 | 48.85 | 48.79 | 0.06 | high | neutral | False |  | 74 |
| reversal_risk_penalty | none | 23916 | 11677 | 12239 | 48.83 | 48.79 | 0.04 | high | neutral | False |  | 74 |
| score_version | v2_conservative_ranker | 31113 | 15176 | 15937 | 48.78 | 48.79 | -0.01 | high | neutral | False |  | 74 |
| overextension_penalty | none | 28294 | 13784 | 14510 | 48.72 | 48.79 | -0.07 | high | neutral | False |  | 74 |
| volume_confirmation_score | moderate | 3375 | 1638 | 1737 | 48.53 | 48.79 | -0.26 | high | neutral | False |  | 74 |
| reversal_risk_penalty | medium | 2897 | 1406 | 1491 | 48.53 | 48.79 | -0.26 | high | neutral | False |  | 74 |
| liquidity_score | confirmed | 6643 | 3222 | 3421 | 48.5 | 48.79 | -0.29 | high | neutral | False |  | 74 |
| final_price_signal_score_v2 | score_20_30 | 8619 | 4148 | 4471 | 48.13 | 48.79 | -0.66 | high | neutral | False |  | 74 |
| reversal_risk_penalty | low | 3030 | 1452 | 1578 | 47.92 | 48.79 | -0.87 | high | neutral | False |  | 74 |
| overextension_penalty | low | 675 | 320 | 355 | 47.41 | 48.79 | -1.38 | high | neutral | False |  | 73 |
| final_price_signal_score_v2 | score_lt_20 | 872 | 412 | 460 | 47.25 | 48.79 | -1.54 | high | neutral | False |  | 74 |
| final_price_signal_score_v2 | score_40_50 | 307 | 144 | 163 | 46.91 | 48.79 | -1.88 | high | neutral | False |  | 8 |
| news_risk_penalty | high | 414 | 194 | 220 | 46.86 | 48.79 | -1.93 | high | neutral | False |  | 71 |
| overextension_penalty | medium | 519 | 243 | 276 | 46.82 | 48.79 | -1.97 | high | neutral | False |  | 71 |
| candidate_rank | rank_11_20 | 620 | 289 | 331 | 46.61 | 48.79 | -2.18 | high | neutral | False |  | 72 |
| attention_noise_penalty | high | 1111 | 510 | 601 | 45.9 | 48.79 | -2.89 | high | neutral | False |  | 66 |
| candidate_rank | rank_21_50 | 1200 | 550 | 650 | 45.83 | 48.79 | -2.96 | high | neutral | False |  | 62 |
| score_version | legacy_or_unknown | 259 | 131 | 128 | 50.58 | 48.79 | 1.79 | medium | neutral | False |  | 5 |
| candidate_rank | missing | 259 | 131 | 128 | 50.58 | 48.79 | 1.79 | medium | neutral | False |  | 5 |
| final_price_signal_score_v2 | missing | 259 | 131 | 128 | 50.58 | 48.79 | 1.79 | medium | neutral | False |  | 5 |
| overextension_penalty | missing | 259 | 131 | 128 | 50.58 | 48.79 | 1.79 | medium | neutral | False |  | 5 |
| reversal_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.79 | 1.79 | medium | neutral | False |  | 5 |
| news_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.79 | 1.79 | medium | neutral | False |  | 5 |
| attention_noise_penalty | missing | 259 | 131 | 128 | 50.58 | 48.79 | 1.79 | medium | neutral | False |  | 5 |
| volume_confirmation_score | missing | 259 | 131 | 128 | 50.58 | 48.79 | 1.79 | medium | neutral | False |  | 5 |
| liquidity_score | missing | 259 | 131 | 128 | 50.58 | 48.79 | 1.79 | medium | neutral | False |  | 5 |