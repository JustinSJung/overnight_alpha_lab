# Market-Adjusted Evaluation Report - 2026-12-30

Generated at: 2026-12-30 06:01:10

Source feature file: `data/processed/market_adjusted_features_20261230.csv`

## Purpose

This report evaluates prediction results using market-adjusted returns. It helps distinguish event-driven stock reactions from broader market movement.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Summary

- Total rows: **330**
- market_data_missing: **329**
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
| 1970-01-01 | 203400 | 에이비온 | volatile | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 012630 | HDC | positive | failure | market_data_missing | -0.42% | N/A | N/A |
| 1970-01-01 | 294870 | IPARK현대산업개발 | positive | success | market_data_missing | 0.37% | N/A | N/A |
| 1970-01-01 | 348950 | 제이알글로벌리츠 | volatile | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 065660 | 안트로젠 | volatile | success | market_data_missing | 2.49% | N/A | N/A |
| 1970-01-01 | 065660 | 안트로젠 | volatile | success | market_data_missing | 2.49% | N/A | N/A |
| 1970-01-01 | 458650 | 성우 | volatile | failure | market_data_missing | 0.73% | N/A | N/A |
| 1970-01-01 | 013580 | 계룡건설산업 | positive | success | market_data_missing | 0.34% | N/A | N/A |
| 1970-01-01 | 013580 | 계룡건설산업 | positive | success | market_data_missing | 0.34% | N/A | N/A |
| 1970-01-01 | 013580 | 계룡건설산업 | positive | success | market_data_missing | 0.34% | N/A | N/A |
| 1970-01-01 | 013580 | 계룡건설산업 | positive | success | market_data_missing | 0.34% | N/A | N/A |
| 1970-01-01 | 307180 | 아이엘 | negative | failure | market_data_missing | 0.74% | N/A | N/A |
| 1970-01-01 | 412350 | 레이저쎌 | positive | failure | market_data_missing | -4.31% | N/A | N/A |
| 1970-01-01 | 412350 | 레이저쎌 | positive | failure | market_data_missing | -4.31% | N/A | N/A |
| 1970-01-01 | 001470 | 삼부토건 | positive | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 005960 | 동부건설 | positive | success | market_data_missing | 2.64% | N/A | N/A |
| 1970-01-01 | 005960 | 동부건설 | positive | success | market_data_missing | 2.64% | N/A | N/A |
| 1970-01-01 | 005960 | 동부건설 | positive | success | market_data_missing | 2.64% | N/A | N/A |
| 1970-01-01 | 005960 | 동부건설 | positive | success | market_data_missing | 2.64% | N/A | N/A |
| 1970-01-01 | 377030 | 비트맥스 | volatile | success | market_data_missing | -3.80% | N/A | N/A |

## Next Step

The next step is to use market-adjusted evaluation results in confidence tracking and daily recommendation scoring.
