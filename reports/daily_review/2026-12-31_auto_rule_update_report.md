# Auto Rule Update Report - 2026-12-31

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
| major_shareholder_change | 5150 | 4147 | 1759 | 2388 | 1003 | 42.42% | -5.0 | mild_negative_learning |
| paid_in_capital_increase | 4412 | 3668 | 2009 | 1659 | 744 | 54.77% | 0.0 | neutral_learning |
| supply_contract | 3546 | 2772 | 1094 | 1678 | 774 | 39.47% | -5.0 | mild_negative_learning |
| convertible_bond | 2536 | 2097 | 1193 | 904 | 439 | 56.89% | 5.0 | mild_positive_learning |
| merger | 1468 | 1270 | 599 | 671 | 198 | 47.17% | 0.0 | neutral_learning |
| investment_decision | 980 | 808 | 391 | 417 | 172 | 48.39% | 0.0 | neutral_learning |
| lawsuit | 937 | 768 | 409 | 359 | 169 | 53.26% | 0.0 | neutral_learning |
| disclosure_violation | 282 | 205 | 86 | 119 | 77 | 41.95% | -5.0 | mild_negative_learning |
| bonus_issue | 218 | 203 | 97 | 106 | 15 | 47.78% | 0.0 | neutral_learning |
| bond_with_warrant | 220 | 201 | 92 | 109 | 19 | 45.77% | 0.0 | neutral_learning |
| spin_off | 217 | 173 | 65 | 108 | 44 | 37.57% | -5.0 | mild_negative_learning |
| earnings_guidance | 128 | 109 | 30 | 79 | 19 | 27.52% | -10.0 | negative_learning |

## Interpretation

- Positive adjustments mean the event type has shown stronger historical performance.
- Negative adjustments mean the event type has shown weaker historical performance.
- Held rules mean there are not enough evaluated cases yet.
- This is a conservative learning layer and should not be interpreted as investment advice.

## Next Step

The next step is to integrate learned_event_score_adjustment into the daily candidate scoring formula.
