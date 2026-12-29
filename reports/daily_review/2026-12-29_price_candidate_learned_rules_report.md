# Price Candidate Learned Rules Report - 2026-12-29

This report learns diagnostic groups from deduped KIS price-candidate evaluations. It does not change score weights or place trades.

## Summary

- Source CSV: `data/processed/price_candidate_learned_rules_20261229.csv`
- Baseline evaluated count: **34411**
- Baseline success rate: **48.8%**
- Total rule rows: **44**
- Boost rules: **0**
- Penalize rules: **10**
- Watch rules: **0**
- Suspicious rules: **0**

Conservative activation uses at least 50 evaluated rows and +/-3 percentage points lift versus baseline.
Suspicious rules are diagnostic only and are not applied to scoring.

## Learned Rule Table

| rule_group | rule_value | evaluated_count | success_count | failure_count | success_rate | baseline_success_rate | lift_vs_baseline | confidence_level | recommended_action | suspicious_flag | suspicious_reason | date_coverage_count |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| candidate_rank | rank_21_50 | 1339 | 611 | 728 | 45.63 | 48.8 | -3.17 | high | penalize | False |  | 64 |
| selected_pick | selected | 1266 | 572 | 694 | 45.18 | 48.8 | -3.62 | high | penalize | False |  | 72 |
| volume_confirmation_score | high | 1878 | 844 | 1034 | 44.94 | 48.8 | -3.86 | high | penalize | False |  | 70 |
| final_price_signal_score_v2 | score_40_50 | 331 | 146 | 185 | 44.11 | 48.8 | -4.69 | high | penalize | False |  | 8 |
| final_price_signal_score_v2 | score_50_plus | 5748 | 2517 | 3231 | 43.79 | 48.8 | -5.01 | high | penalize | False |  | 73 |
| volume_confirmation_score | none | 5811 | 2526 | 3285 | 43.47 | 48.8 | -5.33 | high | penalize | False |  | 73 |
| candidate_rank | top_10 | 658 | 286 | 372 | 43.47 | 48.8 | -5.33 | high | penalize | False |  | 72 |
| candidate_rank | rank_51_100 | 1182 | 506 | 676 | 42.81 | 48.8 | -5.99 | high | penalize | False |  | 40 |
| liquidity_score | none | 710 | 48 | 662 | 6.76 | 48.8 | -42.04 | high | penalize | False |  | 73 |
| news_risk_penalty | medium | 192 | 79 | 113 | 41.15 | 48.8 | -7.65 | medium | penalize | False |  | 62 |
| overextension_penalty | high | 1772 | 908 | 864 | 51.24 | 48.8 | 2.44 | high | neutral | False |  | 73 |
| volume_confirmation_score | negative | 22418 | 11362 | 11056 | 50.68 | 48.8 | 1.88 | high | neutral | False |  | 73 |
| final_price_signal_score_v2 | score_30_40 | 18532 | 9353 | 9179 | 50.47 | 48.8 | 1.67 | high | neutral | False |  | 73 |
| liquidity_score | basic | 25529 | 12842 | 12687 | 50.3 | 48.8 | 1.5 | high | neutral | False |  | 73 |
| reversal_risk_penalty | high | 1237 | 621 | 616 | 50.2 | 48.8 | 1.4 | high | neutral | False |  | 73 |
| news_risk_penalty | high | 403 | 199 | 204 | 49.38 | 48.8 | 0.58 | high | neutral | False |  | 69 |
| candidate_rank | rank_101_plus | 30365 | 14973 | 15392 | 49.31 | 48.8 | 0.51 | high | neutral | False |  | 73 |
| reversal_risk_penalty | medium | 3081 | 1518 | 1563 | 49.27 | 48.8 | 0.47 | high | neutral | False |  | 73 |
| reversal_risk_penalty | low | 3345 | 1644 | 1701 | 49.15 | 48.8 | 0.35 | high | neutral | False |  | 73 |
| selected_pick | broad_pool | 33145 | 16221 | 16924 | 48.94 | 48.8 | 0.14 | high | neutral | False |  | 78 |
| news_risk_penalty | none | 33557 | 16384 | 17173 | 48.82 | 48.8 | 0.02 | high | neutral | False |  | 73 |
| attention_noise_penalty | none | 32742 | 15983 | 16759 | 48.81 | 48.8 | 0.01 | high | neutral | False |  | 73 |
| score_version | v2_conservative_ranker | 34152 | 16662 | 17490 | 48.79 | 48.8 | -0.01 | high | neutral | False |  | 73 |
| final_price_signal_score_v2 | score_20_30 | 8699 | 4244 | 4455 | 48.79 | 48.8 | -0.01 | high | neutral | False |  | 73 |
| overextension_penalty | none | 30905 | 15067 | 15838 | 48.75 | 48.8 | -0.05 | high | neutral | False |  | 73 |
| reversal_risk_penalty | none | 26489 | 12879 | 13610 | 48.62 | 48.8 | -0.18 | high | neutral | False |  | 73 |
| attention_noise_penalty | high | 1199 | 575 | 624 | 47.96 | 48.8 | -0.84 | high | neutral | False |  | 68 |
| final_price_signal_score_v2 | score_lt_20 | 842 | 402 | 440 | 47.74 | 48.8 | -1.06 | high | neutral | False |  | 73 |
| volume_confirmation_score | moderate | 4045 | 1930 | 2115 | 47.71 | 48.8 | -1.09 | high | neutral | False |  | 73 |
| liquidity_score | confirmed | 7913 | 3772 | 4141 | 47.67 | 48.8 | -1.13 | high | neutral | False |  | 73 |
| candidate_rank | rank_11_20 | 608 | 286 | 322 | 47.04 | 48.8 | -1.76 | high | neutral | False |  | 69 |
| overextension_penalty | medium | 631 | 296 | 335 | 46.91 | 48.8 | -1.89 | high | neutral | False |  | 69 |
| overextension_penalty | low | 844 | 391 | 453 | 46.33 | 48.8 | -2.47 | high | neutral | False |  | 72 |
| attention_noise_penalty | medium | 61 | 30 | 31 | 49.18 | 48.8 | 0.38 | low | neutral | False |  | 36 |
| score_version | legacy_or_unknown | 259 | 131 | 128 | 50.58 | 48.8 | 1.78 | medium | neutral | False |  | 5 |
| candidate_rank | missing | 259 | 131 | 128 | 50.58 | 48.8 | 1.78 | medium | neutral | False |  | 5 |
| final_price_signal_score_v2 | missing | 259 | 131 | 128 | 50.58 | 48.8 | 1.78 | medium | neutral | False |  | 5 |
| overextension_penalty | missing | 259 | 131 | 128 | 50.58 | 48.8 | 1.78 | medium | neutral | False |  | 5 |
| reversal_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.8 | 1.78 | medium | neutral | False |  | 5 |
| news_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.8 | 1.78 | medium | neutral | False |  | 5 |
| attention_noise_penalty | missing | 259 | 131 | 128 | 50.58 | 48.8 | 1.78 | medium | neutral | False |  | 5 |
| volume_confirmation_score | missing | 259 | 131 | 128 | 50.58 | 48.8 | 1.78 | medium | neutral | False |  | 5 |
| liquidity_score | missing | 259 | 131 | 128 | 50.58 | 48.8 | 1.78 | medium | neutral | False |  | 5 |
| attention_noise_penalty | low | 150 | 74 | 76 | 49.33 | 48.8 | 0.53 | medium | neutral | False |  | 60 |