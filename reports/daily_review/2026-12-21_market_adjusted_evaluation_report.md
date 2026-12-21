# Market-Adjusted Evaluation Report - 2026-12-21

Generated at: 2026-12-21 03:25:35

Source feature file: `data/processed/market_adjusted_features_20261221.csv`

## Purpose

This report evaluates prediction results using market-adjusted returns. It helps distinguish event-driven stock reactions from broader market movement.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Summary

- Total rows: **429**
- market_data_missing: **428**
- pending: **1**

## Interpretation

- `market_adjusted_success`: stock moved correctly and outperformed the market.
- `market_driven_weak_success`: stock moved correctly but did not outperform the market.
- `relative_success_but_absolute_loss`: stock fell but outperformed a weaker market.
- `market_adjusted_failure`: stock failed after adjusting for market movement.
- `market_driven_volatility`: movement may be mostly explained by market-wide movement.

## Sample Rows

| event_date | stock_code | corp_name | prediction_direction | prediction_result | market_adjusted_result | next_close_return | market_next_close_return | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | failure | market_data_missing | -0.86% | N/A | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | failure | market_data_missing | -0.86% | N/A | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | failure | market_data_missing | -0.86% | N/A | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | failure | market_data_missing | -0.86% | N/A | N/A |
| 1970-01-01 | 363280 | 티와이홀딩스 | positive | failure | market_data_missing | -0.92% | N/A | N/A |
| 1970-01-01 | 363280 | 티와이홀딩스 | positive | failure | market_data_missing | -0.92% | N/A | N/A |
| 1970-01-01 | 009410 | 태영건설 | positive | success | market_data_missing | 0.41% | N/A | N/A |
| 1970-01-01 | 009410 | 태영건설 | positive | success | market_data_missing | 0.41% | N/A | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | failure | market_data_missing | -0.86% | N/A | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | failure | market_data_missing | -0.86% | N/A | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | failure | market_data_missing | -0.86% | N/A | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | failure | market_data_missing | -0.86% | N/A | N/A |
| 1970-01-01 | 001040 | CJ | volatile | failure | market_data_missing | -1.50% | N/A | N/A |
| 1970-01-01 | 079160 | CJ CGV | volatile | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 322780 | 코퍼스코리아 | negative | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 002210 | 동성제약 | positive | success | market_data_missing | 0.10% | N/A | N/A |
| 1970-01-01 | 050090 | 비케이홀딩스 | negative | success | market_data_missing | -1.83% | N/A | N/A |
| 1970-01-01 | 050090 | 비케이홀딩스 | negative | success | market_data_missing | -1.83% | N/A | N/A |
| 1970-01-01 | 050090 | 비케이홀딩스 | negative | success | market_data_missing | -1.83% | N/A | N/A |
| 1970-01-01 | 023450 | 동남합성 | volatile | failure | market_data_missing | 0.66% | N/A | N/A |

## Next Step

The next step is to use market-adjusted evaluation results in confidence tracking and daily recommendation scoring.
