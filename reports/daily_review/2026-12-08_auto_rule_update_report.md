# Auto Rule Update Report - 2026-12-08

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
| major_shareholder_change | 3872 | 3179 | 1253 | 1926 | 693 | 39.41% | -5.0 | mild_negative_learning |
| paid_in_capital_increase | 3530 | 2949 | 1588 | 1361 | 581 | 53.85% | 0.0 | neutral_learning |
| supply_contract | 2433 | 2038 | 820 | 1218 | 395 | 40.24% | -5.0 | mild_negative_learning |
| convertible_bond | 1931 | 1558 | 876 | 682 | 373 | 56.23% | 5.0 | mild_positive_learning |
| merger | 1155 | 994 | 481 | 513 | 161 | 48.39% | 0.0 | neutral_learning |
| lawsuit | 793 | 650 | 315 | 335 | 143 | 48.46% | 0.0 | neutral_learning |
| investment_decision | 759 | 632 | 307 | 325 | 127 | 48.58% | 0.0 | neutral_learning |
| disclosure_violation | 249 | 175 | 78 | 97 | 74 | 44.57% | -5.0 | mild_negative_learning |
| bond_with_warrant | 184 | 172 | 64 | 108 | 12 | 37.21% | -5.0 | mild_negative_learning |
| bonus_issue | 154 | 147 | 74 | 73 | 7 | 50.34% | 0.0 | neutral_learning |
| spin_off | 168 | 132 | 53 | 79 | 36 | 40.15% | -5.0 | mild_negative_learning |
| earnings_guidance | 113 | 102 | 28 | 74 | 11 | 27.45% | -10.0 | negative_learning |

## Interpretation

- Positive adjustments mean the event type has shown stronger historical performance.
- Negative adjustments mean the event type has shown weaker historical performance.
- Held rules mean there are not enough evaluated cases yet.
- This is a conservative learning layer and should not be interpreted as investment advice.

## Next Step

The next step is to integrate learned_event_score_adjustment into the daily candidate scoring formula.
