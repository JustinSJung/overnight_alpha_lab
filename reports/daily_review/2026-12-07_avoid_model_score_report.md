# AVOID Model Score Report (diagnostic only)

Generated at: 2026-12-07 05:19:59

Compares avoid_lr_model_v1 (logistic regression, trained on first-snapshot features, diagnostic only) against the existing final_price_signal_score_v2, on AVOID-direction candidates whose outcome has already resolved. Does not affect candidate_action, final_price_signal_score, or selected_pick.

Overall AVOID evaluated pool: N=27540, success rate=49.66%
Candidates with avoid_model_score populated: N=14111

| Top % | Model N | Model success rate | Model Wilson | v2 raw N | v2 raw success rate | v2 raw Wilson |
|---|---|---|---|---|---|---|
| 10% | 1411 | 50.6% | 48.0 | 2735 | 46.69% | 44.8 |
| 20% | 2822 | 49.36% | 47.5 | 5470 | 47.66% | 46.3 |
| 30% | 4233 | 49.56% | 48.1 | 8205 | 48.3% | 47.2 |