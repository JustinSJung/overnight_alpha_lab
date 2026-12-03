# AVOID Model Score Report (diagnostic only)

Generated at: 2026-12-03 22:25:08

Compares avoid_lr_model_v1 (logistic regression, trained on first-snapshot features, diagnostic only) against the existing final_price_signal_score_v2, on AVOID-direction candidates whose outcome has already resolved. Does not affect candidate_action, final_price_signal_score, or selected_pick.

Overall AVOID evaluated pool: N=27695, success rate=49.62%
Candidates with avoid_model_score populated: N=14107

| Top % | Model N | Model success rate | Model Wilson | v2 raw N | v2 raw success rate | v2 raw Wilson |
|---|---|---|---|---|---|---|
| 10% | 1411 | 50.04% | 47.4 | 2751 | 46.71% | 44.9 |
| 20% | 2821 | 49.03% | 47.2 | 5501 | 47.77% | 46.5 |
| 30% | 4232 | 49.36% | 47.9 | 8252 | 48.33% | 47.3 |