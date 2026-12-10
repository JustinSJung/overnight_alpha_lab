# Auto Rule Update Report - 2026-12-10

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
| major_shareholder_change | 3949 | 3256 | 1297 | 1959 | 693 | 39.83% | -5.0 | mild_negative_learning |
| paid_in_capital_increase | 3648 | 3066 | 1661 | 1405 | 582 | 54.17% | 0.0 | neutral_learning |
| supply_contract | 2495 | 2100 | 850 | 1250 | 395 | 40.48% | -5.0 | mild_negative_learning |
| convertible_bond | 2001 | 1628 | 929 | 699 | 373 | 57.06% | 5.0 | mild_positive_learning |
| merger | 1206 | 1045 | 491 | 554 | 161 | 46.99% | 0.0 | neutral_learning |
| lawsuit | 854 | 711 | 376 | 335 | 143 | 52.88% | 0.0 | neutral_learning |
| investment_decision | 782 | 655 | 309 | 346 | 127 | 47.18% | 0.0 | neutral_learning |
| disclosure_violation | 260 | 186 | 81 | 105 | 74 | 43.55% | -5.0 | mild_negative_learning |
| bond_with_warrant | 184 | 172 | 64 | 108 | 12 | 37.21% | -5.0 | mild_negative_learning |
| bonus_issue | 167 | 160 | 87 | 73 | 7 | 54.37% | 0.0 | neutral_learning |
| spin_off | 188 | 152 | 53 | 99 | 36 | 34.87% | -10.0 | negative_learning |
| earnings_guidance | 113 | 102 | 28 | 74 | 11 | 27.45% | -10.0 | negative_learning |

## Interpretation

- Positive adjustments mean the event type has shown stronger historical performance.
- Negative adjustments mean the event type has shown weaker historical performance.
- Held rules mean there are not enough evaluated cases yet.
- This is a conservative learning layer and should not be interpreted as investment advice.

## Next Step

The next step is to integrate learned_event_score_adjustment into the daily candidate scoring formula.
