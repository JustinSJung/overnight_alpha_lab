# Volume + Market-Adjusted Daily Candidate Report - 2026-12-17

Generated at: 2026-12-17 04:17:47

ML dataset source: `data/processed/ml_dataset_20261217.csv`
Market-adjusted score source: `data/processed/market_adjusted_score_adjustments_20261217.csv`
Trading volume score source: `data/processed/trading_volume_score_adjustments_20261217.csv`

## Purpose

This report applies both market-adjusted score adjustments and trading volume score adjustments to daily candidate scoring.

It is a v3 candidate report for comparison and does not replace the main recommender yet.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Score Formula

```text
base_recommendation_score_v3
+ market_adjusted_score_adjustment
+ trading_volume_score_adjustment
= final_volume_market_adjusted_score
```

## Summary

- Total rows: **1306**
- strong_volume_market_adjusted_candidate: **445**
- risk_or_avoid_review: **437**
- positive_candidate: **387**
- watchlist_candidate: **36**
- volatile_watchlist: **1**

## Strong Volume + Market-Adjusted Candidates

| event_date | stock_code | corp_name | event_type | prediction_direction | prediction_result | market_adjusted_result | volume_reaction_label | base_recommendation_score_v3 | market_adjusted_score_adjustment | trading_volume_score_adjustment | final_volume_market_adjusted_score | market_adjusted_next_close_return | event_volume_ratio_20d | next_volume_ratio_20d |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 025890 | 한국주강 | supply_contract | positive | failure | market_data_missing | insufficient_volume_baseline | 150.00 | 0.00 | 0.00 | 150.00 | N/A | N/A | N/A |
| 1970-01-01 | 079550 | LIG디펜스앤에어로스페이스 | supply_contract | positive | failure | market_data_missing | insufficient_volume_baseline | 135.00 | 0.00 | 0.00 | 135.00 | N/A | N/A | N/A |
| 1970-01-01 | 329180 | HD현대중공업 | supply_contract | positive | failure | market_data_missing | insufficient_volume_baseline | 135.00 | 0.00 | 0.00 | 135.00 | N/A | N/A | N/A |
| 1970-01-01 | 329180 | HD현대중공업 | supply_contract | positive | failure | market_data_missing | insufficient_volume_baseline | 135.00 | 0.00 | 0.00 | 135.00 | N/A | N/A | N/A |
| 1970-01-01 | 438700 | 버넥트 | supply_contract | positive | success | market_data_missing | insufficient_volume_baseline | 130.00 | 0.00 | 0.00 | 130.00 | N/A | N/A | N/A |
| 1970-01-01 | 317400 | 자이에스앤디 | supply_contract | positive | success | market_data_missing | insufficient_volume_baseline | 125.00 | 0.00 | 0.00 | 125.00 | N/A | N/A | N/A |
| 1970-01-01 | 004960 | 한신공영 | supply_contract | positive | failure | market_data_missing | insufficient_volume_baseline | 120.00 | 0.00 | 0.00 | 120.00 | N/A | N/A | N/A |
| 1970-01-01 | 004960 | 한신공영 | supply_contract | positive | failure | market_data_missing | insufficient_volume_baseline | 120.00 | 0.00 | 0.00 | 120.00 | N/A | N/A | N/A |
| 1970-01-01 | 004960 | 한신공영 | supply_contract | positive | failure | market_data_missing | insufficient_volume_baseline | 120.00 | 0.00 | 0.00 | 120.00 | N/A | N/A | N/A |
| 1970-01-01 | 004960 | 한신공영 | supply_contract | positive | failure | market_data_missing | insufficient_volume_baseline | 120.00 | 0.00 | 0.00 | 120.00 | N/A | N/A | N/A |
| 1970-01-01 | 004960 | 한신공영 | supply_contract | positive | failure | market_data_missing | insufficient_volume_baseline | 120.00 | 0.00 | 0.00 | 120.00 | N/A | N/A | N/A |
| 1970-01-01 | 004960 | 한신공영 | supply_contract | positive | failure | market_data_missing | insufficient_volume_baseline | 120.00 | 0.00 | 0.00 | 120.00 | N/A | N/A | N/A |
| 1970-01-01 | 004960 | 한신공영 | supply_contract | positive | failure | market_data_missing | insufficient_volume_baseline | 120.00 | 0.00 | 0.00 | 120.00 | N/A | N/A | N/A |
| 1970-01-01 | 004960 | 한신공영 | supply_contract | positive | failure | market_data_missing | insufficient_volume_baseline | 120.00 | 0.00 | 0.00 | 120.00 | N/A | N/A | N/A |
| 1970-01-01 | 004960 | 한신공영 | supply_contract | positive | failure | market_data_missing | insufficient_volume_baseline | 120.00 | 0.00 | 0.00 | 120.00 | N/A | N/A | N/A |
| 1970-01-01 | 004960 | 한신공영 | supply_contract | positive | failure | market_data_missing | insufficient_volume_baseline | 120.00 | 0.00 | 0.00 | 120.00 | N/A | N/A | N/A |
| 1970-01-01 | 004960 | 한신공영 | supply_contract | positive | failure | market_data_missing | insufficient_volume_baseline | 120.00 | 0.00 | 0.00 | 120.00 | N/A | N/A | N/A |
| 1970-01-01 | 004960 | 한신공영 | supply_contract | positive | failure | market_data_missing | insufficient_volume_baseline | 120.00 | 0.00 | 0.00 | 120.00 | N/A | N/A | N/A |
| 1970-01-01 | 004960 | 한신공영 | supply_contract | positive | failure | market_data_missing | insufficient_volume_baseline | 120.00 | 0.00 | 0.00 | 120.00 | N/A | N/A | N/A |
| 1970-01-01 | 004960 | 한신공영 | supply_contract | positive | failure | market_data_missing | insufficient_volume_baseline | 120.00 | 0.00 | 0.00 | 120.00 | N/A | N/A | N/A |

