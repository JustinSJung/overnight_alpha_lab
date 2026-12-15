# Market-Adjusted Evaluation Report - 2026-12-15

Generated at: 2026-12-15 16:40:17

Source feature file: `data/processed/market_adjusted_features_20261215.csv`

## Purpose

This report evaluates prediction results using market-adjusted returns. It helps distinguish event-driven stock reactions from broader market movement.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Summary

- Total rows: **175**
- pending: **175**

## Interpretation

- `market_adjusted_success`: stock moved correctly and outperformed the market.
- `market_driven_weak_success`: stock moved correctly but did not outperform the market.
- `relative_success_but_absolute_loss`: stock fell but outperformed a weaker market.
- `market_adjusted_failure`: stock failed after adjusting for market movement.
- `market_driven_volatility`: movement may be mostly explained by market-wide movement.

## Sample Rows

| event_date | stock_code | corp_name | prediction_direction | prediction_result | market_adjusted_result | next_close_return | market_next_close_return | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 246960 | SCL사이언스 | volatile | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 277880 | 티에스아이 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 277880 | 티에스아이 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 277880 | 티에스아이 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 317770 | 엑스페릭스 | negative | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 317770 | 엑스페릭스 | negative | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 331920 | 셀레믹스 | volatile | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 331920 | 셀레믹스 | volatile | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 64290 | 인텍플러스 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 64290 | 인텍플러스 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 64290 | 인텍플러스 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 64290 | 인텍플러스 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 2020 | 코오롱 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 2020 | 코오롱 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 2020 | 코오롱 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 412350 | 레이저쎌 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 412350 | 레이저쎌 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 412350 | 레이저쎌 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 3070 | 코오롱글로벌 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 3070 | 코오롱글로벌 | positive | pending | pending | N/A | N/A | N/A |

## Next Step

The next step is to use market-adjusted evaluation results in confidence tracking and daily recommendation scoring.
