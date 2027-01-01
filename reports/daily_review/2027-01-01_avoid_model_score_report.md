# AVOID Model Score Report (diagnostic only)

Generated at: 2027-01-01 03:28:56

Compares avoid_lr_model_v1 (logistic regression, trained on first-snapshot features, diagnostic only) against the existing final_price_signal_score_v2, on AVOID-direction candidates whose outcome has already resolved. Does not affect candidate_action, final_price_signal_score, or selected_pick.

Overall AVOID evaluated pool: N=29456, success rate=49.11%
Candidates with avoid_model_score populated: N=17555

| Top % | Model N | Model success rate | Model Wilson | v2 raw N | v2 raw success rate | v2 raw Wilson |
|---|---|---|---|---|---|---|
| 10% | 1756 | 50.8% | 48.5 | 2927 | 46.4% | 44.6 |
| 20% | 3511 | 49.25% | 47.6 | 5853 | 47.5% | 46.2 |
| 30% | 5266 | 48.65% | 47.3 | 8780 | 48.12% | 47.1 |