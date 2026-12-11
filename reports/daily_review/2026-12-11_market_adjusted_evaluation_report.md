# Market-Adjusted Evaluation Report - 2026-12-11

Generated at: 2026-12-11 12:17:20

Source feature file: `data/processed/market_adjusted_features_20261211.csv`

## Purpose

This report evaluates prediction results using market-adjusted returns. It helps distinguish event-driven stock reactions from broader market movement.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Summary

- Total rows: **279**
- market_data_missing: **279**

## Interpretation

- `market_adjusted_success`: stock moved correctly and outperformed the market.
- `market_driven_weak_success`: stock moved correctly but did not outperform the market.
- `relative_success_but_absolute_loss`: stock fell but outperformed a weaker market.
- `market_adjusted_failure`: stock failed after adjusting for market movement.
- `market_driven_volatility`: movement may be mostly explained by market-wide movement.

## Sample Rows

| event_date | stock_code | corp_name | prediction_direction | prediction_result | market_adjusted_result | next_close_return | market_next_close_return | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 429270 | 시지트로닉스 | volatile | success | market_data_missing | -2.81% | N/A | N/A |
| 1970-01-01 | 429270 | 시지트로닉스 | volatile | success | market_data_missing | -2.81% | N/A | N/A |
| 1970-01-01 | 248170 | 샘표식품 | volatile | success | market_data_missing | -2.58% | N/A | N/A |
| 1970-01-01 | 248170 | 샘표식품 | volatile | success | market_data_missing | -2.58% | N/A | N/A |
| 1970-01-01 | 248170 | 샘표식품 | volatile | success | market_data_missing | -2.58% | N/A | N/A |
| 1970-01-01 | 248170 | 샘표식품 | volatile | success | market_data_missing | -2.58% | N/A | N/A |
| 1970-01-01 | 248170 | 샘표식품 | volatile | success | market_data_missing | -2.58% | N/A | N/A |
| 1970-01-01 | 248170 | 샘표식품 | volatile | success | market_data_missing | -2.58% | N/A | N/A |
| 1970-01-01 | 248170 | 샘표식품 | volatile | success | market_data_missing | -2.58% | N/A | N/A |
| 1970-01-01 | 248170 | 샘표식품 | volatile | success | market_data_missing | -2.58% | N/A | N/A |
| 1970-01-01 | 248170 | 샘표식품 | volatile | success | market_data_missing | -2.58% | N/A | N/A |
| 1970-01-01 | 382150 | 온코크로스 | volatile | success | market_data_missing | -6.50% | N/A | N/A |
| 1970-01-01 | 431190 | 케이쓰리아이 | positive | failure | market_data_missing | -14.87% | N/A | N/A |
| 1970-01-01 | 431190 | 케이쓰리아이 | positive | failure | market_data_missing | -14.87% | N/A | N/A |
| 1970-01-01 | 431190 | 케이쓰리아이 | positive | failure | market_data_missing | -14.87% | N/A | N/A |
| 1970-01-01 | 431190 | 케이쓰리아이 | positive | failure | market_data_missing | -14.87% | N/A | N/A |
| 1970-01-01 | 431190 | 케이쓰리아이 | positive | failure | market_data_missing | -14.87% | N/A | N/A |
| 1970-01-01 | 431190 | 케이쓰리아이 | positive | failure | market_data_missing | -14.87% | N/A | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | success | market_data_missing | 2.22% | N/A | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | success | market_data_missing | 2.22% | N/A | N/A |

## Next Step

The next step is to use market-adjusted evaluation results in confidence tracking and daily recommendation scoring.
