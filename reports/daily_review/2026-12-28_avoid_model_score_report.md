# AVOID Model Score Report (diagnostic only)

Generated at: 2026-12-28 05:11:36

Compares avoid_lr_model_v1 (logistic regression, trained on first-snapshot features, diagnostic only) against the existing final_price_signal_score_v2, on AVOID-direction candidates whose outcome has already resolved. Does not affect candidate_action, final_price_signal_score, or selected_pick.

Overall AVOID evaluated pool: N=30425, success rate=49.82%
Candidates with avoid_model_score populated: N=17414

| Top % | Model N | Model success rate | Model Wilson | v2 raw N | v2 raw success rate | v2 raw Wilson |
|---|---|---|---|---|---|---|
| 10% | 1741 | 51.23% | 48.9 | 3024 | 46.69% | 44.9 |
| 20% | 3483 | 50.13% | 48.5 | 6047 | 48.01% | 46.7 |
| 30% | 5224 | 49.87% | 48.5 | 9071 | 48.61% | 47.6 |