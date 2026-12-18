# Market-Adjusted Daily Candidate Report - 2026-12-18

Generated at: 2026-12-18 03:40:09

ML dataset source: `data/processed/ml_dataset_20261218.csv`
Market-adjusted score source: `data/processed/market_adjusted_score_adjustments_20261218.csv`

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

- Total rows: **862**
- positive_candidate: **645**
- risk_or_avoid_review: **164**
- watchlist_candidate: **32**
- volatile_watchlist: **21**

## Strong Market-Adjusted Candidates

No candidates in this section.

## Positive Candidates

| event_date | stock_code | corp_name | event_type | prediction_direction | prediction_result | market_adjusted_result | base_recommendation_score_v2 | market_adjusted_score_adjustment | final_market_adjusted_score | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 017000 | 신원종합개발 | supply_contract | positive | success | market_data_missing | 145.00 | 0.00 | 145.00 | N/A |
| 1970-01-01 | 047810 | 한국항공우주 | supply_contract | positive | failure | market_data_missing | 145.00 | 0.00 | 145.00 | N/A |
| 1970-01-01 | 059270 | 해성에어로보틱스 | supply_contract | positive | failure | market_data_missing | 135.00 | 0.00 | 135.00 | N/A |
| 1970-01-01 | 418620 | E8 | supply_contract | positive | success | market_data_missing | 135.00 | 0.00 | 135.00 | N/A |
| 1970-01-01 | 217190 | 제너셈 | supply_contract | positive | failure | market_data_missing | 130.00 | 0.00 | 130.00 | N/A |
| 1970-01-01 | 097230 | HJ중공업 | supply_contract | positive | success | market_data_missing | 130.00 | 0.00 | 130.00 | N/A |
| 1970-01-01 | 097230 | HJ중공업 | supply_contract | positive | success | market_data_missing | 130.00 | 0.00 | 130.00 | N/A |
| 1970-01-01 | 097230 | HJ중공업 | supply_contract | positive | success | market_data_missing | 130.00 | 0.00 | 130.00 | N/A |
| 1970-01-01 | 097230 | HJ중공업 | supply_contract | positive | success | market_data_missing | 130.00 | 0.00 | 130.00 | N/A |
| 1970-01-01 | 141000 | 비아트론 | supply_contract | positive | success | market_data_missing | 125.00 | 0.00 | 125.00 | N/A |
| 1970-01-01 | 079550 | LIG디펜스앤에어로스페이스 | supply_contract | positive | failure | market_data_missing | 120.00 | 0.00 | 120.00 | N/A |
| 1970-01-01 | 000720 | 현대건설 | supply_contract | positive | success | market_data_missing | 120.00 | 0.00 | 120.00 | N/A |
| 1970-01-01 | 006360 | GS건설 | supply_contract | positive | success | market_data_missing | 120.00 | 0.00 | 120.00 | N/A |
| 1970-01-01 | 013360 | 일성건설 | supply_contract | positive | failure | market_data_missing | 120.00 | 0.00 | 120.00 | N/A |
| 1970-01-01 | 009410 | 태영건설 | supply_contract | positive | failure | market_data_missing | 115.00 | 0.00 | 115.00 | N/A |
| 1970-01-01 | 009410 | 태영건설 | supply_contract | positive | failure | market_data_missing | 115.00 | 0.00 | 115.00 | N/A |
| 1970-01-01 | 009410 | 태영건설 | supply_contract | positive | failure | market_data_missing | 115.00 | 0.00 | 115.00 | N/A |
| 1970-01-01 | 009410 | 태영건설 | supply_contract | positive | failure | market_data_missing | 115.00 | 0.00 | 115.00 | N/A |
| 1970-01-01 | 009410 | 태영건설 | supply_contract | positive | failure | market_data_missing | 115.00 | 0.00 | 115.00 | N/A |
| 1970-01-01 | 009410 | 태영건설 | supply_contract | positive | failure | market_data_missing | 115.00 | 0.00 | 115.00 | N/A |

## Watchlist Candidates

