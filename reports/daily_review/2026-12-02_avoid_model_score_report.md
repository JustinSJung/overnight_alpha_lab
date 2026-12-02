# AVOID Model Score Report (diagnostic only)

Generated at: 2026-12-02 18:13:20

Compares avoid_lr_model_v1 (logistic regression, trained on first-snapshot features, diagnostic only) against the existing final_price_signal_score_v2, on AVOID-direction candidates whose outcome has already resolved. Does not affect candidate_action, final_price_signal_score, or selected_pick.

Overall AVOID evaluated pool: N=27701, success rate=49.72%
Candidates with avoid_model_score populated: N=13959

| Top % | Model N | Model success rate | Model Wilson | v2 raw N | v2 raw success rate | v2 raw Wilson |
|---|---|---|---|---|---|---|
| 10% | 1396 | 51.0% | 48.4 | 2751 | 46.64% | 44.8 |
| 20% | 2792 | 50.07% | 48.2 | 5502 | 47.89% | 46.6 |
| 30% | 4188 | 50.21% | 48.7 | 8254 | 48.39% | 47.3 |