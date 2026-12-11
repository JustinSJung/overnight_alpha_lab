# AVOID Model Score Report (diagnostic only)

Generated at: 2026-12-11 12:22:48

Compares avoid_lr_model_v1 (logistic regression, trained on first-snapshot features, diagnostic only) against the existing final_price_signal_score_v2, on AVOID-direction candidates whose outcome has already resolved. Does not affect candidate_action, final_price_signal_score, or selected_pick.

Overall AVOID evaluated pool: N=28128, success rate=49.92%
Candidates with avoid_model_score populated: N=14895

| Top % | Model N | Model success rate | Model Wilson | v2 raw N | v2 raw success rate | v2 raw Wilson |
|---|---|---|---|---|---|---|
| 10% | 1490 | 50.74% | 48.2 | 2794 | 46.74% | 44.9 |
| 20% | 2979 | 49.48% | 47.7 | 5588 | 48.03% | 46.7 |
| 30% | 4468 | 50.11% | 48.6 | 8382 | 48.6% | 47.5 |