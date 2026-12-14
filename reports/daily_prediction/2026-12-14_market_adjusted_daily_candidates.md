# Market-Adjusted Daily Candidate Report - 2026-12-14

Generated at: 2026-12-14 10:36:45

ML dataset source: `data/processed/ml_dataset_20261214.csv`
Market-adjusted score source: `data/processed/market_adjusted_score_adjustments_20261214.csv`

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

- Total rows: **1858**
- risk_or_avoid_review: **896**
- volatile_watchlist: **516**
- watchlist_candidate: **340**
- positive_candidate: **106**

## Strong Market-Adjusted Candidates

No candidates in this section.

## Positive Candidates

| event_date | stock_code | corp_name | event_type | prediction_direction | prediction_result | market_adjusted_result | base_recommendation_score_v2 | market_adjusted_score_adjustment | final_market_adjusted_score | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 046940 | 우원개발 | supply_contract | positive | failure | market_data_missing | 140.00 | 0.00 | 140.00 | N/A |
| 1970-01-01 | 091590 | 남화토건 | supply_contract | positive | success | market_data_missing | 130.00 | 0.00 | 130.00 | N/A |
| 1970-01-01 | 475580 | 에이럭스 | supply_contract | positive | failure | market_data_missing | 120.00 | 0.00 | 120.00 | N/A |
| 1970-01-01 | 432720 | 퀄리타스반도체 | supply_contract | positive | success | market_data_missing | 120.00 | 0.00 | 120.00 | N/A |
| 1970-01-01 | 097230 | HJ중공업 | supply_contract | positive | success | market_data_missing | 115.00 | 0.00 | 115.00 | N/A |
| 1970-01-01 | 097230 | HJ중공업 | supply_contract | positive | success | market_data_missing | 115.00 | 0.00 | 115.00 | N/A |
| 1970-01-01 | 097230 | HJ중공업 | supply_contract | positive | success | market_data_missing | 115.00 | 0.00 | 115.00 | N/A |
| 1970-01-01 | 097230 | HJ중공업 | supply_contract | positive | success | market_data_missing | 115.00 | 0.00 | 115.00 | N/A |
| 1970-01-01 | 127120 | 제이에스링크 | supply_contract | positive | success | market_data_missing | 115.00 | 0.00 | 115.00 | N/A |
| 1970-01-01 | 127120 | 제이에스링크 | supply_contract | positive | success | market_data_missing | 115.00 | 0.00 | 115.00 | N/A |
| 1970-01-01 | 187870 | 디바이스 | supply_contract | positive | success | market_data_missing | 110.00 | 0.00 | 110.00 | N/A |
| 1970-01-01 | 187870 | 디바이스 | supply_contract | positive | success | market_data_missing | 110.00 | 0.00 | 110.00 | N/A |
| 1970-01-01 | 028100 | 동아지질 | supply_contract | positive | success | market_data_missing | 110.00 | 0.00 | 110.00 | N/A |
| 1970-01-01 | 187870 | 디바이스 | supply_contract | positive | success | market_data_missing | 110.00 | 0.00 | 110.00 | N/A |
| 1970-01-01 | 187870 | 디바이스 | supply_contract | positive | success | market_data_missing | 110.00 | 0.00 | 110.00 | N/A |
| 1970-01-01 | 010960 | 삼호개발 | supply_contract | positive | failure | market_data_missing | 110.00 | 0.00 | 110.00 | N/A |
| 1970-01-01 | 010960 | 삼호개발 | supply_contract | positive | failure | market_data_missing | 110.00 | 0.00 | 110.00 | N/A |
| 1970-01-01 | 047040 | 대우건설 | supply_contract | positive | failure | market_data_missing | 110.00 | 0.00 | 110.00 | N/A |
| 1970-01-01 | 002100 | 경농 | supply_contract | positive | success | market_data_missing | 110.00 | 0.00 | 110.00 | N/A |
| 1970-01-01 | 010960 | 삼호개발 | supply_contract | positive | failure | market_data_missing | 110.00 | 0.00 | 110.00 | N/A |

## Watchlist Candidates

