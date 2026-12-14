# AVOID Model Score Report (diagnostic only)

Generated at: 2026-12-14 10:41:06

Compares avoid_lr_model_v1 (logistic regression, trained on first-snapshot features, diagnostic only) against the existing final_price_signal_score_v2, on AVOID-direction candidates whose outcome has already resolved. Does not affect candidate_action, final_price_signal_score, or selected_pick.

Overall AVOID evaluated pool: N=28180, success rate=49.77%
Candidates with avoid_model_score populated: N=15132

| Top % | Model N | Model success rate | Model Wilson | v2 raw N | v2 raw success rate | v2 raw Wilson |
|---|---|---|---|---|---|---|
| 10% | 1513 | 50.96% | 48.4 | 2799 | 46.91% | 45.1 |
| 20% | 3026 | 49.27% | 47.5 | 5598 | 48.0% | 46.7 |
| 30% | 4540 | 49.65% | 48.2 | 8397 | 48.56% | 47.5 |