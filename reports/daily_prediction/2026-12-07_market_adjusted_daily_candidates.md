# Market-Adjusted Daily Candidate Report - 2026-12-07

Generated at: 2026-12-07 05:17:04

ML dataset source: `data/processed/ml_dataset_20261207.csv`
Market-adjusted score source: `data/processed/market_adjusted_score_adjustments_20261207.csv`

## Purpose

This report applies market-adjusted score adjustments to daily candidate scoring.

It is a safer v2 report and does not replace the existing daily stock recommender yet.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Score Formula

```text
base_recommendation_score_v2
+ market_adjusted_score_adjustment
= final_market_adjusted_score
```

## Summary

- Total rows: **435**
- risk_or_avoid_review: **287**
- positive_candidate: **132**
- volatile_watchlist: **11**
- watchlist_candidate: **5**

## Strong Market-Adjusted Candidates

No candidates in this section.

## Positive Candidates

| event_date | stock_code | corp_name | event_type | prediction_direction | prediction_result | market_adjusted_result | base_recommendation_score_v2 | market_adjusted_score_adjustment | final_market_adjusted_score | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 205100 | 엑셈 | supply_contract | positive | failure | market_data_missing | 150.00 | 0.00 | 150.00 | N/A |
| 1970-01-01 | 271940 | 일진하이솔루스 | supply_contract | positive | success | market_data_missing | 145.00 | 0.00 | 145.00 | N/A |
| 1970-01-01 | 224110 | 에이텍모빌리티 | supply_contract | positive | failure | market_data_missing | 145.00 | 0.00 | 145.00 | N/A |
| 1970-01-01 | 277880 | 티에스아이 | supply_contract | positive | success | market_data_missing | 135.00 | 0.00 | 135.00 | N/A |
| 1970-01-01 | 277880 | 티에스아이 | supply_contract | positive | success | market_data_missing | 135.00 | 0.00 | 135.00 | N/A |
| 1970-01-01 | 098070 | 한텍 | supply_contract | positive | failure | market_data_missing | 135.00 | 0.00 | 135.00 | N/A |
| 1970-01-01 | 098070 | 한텍 | supply_contract | positive | failure | market_data_missing | 135.00 | 0.00 | 135.00 | N/A |
| 1970-01-01 | 098070 | 한텍 | supply_contract | positive | failure | market_data_missing | 135.00 | 0.00 | 135.00 | N/A |
| 1970-01-01 | 098070 | 한텍 | supply_contract | positive | failure | market_data_missing | 135.00 | 0.00 | 135.00 | N/A |
| 1970-01-01 | 476080 | M83 | supply_contract | positive | success | market_data_missing | 130.00 | 0.00 | 130.00 | N/A |
| 1970-01-01 | 476080 | M83 | supply_contract | positive | success | market_data_missing | 130.00 | 0.00 | 130.00 | N/A |
| 1970-01-01 | 476080 | M83 | supply_contract | positive | success | market_data_missing | 130.00 | 0.00 | 130.00 | N/A |
| 1970-01-01 | 476080 | M83 | supply_contract | positive | success | market_data_missing | 130.00 | 0.00 | 130.00 | N/A |
| 1970-01-01 | 264660 | 씨앤지하이테크 | supply_contract | positive | failure | market_data_missing | 125.00 | 0.00 | 125.00 | N/A |
| 1970-01-01 | 396470 | 워트 | supply_contract | positive | success | market_data_missing | 125.00 | 0.00 | 125.00 | N/A |
| 1970-01-01 | 006260 | LS | supply_contract | positive | success | market_data_missing | 120.00 | 0.00 | 120.00 | N/A |
| 1970-01-01 | 028100 | 동아지질 | supply_contract | positive | failure | market_data_missing | 120.00 | 0.00 | 120.00 | N/A |
| 1970-01-01 | 006260 | LS | supply_contract | positive | success | market_data_missing | 120.00 | 0.00 | 120.00 | N/A |
| 1970-01-01 | 001260 | 남광토건 | supply_contract | positive | success | market_data_missing | 115.00 | 0.00 | 115.00 | N/A |
| 1970-01-01 | 006120 | SK디스커버리 | supply_contract | positive | success | market_data_missing | 115.00 | 0.00 | 115.00 | N/A |

## Watchlist Candidates

| event_date | stock_code | corp_name | event_type | prediction_direction | prediction_result | market_adjusted_result | base_recommendation_score_v2 | market_adjusted_score_adjustment | final_market_adjusted_score | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 008870 | 금비 | major_shareholder_change | volatile | success | market_data_missing | 36.00 | 0.00 | 36.00 | N/A |
| 1970-01-01 | 008870 | 금비 | major_shareholder_change | volatile | success | market_data_missing | 36.00 | 0.00 | 36.00 | N/A |
| 1970-01-01 | 004080 | 신흥 | major_shareholder_change | volatile | failure | market_data_missing | 36.00 | 0.00 | 36.00 | N/A |
| 1970-01-01 | 004080 | 신흥 | major_shareholder_change | volatile | failure | market_data_missing | 36.00 | 0.00 | 36.00 | N/A |
| 1970-01-01 | 069730 | DSR제강 | major_shareholder_change | volatile | failure | market_data_missing | 26.00 | 0.00 | 26.00 | N/A |

## Volatile Watchlist

