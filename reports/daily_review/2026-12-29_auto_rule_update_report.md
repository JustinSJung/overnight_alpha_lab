# Auto Rule Update Report - 2026-12-29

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
| major_shareholder_change | 4860 | 4063 | 1707 | 2356 | 797 | 42.01% | -5.0 | mild_negative_learning |
| paid_in_capital_increase | 4249 | 3629 | 1987 | 1642 | 620 | 54.75% | 0.0 | neutral_learning |
| supply_contract | 3278 | 2691 | 1057 | 1634 | 587 | 39.28% | -5.0 | mild_negative_learning |
| convertible_bond | 2481 | 2060 | 1187 | 873 | 421 | 57.62% | 5.0 | mild_positive_learning |
| merger | 1417 | 1223 | 565 | 658 | 194 | 46.20% | 0.0 | neutral_learning |
| investment_decision | 943 | 775 | 375 | 400 | 168 | 48.39% | 0.0 | neutral_learning |
| lawsuit | 925 | 766 | 408 | 358 | 159 | 53.26% | 0.0 | neutral_learning |
| disclosure_violation | 277 | 203 | 85 | 118 | 74 | 41.87% | -5.0 | mild_negative_learning |
| bonus_issue | 208 | 201 | 96 | 105 | 7 | 47.76% | 0.0 | neutral_learning |
| bond_with_warrant | 220 | 201 | 92 | 109 | 19 | 45.77% | 0.0 | neutral_learning |
| spin_off | 216 | 173 | 65 | 108 | 43 | 37.57% | -5.0 | mild_negative_learning |
| earnings_guidance | 120 | 107 | 30 | 77 | 13 | 28.04% | -10.0 | negative_learning |

## Interpretation

- Positive adjustments mean the event type has shown stronger historical performance.
- Negative adjustments mean the event type has shown weaker historical performance.
- Held rules mean there are not enough evaluated cases yet.
- This is a conservative learning layer and should not be interpreted as investment advice.

## Next Step

The next step is to integrate learned_event_score_adjustment into the daily candidate scoring formula.