| event_date | stock_code | corp_name | event_type | prediction_direction | prediction_result | market_adjusted_result | base_recommendation_score_v2 | market_adjusted_score_adjustment | final_market_adjusted_score | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 011090 | 에넥스 | investment_decision | volatile | failure | market_data_missing | 36.00 | 0.00 | 36.00 | N/A |
| 1970-01-01 | 003540 | 대신증권 | major_shareholder_change | volatile | failure | market_data_missing | 36.00 | 0.00 | 36.00 | N/A |
| 1970-01-01 | 003540 | 대신증권 | major_shareholder_change | volatile | failure | market_data_missing | 36.00 | 0.00 | 36.00 | N/A |
| 1970-01-01 | 003540 | 대신증권 | major_shareholder_change | volatile | failure | market_data_missing | 36.00 | 0.00 | 36.00 | N/A |
| 1970-01-01 | 003540 | 대신증권 | major_shareholder_change | volatile | failure | market_data_missing | 36.00 | 0.00 | 36.00 | N/A |
| 1970-01-01 | 011090 | 에넥스 | investment_decision | volatile | failure | market_data_missing | 36.00 | 0.00 | 36.00 | N/A |
| 1970-01-01 | 011090 | 에넥스 | investment_decision | volatile | failure | market_data_missing | 36.00 | 0.00 | 36.00 | N/A |
| 1970-01-01 | 011090 | 에넥스 | investment_decision | volatile | failure | market_data_missing | 36.00 | 0.00 | 36.00 | N/A |
| 1970-01-01 | 011090 | 에넥스 | investment_decision | volatile | failure | market_data_missing | 36.00 | 0.00 | 36.00 | N/A |
| 1970-01-01 | 268280 | 미원에스씨 | major_shareholder_change | volatile | failure | market_data_missing | 36.00 | 0.00 | 36.00 | N/A |
| 1970-01-01 | 268280 | 미원에스씨 | major_shareholder_change | volatile | failure | market_data_missing | 36.00 | 0.00 | 36.00 | N/A |
| 1970-01-01 | 011090 | 에넥스 | investment_decision | volatile | failure | market_data_missing | 36.00 | 0.00 | 36.00 | N/A |
| 1970-01-01 | 011090 | 에넥스 | investment_decision | volatile | failure | market_data_missing | 36.00 | 0.00 | 36.00 | N/A |
| 1970-01-01 | 003540 | 대신증권 | major_shareholder_change | volatile | failure | market_data_missing | 36.00 | 0.00 | 36.00 | N/A |
| 1970-01-01 | 003540 | 대신증권 | major_shareholder_change | volatile | failure | market_data_missing | 36.00 | 0.00 | 36.00 | N/A |
| 1970-01-01 | 003540 | 대신증권 | major_shareholder_change | volatile | failure | market_data_missing | 36.00 | 0.00 | 36.00 | N/A |
| 1970-01-01 | 003540 | 대신증권 | major_shareholder_change | volatile | failure | market_data_missing | 36.00 | 0.00 | 36.00 | N/A |
| 1970-01-01 | 042420 | 네오위즈홀딩스 | merger | volatile | failure | market_data_missing | 36.00 | 0.00 | 36.00 | N/A |
| 1970-01-01 | 229000 | 젠큐릭스 | investment_decision | volatile | failure | market_data_missing | 36.00 | 0.00 | 36.00 | N/A |
| 1970-01-01 | 011090 | 에넥스 | investment_decision | volatile | failure | market_data_missing | 36.00 | 0.00 | 36.00 | N/A |

## Volatile Watchlist

| event_date | stock_code | corp_name | event_type | prediction_direction | prediction_result | market_adjusted_result | base_recommendation_score_v2 | market_adjusted_score_adjustment | final_market_adjusted_score | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 061250 | 화일약품 | major_shareholder_change | volatile | failure | market_data_missing | 16.00 | 0.00 | 16.00 | N/A |
| 1970-01-01 | 061250 | 화일약품 | major_shareholder_change | volatile | failure | market_data_missing | 16.00 | 0.00 | 16.00 | N/A |
| 1970-01-01 | 061250 | 화일약품 | major_shareholder_change | volatile | failure | market_data_missing | 16.00 | 0.00 | 16.00 | N/A |
| 1970-01-01 | 061250 | 화일약품 | major_shareholder_change | volatile | failure | market_data_missing | 16.00 | 0.00 | 16.00 | N/A |
| 1970-01-01 | 061250 | 화일약품 | major_shareholder_change | volatile | failure | market_data_missing | 16.00 | 0.00 | 16.00 | N/A |
| 1970-01-01 | 011090 | 에넥스 | major_shareholder_change | volatile | failure | market_data_missing | 16.00 | 0.00 | 16.00 | N/A |
| 1970-01-01 | 011090 | 에넥스 | major_shareholder_change | volatile | failure | market_data_missing | 16.00 | 0.00 | 16.00 | N/A |
| 1970-01-01 | 061250 | 화일약품 | major_shareholder_change | volatile | failure | market_data_missing | 16.00 | 0.00 | 16.00 | N/A |
| 1970-01-01 | 061250 | 화일약품 | major_shareholder_change | volatile | failure | market_data_missing | 16.00 | 0.00 | 16.00 | N/A |
| 1970-01-01 | 061250 | 화일약품 | major_shareholder_change | volatile | failure | market_data_missing | 16.00 | 0.00 | 16.00 | N/A |
| 1970-01-01 | 011090 | 에넥스 | major_shareholder_change | volatile | failure | market_data_missing | 16.00 | 0.00 | 16.00 | N/A |
| 1970-01-01 | 008930 | 한미사이언스 | major_shareholder_change | volatile | failure | market_data_missing | 16.00 | 0.00 | 16.00 | N/A |
| 1970-01-01 | 008930 | 한미사이언스 | major_shareholder_change | volatile | failure | market_data_missing | 16.00 | 0.00 | 16.00 | N/A |
| 1970-01-01 | 008930 | 한미사이언스 | major_shareholder_change | volatile | failure | market_data_missing | 16.00 | 0.00 | 16.00 | N/A |
| 1970-01-01 | 008930 | 한미사이언스 | major_shareholder_change | volatile | failure | market_data_missing | 16.00 | 0.00 | 16.00 | N/A |
| 1970-01-01 | 008930 | 한미사이언스 | major_shareholder_change | volatile | failure | market_data_missing | 16.00 | 0.00 | 16.00 | N/A |
| 1970-01-01 | 011090 | 에넥스 | major_shareholder_change | volatile | failure | market_data_missing | 16.00 | 0.00 | 16.00 | N/A |
| 1970-01-01 | 011090 | 에넥스 | major_shareholder_change | volatile | failure | market_data_missing | 16.00 | 0.00 | 16.00 | N/A |
| 1970-01-01 | 011090 | 에넥스 | major_shareholder_change | volatile | failure | market_data_missing | 16.00 | 0.00 | 16.00 | N/A |
| 1970-01-01 | 011090 | 에넥스 | major_shareholder_change | volatile | failure | market_data_missing | 16.00 | 0.00 | 16.00 | N/A |

