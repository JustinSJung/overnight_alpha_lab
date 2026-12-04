# Market-Adjusted Evaluation Report - 2026-12-04

Generated at: 2026-12-04 11:58:12

Source feature file: `data/processed/market_adjusted_features_20261204.csv`

## Purpose

This report evaluates prediction results using market-adjusted returns. It helps distinguish event-driven stock reactions from broader market movement.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Summary

- Total rows: **215**
- market_data_missing: **215**

## Interpretation

- `market_adjusted_success`: stock moved correctly and outperformed the market.
- `market_driven_weak_success`: stock moved correctly but did not outperform the market.
- `relative_success_but_absolute_loss`: stock fell but outperformed a weaker market.
- `market_adjusted_failure`: stock failed after adjusting for market movement.
- `market_driven_volatility`: movement may be mostly explained by market-wide movement.

## Sample Rows

| event_date | stock_code | corp_name | prediction_direction | prediction_result | market_adjusted_result | next_close_return | market_next_close_return | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 191410 | 육일씨엔에쓰 | volatile | failure | market_data_missing | -1.28% | N/A | N/A |
| 1970-01-01 | 310210 | 보로노이 | volatile | success | market_data_missing | -4.53% | N/A | N/A |
| 1970-01-01 | 187220 | 디티앤씨 | volatile | failure | market_data_missing | -0.25% | N/A | N/A |
| 1970-01-01 | 468760 | 유진스팩10호 | volatile | failure | market_data_missing | 1.20% | N/A | N/A |
| 1970-01-01 | 468760 | 유진스팩10호 | volatile | failure | market_data_missing | 1.20% | N/A | N/A |
| 1970-01-01 | 468760 | 유진스팩10호 | volatile | failure | market_data_missing | 1.20% | N/A | N/A |
| 1970-01-01 | 468760 | 유진스팩10호 | volatile | failure | market_data_missing | 1.20% | N/A | N/A |
| 1970-01-01 | 468760 | 유진스팩10호 | volatile | failure | market_data_missing | 1.20% | N/A | N/A |
| 1970-01-01 | 468760 | 유진스팩10호 | volatile | failure | market_data_missing | 1.20% | N/A | N/A |
| 1970-01-01 | 468760 | 유진스팩10호 | volatile | failure | market_data_missing | 1.20% | N/A | N/A |
| 1970-01-01 | 468760 | 유진스팩10호 | volatile | failure | market_data_missing | 1.20% | N/A | N/A |
| 1970-01-01 | 468760 | 유진스팩10호 | volatile | failure | market_data_missing | 1.20% | N/A | N/A |
| 1970-01-01 | 47040 | 대우건설 | positive | failure | market_data_missing | -6.34% | N/A | N/A |
| 1970-01-01 | 12170 | 아센디오 | volatile | success | market_data_missing | -6.53% | N/A | N/A |
| 1970-01-01 | 12170 | 아센디오 | volatile | success | market_data_missing | -6.53% | N/A | N/A |
| 1970-01-01 | 12170 | 아센디오 | volatile | success | market_data_missing | -6.53% | N/A | N/A |
| 1970-01-01 | 12170 | 아센디오 | volatile | success | market_data_missing | -6.53% | N/A | N/A |
| 1970-01-01 | 51980 | 중앙첨단소재 | volatile | success | market_data_missing | -5.94% | N/A | N/A |
| 1970-01-01 | 51980 | 중앙첨단소재 | volatile | success | market_data_missing | -5.94% | N/A | N/A |
| 1970-01-01 | 51980 | 중앙첨단소재 | volatile | success | market_data_missing | -5.94% | N/A | N/A |

## Next Step

The next step is to use market-adjusted evaluation results in confidence tracking and daily recommendation scoring.
