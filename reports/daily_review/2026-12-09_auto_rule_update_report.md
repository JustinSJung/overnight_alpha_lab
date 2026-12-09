# Auto Rule Update Report - 2026-12-09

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
| major_shareholder_change | 3894 | 3201 | 1257 | 1944 | 693 | 39.27% | -5.0 | mild_negative_learning |
| paid_in_capital_increase | 3614 | 3033 | 1657 | 1376 | 581 | 54.63% | 0.0 | neutral_learning |
| supply_contract | 2454 | 2059 | 825 | 1234 | 395 | 40.07% | -5.0 | mild_negative_learning |
| convertible_bond | 1991 | 1618 | 927 | 691 | 373 | 57.29% | 5.0 | mild_positive_learning |
| merger | 1203 | 1042 | 491 | 551 | 161 | 47.12% | 0.0 | neutral_learning |
| lawsuit | 854 | 711 | 376 | 335 | 143 | 52.88% | 0.0 | neutral_learning |
| investment_decision | 779 | 652 | 307 | 345 | 127 | 47.09% | 0.0 | neutral_learning |
| disclosure_violation | 256 | 182 | 78 | 104 | 74 | 42.86% | -5.0 | mild_negative_learning |
| bond_with_warrant | 184 | 172 | 64 | 108 | 12 | 37.21% | -5.0 | mild_negative_learning |
| bonus_issue | 166 | 159 | 86 | 73 | 7 | 54.09% | 0.0 | neutral_learning |
| spin_off | 188 | 152 | 53 | 99 | 36 | 34.87% | -10.0 | negative_learning |
| earnings_guidance | 113 | 102 | 28 | 74 | 11 | 27.45% | -10.0 | negative_learning |

## Interpretation

- Positive adjustments mean the event type has shown stronger historical performance.
- Negative adjustments mean the event type has shown weaker historical performance.
- Held rules mean there are not enough evaluated cases yet.
- This is a conservative learning layer and should not be interpreted as investment advice.

## Next Step

The next step is to integrate learned_event_score_adjustment into the daily candidate scoring formula.
