# Market-Adjusted Evaluation Report - 2026-11-30

Generated at: 2026-11-30 05:06:27

Source feature file: `data/processed/market_adjusted_features_20261130.csv`

## Purpose

This report evaluates prediction results using market-adjusted returns. It helps distinguish event-driven stock reactions from broader market movement.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Summary

- Total rows: **245**
- market_data_missing: **245**

## Interpretation

- `market_adjusted_success`: stock moved correctly and outperformed the market.
- `market_driven_weak_success`: stock moved correctly but did not outperform the market.
- `relative_success_but_absolute_loss`: stock fell but outperformed a weaker market.
- `market_adjusted_failure`: stock failed after adjusting for market movement.
- `market_driven_volatility`: movement may be mostly explained by market-wide movement.

## Sample Rows

| event_date | stock_code | corp_name | prediction_direction | prediction_result | market_adjusted_result | next_close_return | market_next_close_return | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 6120 | SK디스커버리 | positive | success | market_data_missing | 1.68% | N/A | N/A |
| 1970-01-01 | 6120 | SK디스커버리 | positive | success | market_data_missing | 1.68% | N/A | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | failure | market_data_missing | -0.35% | N/A | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | failure | market_data_missing | -0.35% | N/A | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | failure | market_data_missing | -0.35% | N/A | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | failure | market_data_missing | -0.35% | N/A | N/A |
| 1970-01-01 | 445680 | 큐리옥스바이오시스템즈 | negative | failure | market_data_missing | 4.22% | N/A | N/A |
| 1970-01-01 | 950 | 전방 | volatile | failure | market_data_missing | -1.68% | N/A | N/A |
| 1970-01-01 | 950 | 전방 | volatile | failure | market_data_missing | -1.68% | N/A | N/A |
| 1970-01-01 | 90710 | 휴림로봇 | volatile | failure | market_data_missing | 1.79% | N/A | N/A |
| 1970-01-01 | 475040 | 스트라드비젼 | positive | success | market_data_missing | 7.76% | N/A | N/A |
| 1970-01-01 | 348370 | 엔켐 | volatile | success | market_data_missing | -4.05% | N/A | N/A |
| 1970-01-01 | 27040 | 서울전자통신 | negative | failure | market_data_missing | 9.13% | N/A | N/A |
| 1970-01-01 | 27040 | 서울전자통신 | negative | failure | market_data_missing | 9.13% | N/A | N/A |
| 1970-01-01 | 27040 | 서울전자통신 | negative | failure | market_data_missing | 9.13% | N/A | N/A |
| 1970-01-01 | 27040 | 서울전자통신 | negative | failure | market_data_missing | 9.13% | N/A | N/A |
| 1970-01-01 | 27040 | 서울전자통신 | negative | failure | market_data_missing | 9.13% | N/A | N/A |
| 1970-01-01 | 27040 | 서울전자통신 | negative | failure | market_data_missing | 9.13% | N/A | N/A |
| 1970-01-01 | 365330 | 에스와이스틸텍 | positive | success | market_data_missing | 3.29% | N/A | N/A |
| 1970-01-01 | 365330 | 에스와이스틸텍 | positive | success | market_data_missing | 3.29% | N/A | N/A |

## Next Step

The next step is to use market-adjusted evaluation results in confidence tracking and daily recommendation scoring.
