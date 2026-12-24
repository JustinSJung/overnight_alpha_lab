# AVOID Model Score Report (diagnostic only)

Generated at: 2026-12-24 05:18:16

Compares avoid_lr_model_v1 (logistic regression, trained on first-snapshot features, diagnostic only) against the existing final_price_signal_score_v2, on AVOID-direction candidates whose outcome has already resolved. Does not affect candidate_action, final_price_signal_score, or selected_pick.

Overall AVOID evaluated pool: N=29207, success rate=49.54%
Candidates with avoid_model_score populated: N=16738

| Top % | Model N | Model success rate | Model Wilson | v2 raw N | v2 raw success rate | v2 raw Wilson |
|---|---|---|---|---|---|---|
| 10% | 1674 | 51.02% | 48.6 | 2902 | 46.14% | 44.3 |
| 20% | 3348 | 49.91% | 48.2 | 5804 | 47.57% | 46.3 |
| 30% | 5021 | 49.57% | 48.2 | 8705 | 48.06% | 47.0 |