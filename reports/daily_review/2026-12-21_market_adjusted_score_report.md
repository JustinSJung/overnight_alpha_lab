# Market-Adjusted Score Integration Report - 2026-12-21

Generated at: 2026-12-21 03:25:35

Source evaluation file: `data/predictions/market_adjusted_evaluation_20261221.csv`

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

- Total rows: **429**
- Total adjustment score: **0.00**
- Average adjustment score: **0.00**

## Adjustment Label Counts

- neutral_adjustment: **429**

## Market-Adjusted Result Counts

- market_data_missing: **428**
- pending: **1**

## Sample Rows

| event_date | stock_code | corp_name | prediction_direction | market_adjusted_result | market_adjusted_score_adjustment | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 363280 | 티와이홀딩스 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 363280 | 티와이홀딩스 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 009410 | 태영건설 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 009410 | 태영건설 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 001040 | CJ | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 079160 | CJ CGV | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 322780 | 코퍼스코리아 | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 002210 | 동성제약 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 050090 | 비케이홀딩스 | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 050090 | 비케이홀딩스 | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 050090 | 비케이홀딩스 | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 023450 | 동남합성 | volatile | market_data_missing | 0 | N/A |

## Next Step

The next step is to connect this adjustment score directly into the daily stock recommender's final adjusted score.
