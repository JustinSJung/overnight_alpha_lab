# Market-Adjusted Score Integration Report - 2026-12-16

Generated at: 2026-12-16 10:33:35

Source evaluation file: `data/predictions/market_adjusted_evaluation_20261216.csv`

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

- Total rows: **175**
- Total adjustment score: **0.00**
- Average adjustment score: **0.00**

## Adjustment Label Counts

- neutral_adjustment: **175**

## Market-Adjusted Result Counts

- market_data_missing: **175**

## Sample Rows

| event_date | stock_code | corp_name | prediction_direction | market_adjusted_result | market_adjusted_score_adjustment | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|
| 1970-01-01 | 246960 | SCL사이언스 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 277880 | 티에스아이 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 277880 | 티에스아이 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 277880 | 티에스아이 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 317770 | 엑스페릭스 | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 317770 | 엑스페릭스 | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 331920 | 셀레믹스 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 331920 | 셀레믹스 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 064290 | 인텍플러스 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 064290 | 인텍플러스 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 064290 | 인텍플러스 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 064290 | 인텍플러스 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 002020 | 코오롱 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 002020 | 코오롱 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 002020 | 코오롱 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 412350 | 레이저쎌 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 412350 | 레이저쎌 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 412350 | 레이저쎌 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 003070 | 코오롱글로벌 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 003070 | 코오롱글로벌 | positive | market_data_missing | 0 | N/A |

## Next Step

The next step is to connect this adjustment score directly into the daily stock recommender's final adjusted score.
