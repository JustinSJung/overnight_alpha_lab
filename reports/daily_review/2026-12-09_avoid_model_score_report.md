# AVOID Model Score Report (diagnostic only)

Generated at: 2026-12-09 07:31:20

Compares avoid_lr_model_v1 (logistic regression, trained on first-snapshot features, diagnostic only) against the existing final_price_signal_score_v2, on AVOID-direction candidates whose outcome has already resolved. Does not affect candidate_action, final_price_signal_score, or selected_pick.

Overall AVOID evaluated pool: N=27873, success rate=49.6%
Candidates with avoid_model_score populated: N=14387

| Top % | Model N | Model success rate | Model Wilson | v2 raw N | v2 raw success rate | v2 raw Wilson |
|---|---|---|---|---|---|---|
| 10% | 1439 | 50.24% | 47.7 | 2768 | 47.07% | 45.2 |
| 20% | 2877 | 49.32% | 47.5 | 5537 | 47.86% | 46.5 |
| 30% | 4316 | 49.3% | 47.8 | 8305 | 48.3% | 47.2 |