## Strong Market-Adjusted Candidates

No candidates in this section.

## Volume-Confirmed Candidates

No candidates in this section.

## Positive Candidates

| event_date | stock_code | corp_name | event_type | prediction_direction | prediction_result | market_adjusted_result | volume_reaction_label | base_recommendation_score_v3 | market_adjusted_score_adjustment | trading_volume_score_adjustment | final_volume_market_adjusted_score | market_adjusted_next_close_return | event_volume_ratio_20d | next_volume_ratio_20d |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 448900 | 한국피아이엠 | bonus_issue | positive | failure | market_data_missing | insufficient_volume_baseline | 55.00 | 0.00 | 0.00 | 55.00 | N/A | N/A | N/A |
| 1970-01-01 | 448900 | 한국피아이엠 | bonus_issue | positive | failure | market_data_missing | insufficient_volume_baseline | 55.00 | 0.00 | 0.00 | 55.00 | N/A | N/A | N/A |
| 1970-01-01 | 448900 | 한국피아이엠 | bonus_issue | positive | failure | market_data_missing | insufficient_volume_baseline | 55.00 | 0.00 | 0.00 | 55.00 | N/A | N/A | N/A |
| 1970-01-01 | 448900 | 한국피아이엠 | bonus_issue | positive | failure | market_data_missing | insufficient_volume_baseline | 55.00 | 0.00 | 0.00 | 55.00 | N/A | N/A | N/A |
| 1970-01-01 | 448900 | 한국피아이엠 | bonus_issue | positive | failure | market_data_missing | insufficient_volume_baseline | 55.00 | 0.00 | 0.00 | 55.00 | N/A | N/A | N/A |
| 1970-01-01 | 448900 | 한국피아이엠 | bonus_issue | positive | failure | market_data_missing | insufficient_volume_baseline | 55.00 | 0.00 | 0.00 | 55.00 | N/A | N/A | N/A |
| 1970-01-01 | 448900 | 한국피아이엠 | bonus_issue | positive | failure | market_data_missing | insufficient_volume_baseline | 55.00 | 0.00 | 0.00 | 55.00 | N/A | N/A | N/A |
| 1970-01-01 | 448900 | 한국피아이엠 | bonus_issue | positive | failure | market_data_missing | insufficient_volume_baseline | 55.00 | 0.00 | 0.00 | 55.00 | N/A | N/A | N/A |
| 1970-01-01 | 448900 | 한국피아이엠 | bonus_issue | positive | failure | market_data_missing | insufficient_volume_baseline | 55.00 | 0.00 | 0.00 | 55.00 | N/A | N/A | N/A |
| 1970-01-01 | 448900 | 한국피아이엠 | bonus_issue | positive | failure | market_data_missing | insufficient_volume_baseline | 55.00 | 0.00 | 0.00 | 55.00 | N/A | N/A | N/A |
| 1970-01-01 | 448900 | 한국피아이엠 | bonus_issue | positive | failure | market_data_missing | insufficient_volume_baseline | 55.00 | 0.00 | 0.00 | 55.00 | N/A | N/A | N/A |
| 1970-01-01 | 448900 | 한국피아이엠 | bonus_issue | positive | failure | market_data_missing | insufficient_volume_baseline | 55.00 | 0.00 | 0.00 | 55.00 | N/A | N/A | N/A |
| 1970-01-01 | 448900 | 한국피아이엠 | bonus_issue | positive | failure | market_data_missing | insufficient_volume_baseline | 55.00 | 0.00 | 0.00 | 55.00 | N/A | N/A | N/A |
| 1970-01-01 | 448900 | 한국피아이엠 | bonus_issue | positive | failure | market_data_missing | insufficient_volume_baseline | 55.00 | 0.00 | 0.00 | 55.00 | N/A | N/A | N/A |
| 1970-01-01 | 448900 | 한국피아이엠 | bonus_issue | positive | failure | market_data_missing | insufficient_volume_baseline | 55.00 | 0.00 | 0.00 | 55.00 | N/A | N/A | N/A |
| 1970-01-01 | 448900 | 한국피아이엠 | bonus_issue | positive | failure | market_data_missing | insufficient_volume_baseline | 55.00 | 0.00 | 0.00 | 55.00 | N/A | N/A | N/A |
| 1970-01-01 | 448900 | 한국피아이엠 | bonus_issue | positive | failure | market_data_missing | insufficient_volume_baseline | 55.00 | 0.00 | 0.00 | 55.00 | N/A | N/A | N/A |
| 1970-01-01 | 448900 | 한국피아이엠 | bonus_issue | positive | failure | market_data_missing | insufficient_volume_baseline | 55.00 | 0.00 | 0.00 | 55.00 | N/A | N/A | N/A |
| 1970-01-01 | 448900 | 한국피아이엠 | bonus_issue | positive | failure | market_data_missing | insufficient_volume_baseline | 55.00 | 0.00 | 0.00 | 55.00 | N/A | N/A | N/A |
| 1970-01-01 | 448900 | 한국피아이엠 | bonus_issue | positive | failure | market_data_missing | insufficient_volume_baseline | 55.00 | 0.00 | 0.00 | 55.00 | N/A | N/A | N/A |

