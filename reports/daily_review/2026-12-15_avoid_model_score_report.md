# AVOID Model Score Report (diagnostic only)

Generated at: 2026-12-15 16:42:35

Compares avoid_lr_model_v1 (logistic regression, trained on first-snapshot features, diagnostic only) against the existing final_price_signal_score_v2, on AVOID-direction candidates whose outcome has already resolved. Does not affect candidate_action, final_price_signal_score, or selected_pick.

Overall AVOID evaluated pool: N=28505, success rate=49.73%
Candidates with avoid_model_score populated: N=15388

| Top % | Model N | Model success rate | Model Wilson | v2 raw N | v2 raw success rate | v2 raw Wilson |
|---|---|---|---|---|---|---|
| 10% | 1539 | 51.01% | 48.5 | 2832 | 46.79% | 45.0 |
| 20% | 3078 | 49.12% | 47.4 | 5663 | 47.84% | 46.5 |
| 30% | 4616 | 49.37% | 47.9 | 8495 | 48.36% | 47.3 |