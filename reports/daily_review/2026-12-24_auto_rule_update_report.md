# Auto Rule Update Report - 2026-12-24

## Purpose

This report summarizes automatically learned event-type score adjustments based on accumulated prediction success and failure history.

The original rule-based event scoring file is not overwritten. The learned rules are saved separately and can be safely used as an additional score layer.

## Summary

- Total event types: **12**
- Active learned rules: **6**
- Positive adjustment rules: **1**
- Negative adjustment rules: **5**
- Held due to insufficient data: **0**
- Minimum evaluated count: **5**

## Learned Event Rules

| event_type | total_count | evaluated_count | success_count | failure_count | pending_count | success_rate | learned_event_score_adjustment | learning_label |
|---|---|---|---|---|---|---|---|---|
| major_shareholder_change | 4754 | 4014 | 1703 | 2311 | 740 | 42.43% | -5.0 | mild_negative_learning |
| paid_in_capital_increase | 4204 | 3598 | 1959 | 1639 | 606 | 54.45% | 0.0 | neutral_learning |
| supply_contract | 3077 | 2623 | 1013 | 1610 | 454 | 38.62% | -5.0 | mild_negative_learning |
| convertible_bond | 2362 | 1973 | 1168 | 805 | 389 | 59.20% | 5.0 | mild_positive_learning |
| merger | 1371 | 1186 | 534 | 652 | 185 | 45.03% | 0.0 | neutral_learning |
| investment_decision | 898 | 767 | 369 | 398 | 131 | 48.11% | 0.0 | neutral_learning |
| lawsuit | 895 | 751 | 395 | 356 | 144 | 52.60% | 0.0 | neutral_learning |
| disclosure_violation | 277 | 203 | 85 | 118 | 74 | 41.87% | -5.0 | mild_negative_learning |
| bond_with_warrant | 214 | 201 | 92 | 109 | 13 | 45.77% | 0.0 | neutral_learning |
| bonus_issue | 200 | 193 | 88 | 105 | 7 | 45.60% | 0.0 | neutral_learning |
| spin_off | 210 | 173 | 65 | 108 | 37 | 37.57% | -5.0 | mild_negative_learning |
| earnings_guidance | 114 | 103 | 28 | 75 | 11 | 27.18% | -10.0 | negative_learning |

## Interpretation

- Positive adjustments mean the event type has shown stronger historical performance.
- Negative adjustments mean the event type has shown weaker historical performance.
- Held rules mean there are not enough evaluated cases yet.
- This is a conservative learning layer and should not be interpreted as investment advice.

## Next Step

The next step is to integrate learned_event_score_adjustment into the daily candidate scoring formula.
