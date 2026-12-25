# Auto Rule Update Report - 2026-12-25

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
| major_shareholder_change | 4811 | 4014 | 1703 | 2311 | 797 | 42.43% | -5.0 | mild_negative_learning |
| paid_in_capital_increase | 4218 | 3598 | 1959 | 1639 | 620 | 54.45% | 0.0 | neutral_learning |
| supply_contract | 3210 | 2623 | 1013 | 1610 | 587 | 38.62% | -5.0 | mild_negative_learning |
| convertible_bond | 2394 | 1973 | 1168 | 805 | 421 | 59.20% | 5.0 | mild_positive_learning |
| merger | 1380 | 1186 | 534 | 652 | 194 | 45.03% | 0.0 | neutral_learning |
| investment_decision | 935 | 767 | 369 | 398 | 168 | 48.11% | 0.0 | neutral_learning |
| lawsuit | 910 | 751 | 395 | 356 | 159 | 52.60% | 0.0 | neutral_learning |
| disclosure_violation | 277 | 203 | 85 | 118 | 74 | 41.87% | -5.0 | mild_negative_learning |
| bond_with_warrant | 220 | 201 | 92 | 109 | 19 | 45.77% | 0.0 | neutral_learning |
| bonus_issue | 200 | 193 | 88 | 105 | 7 | 45.60% | 0.0 | neutral_learning |
| spin_off | 216 | 173 | 65 | 108 | 43 | 37.57% | -5.0 | mild_negative_learning |
| earnings_guidance | 116 | 103 | 28 | 75 | 13 | 27.18% | -10.0 | negative_learning |

## Interpretation

- Positive adjustments mean the event type has shown stronger historical performance.
- Negative adjustments mean the event type has shown weaker historical performance.
- Held rules mean there are not enough evaluated cases yet.
- This is a conservative learning layer and should not be interpreted as investment advice.

## Next Step

The next step is to integrate learned_event_score_adjustment into the daily candidate scoring formula.
