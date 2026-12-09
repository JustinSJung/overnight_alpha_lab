# Market-Adjusted Daily Candidate Report - 2026-12-09

Generated at: 2026-12-09 07:27:16

ML dataset source: `data/processed/ml_dataset_20261209.csv`
Market-adjusted score source: `data/processed/market_adjusted_score_adjustments_20261209.csv`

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

- Total rows: **1657**
- risk_or_avoid_review: **1262**
- positive_candidate: **361**
- volatile_watchlist: **21**
- watchlist_candidate: **13**

## Strong Market-Adjusted Candidates

No candidates in this section.

## Positive Candidates

| event_date | stock_code | corp_name | event_type | prediction_direction | prediction_result | market_adjusted_result | base_recommendation_score_v2 | market_adjusted_score_adjustment | final_market_adjusted_score | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 065450 | 빅텍 | supply_contract | positive | success | market_data_missing | 155.00 | 0.00 | 155.00 | N/A |
| 1970-01-01 | 046940 | 우원개발 | supply_contract | positive | success | market_data_missing | 155.00 | 0.00 | 155.00 | N/A |
| 1970-01-01 | 068050 | 팬엔터테인먼트 | supply_contract | positive | success | market_data_missing | 150.00 | 0.00 | 150.00 | N/A |
| 1970-01-01 | 388790 | 라이콤 | supply_contract | positive | failure | market_data_missing | 130.00 | 0.00 | 130.00 | N/A |
| 1970-01-01 | 018000 | 유니슨 | supply_contract | positive | success | market_data_missing | 125.00 | 0.00 | 125.00 | N/A |
| 1970-01-01 | 288180 | 케이피항공산업 | bonus_issue | positive | success | market_data_missing | 120.00 | 0.00 | 120.00 | N/A |
| 1970-01-01 | 288180 | 케이피항공산업 | bonus_issue | positive | success | market_data_missing | 120.00 | 0.00 | 120.00 | N/A |
| 1970-01-01 | 288180 | 케이피항공산업 | bonus_issue | positive | success | market_data_missing | 120.00 | 0.00 | 120.00 | N/A |
| 1970-01-01 | 288180 | 케이피항공산업 | bonus_issue | positive | success | market_data_missing | 120.00 | 0.00 | 120.00 | N/A |
| 1970-01-01 | 288180 | 케이피항공산업 | bonus_issue | positive | success | market_data_missing | 120.00 | 0.00 | 120.00 | N/A |
| 1970-01-01 | 288180 | 케이피항공산업 | bonus_issue | positive | success | market_data_missing | 120.00 | 0.00 | 120.00 | N/A |
| 1970-01-01 | 288180 | 케이피항공산업 | bonus_issue | positive | success | market_data_missing | 120.00 | 0.00 | 120.00 | N/A |
| 1970-01-01 | 288180 | 케이피항공산업 | bonus_issue | positive | success | market_data_missing | 120.00 | 0.00 | 120.00 | N/A |
| 1970-01-01 | 288180 | 케이피항공산업 | bonus_issue | positive | success | market_data_missing | 120.00 | 0.00 | 120.00 | N/A |
| 1970-01-01 | 288180 | 케이피항공산업 | bonus_issue | positive | success | market_data_missing | 120.00 | 0.00 | 120.00 | N/A |
| 1970-01-01 | 288180 | 케이피항공산업 | bonus_issue | positive | success | market_data_missing | 120.00 | 0.00 | 120.00 | N/A |
| 1970-01-01 | 288180 | 케이피항공산업 | bonus_issue | positive | success | market_data_missing | 120.00 | 0.00 | 120.00 | N/A |
| 1970-01-01 | 288180 | 케이피항공산업 | bonus_issue | positive | success | market_data_missing | 120.00 | 0.00 | 120.00 | N/A |
| 1970-01-01 | 288180 | 케이피항공산업 | bonus_issue | positive | success | market_data_missing | 120.00 | 0.00 | 120.00 | N/A |
| 1970-01-01 | 288180 | 케이피항공산업 | bonus_issue | positive | success | market_data_missing | 120.00 | 0.00 | 120.00 | N/A |

## Watchlist Candidates

