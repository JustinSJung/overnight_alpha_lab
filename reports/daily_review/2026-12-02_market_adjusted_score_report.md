# Market-Adjusted Score Integration Report - 2026-12-02

Generated at: 2026-12-02 18:10:41

Source evaluation file: `data/predictions/market_adjusted_evaluation_20261202.csv`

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

- Total rows: **127**
- Total adjustment score: **0.00**
- Average adjustment score: **0.00**

## Adjustment Label Counts

- neutral_adjustment: **127**

## Market-Adjusted Result Counts

- pending: **127**

## Sample Rows

| event_date | stock_code | corp_name | prediction_direction | market_adjusted_result | market_adjusted_score_adjustment | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|
| 1970-01-01 | 101000 | KS인더스트리 | negative | pending | 0 | N/A |
| 1970-01-01 | 101000 | KS인더스트리 | negative | pending | 0 | N/A |
| 1970-01-01 | 101000 | KS인더스트리 | negative | pending | 0 | N/A |
| 1970-01-01 | 101000 | KS인더스트리 | negative | pending | 0 | N/A |
| 1970-01-01 | 101000 | KS인더스트리 | negative | pending | 0 | N/A |
| 1970-01-01 | 101000 | KS인더스트리 | negative | pending | 0 | N/A |
| 1970-01-01 | 101000 | KS인더스트리 | negative | pending | 0 | N/A |
| 1970-01-01 | 101000 | KS인더스트리 | negative | pending | 0 | N/A |
| 1970-01-01 | 101000 | KS인더스트리 | negative | pending | 0 | N/A |
| 1970-01-01 | 101000 | KS인더스트리 | negative | pending | 0 | N/A |
| 1970-01-01 | 101000 | KS인더스트리 | negative | pending | 0 | N/A |
| 1970-01-01 | 101000 | KS인더스트리 | negative | pending | 0 | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | negative | pending | 0 | N/A |
| 1970-01-01 | 137310 | 에스디바이오센서 | negative | pending | 0 | N/A |
| 1970-01-01 | 051980 | 중앙첨단소재 | volatile | pending | 0 | N/A |
| 1970-01-01 | 180640 | 한진칼 | volatile | pending | 0 | N/A |
| 1970-01-01 | 003490 | 대한항공 | volatile | pending | 0 | N/A |
| 1970-01-01 | 003490 | 대한항공 | volatile | pending | 0 | N/A |
| 1970-01-01 | 003490 | 대한항공 | volatile | pending | 0 | N/A |
| 1970-01-01 | 003490 | 대한항공 | volatile | pending | 0 | N/A |

## Next Step

The next step is to connect this adjustment score directly into the daily stock recommender's final adjusted score.