## Watchlist Candidates

| event_date | stock_code | corp_name | event_type | prediction_direction | prediction_result | market_adjusted_result | volume_reaction_label | base_recommendation_score_v3 | market_adjusted_score_adjustment | trading_volume_score_adjustment | final_volume_market_adjusted_score | market_adjusted_next_close_return | event_volume_ratio_20d | next_volume_ratio_20d |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 018670 | SK가스 | major_shareholder_change | volatile | failure | market_data_missing | insufficient_volume_baseline | 31.00 | 0.00 | 0.00 | 31.00 | N/A | N/A | N/A |
| 1970-01-01 | 181710 | NHN | major_shareholder_change | volatile | success | market_data_missing | insufficient_volume_baseline | 31.00 | 0.00 | 0.00 | 31.00 | N/A | N/A | N/A |
| 1970-01-01 | 181710 | NHN | major_shareholder_change | volatile | success | market_data_missing | insufficient_volume_baseline | 31.00 | 0.00 | 0.00 | 31.00 | N/A | N/A | N/A |
| 1970-01-01 | 469750 | 아이비젼웍스 | major_shareholder_change | volatile | failure | market_data_missing | insufficient_volume_baseline | 26.00 | 0.00 | 0.00 | 26.00 | N/A | N/A | N/A |
| 1970-01-01 | 469750 | 아이비젼웍스 | major_shareholder_change | volatile | failure | market_data_missing | insufficient_volume_baseline | 26.00 | 0.00 | 0.00 | 26.00 | N/A | N/A | N/A |
| 1970-01-01 | 469750 | 아이비젼웍스 | major_shareholder_change | volatile | failure | market_data_missing | insufficient_volume_baseline | 26.00 | 0.00 | 0.00 | 26.00 | N/A | N/A | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | major_shareholder_change | volatile | success | market_data_missing | insufficient_volume_baseline | 26.00 | 0.00 | 0.00 | 26.00 | N/A | N/A | N/A |
| 1970-01-01 | 469750 | 아이비젼웍스 | major_shareholder_change | volatile | failure | market_data_missing | insufficient_volume_baseline | 26.00 | 0.00 | 0.00 | 26.00 | N/A | N/A | N/A |
| 1970-01-01 | 469750 | 아이비젼웍스 | major_shareholder_change | volatile | failure | market_data_missing | insufficient_volume_baseline | 26.00 | 0.00 | 0.00 | 26.00 | N/A | N/A | N/A |
| 1970-01-01 | 469750 | 아이비젼웍스 | major_shareholder_change | volatile | failure | market_data_missing | insufficient_volume_baseline | 26.00 | 0.00 | 0.00 | 26.00 | N/A | N/A | N/A |
| 1970-01-01 | 469750 | 아이비젼웍스 | major_shareholder_change | volatile | failure | market_data_missing | insufficient_volume_baseline | 26.00 | 0.00 | 0.00 | 26.00 | N/A | N/A | N/A |
| 1970-01-01 | 469750 | 아이비젼웍스 | major_shareholder_change | volatile | failure | market_data_missing | insufficient_volume_baseline | 26.00 | 0.00 | 0.00 | 26.00 | N/A | N/A | N/A |
| 1970-01-01 | 469750 | 아이비젼웍스 | major_shareholder_change | volatile | failure | market_data_missing | insufficient_volume_baseline | 26.00 | 0.00 | 0.00 | 26.00 | N/A | N/A | N/A |
| 1970-01-01 | 469750 | 아이비젼웍스 | major_shareholder_change | volatile | failure | market_data_missing | insufficient_volume_baseline | 26.00 | 0.00 | 0.00 | 26.00 | N/A | N/A | N/A |
| 1970-01-01 | 469750 | 아이비젼웍스 | major_shareholder_change | volatile | failure | market_data_missing | insufficient_volume_baseline | 26.00 | 0.00 | 0.00 | 26.00 | N/A | N/A | N/A |
| 1970-01-01 | 011090 | 에넥스 | investment_decision | volatile | failure | market_data_missing | insufficient_volume_baseline | 26.00 | 0.00 | 0.00 | 26.00 | N/A | N/A | N/A |
| 1970-01-01 | 469750 | 아이비젼웍스 | major_shareholder_change | volatile | failure | market_data_missing | insufficient_volume_baseline | 26.00 | 0.00 | 0.00 | 26.00 | N/A | N/A | N/A |
| 1970-01-01 | 191410 | 육일씨엔에쓰 | major_shareholder_change | volatile | success | market_data_missing | insufficient_volume_baseline | 26.00 | 0.00 | 0.00 | 26.00 | N/A | N/A | N/A |
| 1970-01-01 | 469750 | 아이비젼웍스 | major_shareholder_change | volatile | failure | market_data_missing | insufficient_volume_baseline | 26.00 | 0.00 | 0.00 | 26.00 | N/A | N/A | N/A |
| 1970-01-01 | 469750 | 아이비젼웍스 | major_shareholder_change | volatile | failure | market_data_missing | insufficient_volume_baseline | 26.00 | 0.00 | 0.00 | 26.00 | N/A | N/A | N/A |

