# AVOID Model Score Report (diagnostic only)

Generated at: 2026-12-08 08:30:29

Compares avoid_lr_model_v1 (logistic regression, trained on first-snapshot features, diagnostic only) against the existing final_price_signal_score_v2, on AVOID-direction candidates whose outcome has already resolved. Does not affect candidate_action, final_price_signal_score, or selected_pick.

Overall AVOID evaluated pool: N=27366, success rate=49.39%
Candidates with avoid_model_score populated: N=14290

| Top % | Model N | Model success rate | Model Wilson | v2 raw N | v2 raw success rate | v2 raw Wilson |
|---|---|---|---|---|---|---|
| 10% | 1429 | 50.45% | 47.9 | 2718 | 46.65% | 44.8 |
| 20% | 2858 | 49.2% | 47.4 | 5435 | 47.6% | 46.3 |
| 30% | 4287 | 49.2% | 47.7 | 8153 | 47.99% | 46.9 |