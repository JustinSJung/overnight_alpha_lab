# Auto Rule Update Report - 2026-12-18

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
| major_shareholder_change | 4400 | 3660 | 1538 | 2122 | 740 | 42.02% | -5.0 | mild_negative_learning |
| paid_in_capital_increase | 4019 | 3413 | 1865 | 1548 | 606 | 54.64% | 0.0 | neutral_learning |
| supply_contract | 2839 | 2385 | 930 | 1455 | 454 | 38.99% | -5.0 | mild_negative_learning |
| convertible_bond | 2207 | 1818 | 1045 | 773 | 389 | 57.48% | 5.0 | mild_positive_learning |
| merger | 1308 | 1124 | 525 | 599 | 184 | 46.71% | 0.0 | neutral_learning |
| lawsuit | 883 | 739 | 388 | 351 | 144 | 52.50% | 0.0 | neutral_learning |
| investment_decision | 860 | 729 | 356 | 373 | 131 | 48.83% | 0.0 | neutral_learning |
| disclosure_violation | 273 | 199 | 84 | 115 | 74 | 42.21% | -5.0 | mild_negative_learning |
| bonus_issue | 200 | 193 | 88 | 105 | 7 | 45.60% | 0.0 | neutral_learning |
| bond_with_warrant | 199 | 186 | 77 | 109 | 13 | 41.40% | -5.0 | mild_negative_learning |
| spin_off | 196 | 160 | 58 | 102 | 36 | 36.25% | -5.0 | mild_negative_learning |
| earnings_guidance | 113 | 102 | 28 | 74 | 11 | 27.45% | -10.0 | negative_learning |

## Interpretation

- Positive adjustments mean the event type has shown stronger historical performance.
- Negative adjustments mean the event type has shown weaker historical performance.
- Held rules mean there are not enough evaluated cases yet.
- This is a conservative learning layer and should not be interpreted as investment advice.

## Next Step

The next step is to integrate learned_event_score_adjustment into the daily candidate scoring formula.
