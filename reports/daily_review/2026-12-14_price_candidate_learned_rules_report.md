# Price Candidate Learned Rules Report - 2026-12-14

This report learns diagnostic groups from deduped KIS price-candidate evaluations. It does not change score weights or place trades.

## Summary

- Source CSV: `data/processed/price_candidate_learned_rules_20261214.csv`
- Baseline evaluated count: **32706**
- Baseline success rate: **49.01%**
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
| attention_noise_penalty | medium | 56 | 32 | 24 | 57.14 | 49.01 | 8.13 | low | boost | False |  | 31 |
| attention_noise_penalty | low | 135 | 71 | 64 | 52.59 | 49.01 | 3.58 | medium | boost | False |  | 53 |
| candidate_rank | rank_11_20 | 610 | 280 | 330 | 45.9 | 49.01 | -3.11 | high | penalize | False |  | 70 |
| candidate_rank | rank_21_50 | 1168 | 536 | 632 | 45.89 | 49.01 | -3.12 | high | penalize | False |  | 61 |
| selected_pick | selected | 1298 | 588 | 710 | 45.3 | 49.01 | -3.71 | high | penalize | False |  | 72 |
| candidate_rank | top_10 | 688 | 308 | 380 | 44.77 | 49.01 | -4.24 | high | penalize | False |  | 72 |
| final_price_signal_score_v2 | score_50_plus | 4490 | 2001 | 2489 | 44.57 | 49.01 | -4.44 | high | penalize | False |  | 73 |
| final_price_signal_score_v2 | score_40_50 | 323 | 140 | 183 | 43.34 | 49.01 | -5.67 | high | penalize | False |  | 8 |
| volume_confirmation_score | none | 5501 | 2366 | 3135 | 43.01 | 49.01 | -6.0 | high | penalize | False |  | 73 |
| candidate_rank | rank_51_100 | 854 | 360 | 494 | 42.15 | 49.01 | -6.86 | high | penalize | False |  | 33 |
| liquidity_score | none | 734 | 48 | 686 | 6.54 | 49.01 | -42.47 | high | penalize | False |  | 73 |
| news_risk_penalty | medium | 181 | 75 | 106 | 41.44 | 49.01 | -7.57 | medium | penalize | False |  | 62 |
| reversal_risk_penalty | high | 1271 | 648 | 623 | 50.98 | 49.01 | 1.97 | high | neutral | False |  | 73 |
| volume_confirmation_score | negative | 21688 | 11027 | 10661 | 50.84 | 49.01 | 1.83 | high | neutral | False |  | 73 |
| final_price_signal_score_v2 | score_30_40 | 17924 | 9053 | 8871 | 50.51 | 49.01 | 1.5 | high | neutral | False |  | 73 |
| liquidity_score | basic | 24622 | 12425 | 12197 | 50.46 | 49.01 | 1.45 | high | neutral | False |  | 73 |
| overextension_penalty | high | 1631 | 816 | 815 | 50.03 | 49.01 | 1.02 | high | neutral | False |  | 73 |
| candidate_rank | rank_101_plus | 29127 | 14413 | 14714 | 49.48 | 49.01 | 0.47 | high | neutral | False |  | 73 |
| selected_pick | broad_pool | 31408 | 15440 | 15968 | 49.16 | 49.01 | 0.15 | high | neutral | False |  | 78 |
| news_risk_penalty | none | 31856 | 15627 | 16229 | 49.06 | 49.01 | 0.05 | high | neutral | False |  | 73 |
| attention_noise_penalty | none | 31083 | 15239 | 15844 | 49.03 | 49.01 | 0.02 | high | neutral | False |  | 73 |
| overextension_penalty | none | 29509 | 14461 | 15048 | 49.01 | 49.01 | 0.0 | high | neutral | False |  | 73 |
| score_version | v2_conservative_ranker | 32447 | 15897 | 16550 | 48.99 | 49.01 | -0.02 | high | neutral | False |  | 73 |
| reversal_risk_penalty | none | 24946 | 12209 | 12737 | 48.94 | 49.01 | -0.07 | high | neutral | False |  | 73 |
| reversal_risk_penalty | medium | 2959 | 1447 | 1512 | 48.9 | 49.01 | -0.11 | high | neutral | False |  | 73 |
| reversal_risk_penalty | low | 3271 | 1593 | 1678 | 48.7 | 49.01 | -0.31 | high | neutral | False |  | 73 |
| final_price_signal_score_v2 | score_20_30 | 8816 | 4279 | 4537 | 48.54 | 49.01 | -0.47 | high | neutral | False |  | 73 |
| liquidity_score | confirmed | 7091 | 3424 | 3667 | 48.29 | 49.01 | -0.72 | high | neutral | False |  | 73 |
| volume_confirmation_score | moderate | 3628 | 1748 | 1880 | 48.18 | 49.01 | -0.83 | high | neutral | False |  | 73 |
| overextension_penalty | medium | 560 | 269 | 291 | 48.04 | 49.01 | -0.97 | high | neutral | False |  | 71 |
| news_risk_penalty | high | 410 | 195 | 215 | 47.56 | 49.01 | -1.45 | high | neutral | False |  | 69 |
| final_price_signal_score_v2 | score_lt_20 | 894 | 424 | 470 | 47.43 | 49.01 | -1.58 | high | neutral | False |  | 73 |
| attention_noise_penalty | high | 1173 | 555 | 618 | 47.31 | 49.01 | -1.7 | high | neutral | False |  | 67 |
| overextension_penalty | low | 747 | 351 | 396 | 46.99 | 49.01 | -2.02 | high | neutral | False |  | 73 |
| volume_confirmation_score | high | 1630 | 756 | 874 | 46.38 | 49.01 | -2.63 | high | neutral | False |  | 71 |
| score_version | legacy_or_unknown | 259 | 131 | 128 | 50.58 | 49.01 | 1.57 | medium | neutral | False |  | 5 |
| candidate_rank | missing | 259 | 131 | 128 | 50.58 | 49.01 | 1.57 | medium | neutral | False |  | 5 |
| final_price_signal_score_v2 | missing | 259 | 131 | 128 | 50.58 | 49.01 | 1.57 | medium | neutral | False |  | 5 |
| overextension_penalty | missing | 259 | 131 | 128 | 50.58 | 49.01 | 1.57 | medium | neutral | False |  | 5 |
| reversal_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 49.01 | 1.57 | medium | neutral | False |  | 5 |
| news_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 49.01 | 1.57 | medium | neutral | False |  | 5 |
| attention_noise_penalty | missing | 259 | 131 | 128 | 50.58 | 49.01 | 1.57 | medium | neutral | False |  | 5 |
| volume_confirmation_score | missing | 259 | 131 | 128 | 50.58 | 49.01 | 1.57 | medium | neutral | False |  | 5 |
| liquidity_score | missing | 259 | 131 | 128 | 50.58 | 49.01 | 1.57 | medium | neutral | False |  | 5 |