# Price Candidate Learned Rules Report - 2026-12-25

This report learns diagnostic groups from deduped KIS price-candidate evaluations. It does not change score weights or place trades.

## Summary

- Source CSV: `data/processed/price_candidate_learned_rules_20261225.csv`
- Baseline evaluated count: **33915**
- Baseline success rate: **48.83%**
- Total rule rows: **44**
- Boost rules: **0**
- Penalize rules: **8**
- Watch rules: **0**
- Suspicious rules: **0**

Conservative activation uses at least 50 evaluated rows and +/-3 percentage points lift versus baseline.
Suspicious rules are diagnostic only and are not applied to scoring.

## Learned Rule Table

| rule_group | rule_value | evaluated_count | success_count | failure_count | success_rate | baseline_success_rate | lift_vs_baseline | confidence_level | recommended_action | suspicious_flag | suspicious_reason | date_coverage_count |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| overextension_penalty | low | 817 | 374 | 443 | 45.78 | 48.83 | -3.05 | high | penalize | False |  | 72 |
| final_price_signal_score_v2 | score_40_50 | 329 | 150 | 179 | 45.59 | 48.83 | -3.24 | high | penalize | False |  | 9 |
| candidate_rank | top_10 | 648 | 294 | 354 | 45.37 | 48.83 | -3.46 | high | penalize | False |  | 72 |
| final_price_signal_score_v2 | score_50_plus | 5403 | 2421 | 2982 | 44.81 | 48.83 | -4.02 | high | penalize | False |  | 73 |
| volume_confirmation_score | none | 5729 | 2490 | 3239 | 43.46 | 48.83 | -5.37 | high | penalize | False |  | 73 |
| candidate_rank | rank_51_100 | 1121 | 484 | 637 | 43.18 | 48.83 | -5.65 | high | penalize | False |  | 39 |
| liquidity_score | none | 710 | 45 | 665 | 6.34 | 48.83 | -42.49 | high | penalize | False |  | 73 |
| news_risk_penalty | medium | 198 | 84 | 114 | 42.42 | 48.83 | -6.41 | medium | penalize | False |  | 63 |
| overextension_penalty | high | 1751 | 901 | 850 | 51.46 | 48.83 | 2.63 | high | neutral | False |  | 73 |
| news_risk_penalty | high | 388 | 196 | 192 | 50.52 | 48.83 | 1.69 | high | neutral | False |  | 66 |
| volume_confirmation_score | negative | 22208 | 11215 | 10993 | 50.5 | 48.83 | 1.67 | high | neutral | False |  | 73 |
| final_price_signal_score_v2 | score_30_40 | 18389 | 9256 | 9133 | 50.33 | 48.83 | 1.5 | high | neutral | False |  | 73 |
| liquidity_score | basic | 25242 | 12663 | 12579 | 50.17 | 48.83 | 1.34 | high | neutral | False |  | 73 |
| reversal_risk_penalty | high | 1279 | 638 | 641 | 49.88 | 48.83 | 1.05 | high | neutral | False |  | 73 |
| candidate_rank | rank_101_plus | 29986 | 14769 | 15217 | 49.25 | 48.83 | 0.42 | high | neutral | False |  | 73 |
| reversal_risk_penalty | medium | 3100 | 1518 | 1582 | 48.97 | 48.83 | 0.14 | high | neutral | False |  | 73 |
| selected_pick | broad_pool | 32671 | 15984 | 16687 | 48.92 | 48.83 | 0.09 | high | neutral | False |  | 78 |
| attention_noise_penalty | none | 32231 | 15753 | 16478 | 48.88 | 48.83 | 0.05 | high | neutral | False |  | 73 |
| news_risk_penalty | none | 33070 | 16148 | 16922 | 48.83 | 48.83 | 0.0 | high | neutral | False |  | 73 |
| score_version | v2_conservative_ranker | 33656 | 16428 | 17228 | 48.81 | 48.83 | -0.02 | high | neutral | False |  | 73 |
| overextension_penalty | none | 30464 | 14862 | 15602 | 48.79 | 48.83 | -0.04 | high | neutral | False |  | 73 |
| reversal_risk_penalty | low | 3341 | 1630 | 1711 | 48.79 | 48.83 | -0.04 | high | neutral | False |  | 73 |
| reversal_risk_penalty | none | 25936 | 12642 | 13294 | 48.74 | 48.83 | -0.09 | high | neutral | False |  | 73 |
| final_price_signal_score_v2 | score_20_30 | 8658 | 4194 | 4464 | 48.44 | 48.83 | -0.39 | high | neutral | False |  | 73 |
| liquidity_score | confirmed | 7704 | 3720 | 3984 | 48.29 | 48.83 | -0.54 | high | neutral | False |  | 73 |
| volume_confirmation_score | moderate | 3921 | 1888 | 2033 | 48.15 | 48.83 | -0.68 | high | neutral | False |  | 73 |
| attention_noise_penalty | high | 1219 | 575 | 644 | 47.17 | 48.83 | -1.66 | high | neutral | False |  | 69 |
| candidate_rank | rank_11_20 | 596 | 281 | 315 | 47.15 | 48.83 | -1.68 | high | neutral | False |  | 70 |
| overextension_penalty | medium | 624 | 291 | 333 | 46.63 | 48.83 | -2.2 | high | neutral | False |  | 71 |
| volume_confirmation_score | high | 1798 | 835 | 963 | 46.44 | 48.83 | -2.39 | high | neutral | False |  | 71 |
| final_price_signal_score_v2 | score_lt_20 | 877 | 407 | 470 | 46.41 | 48.83 | -2.42 | high | neutral | False |  | 73 |
| selected_pick | selected | 1244 | 575 | 669 | 46.22 | 48.83 | -2.61 | high | neutral | False |  | 72 |
| candidate_rank | rank_21_50 | 1305 | 600 | 705 | 45.98 | 48.83 | -2.85 | high | neutral | False |  | 64 |
| attention_noise_penalty | medium | 58 | 28 | 30 | 48.28 | 48.83 | -0.55 | low | neutral | False |  | 33 |
| score_version | legacy_or_unknown | 259 | 131 | 128 | 50.58 | 48.83 | 1.75 | medium | neutral | False |  | 5 |
| candidate_rank | missing | 259 | 131 | 128 | 50.58 | 48.83 | 1.75 | medium | neutral | False |  | 5 |
| final_price_signal_score_v2 | missing | 259 | 131 | 128 | 50.58 | 48.83 | 1.75 | medium | neutral | False |  | 5 |
| overextension_penalty | missing | 259 | 131 | 128 | 50.58 | 48.83 | 1.75 | medium | neutral | False |  | 5 |
| reversal_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.83 | 1.75 | medium | neutral | False |  | 5 |
| news_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.83 | 1.75 | medium | neutral | False |  | 5 |
| attention_noise_penalty | missing | 259 | 131 | 128 | 50.58 | 48.83 | 1.75 | medium | neutral | False |  | 5 |
| volume_confirmation_score | missing | 259 | 131 | 128 | 50.58 | 48.83 | 1.75 | medium | neutral | False |  | 5 |
| liquidity_score | missing | 259 | 131 | 128 | 50.58 | 48.83 | 1.75 | medium | neutral | False |  | 5 |
| attention_noise_penalty | low | 148 | 72 | 76 | 48.65 | 48.83 | -0.18 | medium | neutral | False |  | 58 |