# Market-Adjusted Evaluation Report - 2026-12-14

Generated at: 2026-12-14 10:36:44

Source feature file: `data/processed/market_adjusted_features_20261214.csv`

## Purpose

This report evaluates prediction results using market-adjusted returns. It helps distinguish event-driven stock reactions from broader market movement.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Summary

- Total rows: **477**
- market_data_missing: **477**

## Interpretation

- `market_adjusted_success`: stock moved correctly and outperformed the market.
- `market_driven_weak_success`: stock moved correctly but did not outperform the market.
- `relative_success_but_absolute_loss`: stock fell but outperformed a weaker market.
- `market_adjusted_failure`: stock failed after adjusting for market movement.
- `market_driven_volatility`: movement may be mostly explained by market-wide movement.

## Sample Rows

| event_date | stock_code | corp_name | prediction_direction | prediction_result | market_adjusted_result | next_close_return | market_next_close_return | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 083790 | CG인바이츠 | volatile | success | market_data_missing | 12.12% | N/A | N/A |
| 1970-01-01 | 366030 | 나인앤컴퍼니 | negative | success | market_data_missing | -0.27% | N/A | N/A |
| 1970-01-01 | 065420 | 에스아이리소스 | negative | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 065420 | 에스아이리소스 | negative | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 317240 | TS트릴리온 | negative | failure | market_data_missing | 9.98% | N/A | N/A |
| 1970-01-01 | 317240 | TS트릴리온 | negative | failure | market_data_missing | 9.98% | N/A | N/A |
| 1970-01-01 | 317240 | TS트릴리온 | negative | failure | market_data_missing | 9.98% | N/A | N/A |
| 1970-01-01 | 317240 | TS트릴리온 | negative | failure | market_data_missing | 9.98% | N/A | N/A |
| 1970-01-01 | 317240 | TS트릴리온 | negative | failure | market_data_missing | 9.98% | N/A | N/A |
| 1970-01-01 | 317240 | TS트릴리온 | negative | failure | market_data_missing | 9.98% | N/A | N/A |
| 1970-01-01 | 317240 | TS트릴리온 | negative | failure | market_data_missing | 9.98% | N/A | N/A |
| 1970-01-01 | 317240 | TS트릴리온 | negative | failure | market_data_missing | 9.98% | N/A | N/A |
| 1970-01-01 | 317240 | TS트릴리온 | negative | failure | market_data_missing | 9.98% | N/A | N/A |
| 1970-01-01 | 317240 | TS트릴리온 | negative | failure | market_data_missing | 9.98% | N/A | N/A |
| 1970-01-01 | 317240 | TS트릴리온 | volatile | success | market_data_missing | 9.98% | N/A | N/A |
| 1970-01-01 | 317240 | TS트릴리온 | volatile | success | market_data_missing | 9.98% | N/A | N/A |
| 1970-01-01 | 317240 | TS트릴리온 | volatile | success | market_data_missing | 9.98% | N/A | N/A |
| 1970-01-01 | 317240 | TS트릴리온 | volatile | success | market_data_missing | 9.98% | N/A | N/A |
| 1970-01-01 | 317240 | TS트릴리온 | volatile | success | market_data_missing | 9.98% | N/A | N/A |
| 1970-01-01 | 317240 | TS트릴리온 | volatile | success | market_data_missing | 9.98% | N/A | N/A |

## Next Step

The next step is to use market-adjusted evaluation results in confidence tracking and daily recommendation scoring.
