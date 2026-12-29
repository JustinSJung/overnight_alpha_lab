# AVOID Model Score Report (diagnostic only)

Generated at: 2026-12-29 06:57:35

Compares avoid_lr_model_v1 (logistic regression, trained on first-snapshot features, diagnostic only) against the existing final_price_signal_score_v2, on AVOID-direction candidates whose outcome has already resolved. Does not affect candidate_action, final_price_signal_score, or selected_pick.

Overall AVOID evaluated pool: N=28624, success rate=49.86%
Candidates with avoid_model_score populated: N=16717

| Top % | Model N | Model success rate | Model Wilson | v2 raw N | v2 raw success rate | v2 raw Wilson |
|---|---|---|---|---|---|---|
| 10% | 1672 | 51.38% | 49.0 | 2844 | 47.36% | 45.5 |
| 20% | 3343 | 50.1% | 48.4 | 5687 | 48.37% | 47.1 |
| 30% | 5015 | 50.05% | 48.7 | 8530 | 48.83% | 47.8 |