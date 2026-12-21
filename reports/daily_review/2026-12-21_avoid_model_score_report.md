# AVOID Model Score Report (diagnostic only)

Generated at: 2026-12-21 03:29:28

Compares avoid_lr_model_v1 (logistic regression, trained on first-snapshot features, diagnostic only) against the existing final_price_signal_score_v2, on AVOID-direction candidates whose outcome has already resolved. Does not affect candidate_action, final_price_signal_score, or selected_pick.

Overall AVOID evaluated pool: N=27901, success rate=49.64%
Candidates with avoid_model_score populated: N=15686

| Top % | Model N | Model success rate | Model Wilson | v2 raw N | v2 raw success rate | v2 raw Wilson |
|---|---|---|---|---|---|---|
| 10% | 1569 | 50.92% | 48.5 | 2771 | 46.16% | 44.3 |
| 20% | 3137 | 49.54% | 47.8 | 5542 | 47.65% | 46.3 |
| 30% | 4706 | 49.83% | 48.4 | 8314 | 48.41% | 47.3 |