# Market-Adjusted Score Integration Report - 2026-12-08

Generated at: 2026-12-08 08:27:28

Source evaluation file: `data/predictions/market_adjusted_evaluation_20261208.csv`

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

- Total rows: **181**
- Total adjustment score: **0.00**
- Average adjustment score: **0.00**

## Adjustment Label Counts

- neutral_adjustment: **181**

## Market-Adjusted Result Counts

- market_data_missing: **181**

## Sample Rows

| event_date | stock_code | corp_name | prediction_direction | market_adjusted_result | market_adjusted_score_adjustment | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|
| 1970-01-01 | 043260 | 성호전자 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 043260 | 성호전자 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 043260 | 성호전자 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 043260 | 성호전자 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 043260 | 성호전자 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 023440 | 제이스코홀딩스 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 005690 | 파미셀 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 065060 | 지엔코 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 065060 | 지엔코 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 065060 | 지엔코 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 004960 | 한신공영 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 004960 | 한신공영 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 010130 | 고려아연 | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 039980 | 폴라리스AI | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 039980 | 폴라리스AI | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 039980 | 폴라리스AI | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 039980 | 폴라리스AI | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 060900 | 에이전트AI | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 412350 | 레이저쎌 | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | negative | market_data_missing | 0 | N/A |

## Next Step

The next step is to connect this adjustment score directly into the daily stock recommender's final adjusted score.
