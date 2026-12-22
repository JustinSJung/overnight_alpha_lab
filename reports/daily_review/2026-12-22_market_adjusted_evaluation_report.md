# Market-Adjusted Evaluation Report - 2026-12-22

Generated at: 2026-12-22 06:05:16

Source feature file: `data/processed/market_adjusted_features_20261222.csv`

## Purpose

This report evaluates prediction results using market-adjusted returns. It helps distinguish event-driven stock reactions from broader market movement.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Summary

- Total rows: **298**
- market_data_missing: **298**

## Interpretation

- `market_adjusted_success`: stock moved correctly and outperformed the market.
- `market_driven_weak_success`: stock moved correctly but did not outperform the market.
- `relative_success_but_absolute_loss`: stock fell but outperformed a weaker market.
- `market_adjusted_failure`: stock failed after adjusting for market movement.
- `market_driven_volatility`: movement may be mostly explained by market-wide movement.

## Sample Rows

| event_date | stock_code | corp_name | prediction_direction | prediction_result | market_adjusted_result | next_close_return | market_next_close_return | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 66790 | 씨씨에스 | negative | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | success | market_data_missing | -5.16% | N/A | N/A |
| 1970-01-01 | 7460 | 에이프로젠 | negative | success | market_data_missing | -3.42% | N/A | N/A |
| 1970-01-01 | 7460 | 에이프로젠 | negative | success | market_data_missing | -3.42% | N/A | N/A |
| 1970-01-01 | 7460 | 에이프로젠 | negative | success | market_data_missing | -3.42% | N/A | N/A |
| 1970-01-01 | 7460 | 에이프로젠 | negative | success | market_data_missing | -3.42% | N/A | N/A |
| 1970-01-01 | 7460 | 에이프로젠 | negative | success | market_data_missing | -3.42% | N/A | N/A |
| 1970-01-01 | 7460 | 에이프로젠 | negative | success | market_data_missing | -3.42% | N/A | N/A |
| 1970-01-01 | 7460 | 에이프로젠 | negative | success | market_data_missing | -3.42% | N/A | N/A |
| 1970-01-01 | 7460 | 에이프로젠 | negative | success | market_data_missing | -3.42% | N/A | N/A |
| 1970-01-01 | 208890 | 미래엔에듀파트너 | negative | failure | market_data_missing | 12.50% | N/A | N/A |
| 1970-01-01 | 32800 | 판타지오 | negative | failure | market_data_missing | 0.42% | N/A | N/A |
| 1970-01-01 | 282720 | 금양그린파워 | volatile | success | market_data_missing | -2.48% | N/A | N/A |
| 1970-01-01 | 332570 | PS일렉트로닉스 | negative | success | market_data_missing | -0.24% | N/A | N/A |
| 1970-01-01 | 332570 | PS일렉트로닉스 | negative | success | market_data_missing | -0.24% | N/A | N/A |
| 1970-01-01 | 332570 | PS일렉트로닉스 | negative | success | market_data_missing | -0.24% | N/A | N/A |
| 1970-01-01 | 332570 | PS일렉트로닉스 | negative | success | market_data_missing | -0.24% | N/A | N/A |
| 1970-01-01 | 332570 | PS일렉트로닉스 | negative | success | market_data_missing | -0.24% | N/A | N/A |
| 1970-01-01 | 332570 | PS일렉트로닉스 | negative | success | market_data_missing | -0.24% | N/A | N/A |
| 1970-01-01 | 332570 | PS일렉트로닉스 | negative | success | market_data_missing | -0.24% | N/A | N/A |

## Next Step

The next step is to use market-adjusted evaluation results in confidence tracking and daily recommendation scoring.
