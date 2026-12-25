# Market-Adjusted Evaluation Report - 2026-12-25

Generated at: 2026-12-25 03:23:17

Source feature file: `data/processed/market_adjusted_features_20261225.csv`

## Purpose

This report evaluates prediction results using market-adjusted returns. It helps distinguish event-driven stock reactions from broader market movement.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Summary

- Total rows: **311**
- pending: **311**

## Interpretation

- `market_adjusted_success`: stock moved correctly and outperformed the market.
- `market_driven_weak_success`: stock moved correctly but did not outperform the market.
- `relative_success_but_absolute_loss`: stock fell but outperformed a weaker market.
- `market_adjusted_failure`: stock failed after adjusting for market movement.
- `market_driven_volatility`: movement may be mostly explained by market-wide movement.

## Sample Rows

| event_date | stock_code | corp_name | prediction_direction | prediction_result | market_adjusted_result | next_close_return | market_next_close_return | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 012630 | HDC | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 012630 | HDC | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 012630 | HDC | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 012630 | HDC | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 012630 | HDC | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 012630 | HDC | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 294870 | IPARK현대산업개발 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 294870 | IPARK현대산업개발 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 294870 | IPARK현대산업개발 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 294870 | IPARK현대산업개발 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 294870 | IPARK현대산업개발 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 294870 | IPARK현대산업개발 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 012630 | HDC | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 012630 | HDC | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 012630 | HDC | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 012630 | HDC | positive | pending | pending | N/A | N/A | N/A |

## Next Step

The next step is to use market-adjusted evaluation results in confidence tracking and daily recommendation scoring.
