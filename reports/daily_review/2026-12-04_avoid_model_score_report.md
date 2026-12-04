# AVOID Model Score Report (diagnostic only)

Generated at: 2026-12-04 12:00:56

Compares avoid_lr_model_v1 (logistic regression, trained on first-snapshot features, diagnostic only) against the existing final_price_signal_score_v2, on AVOID-direction candidates whose outcome has already resolved. Does not affect candidate_action, final_price_signal_score, or selected_pick.

Overall AVOID evaluated pool: N=27771, success rate=49.67%
Candidates with avoid_model_score populated: N=14232

| Top % | Model N | Model success rate | Model Wilson | v2 raw N | v2 raw success rate | v2 raw Wilson |
|---|---|---|---|---|---|---|
| 10% | 1423 | 50.67% | 48.1 | 2758 | 46.63% | 44.8 |
| 20% | 2846 | 49.58% | 47.7 | 5516 | 47.88% | 46.6 |
| 30% | 4270 | 49.81% | 48.3 | 8275 | 48.36% | 47.3 |