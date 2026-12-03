# Auto Rule Update Report - 2026-12-03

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
| major_shareholder_change | 3749 | 3056 | 1195 | 1861 | 693 | 39.10% | -5.0 | mild_negative_learning |
| paid_in_capital_increase | 3417 | 2836 | 1539 | 1297 | 581 | 54.27% | 0.0 | neutral_learning |
| supply_contract | 2323 | 1928 | 772 | 1156 | 395 | 40.04% | -5.0 | mild_negative_learning |
| convertible_bond | 1888 | 1515 | 851 | 664 | 373 | 56.17% | 5.0 | mild_positive_learning |
| merger | 1085 | 924 | 475 | 449 | 161 | 51.41% | 0.0 | neutral_learning |
| lawsuit | 772 | 629 | 310 | 319 | 143 | 49.28% | 0.0 | neutral_learning |
| investment_decision | 731 | 604 | 299 | 305 | 127 | 49.50% | 0.0 | neutral_learning |
| bond_with_warrant | 183 | 171 | 63 | 108 | 12 | 36.84% | -5.0 | mild_negative_learning |
| disclosure_violation | 238 | 164 | 70 | 94 | 74 | 42.68% | -5.0 | mild_negative_learning |
| bonus_issue | 148 | 141 | 68 | 73 | 7 | 48.23% | 0.0 | neutral_learning |
| spin_off | 159 | 123 | 48 | 75 | 36 | 39.02% | -5.0 | mild_negative_learning |
| earnings_guidance | 107 | 96 | 28 | 68 | 11 | 29.17% | -10.0 | negative_learning |

## Interpretation

- Positive adjustments mean the event type has shown stronger historical performance.
- Negative adjustments mean the event type has shown weaker historical performance.
- Held rules mean there are not enough evaluated cases yet.
- This is a conservative learning layer and should not be interpreted as investment advice.

## Next Step

The next step is to integrate learned_event_score_adjustment into the daily candidate scoring formula.
