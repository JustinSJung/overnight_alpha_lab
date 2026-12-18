# Price Candidate Learned Rules Report - 2026-12-18

This report learns diagnostic groups from deduped KIS price-candidate evaluations. It does not change score weights or place trades.

## Summary

- Source CSV: `data/processed/price_candidate_learned_rules_20261218.csv`
- Baseline evaluated count: **33465**
- Baseline success rate: **48.93%**
- Total rule rows: **44**
- Boost rules: **1**
- Penalize rules: **10**
- Watch rules: **0**
- Suspicious rules: **0**

Conservative activation uses at least 50 evaluated rows and +/-3 percentage points lift versus baseline.
Suspicious rules are diagnostic only and are not applied to scoring.

## Learned Rule Table

| rule_group | rule_value | evaluated_count | success_count | failure_count | success_rate | baseline_success_rate | lift_vs_baseline | confidence_level | recommended_action | suspicious_flag | suspicious_reason | date_coverage_count |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| attention_noise_penalty | medium | 56 | 30 | 26 | 53.57 | 48.93 | 4.64 | low | boost | False |  | 32 |
| volume_confirmation_score | high | 1692 | 777 | 915 | 45.92 | 48.93 | -3.01 | high | penalize | False |  | 72 |
| selected_pick | selected | 1298 | 592 | 706 | 45.61 | 48.93 | -3.32 | high | penalize | False |  | 74 |
| final_price_signal_score_v2 | score_40_50 | 320 | 144 | 176 | 45.0 | 48.93 | -3.93 | high | penalize | False |  | 9 |
| candidate_rank | rank_21_50 | 1222 | 547 | 675 | 44.76 | 48.93 | -4.17 | high | penalize | False |  | 63 |
| candidate_rank | top_10 | 680 | 303 | 377 | 44.56 | 48.93 | -4.37 | high | penalize | False |  | 73 |
| final_price_signal_score_v2 | score_50_plus | 4849 | 2127 | 2722 | 43.86 | 48.93 | -5.07 | high | penalize | False |  | 75 |
| volume_confirmation_score | none | 5599 | 2419 | 3180 | 43.2 | 48.93 | -5.73 | high | penalize | False |  | 75 |
| candidate_rank | rank_51_100 | 952 | 404 | 548 | 42.44 | 48.93 | -6.49 | high | penalize | False |  | 36 |
| liquidity_score | none | 713 | 46 | 667 | 6.45 | 48.93 | -42.48 | high | penalize | False |  | 75 |
| news_risk_penalty | medium | 192 | 81 | 111 | 42.19 | 48.93 | -6.74 | medium | penalize | False |  | 61 |
| reversal_risk_penalty | high | 1235 | 634 | 601 | 51.34 | 48.93 | 2.41 | high | neutral | False |  | 75 |
| volume_confirmation_score | negative | 22145 | 11248 | 10897 | 50.79 | 48.93 | 1.86 | high | neutral | False |  | 75 |
| overextension_penalty | high | 1638 | 828 | 810 | 50.55 | 48.93 | 1.62 | high | neutral | False |  | 75 |
| final_price_signal_score_v2 | score_30_40 | 18235 | 9216 | 9019 | 50.54 | 48.93 | 1.61 | high | neutral | False |  | 75 |
| liquidity_score | basic | 25136 | 12672 | 12464 | 50.41 | 48.93 | 1.48 | high | neutral | False |  | 75 |
| candidate_rank | rank_101_plus | 29734 | 14701 | 15033 | 49.44 | 48.93 | 0.51 | high | neutral | False |  | 75 |
| reversal_risk_penalty | medium | 3031 | 1489 | 1542 | 49.13 | 48.93 | 0.2 | high | neutral | False |  | 75 |
| selected_pick | broad_pool | 32167 | 15783 | 16384 | 49.07 | 48.93 | 0.14 | high | neutral | False |  | 80 |
| news_risk_penalty | none | 32608 | 15968 | 16640 | 48.97 | 48.93 | 0.04 | high | neutral | False |  | 75 |
| attention_noise_penalty | none | 31825 | 15586 | 16239 | 48.97 | 48.93 | 0.04 | high | neutral | False |  | 75 |
| overextension_penalty | none | 30202 | 14784 | 15418 | 48.95 | 48.93 | 0.02 | high | neutral | False |  | 75 |
| score_version | v2_conservative_ranker | 33206 | 16244 | 16962 | 48.92 | 48.93 | -0.01 | high | neutral | False |  | 75 |
| reversal_risk_penalty | none | 25582 | 12501 | 13081 | 48.87 | 48.93 | -0.06 | high | neutral | False |  | 75 |
| final_price_signal_score_v2 | score_20_30 | 8925 | 4341 | 4584 | 48.64 | 48.93 | -0.29 | high | neutral | False |  | 75 |
| reversal_risk_penalty | low | 3358 | 1620 | 1738 | 48.24 | 48.93 | -0.69 | high | neutral | False |  | 75 |
| news_risk_penalty | high | 406 | 195 | 211 | 48.03 | 48.93 | -0.9 | high | neutral | False |  | 69 |
| liquidity_score | confirmed | 7357 | 3526 | 3831 | 47.93 | 48.93 | -1.0 | high | neutral | False |  | 75 |
| volume_confirmation_score | moderate | 3770 | 1800 | 1970 | 47.75 | 48.93 | -1.18 | high | neutral | False |  | 75 |
| final_price_signal_score_v2 | score_lt_20 | 877 | 416 | 461 | 47.43 | 48.93 | -1.5 | high | neutral | False |  | 75 |
| attention_noise_penalty | high | 1189 | 561 | 628 | 47.18 | 48.93 | -1.75 | high | neutral | False |  | 70 |
| candidate_rank | rank_11_20 | 618 | 289 | 329 | 46.76 | 48.93 | -2.17 | high | neutral | False |  | 72 |
| overextension_penalty | medium | 589 | 275 | 314 | 46.69 | 48.93 | -2.24 | high | neutral | False |  | 73 |
| overextension_penalty | low | 777 | 357 | 420 | 45.95 | 48.93 | -2.98 | high | neutral | False |  | 75 |
| score_version | legacy_or_unknown | 259 | 131 | 128 | 50.58 | 48.93 | 1.65 | medium | neutral | False |  | 5 |
| candidate_rank | missing | 259 | 131 | 128 | 50.58 | 48.93 | 1.65 | medium | neutral | False |  | 5 |
| final_price_signal_score_v2 | missing | 259 | 131 | 128 | 50.58 | 48.93 | 1.65 | medium | neutral | False |  | 5 |
| overextension_penalty | missing | 259 | 131 | 128 | 50.58 | 48.93 | 1.65 | medium | neutral | False |  | 5 |
| reversal_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.93 | 1.65 | medium | neutral | False |  | 5 |
| news_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.93 | 1.65 | medium | neutral | False |  | 5 |
| attention_noise_penalty | missing | 259 | 131 | 128 | 50.58 | 48.93 | 1.65 | medium | neutral | False |  | 5 |
| volume_confirmation_score | missing | 259 | 131 | 128 | 50.58 | 48.93 | 1.65 | medium | neutral | False |  | 5 |
| liquidity_score | missing | 259 | 131 | 128 | 50.58 | 48.93 | 1.65 | medium | neutral | False |  | 5 |
| attention_noise_penalty | low | 136 | 67 | 69 | 49.26 | 48.93 | 0.33 | medium | neutral | False |  | 55 |