## Volatile Watchlist

| event_date | stock_code | corp_name | event_type | prediction_direction | prediction_result | market_adjusted_result | volume_reaction_label | base_recommendation_score_v3 | market_adjusted_score_adjustment | trading_volume_score_adjustment | final_volume_market_adjusted_score | market_adjusted_next_close_return | event_volume_ratio_20d | next_volume_ratio_20d |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 301300 | 바이브컴퍼니 | major_shareholder_change | volatile | failure | market_data_missing | insufficient_volume_baseline | 6.00 | 0.00 | 0.00 | 6.00 | N/A | N/A | N/A |

## High-Attention Risk Review

No candidates in this section.

## Risk / Avoid Review

| event_date | stock_code | corp_name | event_type | prediction_direction | prediction_result | market_adjusted_result | volume_reaction_label | base_recommendation_score_v3 | market_adjusted_score_adjustment | trading_volume_score_adjustment | final_volume_market_adjusted_score | market_adjusted_next_close_return | event_volume_ratio_20d | next_volume_ratio_20d |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 123890 | 한국자산신탁 | lawsuit | negative | success | market_data_missing | insufficient_volume_baseline | 0.00 | 0.00 | 0.00 | 0.00 | N/A | N/A | N/A |
| 1970-01-01 | 123890 | 한국자산신탁 | lawsuit | negative | success | market_data_missing | insufficient_volume_baseline | 0.00 | 0.00 | 0.00 | 0.00 | N/A | N/A | N/A |
| 1970-01-01 | 441270 | 파인엠텍 | convertible_bond | negative | success | market_data_missing | insufficient_volume_baseline | -30.00 | 0.00 | 0.00 | -30.00 | N/A | N/A | N/A |
| 1970-01-01 | 079160 | CJ CGV | paid_in_capital_increase | negative | success | market_data_missing | insufficient_volume_baseline | -30.00 | 0.00 | 0.00 | -30.00 | N/A | N/A | N/A |
| 1970-01-01 | 010130 | 고려아연 | lawsuit | negative | success | market_data_missing | insufficient_volume_baseline | -35.00 | 0.00 | 0.00 | -35.00 | N/A | N/A | N/A |
| 1970-01-01 | 123860 | 아나패스 | convertible_bond | negative | success | market_data_missing | insufficient_volume_baseline | -35.00 | 0.00 | 0.00 | -35.00 | N/A | N/A | N/A |
| 1970-01-01 | 123860 | 아나패스 | convertible_bond | negative | success | market_data_missing | insufficient_volume_baseline | -35.00 | 0.00 | 0.00 | -35.00 | N/A | N/A | N/A |
| 1970-01-01 | 010130 | 고려아연 | lawsuit | negative | success | market_data_missing | insufficient_volume_baseline | -35.00 | 0.00 | 0.00 | -35.00 | N/A | N/A | N/A |
| 1970-01-01 | 042040 | 케이피엠테크 | convertible_bond | negative | success | market_data_missing | insufficient_volume_baseline | -35.00 | 0.00 | 0.00 | -35.00 | N/A | N/A | N/A |
| 1970-01-01 | 042040 | 케이피엠테크 | convertible_bond | negative | success | market_data_missing | insufficient_volume_baseline | -35.00 | 0.00 | 0.00 | -35.00 | N/A | N/A | N/A |
| 1970-01-01 | 088290 | 이원컴포텍 | paid_in_capital_increase | negative | success | market_data_missing | insufficient_volume_baseline | -35.00 | 0.00 | 0.00 | -35.00 | N/A | N/A | N/A |
| 1970-01-01 | 010130 | 고려아연 | lawsuit | negative | success | market_data_missing | insufficient_volume_baseline | -35.00 | 0.00 | 0.00 | -35.00 | N/A | N/A | N/A |
| 1970-01-01 | 443060 | HD현대마린솔루션 | paid_in_capital_increase | negative | success | market_data_missing | insufficient_volume_baseline | -35.00 | 0.00 | 0.00 | -35.00 | N/A | N/A | N/A |
| 1970-01-01 | 013580 | 계룡건설산업 | paid_in_capital_increase | negative | success | market_data_missing | insufficient_volume_baseline | -35.00 | 0.00 | 0.00 | -35.00 | N/A | N/A | N/A |
| 1970-01-01 | 013580 | 계룡건설산업 | paid_in_capital_increase | negative | success | market_data_missing | insufficient_volume_baseline | -35.00 | 0.00 | 0.00 | -35.00 | N/A | N/A | N/A |
| 1970-01-01 | 013580 | 계룡건설산업 | paid_in_capital_increase | negative | success | market_data_missing | insufficient_volume_baseline | -35.00 | 0.00 | 0.00 | -35.00 | N/A | N/A | N/A |
| 1970-01-01 | 443060 | HD현대마린솔루션 | paid_in_capital_increase | negative | success | market_data_missing | insufficient_volume_baseline | -35.00 | 0.00 | 0.00 | -35.00 | N/A | N/A | N/A |
| 1970-01-01 | 013580 | 계룡건설산업 | paid_in_capital_increase | negative | success | market_data_missing | insufficient_volume_baseline | -35.00 | 0.00 | 0.00 | -35.00 | N/A | N/A | N/A |
| 1970-01-01 | 010130 | 고려아연 | lawsuit | negative | success | market_data_missing | insufficient_volume_baseline | -35.00 | 0.00 | 0.00 | -35.00 | N/A | N/A | N/A |
| 1970-01-01 | 443060 | HD현대마린솔루션 | paid_in_capital_increase | negative | success | market_data_missing | insufficient_volume_baseline | -35.00 | 0.00 | 0.00 | -35.00 | N/A | N/A | N/A |

## General Review

No candidates in this section.

## Next Step

The next step is to compare this v3 report with the existing recommender and decide which score components should be merged into the main daily stock recommender.