| event_date | stock_code | corp_name | event_type | prediction_direction | prediction_result | market_adjusted_result | base_recommendation_score_v2 | market_adjusted_score_adjustment | final_market_adjusted_score | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 002450 | 삼익악기 | major_shareholder_change | volatile | failure | market_data_missing | 31.00 | 0.00 | 31.00 | N/A |
| 1970-01-01 | 002450 | 삼익악기 | major_shareholder_change | volatile | failure | market_data_missing | 31.00 | 0.00 | 31.00 | N/A |
| 1970-01-01 | 028300 | HLB | merger | volatile | success | market_data_missing | 31.00 | 0.00 | 31.00 | N/A |
| 1970-01-01 | 003540 | 대신증권 | major_shareholder_change | volatile | failure | market_data_missing | 31.00 | 0.00 | 31.00 | N/A |
| 1970-01-01 | 018670 | SK가스 | major_shareholder_change | volatile | failure | market_data_missing | 31.00 | 0.00 | 31.00 | N/A |
| 1970-01-01 | 003540 | 대신증권 | major_shareholder_change | volatile | failure | market_data_missing | 31.00 | 0.00 | 31.00 | N/A |
| 1970-01-01 | 003470 | 유안타증권 | major_shareholder_change | volatile | failure | market_data_missing | 26.00 | 0.00 | 26.00 | N/A |
| 1970-01-01 | 003470 | 유안타증권 | major_shareholder_change | volatile | failure | market_data_missing | 26.00 | 0.00 | 26.00 | N/A |
| 1970-01-01 | 003470 | 유안타증권 | major_shareholder_change | volatile | failure | market_data_missing | 26.00 | 0.00 | 26.00 | N/A |
| 1970-01-01 | 003470 | 유안타증권 | major_shareholder_change | volatile | failure | market_data_missing | 26.00 | 0.00 | 26.00 | N/A |
| 1970-01-01 | 003470 | 유안타증권 | major_shareholder_change | volatile | failure | market_data_missing | 26.00 | 0.00 | 26.00 | N/A |
| 1970-01-01 | 058860 | KTis | major_shareholder_change | volatile | failure | market_data_missing | 21.00 | 0.00 | 21.00 | N/A |
| 1970-01-01 | 058860 | KTis | major_shareholder_change | volatile | failure | market_data_missing | 21.00 | 0.00 | 21.00 | N/A |

## Volatile Watchlist

| event_date | stock_code | corp_name | event_type | prediction_direction | prediction_result | market_adjusted_result | base_recommendation_score_v2 | market_adjusted_score_adjustment | final_market_adjusted_score | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 012800 | 대창 | major_shareholder_change | volatile | failure | market_data_missing | 16.00 | 0.00 | 16.00 | N/A |
| 1970-01-01 | 066790 | 씨씨에스 | major_shareholder_change | volatile | failure | market_data_missing | 16.00 | 0.00 | 16.00 | N/A |
| 1970-01-01 | 019680 | 대교 | major_shareholder_change | volatile | failure | market_data_missing | 11.00 | 0.00 | 11.00 | N/A |
| 1970-01-01 | 019680 | 대교 | major_shareholder_change | volatile | failure | market_data_missing | 11.00 | 0.00 | 11.00 | N/A |
| 1970-01-01 | 019680 | 대교 | major_shareholder_change | volatile | failure | market_data_missing | 11.00 | 0.00 | 11.00 | N/A |
| 1970-01-01 | 019680 | 대교 | major_shareholder_change | volatile | failure | market_data_missing | 11.00 | 0.00 | 11.00 | N/A |
| 1970-01-01 | 166480 | 코아스템켐온 | investment_decision | volatile | failure | market_data_missing | 1.00 | 0.00 | 1.00 | N/A |
| 1970-01-01 | 166480 | 코아스템켐온 | investment_decision | volatile | failure | market_data_missing | 1.00 | 0.00 | 1.00 | N/A |
| 1970-01-01 | 166480 | 코아스템켐온 | investment_decision | volatile | failure | market_data_missing | 1.00 | 0.00 | 1.00 | N/A |
| 1970-01-01 | 166480 | 코아스템켐온 | investment_decision | volatile | failure | market_data_missing | 1.00 | 0.00 | 1.00 | N/A |
| 1970-01-01 | 166480 | 코아스템켐온 | investment_decision | volatile | failure | market_data_missing | 1.00 | 0.00 | 1.00 | N/A |
| 1970-01-01 | 166480 | 코아스템켐온 | investment_decision | volatile | failure | market_data_missing | 1.00 | 0.00 | 1.00 | N/A |
| 1970-01-01 | 166480 | 코아스템켐온 | investment_decision | volatile | failure | market_data_missing | 1.00 | 0.00 | 1.00 | N/A |
| 1970-01-01 | 166480 | 코아스템켐온 | investment_decision | volatile | failure | market_data_missing | 1.00 | 0.00 | 1.00 | N/A |
| 1970-01-01 | 166480 | 코아스템켐온 | investment_decision | volatile | failure | market_data_missing | 1.00 | 0.00 | 1.00 | N/A |
| 1970-01-01 | 166480 | 코아스템켐온 | investment_decision | volatile | failure | market_data_missing | 1.00 | 0.00 | 1.00 | N/A |
| 1970-01-01 | 166480 | 코아스템켐온 | investment_decision | volatile | failure | market_data_missing | 1.00 | 0.00 | 1.00 | N/A |
| 1970-01-01 | 166480 | 코아스템켐온 | investment_decision | volatile | failure | market_data_missing | 1.00 | 0.00 | 1.00 | N/A |
| 1970-01-01 | 166480 | 코아스템켐온 | investment_decision | volatile | failure | market_data_missing | 1.00 | 0.00 | 1.00 | N/A |
| 1970-01-01 | 166480 | 코아스템켐온 | investment_decision | volatile | failure | market_data_missing | 1.00 | 0.00 | 1.00 | N/A |

