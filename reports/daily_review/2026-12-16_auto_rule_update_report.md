# Auto Rule Update Report - 2026-12-16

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
| major_shareholder_change | 4234 | 3494 | 1461 | 2033 | 740 | 41.81% | -5.0 | mild_negative_learning |
| paid_in_capital_increase | 3907 | 3301 | 1789 | 1512 | 606 | 54.20% | 0.0 | neutral_learning |
| supply_contract | 2692 | 2238 | 903 | 1335 | 454 | 40.35% | -5.0 | mild_negative_learning |
| convertible_bond | 2184 | 1795 | 1031 | 764 | 389 | 57.44% | 5.0 | mild_positive_learning |
| merger | 1294 | 1110 | 522 | 588 | 184 | 47.03% | 0.0 | neutral_learning |
| lawsuit | 873 | 729 | 384 | 345 | 144 | 52.67% | 0.0 | neutral_learning |
| investment_decision | 836 | 705 | 347 | 358 | 131 | 49.22% | 0.0 | neutral_learning |
| disclosure_violation | 266 | 192 | 81 | 111 | 74 | 42.19% | -5.0 | mild_negative_learning |
| bond_with_warrant | 190 | 177 | 68 | 109 | 13 | 38.42% | -5.0 | mild_negative_learning |
| bonus_issue | 168 | 161 | 88 | 73 | 7 | 54.66% | 0.0 | neutral_learning |
| spin_off | 196 | 160 | 58 | 102 | 36 | 36.25% | -5.0 | mild_negative_learning |
| earnings_guidance | 113 | 102 | 28 | 74 | 11 | 27.45% | -10.0 | negative_learning |

## Interpretation

- Positive adjustments mean the event type has shown stronger historical performance.
- Negative adjustments mean the event type has shown weaker historical performance.
- Held rules mean there are not enough evaluated cases yet.
- This is a conservative learning layer and should not be interpreted as investment advice.

## Next Step

The next step is to integrate learned_event_score_adjustment into the daily candidate scoring formula.
