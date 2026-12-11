# Auto Rule Update Report - 2026-12-11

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
| major_shareholder_change | 3988 | 3295 | 1316 | 1979 | 693 | 39.94% | -5.0 | mild_negative_learning |
| paid_in_capital_increase | 3752 | 3170 | 1750 | 1420 | 582 | 55.21% | 5.0 | mild_positive_learning |
| supply_contract | 2539 | 2144 | 857 | 1287 | 395 | 39.97% | -5.0 | mild_negative_learning |
| convertible_bond | 2022 | 1649 | 942 | 707 | 373 | 57.13% | 5.0 | mild_positive_learning |
| merger | 1241 | 1080 | 518 | 562 | 161 | 47.96% | 0.0 | neutral_learning |
| lawsuit | 860 | 717 | 380 | 337 | 143 | 53.00% | 0.0 | neutral_learning |
| investment_decision | 803 | 676 | 325 | 351 | 127 | 48.08% | 0.0 | neutral_learning |
| disclosure_violation | 264 | 190 | 81 | 109 | 74 | 42.63% | -5.0 | mild_negative_learning |
| bond_with_warrant | 188 | 176 | 68 | 108 | 12 | 38.64% | -5.0 | mild_negative_learning |
| bonus_issue | 167 | 160 | 87 | 73 | 7 | 54.37% | 0.0 | neutral_learning |
| spin_off | 189 | 153 | 54 | 99 | 36 | 35.29% | -5.0 | mild_negative_learning |
| earnings_guidance | 113 | 102 | 28 | 74 | 11 | 27.45% | -10.0 | negative_learning |

## Interpretation

- Positive adjustments mean the event type has shown stronger historical performance.
- Negative adjustments mean the event type has shown weaker historical performance.
- Held rules mean there are not enough evaluated cases yet.
- This is a conservative learning layer and should not be interpreted as investment advice.

## Next Step

The next step is to integrate learned_event_score_adjustment into the daily candidate scoring formula.