## Risk / Avoid Review

| event_date | stock_code | corp_name | event_type | prediction_direction | prediction_result | market_adjusted_result | base_recommendation_score_v2 | market_adjusted_score_adjustment | final_market_adjusted_score | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 317690 | 퀀타매트릭스 | convertible_bond | negative | success | market_data_missing | -20.00 | 0.00 | -20.00 | N/A |
| 1970-01-01 | 185490 | 아이진 | paid_in_capital_increase | negative | failure | market_data_missing | -30.00 | 0.00 | -30.00 | N/A |
| 1970-01-01 | 299660 | 셀리드 | lawsuit | negative | success | market_data_missing | -40.00 | 0.00 | -40.00 | N/A |
| 1970-01-01 | 217320 | 썬테크 | paid_in_capital_increase | negative | failure | market_data_missing | -45.00 | 0.00 | -45.00 | N/A |
| 1970-01-01 | 217320 | 썬테크 | paid_in_capital_increase | negative | failure | market_data_missing | -45.00 | 0.00 | -45.00 | N/A |
| 1970-01-01 | 900100 | 파이온엑스 | paid_in_capital_increase | negative | success | market_data_missing | -45.00 | 0.00 | -45.00 | N/A |
| 1970-01-01 | 340360 | 다보링크 | convertible_bond | negative | success | market_data_missing | -50.00 | 0.00 | -50.00 | N/A |
| 1970-01-01 | 340360 | 다보링크 | convertible_bond | negative | success | market_data_missing | -50.00 | 0.00 | -50.00 | N/A |
| 1970-01-01 | 340360 | 다보링크 | convertible_bond | negative | success | market_data_missing | -50.00 | 0.00 | -50.00 | N/A |
| 1970-01-01 | 340360 | 다보링크 | convertible_bond | negative | success | market_data_missing | -50.00 | 0.00 | -50.00 | N/A |
| 1970-01-01 | 340360 | 다보링크 | convertible_bond | negative | success | market_data_missing | -50.00 | 0.00 | -50.00 | N/A |
| 1970-01-01 | 340360 | 다보링크 | convertible_bond | negative | success | market_data_missing | -50.00 | 0.00 | -50.00 | N/A |
| 1970-01-01 | 340360 | 다보링크 | convertible_bond | negative | success | market_data_missing | -50.00 | 0.00 | -50.00 | N/A |
| 1970-01-01 | 340810 | 시선AI | convertible_bond | negative | failure | market_data_missing | -50.00 | 0.00 | -50.00 | N/A |
| 1970-01-01 | 340360 | 다보링크 | convertible_bond | negative | success | market_data_missing | -50.00 | 0.00 | -50.00 | N/A |
| 1970-01-01 | 340360 | 다보링크 | convertible_bond | negative | success | market_data_missing | -50.00 | 0.00 | -50.00 | N/A |
| 1970-01-01 | 340360 | 다보링크 | convertible_bond | negative | success | market_data_missing | -50.00 | 0.00 | -50.00 | N/A |
| 1970-01-01 | 340360 | 다보링크 | convertible_bond | negative | success | market_data_missing | -50.00 | 0.00 | -50.00 | N/A |
| 1970-01-01 | 340360 | 다보링크 | convertible_bond | negative | success | market_data_missing | -50.00 | 0.00 | -50.00 | N/A |
| 1970-01-01 | 340360 | 다보링크 | convertible_bond | negative | success | market_data_missing | -50.00 | 0.00 | -50.00 | N/A |

## General Review

No candidates in this section.

## Next Step

The next step is to compare this v2 report with the existing daily recommender report and decide whether to merge the market-adjusted score into the main recommender.
