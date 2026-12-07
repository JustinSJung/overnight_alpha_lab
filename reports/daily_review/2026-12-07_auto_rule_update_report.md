# Auto Rule Update Report - 2026-12-07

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
| major_shareholder_change | 3820 | 3127 | 1229 | 1898 | 693 | 39.30% | -5.0 | mild_negative_learning |
| paid_in_capital_increase | 3493 | 2912 | 1573 | 1339 | 581 | 54.02% | 0.0 | neutral_learning |
| supply_contract | 2403 | 2008 | 796 | 1212 | 395 | 39.64% | -5.0 | mild_negative_learning |
| convertible_bond | 1919 | 1546 | 871 | 675 | 373 | 56.34% | 5.0 | mild_positive_learning |
| merger | 1135 | 974 | 476 | 498 | 161 | 48.87% | 0.0 | neutral_learning |
| lawsuit | 788 | 645 | 314 | 331 | 143 | 48.68% | 0.0 | neutral_learning |
| investment_decision | 744 | 617 | 303 | 314 | 127 | 49.11% | 0.0 | neutral_learning |
| disclosure_violation | 249 | 175 | 78 | 97 | 74 | 44.57% | -5.0 | mild_negative_learning |
| bond_with_warrant | 183 | 171 | 63 | 108 | 12 | 36.84% | -5.0 | mild_negative_learning |
| bonus_issue | 152 | 145 | 72 | 73 | 7 | 49.66% | 0.0 | neutral_learning |
| spin_off | 161 | 125 | 49 | 76 | 36 | 39.20% | -5.0 | mild_negative_learning |
| earnings_guidance | 113 | 102 | 28 | 74 | 11 | 27.45% | -10.0 | negative_learning |

## Interpretation

- Positive adjustments mean the event type has shown stronger historical performance.
- Negative adjustments mean the event type has shown weaker historical performance.
- Held rules mean there are not enough evaluated cases yet.
- This is a conservative learning layer and should not be interpreted as investment advice.

## Next Step

The next step is to integrate learned_event_score_adjustment into the daily candidate scoring formula.
