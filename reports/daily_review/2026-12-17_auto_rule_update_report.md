# Auto Rule Update Report - 2026-12-17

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
| major_shareholder_change | 4325 | 3585 | 1510 | 2075 | 740 | 42.12% | -5.0 | mild_negative_learning |
| paid_in_capital_increase | 3995 | 3389 | 1850 | 1539 | 606 | 54.59% | 0.0 | neutral_learning |
| supply_contract | 2754 | 2300 | 917 | 1383 | 454 | 39.87% | -5.0 | mild_negative_learning |
| convertible_bond | 2196 | 1807 | 1036 | 771 | 389 | 57.33% | 5.0 | mild_positive_learning |
| merger | 1302 | 1118 | 525 | 593 | 184 | 46.96% | 0.0 | neutral_learning |
| lawsuit | 879 | 735 | 388 | 347 | 144 | 52.79% | 0.0 | neutral_learning |
| investment_decision | 838 | 707 | 347 | 360 | 131 | 49.08% | 0.0 | neutral_learning |
| disclosure_violation | 269 | 195 | 82 | 113 | 74 | 42.05% | -5.0 | mild_negative_learning |
| bonus_issue | 200 | 193 | 88 | 105 | 7 | 45.60% | 0.0 | neutral_learning |
| bond_with_warrant | 190 | 177 | 68 | 109 | 13 | 38.42% | -5.0 | mild_negative_learning |
| spin_off | 196 | 160 | 58 | 102 | 36 | 36.25% | -5.0 | mild_negative_learning |
| earnings_guidance | 113 | 102 | 28 | 74 | 11 | 27.45% | -10.0 | negative_learning |

## Interpretation

- Positive adjustments mean the event type has shown stronger historical performance.
- Negative adjustments mean the event type has shown weaker historical performance.
- Held rules mean there are not enough evaluated cases yet.
- This is a conservative learning layer and should not be interpreted as investment advice.

## Next Step

The next step is to integrate learned_event_score_adjustment into the daily candidate scoring formula.
