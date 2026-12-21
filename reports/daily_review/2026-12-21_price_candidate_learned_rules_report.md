# Price Candidate Learned Rules Report - 2026-12-21

This report learns diagnostic groups from deduped KIS price-candidate evaluations. It does not change score weights or place trades.

## Summary

- Source CSV: `data/processed/price_candidate_learned_rules_20261221.csv`
- Baseline evaluated count: **32816**
- Baseline success rate: **48.74%**
- Total rule rows: **44**
- Boost rules: **0**
- Penalize rules: **9**
- Watch rules: **0**
- Suspicious rules: **0**

Conservative activation uses at least 50 evaluated rows and +/-3 percentage points lift versus baseline.
Suspicious rules are diagnostic only and are not applied to scoring.

## Learned Rule Table

| rule_group | rule_value | evaluated_count | success_count | failure_count | success_rate | baseline_success_rate | lift_vs_baseline | confidence_level | recommended_action | suspicious_flag | suspicious_reason | date_coverage_count |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| candidate_rank | rank_21_50 | 1224 | 557 | 667 | 45.51 | 48.74 | -3.23 | high | penalize | False |  | 62 |
| selected_pick | selected | 1243 | 565 | 678 | 45.45 | 48.74 | -3.29 | high | penalize | False |  | 72 |
| volume_confirmation_score | high | 1683 | 763 | 920 | 45.34 | 48.74 | -3.4 | high | penalize | False |  | 71 |
| candidate_rank | top_10 | 646 | 289 | 357 | 44.74 | 48.74 | -4.0 | high | penalize | False |  | 72 |
| final_price_signal_score_v2 | score_50_plus | 4875 | 2143 | 2732 | 43.96 | 48.74 | -4.78 | high | penalize | False |  | 73 |
| volume_confirmation_score | none | 5517 | 2377 | 3140 | 43.09 | 48.74 | -5.65 | high | penalize | False |  | 73 |
| candidate_rank | rank_51_100 | 987 | 423 | 564 | 42.86 | 48.74 | -5.88 | high | penalize | False |  | 37 |
| liquidity_score | none | 721 | 47 | 674 | 6.52 | 48.74 | -42.22 | high | penalize | False |  | 72 |
| news_risk_penalty | medium | 184 | 75 | 109 | 40.76 | 48.74 | -7.98 | medium | penalize | False |  | 63 |
| volume_confirmation_score | negative | 21626 | 10922 | 10704 | 50.5 | 48.74 | 1.76 | high | neutral | False |  | 73 |
| overextension_penalty | high | 1672 | 843 | 829 | 50.42 | 48.74 | 1.68 | high | neutral | False |  | 73 |
| final_price_signal_score_v2 | score_30_40 | 17715 | 8904 | 8811 | 50.26 | 48.74 | 1.52 | high | neutral | False |  | 73 |
| liquidity_score | basic | 24545 | 12316 | 12229 | 50.18 | 48.74 | 1.44 | high | neutral | False |  | 73 |
| reversal_risk_penalty | high | 1261 | 631 | 630 | 50.04 | 48.74 | 1.3 | high | neutral | False |  | 73 |
| candidate_rank | rank_101_plus | 29103 | 14319 | 14784 | 49.2 | 48.74 | 0.46 | high | neutral | False |  | 73 |
| reversal_risk_penalty | medium | 3033 | 1483 | 1550 | 48.9 | 48.74 | 0.16 | high | neutral | False |  | 73 |
| selected_pick | broad_pool | 31573 | 15430 | 16143 | 48.87 | 48.74 | 0.13 | high | neutral | False |  | 78 |
| attention_noise_penalty | none | 31188 | 15216 | 15972 | 48.79 | 48.74 | 0.05 | high | neutral | False |  | 73 |
| news_risk_penalty | none | 31979 | 15597 | 16382 | 48.77 | 48.74 | 0.03 | high | neutral | False |  | 73 |
| score_version | v2_conservative_ranker | 32557 | 15864 | 16693 | 48.73 | 48.74 | -0.01 | high | neutral | False |  | 73 |
| news_risk_penalty | high | 394 | 192 | 202 | 48.73 | 48.74 | -0.01 | high | neutral | False |  | 67 |
| overextension_penalty | none | 29507 | 14375 | 15132 | 48.72 | 48.74 | -0.02 | high | neutral | False |  | 73 |
| reversal_risk_penalty | none | 24918 | 12124 | 12794 | 48.66 | 48.74 | -0.08 | high | neutral | False |  | 73 |
| reversal_risk_penalty | low | 3345 | 1626 | 1719 | 48.61 | 48.74 | -0.13 | high | neutral | False |  | 73 |
| final_price_signal_score_v2 | score_20_30 | 8743 | 4248 | 4495 | 48.59 | 48.74 | -0.15 | high | neutral | False |  | 73 |
| volume_confirmation_score | moderate | 3731 | 1802 | 1929 | 48.3 | 48.74 | -0.44 | high | neutral | False |  | 73 |
| liquidity_score | confirmed | 7291 | 3501 | 3790 | 48.02 | 48.74 | -0.72 | high | neutral | False |  | 73 |
| overextension_penalty | medium | 598 | 282 | 316 | 47.16 | 48.74 | -1.58 | high | neutral | False |  | 69 |
| attention_noise_penalty | high | 1176 | 553 | 623 | 47.02 | 48.74 | -1.72 | high | neutral | False |  | 68 |
| final_price_signal_score_v2 | score_lt_20 | 894 | 418 | 476 | 46.76 | 48.74 | -1.98 | high | neutral | False |  | 73 |
| overextension_penalty | low | 780 | 364 | 416 | 46.67 | 48.74 | -2.07 | high | neutral | False |  | 73 |
| candidate_rank | rank_11_20 | 597 | 276 | 321 | 46.23 | 48.74 | -2.51 | high | neutral | False |  | 70 |
| final_price_signal_score_v2 | score_40_50 | 330 | 151 | 179 | 45.76 | 48.74 | -2.98 | high | neutral | False |  | 9 |
| attention_noise_penalty | medium | 59 | 28 | 31 | 47.46 | 48.74 | -1.28 | low | neutral | False |  | 34 |
| score_version | legacy_or_unknown | 259 | 131 | 128 | 50.58 | 48.74 | 1.84 | medium | neutral | False |  | 5 |
| candidate_rank | missing | 259 | 131 | 128 | 50.58 | 48.74 | 1.84 | medium | neutral | False |  | 5 |
| final_price_signal_score_v2 | missing | 259 | 131 | 128 | 50.58 | 48.74 | 1.84 | medium | neutral | False |  | 5 |
| overextension_penalty | missing | 259 | 131 | 128 | 50.58 | 48.74 | 1.84 | medium | neutral | False |  | 5 |
| reversal_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.74 | 1.84 | medium | neutral | False |  | 5 |
| news_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.74 | 1.84 | medium | neutral | False |  | 5 |
| attention_noise_penalty | missing | 259 | 131 | 128 | 50.58 | 48.74 | 1.84 | medium | neutral | False |  | 5 |
| volume_confirmation_score | missing | 259 | 131 | 128 | 50.58 | 48.74 | 1.84 | medium | neutral | False |  | 5 |
| liquidity_score | missing | 259 | 131 | 128 | 50.58 | 48.74 | 1.84 | medium | neutral | False |  | 5 |
| attention_noise_penalty | low | 134 | 67 | 67 | 50.0 | 48.74 | 1.26 | medium | neutral | False |  | 53 |