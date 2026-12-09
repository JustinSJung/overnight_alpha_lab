# Price Candidate Learned Rules Report - 2026-12-09

This report learns diagnostic groups from deduped KIS price-candidate evaluations. It does not change score weights or place trades.

## Summary

- Source CSV: `data/processed/price_candidate_learned_rules_20261209.csv`
- Baseline evaluated count: **31988**
- Baseline success rate: **48.91%**
- Total rule rows: **44**
- Boost rules: **2**
- Penalize rules: **11**
- Watch rules: **0**
- Suspicious rules: **0**

Conservative activation uses at least 50 evaluated rows and +/-3 percentage points lift versus baseline.
Suspicious rules are diagnostic only and are not applied to scoring.

## Learned Rule Table

| rule_group | rule_value | evaluated_count | success_count | failure_count | success_rate | baseline_success_rate | lift_vs_baseline | confidence_level | recommended_action | suspicious_flag | suspicious_reason | date_coverage_count |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| attention_noise_penalty | medium | 52 | 28 | 24 | 53.85 | 48.91 | 4.94 | low | boost | False |  | 30 |
| attention_noise_penalty | low | 134 | 72 | 62 | 53.73 | 48.91 | 4.82 | medium | boost | False |  | 49 |
| volume_confirmation_score | high | 1511 | 693 | 818 | 45.86 | 48.91 | -3.05 | high | penalize | False |  | 72 |
| news_risk_penalty | high | 431 | 197 | 234 | 45.71 | 48.91 | -3.2 | high | penalize | False |  | 71 |
| candidate_rank | rank_21_50 | 1229 | 558 | 671 | 45.4 | 48.91 | -3.51 | high | penalize | False |  | 63 |
| final_price_signal_score_v2 | score_40_50 | 319 | 144 | 175 | 45.14 | 48.91 | -3.77 | high | penalize | False |  | 8 |
| final_price_signal_score_v2 | score_50_plus | 4081 | 1818 | 2263 | 44.55 | 48.91 | -4.36 | high | penalize | False |  | 75 |
| selected_pick | selected | 1342 | 597 | 745 | 44.49 | 48.91 | -4.42 | high | penalize | False |  | 75 |
| volume_confirmation_score | none | 5381 | 2339 | 3042 | 43.47 | 48.91 | -5.44 | high | penalize | False |  | 75 |
| candidate_rank | top_10 | 701 | 302 | 399 | 43.08 | 48.91 | -5.83 | high | penalize | False |  | 74 |
| candidate_rank | rank_51_100 | 749 | 311 | 438 | 41.52 | 48.91 | -7.39 | high | penalize | False |  | 34 |
| liquidity_score | none | 693 | 47 | 646 | 6.78 | 48.91 | -42.13 | high | penalize | False |  | 74 |
| news_risk_penalty | medium | 192 | 79 | 113 | 41.15 | 48.91 | -7.76 | medium | penalize | False |  | 65 |
| reversal_risk_penalty | high | 1238 | 634 | 604 | 51.21 | 48.91 | 2.3 | high | neutral | False |  | 75 |
| volume_confirmation_score | negative | 21409 | 10836 | 10573 | 50.61 | 48.91 | 1.7 | high | neutral | False |  | 75 |
| overextension_penalty | high | 1614 | 816 | 798 | 50.56 | 48.91 | 1.65 | high | neutral | False |  | 75 |
| final_price_signal_score_v2 | score_30_40 | 17662 | 8883 | 8779 | 50.29 | 48.91 | 1.38 | high | neutral | False |  | 75 |
| liquidity_score | basic | 24296 | 12214 | 12082 | 50.27 | 48.91 | 1.36 | high | neutral | False |  | 75 |
| candidate_rank | rank_101_plus | 28409 | 14048 | 14361 | 49.45 | 48.91 | 0.54 | high | neutral | False |  | 75 |
| selected_pick | broad_pool | 30646 | 15048 | 15598 | 49.1 | 48.91 | 0.19 | high | neutral | False |  | 80 |
| news_risk_penalty | none | 31106 | 15238 | 15868 | 48.99 | 48.91 | 0.08 | high | neutral | False |  | 75 |
| reversal_risk_penalty | none | 24503 | 11996 | 12507 | 48.96 | 48.91 | 0.05 | high | neutral | False |  | 75 |
| attention_noise_penalty | none | 30421 | 14888 | 15533 | 48.94 | 48.91 | 0.03 | high | neutral | False |  | 75 |
| score_version | v2_conservative_ranker | 31729 | 15514 | 16215 | 48.9 | 48.91 | -0.01 | high | neutral | False |  | 75 |
| overextension_penalty | none | 28900 | 14129 | 14771 | 48.89 | 48.91 | -0.02 | high | neutral | False |  | 75 |
| reversal_risk_penalty | medium | 2892 | 1409 | 1483 | 48.72 | 48.91 | -0.19 | high | neutral | False |  | 75 |
| final_price_signal_score_v2 | score_20_30 | 8807 | 4257 | 4550 | 48.34 | 48.91 | -0.57 | high | neutral | False |  | 75 |
| liquidity_score | confirmed | 6740 | 3253 | 3487 | 48.26 | 48.91 | -0.65 | high | neutral | False |  | 75 |
| volume_confirmation_score | moderate | 3428 | 1646 | 1782 | 48.02 | 48.91 | -0.89 | high | neutral | False |  | 75 |
| final_price_signal_score_v2 | score_lt_20 | 860 | 412 | 448 | 47.91 | 48.91 | -1.0 | high | neutral | False |  | 75 |
| reversal_risk_penalty | low | 3096 | 1475 | 1621 | 47.64 | 48.91 | -1.27 | high | neutral | False |  | 75 |
| overextension_penalty | low | 691 | 325 | 366 | 47.03 | 48.91 | -1.88 | high | neutral | False |  | 75 |
| attention_noise_penalty | high | 1122 | 526 | 596 | 46.88 | 48.91 | -2.03 | high | neutral | False |  | 67 |
| overextension_penalty | medium | 524 | 244 | 280 | 46.56 | 48.91 | -2.35 | high | neutral | False |  | 73 |
| candidate_rank | rank_11_20 | 641 | 295 | 346 | 46.02 | 48.91 | -2.89 | high | neutral | False |  | 73 |
| score_version | legacy_or_unknown | 259 | 131 | 128 | 50.58 | 48.91 | 1.67 | medium | neutral | False |  | 5 |
| candidate_rank | missing | 259 | 131 | 128 | 50.58 | 48.91 | 1.67 | medium | neutral | False |  | 5 |
| final_price_signal_score_v2 | missing | 259 | 131 | 128 | 50.58 | 48.91 | 1.67 | medium | neutral | False |  | 5 |
| overextension_penalty | missing | 259 | 131 | 128 | 50.58 | 48.91 | 1.67 | medium | neutral | False |  | 5 |
| reversal_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.91 | 1.67 | medium | neutral | False |  | 5 |
| news_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.91 | 1.67 | medium | neutral | False |  | 5 |
| attention_noise_penalty | missing | 259 | 131 | 128 | 50.58 | 48.91 | 1.67 | medium | neutral | False |  | 5 |
| volume_confirmation_score | missing | 259 | 131 | 128 | 50.58 | 48.91 | 1.67 | medium | neutral | False |  | 5 |
| liquidity_score | missing | 259 | 131 | 128 | 50.58 | 48.91 | 1.67 | medium | neutral | False |  | 5 |