| event_date | stock_code | corp_name | event_type | prediction_direction | prediction_result | market_adjusted_result | base_recommendation_score_v2 | market_adjusted_score_adjustment | final_market_adjusted_score | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 002690 | 동일제강 | major_shareholder_change | volatile | failure | market_data_missing | 16.00 | 0.00 | 16.00 | N/A |
| 1970-01-01 | 002840 | 미원상사 | major_shareholder_change | volatile | success | market_data_missing | 16.00 | 0.00 | 16.00 | N/A |
| 1970-01-01 | 187220 | 디티앤씨 | major_shareholder_change | volatile | failure | market_data_missing | 11.00 | 0.00 | 11.00 | N/A |
| 1970-01-01 | 008770 | 호텔신라 | major_shareholder_change | volatile | failure | market_data_missing | 6.00 | 0.00 | 6.00 | N/A |
| 1970-01-01 | 900140 | 엘브이엠씨 | major_shareholder_change | volatile | failure | market_data_missing | 1.00 | 0.00 | 1.00 | N/A |
| 1970-01-01 | 900140 | 엘브이엠씨 | major_shareholder_change | volatile | failure | market_data_missing | 1.00 | 0.00 | 1.00 | N/A |
| 1970-01-01 | 900140 | 엘브이엠씨 | major_shareholder_change | volatile | failure | market_data_missing | 1.00 | 0.00 | 1.00 | N/A |
| 1970-01-01 | 900140 | 엘브이엠씨 | major_shareholder_change | volatile | failure | market_data_missing | 1.00 | 0.00 | 1.00 | N/A |
| 1970-01-01 | 900140 | 엘브이엠씨 | major_shareholder_change | volatile | failure | market_data_missing | 1.00 | 0.00 | 1.00 | N/A |
| 1970-01-01 | 069640 | 한세엠케이 | major_shareholder_change | volatile | failure | market_data_missing | 1.00 | 0.00 | 1.00 | N/A |
| 1970-01-01 | 069640 | 한세엠케이 | major_shareholder_change | volatile | failure | market_data_missing | 1.00 | 0.00 | 1.00 | N/A |

## Risk / Avoid Review

| event_date | stock_code | corp_name | event_type | prediction_direction | prediction_result | market_adjusted_result | base_recommendation_score_v2 | market_adjusted_score_adjustment | final_market_adjusted_score | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 076080 | 웰크론한텍 | lawsuit | negative | success | market_data_missing | -10.00 | 0.00 | -10.00 | N/A |
| 1970-01-01 | 317120 | 라닉스 | convertible_bond | negative | failure | market_data_missing | -25.00 | 0.00 | -25.00 | N/A |
| 1970-01-01 | 179530 | 애드바이오텍 | convertible_bond | negative | failure | market_data_missing | -40.00 | 0.00 | -40.00 | N/A |
| 1970-01-01 | 179530 | 애드바이오텍 | convertible_bond | negative | failure | market_data_missing | -40.00 | 0.00 | -40.00 | N/A |
| 1970-01-01 | 179530 | 애드바이오텍 | convertible_bond | negative | failure | market_data_missing | -40.00 | 0.00 | -40.00 | N/A |
| 1970-01-01 | 179530 | 애드바이오텍 | convertible_bond | negative | failure | market_data_missing | -40.00 | 0.00 | -40.00 | N/A |
| 1970-01-01 | 179530 | 애드바이오텍 | convertible_bond | negative | failure | market_data_missing | -40.00 | 0.00 | -40.00 | N/A |
| 1970-01-01 | 179530 | 애드바이오텍 | convertible_bond | negative | failure | market_data_missing | -40.00 | 0.00 | -40.00 | N/A |
| 1970-01-01 | 179530 | 애드바이오텍 | convertible_bond | negative | failure | market_data_missing | -40.00 | 0.00 | -40.00 | N/A |
| 1970-01-01 | 179530 | 애드바이오텍 | convertible_bond | negative | failure | market_data_missing | -40.00 | 0.00 | -40.00 | N/A |
| 1970-01-01 | 179530 | 애드바이오텍 | convertible_bond | negative | failure | market_data_missing | -40.00 | 0.00 | -40.00 | N/A |
| 1970-01-01 | 179530 | 애드바이오텍 | convertible_bond | negative | failure | market_data_missing | -40.00 | 0.00 | -40.00 | N/A |
| 1970-01-01 | 179530 | 애드바이오텍 | convertible_bond | negative | failure | market_data_missing | -40.00 | 0.00 | -40.00 | N/A |
| 1970-01-01 | 179530 | 애드바이오텍 | convertible_bond | negative | failure | market_data_missing | -40.00 | 0.00 | -40.00 | N/A |
| 1970-01-01 | 179530 | 애드바이오텍 | convertible_bond | negative | failure | market_data_missing | -40.00 | 0.00 | -40.00 | N/A |
| 1970-01-01 | 179530 | 애드바이오텍 | convertible_bond | negative | failure | market_data_missing | -40.00 | 0.00 | -40.00 | N/A |
| 1970-01-01 | 179530 | 애드바이오텍 | convertible_bond | negative | failure | market_data_missing | -40.00 | 0.00 | -40.00 | N/A |
| 1970-01-01 | 179530 | 애드바이오텍 | convertible_bond | negative | failure | market_data_missing | -40.00 | 0.00 | -40.00 | N/A |
| 1970-01-01 | 179530 | 애드바이오텍 | convertible_bond | negative | failure | market_data_missing | -40.00 | 0.00 | -40.00 | N/A |
| 1970-01-01 | 179530 | 애드바이오텍 | convertible_bond | negative | failure | market_data_missing | -40.00 | 0.00 | -40.00 | N/A |

## General Review

No candidates in this section.

## Next Step

The next step is to compare this v2 report with the existing daily recommender report and decide whether to merge the market-adjusted score into the main recommender.
