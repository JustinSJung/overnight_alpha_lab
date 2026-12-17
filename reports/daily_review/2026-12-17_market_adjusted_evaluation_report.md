# Market-Adjusted Evaluation Report - 2026-12-17

Generated at: 2026-12-17 04:17:31

Source feature file: `data/processed/market_adjusted_features_20261217.csv`

## Purpose

This report evaluates prediction results using market-adjusted returns. It helps distinguish event-driven stock reactions from broader market movement.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Summary

- Total rows: **304**
- market_data_missing: **304**

## Interpretation

- `market_adjusted_success`: stock moved correctly and outperformed the market.
- `market_driven_weak_success`: stock moved correctly but did not outperform the market.
- `relative_success_but_absolute_loss`: stock fell but outperformed a weaker market.
- `market_adjusted_failure`: stock failed after adjusting for market movement.
- `market_driven_volatility`: movement may be mostly explained by market-wide movement.

## Sample Rows

| event_date | stock_code | corp_name | prediction_direction | prediction_result | market_adjusted_result | next_close_return | market_next_close_return | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 372320 | 큐로셀 | volatile | failure | market_data_missing | -0.99% | N/A | N/A |
| 1970-01-01 | 78590 | 휴림에이텍 | negative | failure | market_data_missing | 23.61% | N/A | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | success | market_data_missing | -6.23% | N/A | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | success | market_data_missing | -6.23% | N/A | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | success | market_data_missing | -6.23% | N/A | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | success | market_data_missing | -6.23% | N/A | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | success | market_data_missing | -6.23% | N/A | N/A |
| 1970-01-01 | 207940 | 삼성바이오로직스 | positive | success | market_data_missing | 0.29% | N/A | N/A |
| 1970-01-01 | 207940 | 삼성바이오로직스 | positive | success | market_data_missing | 0.29% | N/A | N/A |
| 1970-01-01 | 53260 | 금강철강 | negative | success | market_data_missing | -2.93% | N/A | N/A |
| 1970-01-01 | 32350 | 롯데관광개발 | volatile | failure | market_data_missing | -0.13% | N/A | N/A |
| 1970-01-01 | 32350 | 롯데관광개발 | volatile | failure | market_data_missing | -0.13% | N/A | N/A |
| 1970-01-01 | 32350 | 롯데관광개발 | volatile | failure | market_data_missing | -0.13% | N/A | N/A |
| 1970-01-01 | 32350 | 롯데관광개발 | volatile | failure | market_data_missing | -0.13% | N/A | N/A |
| 1970-01-01 | 33310 | 엠투엔 | volatile | success | market_data_missing | -2.10% | N/A | N/A |
| 1970-01-01 | 33310 | 엠투엔 | volatile | success | market_data_missing | -2.10% | N/A | N/A |
| 1970-01-01 | 443060 | HD현대마린솔루션 | negative | success | market_data_missing | -0.49% | N/A | N/A |
| 1970-01-01 | 443060 | HD현대마린솔루션 | negative | success | market_data_missing | -0.49% | N/A | N/A |
| 1970-01-01 | 443060 | HD현대마린솔루션 | negative | success | market_data_missing | -0.49% | N/A | N/A |
| 1970-01-01 | 443060 | HD현대마린솔루션 | negative | success | market_data_missing | -0.49% | N/A | N/A |

## Next Step

The next step is to use market-adjusted evaluation results in confidence tracking and daily recommendation scoring.