| event_date | stock_code | corp_name | event_type | prediction_direction | prediction_result | market_adjusted_result | base_recommendation_score_v2 | market_adjusted_score_adjustment | final_market_adjusted_score | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 001570 | 금양 | investment_decision | volatile | failure | market_data_missing | 36.00 | 0.00 | 36.00 | N/A |
| 1970-01-01 | 093050 | LF | major_shareholder_change | volatile | success | market_data_missing | 36.00 | 0.00 | 36.00 | N/A |
| 1970-01-01 | 007310 | 오뚜기 | major_shareholder_change | volatile | failure | market_data_missing | 36.00 | 0.00 | 36.00 | N/A |
| 1970-01-01 | 006800 | 미래에셋증권 | major_shareholder_change | volatile | failure | market_data_missing | 31.00 | 0.00 | 31.00 | N/A |
| 1970-01-01 | 006800 | 미래에셋증권 | major_shareholder_change | volatile | failure | market_data_missing | 31.00 | 0.00 | 31.00 | N/A |
| 1970-01-01 | 006800 | 미래에셋증권 | major_shareholder_change | volatile | failure | market_data_missing | 31.00 | 0.00 | 31.00 | N/A |
| 1970-01-01 | 006800 | 미래에셋증권 | major_shareholder_change | volatile | failure | market_data_missing | 31.00 | 0.00 | 31.00 | N/A |
| 1970-01-01 | 006800 | 미래에셋증권 | major_shareholder_change | volatile | failure | market_data_missing | 31.00 | 0.00 | 31.00 | N/A |
| 1970-01-01 | 180640 | 한진칼 | major_shareholder_change | volatile | success | market_data_missing | 31.00 | 0.00 | 31.00 | N/A |
| 1970-01-01 | 006800 | 미래에셋증권 | major_shareholder_change | volatile | failure | market_data_missing | 31.00 | 0.00 | 31.00 | N/A |
| 1970-01-01 | 006800 | 미래에셋증권 | major_shareholder_change | volatile | failure | market_data_missing | 31.00 | 0.00 | 31.00 | N/A |
| 1970-01-01 | 006800 | 미래에셋증권 | major_shareholder_change | volatile | failure | market_data_missing | 31.00 | 0.00 | 31.00 | N/A |
| 1970-01-01 | 060980 | HL홀딩스 | major_shareholder_change | volatile | failure | market_data_missing | 31.00 | 0.00 | 31.00 | N/A |
| 1970-01-01 | 006800 | 미래에셋증권 | major_shareholder_change | volatile | failure | market_data_missing | 31.00 | 0.00 | 31.00 | N/A |
| 1970-01-01 | 180640 | 한진칼 | major_shareholder_change | volatile | success | market_data_missing | 31.00 | 0.00 | 31.00 | N/A |
| 1970-01-01 | 180640 | 한진칼 | major_shareholder_change | volatile | success | market_data_missing | 31.00 | 0.00 | 31.00 | N/A |
| 1970-01-01 | 180640 | 한진칼 | major_shareholder_change | volatile | success | market_data_missing | 31.00 | 0.00 | 31.00 | N/A |
| 1970-01-01 | 180640 | 한진칼 | major_shareholder_change | volatile | success | market_data_missing | 31.00 | 0.00 | 31.00 | N/A |
| 1970-01-01 | 180640 | 한진칼 | major_shareholder_change | volatile | success | market_data_missing | 31.00 | 0.00 | 31.00 | N/A |
| 1970-01-01 | 180640 | 한진칼 | major_shareholder_change | volatile | success | market_data_missing | 31.00 | 0.00 | 31.00 | N/A |

## Volatile Watchlist

| event_date | stock_code | corp_name | event_type | prediction_direction | prediction_result | market_adjusted_result | base_recommendation_score_v2 | market_adjusted_score_adjustment | final_market_adjusted_score | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 069730 | DSR제강 | major_shareholder_change | volatile | failure | market_data_missing | 16.00 | 0.00 | 16.00 | N/A |
| 1970-01-01 | 109070 | 주성코퍼레이션 | major_shareholder_change | volatile | failure | market_data_missing | -9.00 | 0.00 | -9.00 | N/A |
| 1970-01-01 | 109070 | 주성코퍼레이션 | major_shareholder_change | volatile | failure | market_data_missing | -9.00 | 0.00 | -9.00 | N/A |
| 1970-01-01 | 109070 | 주성코퍼레이션 | major_shareholder_change | volatile | failure | market_data_missing | -9.00 | 0.00 | -9.00 | N/A |
| 1970-01-01 | 123010 | MSDI | major_shareholder_change | volatile | success | market_data_missing | -14.00 | 0.00 | -14.00 | N/A |
| 1970-01-01 | 123010 | MSDI | major_shareholder_change | volatile | success | market_data_missing | -14.00 | 0.00 | -14.00 | N/A |
| 1970-01-01 | 123010 | MSDI | major_shareholder_change | volatile | success | market_data_missing | -14.00 | 0.00 | -14.00 | N/A |
| 1970-01-01 | 123010 | MSDI | major_shareholder_change | volatile | success | market_data_missing | -14.00 | 0.00 | -14.00 | N/A |
| 1970-01-01 | 123010 | MSDI | major_shareholder_change | volatile | success | market_data_missing | -14.00 | 0.00 | -14.00 | N/A |
| 1970-01-01 | 123010 | MSDI | major_shareholder_change | volatile | success | market_data_missing | -14.00 | 0.00 | -14.00 | N/A |
| 1970-01-01 | 123010 | MSDI | major_shareholder_change | volatile | success | market_data_missing | -14.00 | 0.00 | -14.00 | N/A |
| 1970-01-01 | 123010 | MSDI | major_shareholder_change | volatile | success | market_data_missing | -14.00 | 0.00 | -14.00 | N/A |
| 1970-01-01 | 123010 | MSDI | major_shareholder_change | volatile | success | market_data_missing | -14.00 | 0.00 | -14.00 | N/A |
| 1970-01-01 | 123010 | MSDI | major_shareholder_change | volatile | success | market_data_missing | -14.00 | 0.00 | -14.00 | N/A |
| 1970-01-01 | 123010 | MSDI | major_shareholder_change | volatile | success | market_data_missing | -14.00 | 0.00 | -14.00 | N/A |
| 1970-01-01 | 123010 | MSDI | major_shareholder_change | volatile | success | market_data_missing | -14.00 | 0.00 | -14.00 | N/A |
| 1970-01-01 | 123010 | MSDI | major_shareholder_change | volatile | success | market_data_missing | -14.00 | 0.00 | -14.00 | N/A |
| 1970-01-01 | 123010 | MSDI | major_shareholder_change | volatile | success | market_data_missing | -14.00 | 0.00 | -14.00 | N/A |
| 1970-01-01 | 123010 | MSDI | major_shareholder_change | volatile | success | market_data_missing | -14.00 | 0.00 | -14.00 | N/A |
| 1970-01-01 | 123010 | MSDI | major_shareholder_change | volatile | success | market_data_missing | -14.00 | 0.00 | -14.00 | N/A |

