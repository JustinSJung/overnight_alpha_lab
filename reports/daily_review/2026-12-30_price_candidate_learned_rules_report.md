# Price Candidate Learned Rules Report - 2026-12-30

This report learns diagnostic groups from deduped KIS price-candidate evaluations. It does not change score weights or place trades.

## Summary

- Source CSV: `data/processed/price_candidate_learned_rules_20261230.csv`
- Baseline evaluated count: **34603**
- Baseline success rate: **48.65%**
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
| selected_pick | selected | 1270 | 578 | 692 | 45.51 | 48.65 | -3.14 | high | penalize | False |  | 73 |
| volume_confirmation_score | high | 1917 | 872 | 1045 | 45.49 | 48.65 | -3.16 | high | penalize | False |  | 71 |
| final_price_signal_score_v2 | score_40_50 | 344 | 156 | 188 | 45.35 | 48.65 | -3.3 | high | penalize | False |  | 9 |
| candidate_rank | rank_21_50 | 1331 | 600 | 731 | 45.08 | 48.65 | -3.57 | high | penalize | False |  | 65 |
| final_price_signal_score_v2 | score_50_plus | 5946 | 2627 | 3319 | 44.18 | 48.65 | -4.47 | high | penalize | False |  | 74 |
| volume_confirmation_score | none | 5931 | 2582 | 3349 | 43.53 | 48.65 | -5.12 | high | penalize | False |  | 74 |
| candidate_rank | top_10 | 666 | 287 | 379 | 43.09 | 48.65 | -5.56 | high | penalize | False |  | 73 |
| candidate_rank | rank_51_100 | 1212 | 520 | 692 | 42.9 | 48.65 | -5.75 | high | penalize | False |  | 40 |
| liquidity_score | none | 752 | 49 | 703 | 6.52 | 48.65 | -42.13 | high | penalize | False |  | 74 |
| news_risk_penalty | medium | 201 | 88 | 113 | 43.78 | 48.65 | -4.87 | medium | penalize | False |  | 63 |
| overextension_penalty | high | 1811 | 927 | 884 | 51.19 | 48.65 | 2.54 | high | neutral | False |  | 74 |
| reversal_risk_penalty | high | 1257 | 635 | 622 | 50.52 | 48.65 | 1.87 | high | neutral | False |  | 74 |
| volume_confirmation_score | negative | 22424 | 11306 | 11118 | 50.42 | 48.65 | 1.77 | high | neutral | False |  | 74 |
| final_price_signal_score_v2 | score_30_40 | 18487 | 9279 | 9208 | 50.19 | 48.65 | 1.54 | high | neutral | False |  | 74 |
| liquidity_score | basic | 25579 | 12810 | 12769 | 50.08 | 48.65 | 1.43 | high | neutral | False |  | 74 |
| news_risk_penalty | high | 414 | 204 | 210 | 49.28 | 48.65 | 0.63 | high | neutral | False |  | 69 |
| candidate_rank | rank_101_plus | 30531 | 15006 | 15525 | 49.15 | 48.65 | 0.5 | high | neutral | False |  | 74 |
| selected_pick | broad_pool | 33333 | 16257 | 17076 | 48.77 | 48.65 | 0.12 | high | neutral | False |  | 79 |
| final_price_signal_score_v2 | score_20_30 | 8707 | 4242 | 4465 | 48.72 | 48.65 | 0.07 | high | neutral | False |  | 74 |
| attention_noise_penalty | none | 32883 | 16009 | 16874 | 48.68 | 48.65 | 0.03 | high | neutral | False |  | 74 |
| news_risk_penalty | none | 33729 | 16412 | 17317 | 48.66 | 48.65 | 0.01 | high | neutral | False |  | 74 |
| score_version | v2_conservative_ranker | 34344 | 16704 | 17640 | 48.64 | 48.65 | -0.01 | high | neutral | False |  | 74 |
| reversal_risk_penalty | none | 26600 | 12939 | 13661 | 48.64 | 48.65 | -0.01 | high | neutral | False |  | 74 |
| reversal_risk_penalty | low | 3352 | 1630 | 1722 | 48.63 | 48.65 | -0.02 | high | neutral | False |  | 74 |
| overextension_penalty | none | 31048 | 15093 | 15955 | 48.61 | 48.65 | -0.04 | high | neutral | False |  | 74 |
| candidate_rank | rank_11_20 | 604 | 291 | 313 | 48.18 | 48.65 | -0.47 | high | neutral | False |  | 71 |
| liquidity_score | confirmed | 8013 | 3845 | 4168 | 47.98 | 48.65 | -0.67 | high | neutral | False |  | 74 |
| reversal_risk_penalty | medium | 3135 | 1500 | 1635 | 47.85 | 48.65 | -0.8 | high | neutral | False |  | 74 |
| volume_confirmation_score | moderate | 4072 | 1944 | 2128 | 47.74 | 48.65 | -0.91 | high | neutral | False |  | 74 |
| attention_noise_penalty | high | 1238 | 584 | 654 | 47.17 | 48.65 | -1.48 | high | neutral | False |  | 69 |
| overextension_penalty | medium | 636 | 296 | 340 | 46.54 | 48.65 | -2.11 | high | neutral | False |  | 71 |
| final_price_signal_score_v2 | score_lt_20 | 860 | 400 | 460 | 46.51 | 48.65 | -2.14 | high | neutral | False |  | 74 |
| overextension_penalty | low | 849 | 388 | 461 | 45.7 | 48.65 | -2.95 | high | neutral | False |  | 73 |
| attention_noise_penalty | medium | 67 | 34 | 33 | 50.75 | 48.65 | 2.1 | low | neutral | False |  | 37 |
| score_version | legacy_or_unknown | 259 | 131 | 128 | 50.58 | 48.65 | 1.93 | medium | neutral | False |  | 5 |
| candidate_rank | missing | 259 | 131 | 128 | 50.58 | 48.65 | 1.93 | medium | neutral | False |  | 5 |
| final_price_signal_score_v2 | missing | 259 | 131 | 128 | 50.58 | 48.65 | 1.93 | medium | neutral | False |  | 5 |
| overextension_penalty | missing | 259 | 131 | 128 | 50.58 | 48.65 | 1.93 | medium | neutral | False |  | 5 |
| reversal_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.65 | 1.93 | medium | neutral | False |  | 5 |
| news_risk_penalty | missing | 259 | 131 | 128 | 50.58 | 48.65 | 1.93 | medium | neutral | False |  | 5 |
| attention_noise_penalty | missing | 259 | 131 | 128 | 50.58 | 48.65 | 1.93 | medium | neutral | False |  | 5 |
| volume_confirmation_score | missing | 259 | 131 | 128 | 50.58 | 48.65 | 1.93 | medium | neutral | False |  | 5 |
| liquidity_score | missing | 259 | 131 | 128 | 50.58 | 48.65 | 1.93 | medium | neutral | False |  | 5 |
| attention_noise_penalty | low | 156 | 77 | 79 | 49.36 | 48.65 | 0.71 | medium | neutral | False |  | 60 |