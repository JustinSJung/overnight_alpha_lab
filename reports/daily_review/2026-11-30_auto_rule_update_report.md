# Auto Rule Update Report - 2026-11-30

## Purpose

This report summarizes automatically learned event-type score adjustments based on accumulated prediction success and failure history.

The original rule-based event scoring file is not overwritten. The learned rules are saved separately and can be safely used as an additional score layer.

## Summary

- Total event types: **12**
- Active learned rules: **8**
- Positive adjustment rules: **2**
- Negative adjustment rules: **6**
- Held due to insufficient data: **0**
- Minimum evaluated count: **5**

## Learned Event Rules

| event_type | total_count | evaluated_count | success_count | failure_count | pending_count | success_rate | learned_event_score_adjustment | learning_label |
|---|---|---|---|---|---|---|---|---|
| major_shareholder_change | 3570 | 2936 | 1176 | 1760 | 634 | 40.05% | -5.0 | mild_negative_learning |
| paid_in_capital_increase | 3262 | 2741 | 1513 | 1228 | 521 | 55.20% | 5.0 | mild_positive_learning |
| supply_contract | 2137 | 1811 | 691 | 1120 | 326 | 38.16% | -5.0 | mild_negative_learning |
| convertible_bond | 1796 | 1463 | 841 | 622 | 333 | 57.48% | 5.0 | mild_positive_learning |
| merger | 1017 | 921 | 475 | 446 | 96 | 51.57% | 0.0 | neutral_learning |
| lawsuit | 727 | 606 | 309 | 297 | 121 | 50.99% | 0.0 | neutral_learning |
| investment_decision | 680 | 565 | 285 | 280 | 115 | 50.44% | 0.0 | neutral_learning |
| disclosure_violation | 234 | 164 | 70 | 94 | 70 | 42.68% | -5.0 | mild_negative_learning |
| bond_with_warrant | 172 | 160 | 63 | 97 | 12 | 39.37% | -5.0 | mild_negative_learning |
| bonus_issue | 132 | 129 | 68 | 61 | 3 | 52.71% | 0.0 | neutral_learning |
| spin_off | 159 | 123 | 48 | 75 | 36 | 39.02% | -5.0 | mild_negative_learning |
| earnings_guidance | 100 | 96 | 28 | 68 | 4 | 29.17% | -10.0 | negative_learning |

## Interpretation

- Positive adjustments mean the event type has shown stronger historical performance.
- Negative adjustments mean the event type has shown weaker historical performance.
- Held rules mean there are not enough evaluated cases yet.
- This is a conservative learning layer and should not be interpreted as investment advice.

## Next Step

The next step is to integrate learned_event_score_adjustment into the daily candidate scoring formula.
