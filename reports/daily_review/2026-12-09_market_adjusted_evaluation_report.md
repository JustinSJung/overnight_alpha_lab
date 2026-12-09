# Market-Adjusted Evaluation Report - 2026-12-09

Generated at: 2026-12-09 07:27:16

Source feature file: `data/processed/market_adjusted_features_20261209.csv`

## Purpose

This report evaluates prediction results using market-adjusted returns. It helps distinguish event-driven stock reactions from broader market movement.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Summary

- Total rows: **355**
- market_data_missing: **355**

## Interpretation

- `market_adjusted_success`: stock moved correctly and outperformed the market.
- `market_driven_weak_success`: stock moved correctly but did not outperform the market.
- `relative_success_but_absolute_loss`: stock fell but outperformed a weaker market.
- `market_adjusted_failure`: stock failed after adjusting for market movement.
- `market_driven_volatility`: movement may be mostly explained by market-wide movement.

## Sample Rows

| event_date | stock_code | corp_name | prediction_direction | prediction_result | market_adjusted_result | next_close_return | market_next_close_return | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 028300 | HLB | volatile | success | market_data_missing | -2.60% | N/A | N/A |
| 1970-01-01 | 067630 | HLB생명과학 | volatile | success | market_data_missing | -2.39% | N/A | N/A |
| 1970-01-01 | 067080 | 대화제약 | negative | failure | market_data_missing | 1.29% | N/A | N/A |
| 1970-01-01 | 159910 | 에코글로우 | negative | failure | market_data_missing | 1.12% | N/A | N/A |
| 1970-01-01 | 159910 | 에코글로우 | negative | failure | market_data_missing | 1.12% | N/A | N/A |
| 1970-01-01 | 159910 | 에코글로우 | negative | failure | market_data_missing | 1.12% | N/A | N/A |
| 1970-01-01 | 224060 | 더코디 | negative | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 224060 | 더코디 | negative | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 224060 | 더코디 | negative | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 065420 | 에스아이리소스 | positive | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 187660 | 페니트리움바이오 | positive | failure | market_data_missing | -7.36% | N/A | N/A |
| 1970-01-01 | 0220W0 | 한화머시너리앤서비스홀딩스 | negative | success | market_data_missing | -0.62% | N/A | N/A |
| 1970-01-01 | 078160 | 메디포스트 | volatile | success | market_data_missing | -3.59% | N/A | N/A |
| 1970-01-01 | 078160 | 메디포스트 | volatile | success | market_data_missing | -3.59% | N/A | N/A |
| 1970-01-01 | 078160 | 메디포스트 | volatile | success | market_data_missing | -3.59% | N/A | N/A |
| 1970-01-01 | 078160 | 메디포스트 | volatile | success | market_data_missing | -3.59% | N/A | N/A |
| 1970-01-01 | 260870 | SK시그넷 | volatile | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 260870 | SK시그넷 | volatile | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 260870 | SK시그넷 | volatile | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 260870 | SK시그넷 | volatile | failure | market_data_missing | 0.00% | N/A | N/A |

## Next Step

The next step is to use market-adjusted evaluation results in confidence tracking and daily recommendation scoring.
