# Price Candidate Learned Rules Report - 2026-12-16

This report learns diagnostic groups from deduped KIS price-candidate evaluations. It does not change score weights or place trades.

## Summary

- Source CSV: `data/processed/price_candidate_learned_rules_20261216.csv`
- Baseline evaluated count: **33752**
- Baseline success rate: **49.0%**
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
| selected_pick | selected | 1335 | 609 | 726 | 45.62 | 49.0 | -3.38 | high | penalize | False |  | 74 |
| candidate_rank | rank_21_50 | 1243 | 564 | 679 | 45.37 | 49.0 | -3.63 | high | penalize | False |  | 63 |
| candidate_rank | top_10 | 693 | 312 | 381 | 45.02 | 49.0 | -3.98 | high | penalize | False |  | 74 |
| final_price_signal_score_v2 | score_50_plus | 4907 | 2176 | 2731 | 44.34 | 49.0 | -4.66 | high | penalize | False |  | 75 |
| volume_confirmation_score | none | 5706 | 2478 | 3228 | 43.43 | 49.0 | -5.57 | high | penalize | False |  | 75 |
| candidate_rank | rank_51_100 | 956 | 412 | 544 | 43.1 | 49.0 | -5.9 | high | penalize | False |  | 35 |
| liquidity_score | none | 727 | 48 | 679 | 6.6 | 49.0 | -42.4 | high | penalize | False |  | 75 |
| news_risk_penalty | medium | 192 | 78 | 114 | 40.62 | 49.0 | -8.38 | medium | penalize | False |  | 64 |
| volume_confirmation_score | negative | 22274 | 11323 | 10951 | 50.84 | 49.0 | 1.84 | high | neutral | False |  | 75 |
| reversal_risk_penalty | high | 1321 | 669 | 652 | 50.64 | 49.0 | 1.64 | high | neutral | False |  | 75 |
| final_price_signal_score_v2 | score_30_40 | 18279 | 9239 | 9040 | 50.54 | 49.0 | 1.54 | high | neutral | False |  | 75 |
| liquidity_score | basic | 25319 | 12777 | 12542 | 50.46 | 49.0 | 1.46 | high | neutral | False |  | 75 |
| overextension_penalty | high | 1738 | 870 | 868 | 50.06 | 49.0 | 1.06 | high | neutral | False |  | 75 |
| candidate_rank | rank_101_plus | 29959 | 14822 | 15137 | 49.47 | 49.0 | 0.47 | high | neutral | False |  | 75 |
| selected_pick | broad_pool | 32417 | 15929 | 16488 | 49.14 | 49.0 | 0.14 | high | neutral | False |  | 80 |
| attention_noise_penalty | none | 32091 | 15743 | 16348 | 49.06 | 49.0 | 0.06 | high | neutral | False |  | 75 |
| news_risk_penalty | none | 32885 | 16129 | 16756 | 49.05 | 49.0 | 0.05 | high | neutral | False |  | 75 |
| overextension_penalty | none | 30371 | 14887 | 15484 | 49.02 | 49.0 | 0.02 | high | neutral | False |  | 75 |
| score_version | v2_conservative_ranker | 33493 | 16407 | 17086 | 48.99 | 49.0 | -0.01 | high | neutral | False |  | 75 |
| reversal_risk_penalty | none | 25667 | 12571 | 13096 | 48.98 | 49.0 | -0.02 | high | neutral | False |  | 75 |
| reversal_risk_penalty | medium | 3112 | 1518 | 1594 | 48.78 | 49.0 | -0.22 | high | neutral | False |  | 75 |
| final_price_signal_score_v2 | score_20_30 | 9065 | 4408 | 4657 | 48.63 | 49.0 | -0.37 | high | neutral | False |  | 75 |
| reversal_risk_penalty | low | 3393 | 1649 | 1744 | 48.6 | 49.0 | -0.4 | high | neutral | False |  | 75 |
| liquidity_score | confirmed | 7447 | 3582 | 3865 | 48.1 | 49.0 | -0.9 | high | neutral | False |  | 75 |
| news_risk_penalty | high | 416 | 200 | 216 | 48.08 | 49.0 | -0.92 | high | neutral | False |  | 70 |
| volume_confirmation_score | moderate | 3798 | 1815 | 1983 | 47.79 | 49.0 | -1.21 | high | neutral | False |  | 75 |
| overextension_penalty | medium | 602 | 285 | 317 | 47.34 | 49.0 | -1.66 | high | neutral | False |  | 73 |
| final_price_signal_score_v2 | score_lt_20 | 921 | 435 | 486 | 47.23 | 49.0 | -1.77 | high | neutral | False |  | 75 |
| attention_noise_penalty | high | 1218 | 571 | 647 | 46.88 | 49.0 | -2.12 | high | neutral | False |  | 69 |
| overextension_penalty | low | 782 | 365 | 417 | 46.68 | 49.0 | -2.32 | high | neutral | False |  | 75 |
| final_price_signal_score_v2 | score_40_50 | 321 | 149 | 172 | 46.42 | 49.0 | -2.58 | high | neutral | False |  | 8 |
| candidate_rank | rank_11_20 | 642 | 297 | 345 | 46.26 | 49.0 | -2.74 | high | neutral | False |  | 72 |
| volume_confirmation_score | high | 1715 | 791 | 924 | 46.12 | 49.0 | -2.88 | high | neutral | False |  | 73 |
| attention_noise_penalty | medium | 54 | 27 | 27 | 50.0 | 49.0 | 1.0 | low | neutral | False |  | 31 |
| attention_noise_penalty | low | 130 | 66 | 64 | 50.77 | 49.0 | 1.77 | medium | neutral | False |  | 52 |
| score_version | legacy_or_unknown | 259 | 131 | 128 | 50.58 | 49.0 | 1.58 | medium | neutral | False |  | 5 |
| candidate_rank | missing | 259 | 131 | 128 | 50.58 | 49.0 | 1.58 | medium | neutral | False |  | 5 |
| final_price_signal_score_v2 | missing | 259 | 131 | 128 | 50.58 | 49.0 | 1.58 | medium | neutral | False |  | 5 |
| overextension_penalty | missing | 259 | 131 | 128 | 50.58 | 49.0 | 1.58 | medium | neutral | False |  | 5 |
| reversal_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 49.0 | 1.58 | medium | neutral | False |  | 5 |
| news_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 49.0 | 1.58 | medium | neutral | False |  | 5 |
| attention_noise_penalty | missing | 259 | 131 | 128 | 50.58 | 49.0 | 1.58 | medium | neutral | False |  | 5 |
| volume_confirmation_score | missing | 259 | 131 | 128 | 50.58 | 49.0 | 1.58 | medium | neutral | False |  | 5 |
| liquidity_score | missing | 259 | 131 | 128 | 50.58 | 49.0 | 1.58 | medium | neutral | False |  | 5 |