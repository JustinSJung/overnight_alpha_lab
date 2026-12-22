# Auto Rule Update Report - 2026-12-22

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
| major_shareholder_change | 4645 | 3905 | 1685 | 2220 | 740 | 43.15% | -5.0 | mild_negative_learning |
| paid_in_capital_increase | 4148 | 3542 | 1929 | 1613 | 606 | 54.46% | 0.0 | neutral_learning |
| supply_contract | 2981 | 2527 | 1001 | 1526 | 454 | 39.61% | -5.0 | mild_negative_learning |
| convertible_bond | 2299 | 1910 | 1125 | 785 | 389 | 58.90% | 5.0 | mild_positive_learning |
| merger | 1359 | 1174 | 527 | 647 | 185 | 44.89% | -5.0 | mild_negative_learning |
| investment_decision | 887 | 756 | 361 | 395 | 131 | 47.75% | 0.0 | neutral_learning |
| lawsuit | 894 | 750 | 395 | 355 | 144 | 52.67% | 0.0 | neutral_learning |
| disclosure_violation | 276 | 202 | 84 | 118 | 74 | 41.58% | -5.0 | mild_negative_learning |
| bond_with_warrant | 214 | 201 | 92 | 109 | 13 | 45.77% | 0.0 | neutral_learning |
| bonus_issue | 200 | 193 | 88 | 105 | 7 | 45.60% | 0.0 | neutral_learning |
| spin_off | 207 | 171 | 64 | 107 | 36 | 37.43% | -5.0 | mild_negative_learning |
| earnings_guidance | 114 | 103 | 28 | 75 | 11 | 27.18% | -10.0 | negative_learning |

## Interpretation

- Positive adjustments mean the event type has shown stronger historical performance.
- Negative adjustments mean the event type has shown weaker historical performance.
- Held rules mean there are not enough evaluated cases yet.
- This is a conservative learning layer and should not be interpreted as investment advice.

## Next Step

The next step is to integrate learned_event_score_adjustment into the daily candidate scoring formula.
