# Market-Adjusted Evaluation Report - 2026-12-08

Generated at: 2026-12-08 08:27:27

Source feature file: `data/processed/market_adjusted_features_20261208.csv`

## Purpose

This report evaluates prediction results using market-adjusted returns. It helps distinguish event-driven stock reactions from broader market movement.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Summary

- Total rows: **181**
- market_data_missing: **181**

## Interpretation

- `market_adjusted_success`: stock moved correctly and outperformed the market.
- `market_driven_weak_success`: stock moved correctly but did not outperform the market.
- `relative_success_but_absolute_loss`: stock fell but outperformed a weaker market.
- `market_adjusted_failure`: stock failed after adjusting for market movement.
- `market_driven_volatility`: movement may be mostly explained by market-wide movement.

## Sample Rows

| event_date | stock_code | corp_name | prediction_direction | prediction_result | market_adjusted_result | next_close_return | market_next_close_return | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 043260 | 성호전자 | volatile | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 043260 | 성호전자 | volatile | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 043260 | 성호전자 | volatile | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 043260 | 성호전자 | volatile | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 043260 | 성호전자 | volatile | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 023440 | 제이스코홀딩스 | volatile | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 005690 | 파미셀 | positive | success | market_data_missing | 1.44% | N/A | N/A |
| 1970-01-01 | 065060 | 지엔코 | volatile | success | market_data_missing | 4.81% | N/A | N/A |
| 1970-01-01 | 065060 | 지엔코 | volatile | success | market_data_missing | 4.81% | N/A | N/A |
| 1970-01-01 | 065060 | 지엔코 | volatile | success | market_data_missing | 4.81% | N/A | N/A |
| 1970-01-01 | 004960 | 한신공영 | positive | success | market_data_missing | 0.48% | N/A | N/A |
| 1970-01-01 | 004960 | 한신공영 | positive | success | market_data_missing | 0.48% | N/A | N/A |
| 1970-01-01 | 010130 | 고려아연 | negative | success | market_data_missing | -1.18% | N/A | N/A |
| 1970-01-01 | 039980 | 폴라리스AI | negative | failure | market_data_missing | 8.52% | N/A | N/A |
| 1970-01-01 | 039980 | 폴라리스AI | negative | failure | market_data_missing | 8.52% | N/A | N/A |
| 1970-01-01 | 039980 | 폴라리스AI | negative | failure | market_data_missing | 8.52% | N/A | N/A |
| 1970-01-01 | 039980 | 폴라리스AI | negative | failure | market_data_missing | 8.52% | N/A | N/A |
| 1970-01-01 | 060900 | 에이전트AI | negative | success | market_data_missing | -19.49% | N/A | N/A |
| 1970-01-01 | 412350 | 레이저쎌 | negative | failure | market_data_missing | 8.63% | N/A | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | negative | failure | market_data_missing | 2.57% | N/A | N/A |

## Next Step

The next step is to use market-adjusted evaluation results in confidence tracking and daily recommendation scoring.
