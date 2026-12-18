# Trading Volume Feature Report - 2026-12-18

Generated at: 2026-12-18 03:40:12

Source ML dataset: `data/processed/ml_dataset_20261218.csv`

## Purpose

This report measures whether disclosure events were followed by meaningful trading volume changes.

Trading volume helps distinguish events that attracted market attention from events that had weak market response.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Summary

- Total rows: **62352**
- Rows with price file found: **62352**

## Volume Reaction Label Counts

- insufficient_volume_baseline: **62352**

## Interpretation

- `extreme_volume_spike`: event or next-day volume was at least 5x the 20-day average.
- `strong_volume_spike`: event or next-day volume was at least 3x the 20-day average.
- `moderate_volume_increase`: event or next-day volume was at least 1.5x the 20-day average.
- `normal_or_weak_volume`: volume reaction was not meaningfully higher than baseline.
- `price_file_missing`: price data was not available for that stock.

## Sample Rows

| event_date | stock_code | corp_name | event_type | prediction_direction | volume_reaction_label | event_day_volume | avg_volume_20d_before | event_volume_ratio_20d | next_day_volume | next_volume_ratio_20d |
|---|---|---|---|---|---|---|---|---|---|---|
| 20261217 | 011300 | 우성머티리얼스 | investment_decision | volatile | N/A | 21,165 | N/A | N/A | 57,544 | N/A |
| 20261217 | 011300 | 우성머티리얼스 | investment_decision | volatile | N/A | 21,165 | N/A | N/A | 57,544 | N/A |
| 20261217 | 011300 | 우성머티리얼스 | investment_decision | volatile | N/A | 21,165 | N/A | N/A | 57,544 | N/A |
| 20261217 | 011300 | 우성머티리얼스 | investment_decision | volatile | N/A | 21,165 | N/A | N/A | 57,544 | N/A |
| 20261217 | 011300 | 우성머티리얼스 | investment_decision | volatile | N/A | 21,165 | N/A | N/A | 57,544 | N/A |
| 20261217 | 011300 | 우성머티리얼스 | investment_decision | volatile | N/A | 21,165 | N/A | N/A | 57,544 | N/A |
| 20261217 | 011300 | 우성머티리얼스 | investment_decision | volatile | N/A | 21,165 | N/A | N/A | 57,544 | N/A |
| 20261217 | 011300 | 우성머티리얼스 | investment_decision | volatile | N/A | 21,165 | N/A | N/A | 57,544 | N/A |
| 20261217 | 011300 | 우성머티리얼스 | investment_decision | volatile | N/A | 21,165 | N/A | N/A | 57,544 | N/A |
| 20261217 | 042420 | 네오위즈홀딩스 | merger | volatile | N/A | 26,283 | N/A | N/A | 42,857 | N/A |
| 20261217 | 095660 | 네오위즈 | merger | volatile | N/A | 52,765 | N/A | N/A | 82,636 | N/A |
| 20261217 | 262260 | 에이프로 | convertible_bond | negative | N/A | 39,619 | N/A | N/A | 47,765 | N/A |
| 20261217 | 105550 | 엣지파운드리 | paid_in_capital_increase | negative | N/A | 85,153 | N/A | N/A | 59,211 | N/A |
| 20261217 | 041910 | 폴라리스AI파마 | paid_in_capital_increase | negative | N/A | 47,189 | N/A | N/A | 13,190 | N/A |
| 20261217 | 486990 | 노타 | supply_contract | positive | N/A | 131,764 | N/A | N/A | 64,996 | N/A |
| 20261217 | 001470 | 삼부토건 | supply_contract | positive | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261217 | 137310 | 에스디바이오센서 | lawsuit | negative | N/A | 178,978 | N/A | N/A | 107,992 | N/A |
| 20261217 | 000720 | 현대건설 | supply_contract | positive | N/A | 311,771 | N/A | N/A | 301,007 | N/A |
| 20261217 | 003470 | 유안타증권 | major_shareholder_change | volatile | N/A | 436,720 | N/A | N/A | 169,992 | N/A |
| 20261217 | 005960 | 동부건설 | supply_contract | positive | N/A | 210,317 | N/A | N/A | 73,754 | N/A |
| 20261217 | 005960 | 동부건설 | supply_contract | positive | N/A | 210,317 | N/A | N/A | 73,754 | N/A |
| 20261217 | 005960 | 동부건설 | supply_contract | positive | N/A | 210,317 | N/A | N/A | 73,754 | N/A |
| 20261217 | 005960 | 동부건설 | supply_contract | positive | N/A | 210,317 | N/A | N/A | 73,754 | N/A |
| 20261217 | 005960 | 동부건설 | supply_contract | positive | N/A | 210,317 | N/A | N/A | 73,754 | N/A |
| 20261217 | 005960 | 동부건설 | supply_contract | positive | N/A | 210,317 | N/A | N/A | 73,754 | N/A |
| 20261217 | 005960 | 동부건설 | supply_contract | positive | N/A | 210,317 | N/A | N/A | 73,754 | N/A |
| 20261217 | 005960 | 동부건설 | supply_contract | positive | N/A | 210,317 | N/A | N/A | 73,754 | N/A |
| 20261217 | 005960 | 동부건설 | supply_contract | positive | N/A | 210,317 | N/A | N/A | 73,754 | N/A |
| 20261217 | 005960 | 동부건설 | supply_contract | positive | N/A | 210,317 | N/A | N/A | 73,754 | N/A |
| 20261217 | 005960 | 동부건설 | supply_contract | positive | N/A | 210,317 | N/A | N/A | 73,754 | N/A |

## Next Step

The next step is to convert volume reaction labels into score adjustment signals and connect them to the daily candidate report.