## Risk / Avoid Review

| event_date | stock_code | corp_name | event_type | prediction_direction | prediction_result | market_adjusted_result | base_recommendation_score_v2 | market_adjusted_score_adjustment | final_market_adjusted_score | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 445680 | 큐리옥스바이오시스템즈 | convertible_bond | negative | failure | market_data_missing | -10.00 | 0.00 | -10.00 | N/A |
| 1970-01-01 | 192820 | 코스맥스 | paid_in_capital_increase | negative | failure | market_data_missing | -35.00 | 0.00 | -35.00 | N/A |
| 1970-01-01 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | failure | market_data_missing | -35.00 | 0.00 | -35.00 | N/A |
| 1970-01-01 | 192820 | 코스맥스 | paid_in_capital_increase | negative | failure | market_data_missing | -35.00 | 0.00 | -35.00 | N/A |
| 1970-01-01 | 192820 | 코스맥스 | paid_in_capital_increase | negative | failure | market_data_missing | -35.00 | 0.00 | -35.00 | N/A |
| 1970-01-01 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | failure | market_data_missing | -35.00 | 0.00 | -35.00 | N/A |
| 1970-01-01 | 192820 | 코스맥스 | paid_in_capital_increase | negative | failure | market_data_missing | -35.00 | 0.00 | -35.00 | N/A |
| 1970-01-01 | 192820 | 코스맥스 | paid_in_capital_increase | negative | failure | market_data_missing | -35.00 | 0.00 | -35.00 | N/A |
| 1970-01-01 | 272290 | 이녹스첨단소재 | paid_in_capital_increase | negative | failure | market_data_missing | -35.00 | 0.00 | -35.00 | N/A |
| 1970-01-01 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | failure | market_data_missing | -35.00 | 0.00 | -35.00 | N/A |
| 1970-01-01 | 272290 | 이녹스첨단소재 | paid_in_capital_increase | negative | failure | market_data_missing | -35.00 | 0.00 | -35.00 | N/A |
| 1970-01-01 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | failure | market_data_missing | -35.00 | 0.00 | -35.00 | N/A |
| 1970-01-01 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | failure | market_data_missing | -35.00 | 0.00 | -35.00 | N/A |
| 1970-01-01 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | failure | market_data_missing | -35.00 | 0.00 | -35.00 | N/A |
| 1970-01-01 | 192820 | 코스맥스 | paid_in_capital_increase | negative | failure | market_data_missing | -35.00 | 0.00 | -35.00 | N/A |
| 1970-01-01 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | failure | market_data_missing | -35.00 | 0.00 | -35.00 | N/A |
| 1970-01-01 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | failure | market_data_missing | -35.00 | 0.00 | -35.00 | N/A |
| 1970-01-01 | 192820 | 코스맥스 | paid_in_capital_increase | negative | failure | market_data_missing | -35.00 | 0.00 | -35.00 | N/A |
| 1970-01-01 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | failure | market_data_missing | -35.00 | 0.00 | -35.00 | N/A |
| 1970-01-01 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | failure | market_data_missing | -35.00 | 0.00 | -35.00 | N/A |

## General Review

No candidates in this section.

## Next Step

The next step is to compare this v2 report with the existing daily recommender report and decide whether to merge the market-adjusted score into the main recommender.
