# Trading Volume Feature Report - 2026-12-04

Generated at: 2026-12-04 11:58:21

Source ML dataset: `data/processed/ml_dataset_20261204.csv`

## Purpose

This report measures whether disclosure events were followed by meaningful trading volume changes.

Trading volume helps distinguish events that attracted market attention from events that had weak market response.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Summary

- Total rows: **567058**
- Rows with price file found: **567058**

## Volume Reaction Label Counts

- insufficient_volume_baseline: **567058**

## Interpretation

- `extreme_volume_spike`: event or next-day volume was at least 5x the 20-day average.
- `strong_volume_spike`: event or next-day volume was at least 3x the 20-day average.
- `moderate_volume_increase`: event or next-day volume was at least 1.5x the 20-day average.
- `normal_or_weak_volume`: volume reaction was not meaningfully higher than baseline.
- `price_file_missing`: price data was not available for that stock.

## Sample Rows

| event_date | stock_code | corp_name | event_type | prediction_direction | volume_reaction_label | event_day_volume | avg_volume_20d_before | event_volume_ratio_20d | next_day_volume | next_volume_ratio_20d |
|---|---|---|---|---|---|---|---|---|---|---|
| 20261203 | 191410 | 육일씨엔에쓰 | major_shareholder_change | volatile | N/A | 20,977 | N/A | N/A | 60,087 | N/A |
| 20261203 | 310210 | 보로노이 | investment_decision | volatile | N/A | 136,601 | N/A | N/A | 73,313 | N/A |
| 20261203 | 187220 | 디티앤씨 | major_shareholder_change | volatile | N/A | 7,172 | N/A | N/A | 5,068 | N/A |
| 20261203 | 468760 | 유진스팩10호 | merger | volatile | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261203 | 468760 | 유진스팩10호 | merger | volatile | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261203 | 468760 | 유진스팩10호 | merger | volatile | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261203 | 468760 | 유진스팩10호 | merger | volatile | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261203 | 468760 | 유진스팩10호 | merger | volatile | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261203 | 468760 | 유진스팩10호 | merger | volatile | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261203 | 468760 | 유진스팩10호 | merger | volatile | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261203 | 468760 | 유진스팩10호 | merger | volatile | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261203 | 468760 | 유진스팩10호 | merger | volatile | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261203 | 468760 | 유진스팩10호 | merger | volatile | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261203 | 468760 | 유진스팩10호 | merger | volatile | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261203 | 468760 | 유진스팩10호 | merger | volatile | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261203 | 468760 | 유진스팩10호 | merger | volatile | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261203 | 468760 | 유진스팩10호 | merger | volatile | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261203 | 468760 | 유진스팩10호 | merger | volatile | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261203 | 468760 | 유진스팩10호 | merger | volatile | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261203 | 468760 | 유진스팩10호 | merger | volatile | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261203 | 468760 | 유진스팩10호 | merger | volatile | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261203 | 468760 | 유진스팩10호 | merger | volatile | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261203 | 468760 | 유진스팩10호 | merger | volatile | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261203 | 468760 | 유진스팩10호 | merger | volatile | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261203 | 468760 | 유진스팩10호 | merger | volatile | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261203 | 468760 | 유진스팩10호 | merger | volatile | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261203 | 468760 | 유진스팩10호 | merger | volatile | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261203 | 468760 | 유진스팩10호 | merger | volatile | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261203 | 468760 | 유진스팩10호 | merger | volatile | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261203 | 468760 | 유진스팩10호 | merger | volatile | N/A | 0 | N/A | N/A | 0 | N/A |

## Next Step

The next step is to convert volume reaction labels into score adjustment signals and connect them to the daily candidate report.
