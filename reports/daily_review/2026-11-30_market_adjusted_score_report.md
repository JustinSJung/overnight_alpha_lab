# Market-Adjusted Score Integration Report - 2026-11-30

Generated at: 2026-11-30 05:06:27

Source evaluation file: `data/predictions/market_adjusted_evaluation_20261130.csv`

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

- Total rows: **245**
- Total adjustment score: **0.00**
- Average adjustment score: **0.00**

## Adjustment Label Counts

- neutral_adjustment: **245**

## Market-Adjusted Result Counts

- market_data_missing: **245**

## Sample Rows

| event_date | stock_code | corp_name | prediction_direction | market_adjusted_result | market_adjusted_score_adjustment | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|
| 1970-01-01 | 006120 | SK디스커버리 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 006120 | SK디스커버리 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 445680 | 큐리옥스바이오시스템즈 | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 000950 | 전방 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 000950 | 전방 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 090710 | 휴림로봇 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 475040 | 스트라드비젼 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 348370 | 엔켐 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 027040 | 서울전자통신 | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 027040 | 서울전자통신 | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 027040 | 서울전자통신 | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 027040 | 서울전자통신 | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 027040 | 서울전자통신 | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 027040 | 서울전자통신 | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 365330 | 에스와이스틸텍 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 365330 | 에스와이스틸텍 | positive | market_data_missing | 0 | N/A |

## Next Step

The next step is to connect this adjustment score directly into the daily stock recommender's final adjusted score.
