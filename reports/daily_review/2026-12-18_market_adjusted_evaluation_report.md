# Market-Adjusted Evaluation Report - 2026-12-18

Generated at: 2026-12-18 03:40:08

Source feature file: `data/processed/market_adjusted_features_20261218.csv`

## Purpose

This report evaluates prediction results using market-adjusted returns. It helps distinguish event-driven stock reactions from broader market movement.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Summary

- Total rows: **240**
- market_data_missing: **240**

## Interpretation

- `market_adjusted_success`: stock moved correctly and outperformed the market.
- `market_driven_weak_success`: stock moved correctly but did not outperform the market.
- `relative_success_but_absolute_loss`: stock fell but outperformed a weaker market.
- `market_adjusted_failure`: stock failed after adjusting for market movement.
- `market_driven_volatility`: movement may be mostly explained by market-wide movement.

## Sample Rows

| event_date | stock_code | corp_name | prediction_direction | prediction_result | market_adjusted_result | next_close_return | market_next_close_return | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 011300 | 우성머티리얼스 | volatile | failure | market_data_missing | -1.19% | N/A | N/A |
| 1970-01-01 | 011300 | 우성머티리얼스 | volatile | failure | market_data_missing | -1.19% | N/A | N/A |
| 1970-01-01 | 011300 | 우성머티리얼스 | volatile | failure | market_data_missing | -1.19% | N/A | N/A |
| 1970-01-01 | 042420 | 네오위즈홀딩스 | volatile | failure | market_data_missing | 0.11% | N/A | N/A |
| 1970-01-01 | 095660 | 네오위즈 | volatile | failure | market_data_missing | 1.30% | N/A | N/A |
| 1970-01-01 | 262260 | 에이프로 | negative | success | market_data_missing | -2.52% | N/A | N/A |
| 1970-01-01 | 105550 | 엣지파운드리 | negative | failure | market_data_missing | 0.29% | N/A | N/A |
| 1970-01-01 | 041910 | 폴라리스AI파마 | negative | success | market_data_missing | -2.92% | N/A | N/A |
| 1970-01-01 | 486990 | 노타 | positive | failure | market_data_missing | -6.14% | N/A | N/A |
| 1970-01-01 | 001470 | 삼부토건 | positive | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 137310 | 에스디바이오센서 | negative | failure | market_data_missing | 0.48% | N/A | N/A |
| 1970-01-01 | 000720 | 현대건설 | positive | success | market_data_missing | 4.40% | N/A | N/A |
| 1970-01-01 | 003470 | 유안타증권 | volatile | failure | market_data_missing | -0.48% | N/A | N/A |
| 1970-01-01 | 005960 | 동부건설 | positive | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 005960 | 동부건설 | positive | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 005960 | 동부건설 | positive | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 005960 | 동부건설 | positive | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 331920 | 셀레믹스 | negative | success | market_data_missing | -0.38% | N/A | N/A |
| 1970-01-01 | 331920 | 셀레믹스 | negative | success | market_data_missing | -0.38% | N/A | N/A |
| 1970-01-01 | 363280 | 티와이홀딩스 | positive | failure | market_data_missing | -1.16% | N/A | N/A |

## Next Step

The next step is to use market-adjusted evaluation results in confidence tracking and daily recommendation scoring.
