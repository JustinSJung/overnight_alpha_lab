# Market-Adjusted Evaluation Report - 2026-12-29

Generated at: 2026-12-29 06:53:24

Source feature file: `data/processed/market_adjusted_features_20261229.csv`

## Purpose

This report evaluates prediction results using market-adjusted returns. It helps distinguish event-driven stock reactions from broader market movement.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Summary

- Total rows: **307**
- market_data_missing: **307**

## Interpretation

- `market_adjusted_success`: stock moved correctly and outperformed the market.
- `market_driven_weak_success`: stock moved correctly but did not outperform the market.
- `relative_success_but_absolute_loss`: stock fell but outperformed a weaker market.
- `market_adjusted_failure`: stock failed after adjusting for market movement.
- `market_driven_volatility`: movement may be mostly explained by market-wide movement.

## Sample Rows

| event_date | stock_code | corp_name | prediction_direction | prediction_result | market_adjusted_result | next_close_return | market_next_close_return | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 010130 | 고려아연 | negative | success | market_data_missing | -5.10% | N/A | N/A |
| 1970-01-01 | 026910 | 광진실업 | negative | success | market_data_missing | -10.58% | N/A | N/A |
| 1970-01-01 | 026910 | 광진실업 | negative | success | market_data_missing | -10.58% | N/A | N/A |
| 1970-01-01 | 026910 | 광진실업 | negative | success | market_data_missing | -10.58% | N/A | N/A |
| 1970-01-01 | 026910 | 광진실업 | negative | success | market_data_missing | -10.58% | N/A | N/A |
| 1970-01-01 | 026910 | 광진실업 | negative | success | market_data_missing | -10.58% | N/A | N/A |
| 1970-01-01 | 026910 | 광진실업 | negative | success | market_data_missing | -10.58% | N/A | N/A |
| 1970-01-01 | 026910 | 광진실업 | negative | success | market_data_missing | -10.58% | N/A | N/A |
| 1970-01-01 | 026910 | 광진실업 | negative | success | market_data_missing | -10.58% | N/A | N/A |
| 1970-01-01 | 026910 | 광진실업 | negative | success | market_data_missing | -10.58% | N/A | N/A |
| 1970-01-01 | 026910 | 광진실업 | negative | success | market_data_missing | -10.58% | N/A | N/A |
| 1970-01-01 | 026910 | 광진실업 | negative | success | market_data_missing | -10.58% | N/A | N/A |
| 1970-01-01 | 026910 | 광진실업 | negative | success | market_data_missing | -10.58% | N/A | N/A |
| 1970-01-01 | 294090 | 이오플로우 | negative | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 294090 | 이오플로우 | negative | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 294090 | 이오플로우 | negative | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 294090 | 이오플로우 | negative | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 294090 | 이오플로우 | negative | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 294090 | 이오플로우 | negative | failure | market_data_missing | 0.00% | N/A | N/A |
| 1970-01-01 | 005960 | 동부건설 | positive | failure | market_data_missing | -3.43% | N/A | N/A |

## Next Step

The next step is to use market-adjusted evaluation results in confidence tracking and daily recommendation scoring.
