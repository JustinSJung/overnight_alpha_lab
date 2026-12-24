# Price Candidate Learned Rules Report - 2026-12-24

This report learns diagnostic groups from deduped KIS price-candidate evaluations. It does not change score weights or place trades.

## Summary

- Source CSV: `data/processed/price_candidate_learned_rules_20261224.csv`
- Baseline evaluated count: **34752**
- Baseline success rate: **48.73%**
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
| candidate_rank | top_10 | 678 | 310 | 368 | 45.72 | 48.73 | -3.01 | high | penalize | False |  | 73 |
| candidate_rank | rank_21_50 | 1336 | 610 | 726 | 45.66 | 48.73 | -3.07 | high | penalize | False |  | 65 |
| final_price_signal_score_v2 | score_40_50 | 345 | 156 | 189 | 45.22 | 48.73 | -3.51 | high | penalize | False |  | 9 |
| final_price_signal_score_v2 | score_50_plus | 5502 | 2461 | 3041 | 44.73 | 48.73 | -4.0 | high | penalize | False |  | 74 |
| candidate_rank | rank_51_100 | 1139 | 494 | 645 | 43.37 | 48.73 | -5.36 | high | penalize | False |  | 39 |
| volume_confirmation_score | none | 5869 | 2536 | 3333 | 43.21 | 48.73 | -5.52 | high | penalize | False |  | 74 |
| liquidity_score | none | 736 | 48 | 688 | 6.52 | 48.73 | -42.21 | high | penalize | False |  | 74 |
| news_risk_penalty | medium | 196 | 84 | 112 | 42.86 | 48.73 | -5.87 | medium | penalize | False |  | 64 |
| overextension_penalty | high | 1818 | 932 | 886 | 51.27 | 48.73 | 2.54 | high | neutral | False |  | 74 |
| volume_confirmation_score | negative | 22746 | 11475 | 11271 | 50.45 | 48.73 | 1.72 | high | neutral | False |  | 74 |
| final_price_signal_score_v2 | score_30_40 | 18871 | 9488 | 9383 | 50.28 | 48.73 | 1.55 | high | neutral | False |  | 74 |
| liquidity_score | basic | 25872 | 12955 | 12917 | 50.07 | 48.73 | 1.34 | high | neutral | False |  | 74 |
| reversal_risk_penalty | high | 1280 | 640 | 640 | 50.0 | 48.73 | 1.27 | high | neutral | False |  | 74 |
| candidate_rank | rank_101_plus | 30725 | 15105 | 15620 | 49.16 | 48.73 | 0.43 | high | neutral | False |  | 74 |
| reversal_risk_penalty | low | 3468 | 1700 | 1768 | 49.02 | 48.73 | 0.29 | high | neutral | False |  | 74 |
| selected_pick | broad_pool | 33459 | 16340 | 17119 | 48.84 | 48.73 | 0.11 | high | neutral | False |  | 79 |
| news_risk_penalty | high | 410 | 200 | 210 | 48.78 | 48.73 | 0.05 | high | neutral | False |  | 69 |
| attention_noise_penalty | none | 33065 | 16126 | 16939 | 48.77 | 48.73 | 0.04 | high | neutral | False |  | 74 |
| news_risk_penalty | none | 33887 | 16519 | 17368 | 48.75 | 48.73 | 0.02 | high | neutral | False |  | 74 |
| score_version | v2_conservative_ranker | 34493 | 16803 | 17690 | 48.71 | 48.73 | -0.02 | high | neutral | False |  | 74 |
| overextension_penalty | none | 31192 | 15178 | 16014 | 48.66 | 48.73 | -0.07 | high | neutral | False |  | 74 |
| reversal_risk_penalty | none | 26552 | 12912 | 13640 | 48.63 | 48.73 | -0.1 | high | neutral | False |  | 74 |
| reversal_risk_penalty | medium | 3193 | 1551 | 1642 | 48.58 | 48.73 | -0.15 | high | neutral | False |  | 74 |
| final_price_signal_score_v2 | score_20_30 | 8914 | 4300 | 4614 | 48.24 | 48.73 | -0.49 | high | neutral | False |  | 74 |
| liquidity_score | confirmed | 7885 | 3800 | 4085 | 48.19 | 48.73 | -0.54 | high | neutral | False |  | 74 |
| volume_confirmation_score | moderate | 4034 | 1940 | 2094 | 48.09 | 48.73 | -0.64 | high | neutral | False |  | 74 |
| overextension_penalty | medium | 638 | 304 | 334 | 47.65 | 48.73 | -1.08 | high | neutral | False |  | 72 |
| attention_noise_penalty | high | 1222 | 576 | 646 | 47.14 | 48.73 | -1.59 | high | neutral | False |  | 70 |
| final_price_signal_score_v2 | score_lt_20 | 861 | 398 | 463 | 46.23 | 48.73 | -2.5 | high | neutral | False |  | 74 |
| volume_confirmation_score | high | 1844 | 852 | 992 | 46.2 | 48.73 | -2.53 | high | neutral | False |  | 71 |
| candidate_rank | rank_11_20 | 615 | 284 | 331 | 46.18 | 48.73 | -2.55 | high | neutral | False |  | 71 |
| overextension_penalty | low | 845 | 389 | 456 | 46.04 | 48.73 | -2.69 | high | neutral | False |  | 74 |
| selected_pick | selected | 1293 | 594 | 699 | 45.94 | 48.73 | -2.79 | high | neutral | False |  | 73 |
| attention_noise_penalty | medium | 58 | 29 | 29 | 50.0 | 48.73 | 1.27 | low | neutral | False |  | 34 |
| score_version | legacy_or_unknown | 259 | 131 | 128 | 50.58 | 48.73 | 1.85 | medium | neutral | False |  | 5 |
| candidate_rank | missing | 259 | 131 | 128 | 50.58 | 48.73 | 1.85 | medium | neutral | False |  | 5 |
| final_price_signal_score_v2 | missing | 259 | 131 | 128 | 50.58 | 48.73 | 1.85 | medium | neutral | False |  | 5 |
| overextension_penalty | missing | 259 | 131 | 128 | 50.58 | 48.73 | 1.85 | medium | neutral | False |  | 5 |
| reversal_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.73 | 1.85 | medium | neutral | False |  | 5 |
| news_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.73 | 1.85 | medium | neutral | False |  | 5 |
| attention_noise_penalty | missing | 259 | 131 | 128 | 50.58 | 48.73 | 1.85 | medium | neutral | False |  | 5 |
| volume_confirmation_score | missing | 259 | 131 | 128 | 50.58 | 48.73 | 1.85 | medium | neutral | False |  | 5 |
| liquidity_score | missing | 259 | 131 | 128 | 50.58 | 48.73 | 1.85 | medium | neutral | False |  | 5 |
| attention_noise_penalty | low | 148 | 72 | 76 | 48.65 | 48.73 | -0.08 | medium | neutral | False |  | 58 |