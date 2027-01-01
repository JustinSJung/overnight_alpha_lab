# Trading Volume Feature Report - 2027-01-01

Generated at: 2027-01-01 03:25:22

Source ML dataset: `data/processed/ml_dataset_20270101.csv`

## Purpose

This report measures whether disclosure events were followed by meaningful trading volume changes.

Trading volume helps distinguish events that attracted market attention from events that had weak market response.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Summary

- Total rows: **129**
- Rows with price file found: **129**

## Volume Reaction Label Counts

- insufficient_volume_baseline: **129**

## Interpretation

- `extreme_volume_spike`: event or next-day volume was at least 5x the 20-day average.
- `strong_volume_spike`: event or next-day volume was at least 3x the 20-day average.
- `moderate_volume_increase`: event or next-day volume was at least 1.5x the 20-day average.
- `normal_or_weak_volume`: volume reaction was not meaningfully higher than baseline.
- `price_file_missing`: price data was not available for that stock.

## Sample Rows

| event_date | stock_code | corp_name | event_type | prediction_direction | volume_reaction_label | event_day_volume | avg_volume_20d_before | event_volume_ratio_20d | next_day_volume | next_volume_ratio_20d |
|---|---|---|---|---|---|---|---|---|---|---|
| 20261231 | 010960 | 삼호개발 | supply_contract | positive | N/A | 35,129 | N/A | N/A | 40,370 | N/A |
| 20261231 | 115530 | 씨엔플러스 | supply_contract | positive | N/A | 17,533 | N/A | N/A | 13,332 | N/A |
| 20261231 | 115530 | 씨엔플러스 | supply_contract | positive | N/A | 17,533 | N/A | N/A | 13,332 | N/A |
| 20261231 | 143540 | 영우디에스피 | supply_contract | positive | N/A | 92,713 | N/A | N/A | 94,057 | N/A |
| 20261231 | 363280 | 티와이홀딩스 | supply_contract | positive | N/A | 4,137 | N/A | N/A | 20,746 | N/A |
| 20261231 | 009410 | 태영건설 | supply_contract | positive | N/A | 199,910 | N/A | N/A | 192,977 | N/A |
| 20261231 | 090150 | 아이윈 | merger | volatile | N/A | 3,784 | N/A | N/A | 21,419 | N/A |
| 20261231 | 298000 | 효성화학 | supply_contract | positive | N/A | 8,103 | N/A | N/A | 12,927 | N/A |
| 20261231 | 373110 | 엑셀세라퓨틱스 | paid_in_capital_increase | negative | N/A | 193,585 | N/A | N/A | 74,299 | N/A |
| 20261231 | 013580 | 계룡건설산업 | supply_contract | positive | N/A | 263,806 | N/A | N/A | 282,080 | N/A |
| 20261231 | 207940 | 삼성바이오로직스 | supply_contract | positive | N/A | 59,324 | N/A | N/A | 53,476 | N/A |
| 20261231 | 207940 | 삼성바이오로직스 | supply_contract | positive | N/A | 59,324 | N/A | N/A | 53,476 | N/A |
| 20261231 | 127120 | 제이에스링크 | convertible_bond | negative | N/A | 222,898 | N/A | N/A | 234,344 | N/A |
| 20261231 | 304840 | 타임X AI | convertible_bond | negative | N/A | 554,582 | N/A | N/A | 325,428 | N/A |
| 20261231 | 115530 | 씨엔플러스 | supply_contract | positive | N/A | 17,533 | N/A | N/A | 13,332 | N/A |
| 20261231 | 115530 | 씨엔플러스 | supply_contract | positive | N/A | 17,533 | N/A | N/A | 13,332 | N/A |
| 20261231 | 207940 | 삼성바이오로직스 | supply_contract | positive | N/A | 59,324 | N/A | N/A | 53,476 | N/A |
| 20261231 | 207940 | 삼성바이오로직스 | supply_contract | positive | N/A | 59,324 | N/A | N/A | 53,476 | N/A |
| 20261231 | 402030 | 코난테크놀로지 | major_shareholder_change | volatile | N/A | 54,954 | N/A | N/A | 40,996 | N/A |
| 20261231 | 001840 | 이화공영 | supply_contract | positive | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261231 | 001840 | 이화공영 | supply_contract | positive | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261231 | 366030 | 나인앤컴퍼니 | major_shareholder_change | volatile | N/A | 42,839 | N/A | N/A | 63,572 | N/A |
| 20261231 | 333620 | 엔시스 | supply_contract | positive | N/A | 4,242 | N/A | N/A | 4,753 | N/A |
| 20261231 | 333620 | 엔시스 | supply_contract | positive | N/A | 4,242 | N/A | N/A | 4,753 | N/A |
| 20261231 | 333620 | 엔시스 | supply_contract | positive | N/A | 4,242 | N/A | N/A | 4,753 | N/A |
| 20261231 | 333620 | 엔시스 | supply_contract | positive | N/A | 4,242 | N/A | N/A | 4,753 | N/A |
| 20261231 | 398120 | 에스지헬스케어 | supply_contract | positive | N/A | 190,859 | N/A | N/A | 98,415 | N/A |
| 20261231 | 105550 | 엣지파운드리 | convertible_bond | negative | N/A | 80,600 | N/A | N/A | 45,870 | N/A |
| 20261231 | 069540 | 빛과전자 | convertible_bond | negative | N/A | 28,952,143 | N/A | N/A | 14,571,290 | N/A |
| 20261231 | 004250 | 엔피씨 | major_shareholder_change | volatile | N/A | 4,778 | N/A | N/A | 19,148 | N/A |

## Next Step

The next step is to convert volume reaction labels into score adjustment signals and connect them to the daily candidate report.
