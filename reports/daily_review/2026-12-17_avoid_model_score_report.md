# AVOID Model Score Report (diagnostic only)

Generated at: 2026-12-17 04:21:12

Compares avoid_lr_model_v1 (logistic regression, trained on first-snapshot features, diagnostic only) against the existing final_price_signal_score_v2, on AVOID-direction candidates whose outcome has already resolved. Does not affect candidate_action, final_price_signal_score, or selected_pick.

Overall AVOID evaluated pool: N=28859, success rate=49.85%
Candidates with avoid_model_score populated: N=15715

| Top % | Model N | Model success rate | Model Wilson | v2 raw N | v2 raw success rate | v2 raw Wilson |
|---|---|---|---|---|---|---|
| 10% | 1572 | 50.83% | 48.4 | 2867 | 46.56% | 44.7 |
| 20% | 3143 | 49.38% | 47.6 | 5734 | 47.85% | 46.6 |
| 30% | 4714 | 49.85% | 48.4 | 8601 | 48.52% | 47.5 |