# AVOID Model Score Report (diagnostic only)

Generated at: 2026-12-22 06:09:20

Compares avoid_lr_model_v1 (logistic regression, trained on first-snapshot features, diagnostic only) against the existing final_price_signal_score_v2, on AVOID-direction candidates whose outcome has already resolved. Does not affect candidate_action, final_price_signal_score, or selected_pick.

Overall AVOID evaluated pool: N=28554, success rate=49.29%
Candidates with avoid_model_score populated: N=16228

| Top % | Model N | Model success rate | Model Wilson | v2 raw N | v2 raw success rate | v2 raw Wilson |
|---|---|---|---|---|---|---|
| 10% | 1623 | 51.32% | 48.9 | 2836 | 45.63% | 43.8 |
| 20% | 3246 | 49.29% | 47.6 | 5673 | 47.12% | 45.8 |
| 30% | 4868 | 49.4% | 48.0 | 8510 | 47.97% | 46.9 |