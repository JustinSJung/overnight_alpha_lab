# AVOID Model Score Report (diagnostic only)

Generated at: 2026-12-25 03:27:24

Compares avoid_lr_model_v1 (logistic regression, trained on first-snapshot features, diagnostic only) against the existing final_price_signal_score_v2, on AVOID-direction candidates whose outcome has already resolved. Does not affect candidate_action, final_price_signal_score, or selected_pick.

Overall AVOID evaluated pool: N=28472, success rate=49.64%
Candidates with avoid_model_score populated: N=16514

| Top % | Model N | Model success rate | Model Wilson | v2 raw N | v2 raw success rate | v2 raw Wilson |
|---|---|---|---|---|---|---|
| 10% | 1651 | 51.0% | 48.6 | 2828 | 46.46% | 44.6 |
| 20% | 3303 | 49.74% | 48.0 | 5657 | 47.66% | 46.4 |
| 30% | 4954 | 49.72% | 48.3 | 8485 | 48.32% | 47.3 |