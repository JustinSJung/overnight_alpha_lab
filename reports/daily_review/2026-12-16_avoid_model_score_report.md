# AVOID Model Score Report (diagnostic only)

Generated at: 2026-12-16 10:37:06

Compares avoid_lr_model_v1 (logistic regression, trained on first-snapshot features, diagnostic only) against the existing final_price_signal_score_v2, on AVOID-direction candidates whose outcome has already resolved. Does not affect candidate_action, final_price_signal_score, or selected_pick.

Overall AVOID evaluated pool: N=28812, success rate=49.84%
Candidates with avoid_model_score populated: N=15695

| Top % | Model N | Model success rate | Model Wilson | v2 raw N | v2 raw success rate | v2 raw Wilson |
|---|---|---|---|---|---|---|
| 10% | 1570 | 51.27% | 48.8 | 2862 | 46.86% | 45.0 |
| 20% | 3139 | 49.41% | 47.7 | 5725 | 47.88% | 46.6 |
| 30% | 4708 | 49.92% | 48.5 | 8587 | 48.46% | 47.4 |