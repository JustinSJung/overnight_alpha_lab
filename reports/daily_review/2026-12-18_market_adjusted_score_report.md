# Market-Adjusted Score Integration Report - 2026-12-18

Generated at: 2026-12-18 03:40:09

Source evaluation file: `data/predictions/market_adjusted_evaluation_20261218.csv`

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

- Total rows: **240**
- Total adjustment score: **0.00**
- Average adjustment score: **0.00**

## Adjustment Label Counts

- neutral_adjustment: **240**

## Market-Adjusted Result Counts

- market_data_missing: **240**

## Sample Rows

| event_date | stock_code | corp_name | prediction_direction | market_adjusted_result | market_adjusted_score_adjustment | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|
| 1970-01-01 | 011300 | 우성머티리얼스 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 011300 | 우성머티리얼스 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 011300 | 우성머티리얼스 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 042420 | 네오위즈홀딩스 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 095660 | 네오위즈 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 262260 | 에이프로 | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 105550 | 엣지파운드리 | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 041910 | 폴라리스AI파마 | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 486990 | 노타 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 001470 | 삼부토건 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 137310 | 에스디바이오센서 | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 000720 | 현대건설 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 003470 | 유안타증권 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 005960 | 동부건설 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 005960 | 동부건설 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 005960 | 동부건설 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 005960 | 동부건설 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 331920 | 셀레믹스 | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 331920 | 셀레믹스 | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 363280 | 티와이홀딩스 | positive | market_data_missing | 0 | N/A |

## Next Step

The next step is to connect this adjustment score directly into the daily stock recommender's final adjusted score.
