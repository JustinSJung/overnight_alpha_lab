# Price Candidate Learned Rules Report - 2026-12-03

This report learns diagnostic groups from deduped KIS price-candidate evaluations. It does not change score weights or place trades.

## Summary

- Source CSV: `data/processed/price_candidate_learned_rules_20261203.csv`
- Baseline evaluated count: **31235**
- Baseline success rate: **49.03%**
- Total rule rows: **45**
- Boost rules: **2**
- Penalize rules: **11**
- Watch rules: **1**
- Suspicious rules: **1**

Conservative activation uses at least 50 evaluated rows and +/-3 percentage points lift versus baseline.
Suspicious rules are diagnostic only and are not applied to scoring.

## Learned Rule Table

| rule_group | rule_value | evaluated_count | success_count | failure_count | success_rate | baseline_success_rate | lift_vs_baseline | confidence_level | recommended_action | suspicious_flag | suspicious_reason | date_coverage_count |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| attention_noise_penalty | medium | 53 | 29 | 24 | 54.72 | 49.03 | 5.69 | low | boost | False |  | 30 |
| attention_noise_penalty | low | 128 | 67 | 61 | 52.34 | 49.03 | 3.31 | medium | boost | False |  | 47 |
| news_risk_penalty | high | 408 | 186 | 222 | 45.59 | 49.03 | -3.44 | high | penalize | False |  | 70 |
| final_price_signal_score_v2 | score_40_50 | 300 | 136 | 164 | 45.33 | 49.03 | -3.7 | high | penalize | False |  | 8 |
| candidate_rank | rank_21_50 | 1174 | 531 | 643 | 45.23 | 49.03 | -3.8 | high | penalize | False |  | 63 |
| final_price_signal_score_v2 | score_50_plus | 3509 | 1576 | 1933 | 44.91 | 49.03 | -4.12 | high | penalize | False |  | 75 |
| volume_confirmation_score | high | 1366 | 610 | 756 | 44.66 | 49.03 | -4.37 | high | penalize | False |  | 73 |
| selected_pick | selected | 1327 | 589 | 738 | 44.39 | 49.03 | -4.64 | high | penalize | False |  | 75 |
| volume_confirmation_score | none | 5250 | 2285 | 2965 | 43.52 | 49.03 | -5.51 | high | penalize | False |  | 75 |
| candidate_rank | top_10 | 697 | 297 | 400 | 42.61 | 49.03 | -6.42 | high | penalize | False |  | 75 |
| candidate_rank | rank_51_100 | 646 | 272 | 374 | 42.11 | 49.03 | -6.92 | high | penalize | False |  | 32 |
| liquidity_score | none | 737 | 49 | 688 | 6.65 | 49.03 | -42.38 | high | penalize | False |  | 75 |
| news_risk_penalty | medium | 198 | 84 | 114 | 42.42 | 49.03 | -6.61 | medium | penalize | False |  | 65 |
| volume_confirmation_score | negative | 21160 | 10728 | 10432 | 50.7 | 49.03 | 1.67 | high | neutral | False |  | 75 |
| overextension_penalty | high | 1625 | 822 | 803 | 50.58 | 49.03 | 1.55 | high | neutral | False |  | 75 |
| liquidity_score | basic | 23959 | 12088 | 11871 | 50.45 | 49.03 | 1.42 | high | neutral | False |  | 75 |
| reversal_risk_penalty | high | 1286 | 648 | 638 | 50.39 | 49.03 | 1.36 | high | neutral | False |  | 75 |
| final_price_signal_score_v2 | score_30_40 | 17450 | 8770 | 8680 | 50.26 | 49.03 | 1.23 | high | neutral | False |  | 75 |
| candidate_rank | rank_101_plus | 27829 | 13793 | 14036 | 49.56 | 49.03 | 0.53 | high | neutral | False |  | 75 |
| selected_pick | broad_pool | 29908 | 14727 | 15181 | 49.24 | 49.03 | 0.21 | high | neutral | False |  | 80 |
| reversal_risk_penalty | none | 23786 | 11709 | 12077 | 49.23 | 49.03 | 0.2 | high | neutral | False |  | 75 |
| news_risk_penalty | none | 30368 | 14914 | 15454 | 49.11 | 49.03 | 0.08 | high | neutral | False |  | 75 |
| attention_noise_penalty | none | 29647 | 14548 | 15099 | 49.07 | 49.03 | 0.04 | high | neutral | False |  | 75 |
| score_version | v2_conservative_ranker | 30976 | 15185 | 15791 | 49.02 | 49.03 | -0.01 | high | neutral | False |  | 75 |
| overextension_penalty | none | 28224 | 13821 | 14403 | 48.97 | 49.03 | -0.06 | high | neutral | False |  | 75 |
| volume_confirmation_score | moderate | 3200 | 1562 | 1638 | 48.81 | 49.03 | -0.22 | high | neutral | False |  | 75 |
| reversal_risk_penalty | medium | 2887 | 1405 | 1482 | 48.67 | 49.03 | -0.36 | high | neutral | False |  | 75 |
| liquidity_score | confirmed | 6280 | 3048 | 3232 | 48.54 | 49.03 | -0.49 | high | neutral | False |  | 75 |
| final_price_signal_score_v2 | score_20_30 | 8812 | 4272 | 4540 | 48.48 | 49.03 | -0.55 | high | neutral | False |  | 75 |
| overextension_penalty | medium | 479 | 232 | 247 | 48.43 | 49.03 | -0.6 | high | neutral | False |  | 73 |
| overextension_penalty | low | 648 | 310 | 338 | 47.84 | 49.03 | -1.19 | high | neutral | False |  | 74 |
| final_price_signal_score_v2 | score_lt_20 | 905 | 431 | 474 | 47.62 | 49.03 | -1.41 | high | neutral | False |  | 75 |
| reversal_risk_penalty | low | 3017 | 1423 | 1594 | 47.17 | 49.03 | -1.86 | high | neutral | False |  | 75 |
| attention_noise_penalty | high | 1148 | 541 | 607 | 47.13 | 49.03 | -1.9 | high | neutral | False |  | 66 |
| candidate_rank | rank_11_20 | 630 | 292 | 338 | 46.35 | 49.03 | -2.68 | high | neutral | False |  | 73 |
| score_version | legacy_or_unknown | 259 | 131 | 128 | 50.58 | 49.03 | 1.55 | medium | neutral | False |  | 5 |
| candidate_rank | missing | 259 | 131 | 128 | 50.58 | 49.03 | 1.55 | medium | neutral | False |  | 5 |
| final_price_signal_score_v2 | missing | 259 | 131 | 128 | 50.58 | 49.03 | 1.55 | medium | neutral | False |  | 5 |
| overextension_penalty | missing | 259 | 131 | 128 | 50.58 | 49.03 | 1.55 | medium | neutral | False |  | 5 |
| reversal_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 49.03 | 1.55 | medium | neutral | False |  | 5 |
| news_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 49.03 | 1.55 | medium | neutral | False |  | 5 |
| attention_noise_penalty | missing | 259 | 131 | 128 | 50.58 | 49.03 | 1.55 | medium | neutral | False |  | 5 |
| volume_confirmation_score | missing | 259 | 131 | 128 | 50.58 | 49.03 | 1.55 | medium | neutral | False |  | 5 |
| liquidity_score | missing | 259 | 131 | 128 | 50.58 | 49.03 | 1.55 | medium | neutral | False |  | 5 |
| news_risk_penalty | low | 2 | 1 | 1 | 50.0 | 49.03 | 0.97 | insufficient | watch | True | only_one_or_two_signal_dates | 1 |