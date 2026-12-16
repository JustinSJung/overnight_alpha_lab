# Market-Adjusted Evaluation Report - 2026-12-16

Generated at: 2026-12-16 10:33:35

Source feature file: `data/processed/market_adjusted_features_20261216.csv`

## Purpose

This report evaluates prediction results using market-adjusted returns. It helps distinguish event-driven stock reactions from broader market movement.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Summary

- Total rows: **175**
- market_data_missing: **175**

## Interpretation

- `market_adjusted_success`: stock moved correctly and outperformed the market.
- `market_driven_weak_success`: stock moved correctly but did not outperform the market.
- `relative_success_but_absolute_loss`: stock fell but outperformed a weaker market.
- `market_adjusted_failure`: stock failed after adjusting for market movement.
- `market_driven_volatility`: movement may be mostly explained by market-wide movement.

## Sample Rows

| event_date | stock_code | corp_name | prediction_direction | prediction_result | market_adjusted_result | next_close_return | market_next_close_return | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 246960 | SCL사이언스 | volatile | success | market_data_missing | -2.14% | N/A | N/A |
| 1970-01-01 | 277880 | 티에스아이 | positive | success | market_data_missing | 0.37% | N/A | N/A |
| 1970-01-01 | 277880 | 티에스아이 | positive | success | market_data_missing | 0.37% | N/A | N/A |
| 1970-01-01 | 277880 | 티에스아이 | positive | success | market_data_missing | 0.37% | N/A | N/A |
| 1970-01-01 | 317770 | 엑스페릭스 | negative | success | market_data_missing | -4.82% | N/A | N/A |
| 1970-01-01 | 317770 | 엑스페릭스 | negative | success | market_data_missing | -4.82% | N/A | N/A |
| 1970-01-01 | 331920 | 셀레믹스 | volatile | success | market_data_missing | -3.71% | N/A | N/A |
| 1970-01-01 | 331920 | 셀레믹스 | volatile | success | market_data_missing | -3.71% | N/A | N/A |
| 1970-01-01 | 64290 | 인텍플러스 | positive | success | market_data_missing | 6.68% | N/A | N/A |
| 1970-01-01 | 64290 | 인텍플러스 | positive | success | market_data_missing | 6.68% | N/A | N/A |
| 1970-01-01 | 64290 | 인텍플러스 | positive | success | market_data_missing | 6.68% | N/A | N/A |
| 1970-01-01 | 64290 | 인텍플러스 | positive | success | market_data_missing | 6.68% | N/A | N/A |
| 1970-01-01 | 2020 | 코오롱 | positive | success | market_data_missing | 0.66% | N/A | N/A |
| 1970-01-01 | 2020 | 코오롱 | positive | success | market_data_missing | 0.66% | N/A | N/A |
| 1970-01-01 | 2020 | 코오롱 | positive | success | market_data_missing | 0.66% | N/A | N/A |
| 1970-01-01 | 412350 | 레이저쎌 | positive | failure | market_data_missing | -2.03% | N/A | N/A |
| 1970-01-01 | 412350 | 레이저쎌 | positive | failure | market_data_missing | -2.03% | N/A | N/A |
| 1970-01-01 | 412350 | 레이저쎌 | positive | failure | market_data_missing | -2.03% | N/A | N/A |
| 1970-01-01 | 3070 | 코오롱글로벌 | positive | failure | market_data_missing | -0.50% | N/A | N/A |
| 1970-01-01 | 3070 | 코오롱글로벌 | positive | failure | market_data_missing | -0.50% | N/A | N/A |

## Next Step

The next step is to use market-adjusted evaluation results in confidence tracking and daily recommendation scoring.
