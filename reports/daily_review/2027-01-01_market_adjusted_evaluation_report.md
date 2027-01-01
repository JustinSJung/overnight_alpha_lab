# Market-Adjusted Evaluation Report - 2027-01-01

Generated at: 2027-01-01 03:25:21

Source feature file: `data/processed/market_adjusted_features_20270101.csv`

## Purpose

This report evaluates prediction results using market-adjusted returns. It helps distinguish event-driven stock reactions from broader market movement.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Summary

- Total rows: **274**
- pending: **274**

## Interpretation

- `market_adjusted_success`: stock moved correctly and outperformed the market.
- `market_driven_weak_success`: stock moved correctly but did not outperform the market.
- `relative_success_but_absolute_loss`: stock fell but outperformed a weaker market.
- `market_adjusted_failure`: stock failed after adjusting for market movement.
- `market_driven_volatility`: movement may be mostly explained by market-wide movement.

## Sample Rows

| event_date | stock_code | corp_name | prediction_direction | prediction_result | market_adjusted_result | next_close_return | market_next_close_return | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 10960 | 삼호개발 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 10960 | 삼호개발 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 10960 | 삼호개발 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 10960 | 삼호개발 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 10960 | 삼호개발 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 10960 | 삼호개발 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 10960 | 삼호개발 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 115530 | 씨엔플러스 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 115530 | 씨엔플러스 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 115530 | 씨엔플러스 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 115530 | 씨엔플러스 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 143540 | 영우디에스피 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 363280 | 티와이홀딩스 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 9410 | 태영건설 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 90150 | 아이윈 | volatile | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 298000 | 효성화학 | positive | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 373110 | 엑셀세라퓨틱스 | negative | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 373110 | 엑셀세라퓨틱스 | negative | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 373110 | 엑셀세라퓨틱스 | negative | pending | pending | N/A | N/A | N/A |
| 1970-01-01 | 13580 | 계룡건설산업 | positive | pending | pending | N/A | N/A | N/A |

## Next Step

The next step is to use market-adjusted evaluation results in confidence tracking and daily recommendation scoring.
