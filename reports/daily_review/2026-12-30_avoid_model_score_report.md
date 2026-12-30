# AVOID Model Score Report (diagnostic only)

Generated at: 2026-12-30 06:05:29

Compares avoid_lr_model_v1 (logistic regression, trained on first-snapshot features, diagnostic only) against the existing final_price_signal_score_v2, on AVOID-direction candidates whose outcome has already resolved. Does not affect candidate_action, final_price_signal_score, or selected_pick.

Overall AVOID evaluated pool: N=28617, success rate=49.63%
Candidates with avoid_model_score populated: N=16842

| Top % | Model N | Model success rate | Model Wilson | v2 raw N | v2 raw success rate | v2 raw Wilson |
|---|---|---|---|---|---|---|
| 10% | 1684 | 51.96% | 49.6 | 2843 | 46.99% | 45.2 |
| 20% | 3368 | 49.82% | 48.1 | 5686 | 48.0% | 46.7 |
| 30% | 5053 | 49.57% | 48.2 | 8528 | 48.55% | 47.5 |