## Risk / Avoid Review

| event_date | stock_code | corp_name | event_type | prediction_direction | prediction_result | market_adjusted_result | base_recommendation_score_v2 | market_adjusted_score_adjustment | final_market_adjusted_score | market_adjusted_next_close_return |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970-01-01 | 112290 | 와이씨켐 | bond_with_warrant | negative | success | market_data_missing | -10.00 | 0.00 | -10.00 | N/A |
| 1970-01-01 | 112290 | 와이씨켐 | bond_with_warrant | negative | success | market_data_missing | -10.00 | 0.00 | -10.00 | N/A |
| 1970-01-01 | 112290 | 와이씨켐 | bond_with_warrant | negative | success | market_data_missing | -10.00 | 0.00 | -10.00 | N/A |
| 1970-01-01 | 112290 | 와이씨켐 | bond_with_warrant | negative | success | market_data_missing | -10.00 | 0.00 | -10.00 | N/A |
| 1970-01-01 | 112290 | 와이씨켐 | bond_with_warrant | negative | success | market_data_missing | -10.00 | 0.00 | -10.00 | N/A |
| 1970-01-01 | 112290 | 와이씨켐 | bond_with_warrant | negative | success | market_data_missing | -10.00 | 0.00 | -10.00 | N/A |
| 1970-01-01 | 112290 | 와이씨켐 | bond_with_warrant | negative | success | market_data_missing | -10.00 | 0.00 | -10.00 | N/A |
| 1970-01-01 | 112290 | 와이씨켐 | bond_with_warrant | negative | success | market_data_missing | -10.00 | 0.00 | -10.00 | N/A |
| 1970-01-01 | 112290 | 와이씨켐 | bond_with_warrant | negative | success | market_data_missing | -10.00 | 0.00 | -10.00 | N/A |
| 1970-01-01 | 112290 | 와이씨켐 | bond_with_warrant | negative | success | market_data_missing | -10.00 | 0.00 | -10.00 | N/A |
| 1970-01-01 | 112290 | 와이씨켐 | bond_with_warrant | negative | success | market_data_missing | -10.00 | 0.00 | -10.00 | N/A |
| 1970-01-01 | 112290 | 와이씨켐 | bond_with_warrant | negative | success | market_data_missing | -10.00 | 0.00 | -10.00 | N/A |
| 1970-01-01 | 112290 | 와이씨켐 | bond_with_warrant | negative | success | market_data_missing | -10.00 | 0.00 | -10.00 | N/A |
| 1970-01-01 | 112290 | 와이씨켐 | bond_with_warrant | negative | success | market_data_missing | -10.00 | 0.00 | -10.00 | N/A |
| 1970-01-01 | 112290 | 와이씨켐 | bond_with_warrant | negative | success | market_data_missing | -10.00 | 0.00 | -10.00 | N/A |
| 1970-01-01 | 112290 | 와이씨켐 | bond_with_warrant | negative | success | market_data_missing | -10.00 | 0.00 | -10.00 | N/A |
| 1970-01-01 | 112290 | 와이씨켐 | bond_with_warrant | negative | success | market_data_missing | -10.00 | 0.00 | -10.00 | N/A |
| 1970-01-01 | 112290 | 와이씨켐 | bond_with_warrant | negative | success | market_data_missing | -10.00 | 0.00 | -10.00 | N/A |
| 1970-01-01 | 112290 | 와이씨켐 | bond_with_warrant | negative | success | market_data_missing | -10.00 | 0.00 | -10.00 | N/A |
| 1970-01-01 | 112290 | 와이씨켐 | bond_with_warrant | negative | success | market_data_missing | -10.00 | 0.00 | -10.00 | N/A |

## General Review

No candidates in this section.

## Next Step

The next step is to compare this v2 report with the existing daily recommender report and decide whether to merge the market-adjusted score into the main recommender.
