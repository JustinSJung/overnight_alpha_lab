# AVOID Model Score Report (diagnostic only)

Generated at: 2026-12-18 03:42:14

Compares avoid_lr_model_v1 (logistic regression, trained on first-snapshot features, diagnostic only) against the existing final_price_signal_score_v2, on AVOID-direction candidates whose outcome has already resolved. Does not affect candidate_action, final_price_signal_score, or selected_pick.

Overall AVOID evaluated pool: N=28584, success rate=49.85%
Candidates with avoid_model_score populated: N=15661

| Top % | Model N | Model success rate | Model Wilson | v2 raw N | v2 raw success rate | v2 raw Wilson |
|---|---|---|---|---|---|---|
| 10% | 1566 | 50.7% | 48.2 | 2840 | 46.62% | 44.8 |
| 20% | 3132 | 49.36% | 47.6 | 5679 | 47.88% | 46.6 |
| 30% | 4698 | 50.0% | 48.6 | 8518 | 48.59% | 47.5 |