# Trading Volume Feature Report - 2026-12-17

Generated at: 2026-12-17 04:17:39

Source ML dataset: `data/processed/ml_dataset_20261217.csv`

## Purpose

This report measures whether disclosure events were followed by meaningful trading volume changes.

Trading volume helps distinguish events that attracted market attention from events that had weak market response.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Summary

- Total rows: **215400**
- Rows with price file found: **215400**

## Volume Reaction Label Counts

- insufficient_volume_baseline: **215400**

## Interpretation

- `extreme_volume_spike`: event or next-day volume was at least 5x the 20-day average.
- `strong_volume_spike`: event or next-day volume was at least 3x the 20-day average.
- `moderate_volume_increase`: event or next-day volume was at least 1.5x the 20-day average.
- `normal_or_weak_volume`: volume reaction was not meaningfully higher than baseline.
- `price_file_missing`: price data was not available for that stock.

## Sample Rows

| event_date | stock_code | corp_name | event_type | prediction_direction | volume_reaction_label | event_day_volume | avg_volume_20d_before | event_volume_ratio_20d | next_day_volume | next_volume_ratio_20d |
|---|---|---|---|---|---|---|---|---|---|---|
| 20261216 | 372320 | 큐로셀 | investment_decision | volatile | N/A | 23,679 | N/A | N/A | 17,115 | N/A |
| 20261216 | 078590 | 휴림에이텍 | disclosure_violation | negative | N/A | 25,897 | N/A | N/A | 41,871 | N/A |
| 20261216 | 191410 | 육일씨엔에쓰 | major_shareholder_change | volatile | N/A | 51,562 | N/A | N/A | 50,944 | N/A |
| 20261216 | 191410 | 육일씨엔에쓰 | major_shareholder_change | volatile | N/A | 51,562 | N/A | N/A | 50,944 | N/A |
| 20261216 | 191410 | 육일씨엔에쓰 | major_shareholder_change | volatile | N/A | 51,562 | N/A | N/A | 50,944 | N/A |
| 20261216 | 191410 | 육일씨엔에쓰 | major_shareholder_change | volatile | N/A | 51,562 | N/A | N/A | 50,944 | N/A |
| 20261216 | 191410 | 육일씨엔에쓰 | major_shareholder_change | volatile | N/A | 51,562 | N/A | N/A | 50,944 | N/A |
| 20261216 | 191410 | 육일씨엔에쓰 | major_shareholder_change | volatile | N/A | 51,562 | N/A | N/A | 50,944 | N/A |
| 20261216 | 191410 | 육일씨엔에쓰 | major_shareholder_change | volatile | N/A | 51,562 | N/A | N/A | 50,944 | N/A |
| 20261216 | 191410 | 육일씨엔에쓰 | major_shareholder_change | volatile | N/A | 51,562 | N/A | N/A | 50,944 | N/A |
| 20261216 | 191410 | 육일씨엔에쓰 | major_shareholder_change | volatile | N/A | 51,562 | N/A | N/A | 50,944 | N/A |
| 20261216 | 191410 | 육일씨엔에쓰 | major_shareholder_change | volatile | N/A | 51,562 | N/A | N/A | 50,944 | N/A |
| 20261216 | 191410 | 육일씨엔에쓰 | major_shareholder_change | volatile | N/A | 51,562 | N/A | N/A | 50,944 | N/A |
| 20261216 | 191410 | 육일씨엔에쓰 | major_shareholder_change | volatile | N/A | 51,562 | N/A | N/A | 50,944 | N/A |
| 20261216 | 191410 | 육일씨엔에쓰 | major_shareholder_change | volatile | N/A | 51,562 | N/A | N/A | 50,944 | N/A |
| 20261216 | 191410 | 육일씨엔에쓰 | major_shareholder_change | volatile | N/A | 51,562 | N/A | N/A | 50,944 | N/A |
| 20261216 | 191410 | 육일씨엔에쓰 | major_shareholder_change | volatile | N/A | 51,562 | N/A | N/A | 50,944 | N/A |
| 20261216 | 191410 | 육일씨엔에쓰 | major_shareholder_change | volatile | N/A | 51,562 | N/A | N/A | 50,944 | N/A |
| 20261216 | 191410 | 육일씨엔에쓰 | major_shareholder_change | volatile | N/A | 51,562 | N/A | N/A | 50,944 | N/A |
| 20261216 | 191410 | 육일씨엔에쓰 | major_shareholder_change | volatile | N/A | 51,562 | N/A | N/A | 50,944 | N/A |
| 20261216 | 191410 | 육일씨엔에쓰 | major_shareholder_change | volatile | N/A | 51,562 | N/A | N/A | 50,944 | N/A |
| 20261216 | 191410 | 육일씨엔에쓰 | major_shareholder_change | volatile | N/A | 51,562 | N/A | N/A | 50,944 | N/A |
| 20261216 | 191410 | 육일씨엔에쓰 | major_shareholder_change | volatile | N/A | 51,562 | N/A | N/A | 50,944 | N/A |
| 20261216 | 191410 | 육일씨엔에쓰 | major_shareholder_change | volatile | N/A | 51,562 | N/A | N/A | 50,944 | N/A |
| 20261216 | 191410 | 육일씨엔에쓰 | major_shareholder_change | volatile | N/A | 51,562 | N/A | N/A | 50,944 | N/A |
| 20261216 | 191410 | 육일씨엔에쓰 | major_shareholder_change | volatile | N/A | 51,562 | N/A | N/A | 50,944 | N/A |
| 20261216 | 191410 | 육일씨엔에쓰 | major_shareholder_change | volatile | N/A | 51,562 | N/A | N/A | 50,944 | N/A |
| 20261216 | 207940 | 삼성바이오로직스 | supply_contract | positive | N/A | 56,485 | N/A | N/A | 35,630 | N/A |
| 20261216 | 207940 | 삼성바이오로직스 | supply_contract | positive | N/A | 56,485 | N/A | N/A | 35,630 | N/A |
| 20261216 | 207940 | 삼성바이오로직스 | supply_contract | positive | N/A | 56,485 | N/A | N/A | 35,630 | N/A |

## Next Step

The next step is to convert volume reaction labels into score adjustment signals and connect them to the daily candidate report.
