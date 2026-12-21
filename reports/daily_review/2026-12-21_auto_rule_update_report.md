# Auto Rule Update Report - 2026-12-21

## Purpose

This report summarizes automatically learned event-type score adjustments based on accumulated prediction success and failure history.

The original rule-based event scoring file is not overwritten. The learned rules are saved separately and can be safely used as an additional score layer.

## Summary

- Total event types: **12**
- Active learned rules: **7**
- Positive adjustment rules: **1**
- Negative adjustment rules: **6**
- Held due to insufficient data: **0**
- Minimum evaluated count: **5**

## Learned Event Rules

| event_type | total_count | evaluated_count | success_count | failure_count | pending_count | success_rate | learned_event_score_adjustment | learning_label |
|---|---|---|---|---|---|---|---|---|
| major_shareholder_change | 4585 | 3845 | 1673 | 2172 | 740 | 43.51% | -5.0 | mild_negative_learning |
| paid_in_capital_increase | 4125 | 3519 | 1910 | 1609 | 606 | 54.28% | 0.0 | neutral_learning |
| supply_contract | 2924 | 2470 | 986 | 1484 | 454 | 39.92% | -5.0 | mild_negative_learning |
| convertible_bond | 2221 | 1832 | 1050 | 782 | 389 | 57.31% | 5.0 | mild_positive_learning |
| merger | 1324 | 1139 | 527 | 612 | 185 | 46.27% | 0.0 | neutral_learning |
| lawsuit | 886 | 742 | 389 | 353 | 144 | 52.43% | 0.0 | neutral_learning |
| investment_decision | 871 | 740 | 360 | 380 | 131 | 48.65% | 0.0 | neutral_learning |
| disclosure_violation | 274 | 200 | 84 | 116 | 74 | 42.00% | -5.0 | mild_negative_learning |
| bonus_issue | 200 | 193 | 88 | 105 | 7 | 45.60% | 0.0 | neutral_learning |
| bond_with_warrant | 199 | 186 | 77 | 109 | 13 | 41.40% | -5.0 | mild_negative_learning |
| spin_off | 203 | 167 | 61 | 106 | 36 | 36.53% | -5.0 | mild_negative_learning |
| earnings_guidance | 114 | 103 | 28 | 75 | 11 | 27.18% | -10.0 | negative_learning |

## Interpretation

- Positive adjustments mean the event type has shown stronger historical performance.
- Negative adjustments mean the event type has shown weaker historical performance.
- Held rules mean there are not enough evaluated cases yet.
- This is a conservative learning layer and should not be interpreted as investment advice.

## Next Step

The next step is to integrate learned_event_score_adjustment into the daily candidate scoring formula.
