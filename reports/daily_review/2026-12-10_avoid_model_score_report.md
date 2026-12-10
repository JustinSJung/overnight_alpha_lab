# AVOID Model Score Report (diagnostic only)

Generated at: 2026-12-10 11:02:14

Compares avoid_lr_model_v1 (logistic regression, trained on first-snapshot features, diagnostic only) against the existing final_price_signal_score_v2, on AVOID-direction candidates whose outcome has already resolved. Does not affect candidate_action, final_price_signal_score, or selected_pick.

Overall AVOID evaluated pool: N=28065, success rate=49.41%
Candidates with avoid_model_score populated: N=14630

| Top % | Model N | Model success rate | Model Wilson | v2 raw N | v2 raw success rate | v2 raw Wilson |
|---|---|---|---|---|---|---|
| 10% | 1463 | 50.17% | 47.6 | 2788 | 46.52% | 44.7 |
| 20% | 2926 | 48.77% | 47.0 | 5575 | 47.64% | 46.3 |
| 30% | 4389 | 48.89% | 47.4 | 8363 | 48.16% | 47.1 |