# Market-Adjusted Score Integration Report - 2026-12-30

Generated at: 2026-12-30 06:01:11

Source evaluation file: `data/predictions/market_adjusted_evaluation_20261230.csv`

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

- Total rows: **330**
- Total adjustment score: **0.00**
- Average adjustment score: **0.00**

## Adjustment Label Counts

- neutral_adjustment: **330**

## Market-Adjusted Result Counts

- market_data_missing: **329**
- pending: **1**

## Sample Rows

| event_date | stock_code | corp_name | prediction_direction | market_adjusted_result | market_adjusted_score_adjustment | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|
| 1970-01-01 | 203400 | 에이비온 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 012630 | HDC | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 294870 | IPARK현대산업개발 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 348950 | 제이알글로벌리츠 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 065660 | 안트로젠 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 065660 | 안트로젠 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 458650 | 성우 | volatile | market_data_missing | 0 | N/A |
| 1970-01-01 | 013580 | 계룡건설산업 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 013580 | 계룡건설산업 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 013580 | 계룡건설산업 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 013580 | 계룡건설산업 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 307180 | 아이엘 | negative | market_data_missing | 0 | N/A |
| 1970-01-01 | 412350 | 레이저쎌 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 412350 | 레이저쎌 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 001470 | 삼부토건 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 005960 | 동부건설 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 005960 | 동부건설 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 005960 | 동부건설 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 005960 | 동부건설 | positive | market_data_missing | 0 | N/A |
| 1970-01-01 | 377030 | 비트맥스 | volatile | market_data_missing | 0 | N/A |

## Next Step

The next step is to connect this adjustment score directly into the daily stock recommender's final adjusted score.
