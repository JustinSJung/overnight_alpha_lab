# AVOID Model Score Report (diagnostic only)

Generated at: 2026-12-01 11:37:26

Compares avoid_lr_model_v1 (logistic regression, trained on first-snapshot features, diagnostic only) against the existing final_price_signal_score_v2, on AVOID-direction candidates whose outcome has already resolved. Does not affect candidate_action, final_price_signal_score, or selected_pick.

Overall AVOID evaluated pool: N=26694, success rate=49.46%
Candidates with avoid_model_score populated: N=13742

| Top % | Model N | Model success rate | Model Wilson | v2 raw N | v2 raw success rate | v2 raw Wilson |
|---|---|---|---|---|---|---|
| 10% | 1374 | 50.29% | 47.7 | 2650 | 46.19% | 44.3 |
| 20% | 2748 | 49.2% | 47.3 | 5301 | 47.43% | 46.1 |
| 30% | 4123 | 49.82% | 48.3 | 7952 | 48.09% | 47.0 |