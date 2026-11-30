# AVOID Model Score Report (diagnostic only)

Generated at: 2026-11-30 05:08:31

Compares avoid_lr_model_v1 (logistic regression, trained on first-snapshot features, diagnostic only) against the existing final_price_signal_score_v2, on AVOID-direction candidates whose outcome has already resolved. Does not affect candidate_action, final_price_signal_score, or selected_pick.

Overall AVOID evaluated pool: N=25990, success rate=50.59%
Candidates with avoid_model_score populated: N=12669

| Top % | Model N | Model success rate | Model Wilson | v2 raw N | v2 raw success rate | v2 raw Wilson |
|---|---|---|---|---|---|---|
| 10% | 1267 | 52.64% | 49.9 | 2580 | 47.79% | 45.9 |
| 20% | 2534 | 51.3% | 49.4 | 5160 | 48.99% | 47.6 |
| 30% | 3801 | 51.59% | 50.0 | 7740 | 49.44% | 48.3 |