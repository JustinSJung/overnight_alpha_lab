# AVOID Model Score Report (diagnostic only)

Generated at: 2026-12-31 03:39:30

Compares avoid_lr_model_v1 (logistic regression, trained on first-snapshot features, diagnostic only) against the existing final_price_signal_score_v2, on AVOID-direction candidates whose outcome has already resolved. Does not affect candidate_action, final_price_signal_score, or selected_pick.

Overall AVOID evaluated pool: N=28512, success rate=49.0%
Candidates with avoid_model_score populated: N=17044

| Top % | Model N | Model success rate | Model Wilson | v2 raw N | v2 raw success rate | v2 raw Wilson |
|---|---|---|---|---|---|---|
| 10% | 1704 | 50.47% | 48.1 | 2832 | 46.05% | 44.2 |
| 20% | 3409 | 48.46% | 46.8 | 5665 | 47.22% | 45.9 |
| 30% | 5113 | 47.96% | 46.6 | 8497 | 48.02% | 47.0 |