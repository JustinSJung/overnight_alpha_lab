# Market-Adjusted Score Integration Report - 2026-12-09

Generated at: 2026-12-09 07:27:16

Source evaluation file: `data/predictions/market_adjusted_evaluation_20261209.csv`

## Purpose

This report converts market-adjusted evaluation results into recommendation score adjustment signals.

The goal is to reward predictions that outperform the market and penalize results that only appear successful because of broader market movement.

## Score Rules

| Market-Adjusted Result | Score Adjustment |
|---|---:|
| market_adjusted_success | 15 |
| market_driven_weak_success | -5 |
| relative_success_but_absolute_loss | 5 |
| market_adjusted_failure | -15 |
| relative_failure_despite_absolute_gain | -10 |
| market_adjusted_volatility_success | 10 |
| market_driven_volatility | -5 |
| volatility_overestimated | -10 |
| market_data_missing | 0 |
| pending | 0 |
| unknown | 0 |

## Summary

- Total rows: **355**
- Total adjustment score: **0.00**
- Average adjustment score: **0.00**

## Adjustment Label Counts

- neutral_adjustment: **355**

## Market-Adjusted Result Counts

- market_data_missing: **355**

## Sample Rows

| event_date | stock_code | corp_name | prediction_direction | market_adjusted_result | market_adjusted_score_adjustment | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|
| 1970-01-01 | 028300 | HLB | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 067630 | HLB생명과학 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 067080 | 대화제약 | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 159910 | 에코글로우 | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 159910 | 에코글로우 | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 159910 | 에코글로우 | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 224060 | 더코디 | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 224060 | 더코디 | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 224060 | 더코디 | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 065420 | 에스아이리소스 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 187660 | 페니트리움바이오 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 0220W0 | 한화머시너리앤서비스홀딩스 | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 078160 | 메디포스트 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 078160 | 메디포스트 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 078160 | 메디포스트 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 078160 | 메디포스트 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 260870 | SK시그넷 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 260870 | SK시그넷 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 260870 | SK시그넷 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 260870 | SK시그넷 | volatile | market_data_missing | 0 | N/A |

## Next Step

The next step is to connect this adjustment score directly into the daily stock recommender's final adjusted score.
