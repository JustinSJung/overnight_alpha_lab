# Trading Volume Feature Report - 2026-12-09

Generated at: 2026-12-09 07:27:33

Source ML dataset: `data/processed/ml_dataset_20261209.csv`

## Purpose

This report measures whether disclosure events were followed by meaningful trading volume changes.

Trading volume helps distinguish events that attracted market attention from events that had weak market response.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Summary

- Total rows: **903851**
- Rows with price file found: **903851**

## Volume Reaction Label Counts

- insufficient_volume_baseline: **903851**

## Interpretation

- `extreme_volume_spike`: event or next-day volume was at least 5x the 20-day average.
- `strong_volume_spike`: event or next-day volume was at least 3x the 20-day average.
- `moderate_volume_increase`: event or next-day volume was at least 1.5x the 20-day average.
- `normal_or_weak_volume`: volume reaction was not meaningfully higher than baseline.
- `price_file_missing`: price data was not available for that stock.

## Sample Rows

| event_date | stock_code | corp_name | event_type | prediction_direction | volume_reaction_label | event_day_volume | avg_volume_20d_before | event_volume_ratio_20d | next_day_volume | next_volume_ratio_20d |
|---|---|---|---|---|---|---|---|---|---|---|
| 20261208 | 028300 | HLB | merger | volatile | N/A | 594,926 | N/A | N/A | 608,152 | N/A |
| 20261208 | 067630 | HLB생명과학 | merger | volatile | N/A | 371,368 | N/A | N/A | 197,435 | N/A |
| 20261208 | 067080 | 대화제약 | disclosure_violation | negative | N/A | 28,090 | N/A | N/A | 33,459 | N/A |
| 20261208 | 159910 | 에코글로우 | disclosure_violation | negative | N/A | 52,100 | N/A | N/A | 56,468 | N/A |
| 20261208 | 159910 | 에코글로우 | disclosure_violation | negative | N/A | 52,100 | N/A | N/A | 56,468 | N/A |
| 20261208 | 159910 | 에코글로우 | disclosure_violation | negative | N/A | 52,100 | N/A | N/A | 56,468 | N/A |
| 20261208 | 159910 | 에코글로우 | disclosure_violation | negative | N/A | 52,100 | N/A | N/A | 56,468 | N/A |
| 20261208 | 159910 | 에코글로우 | disclosure_violation | negative | N/A | 52,100 | N/A | N/A | 56,468 | N/A |
| 20261208 | 159910 | 에코글로우 | disclosure_violation | negative | N/A | 52,100 | N/A | N/A | 56,468 | N/A |
| 20261208 | 159910 | 에코글로우 | disclosure_violation | negative | N/A | 52,100 | N/A | N/A | 56,468 | N/A |
| 20261208 | 159910 | 에코글로우 | disclosure_violation | negative | N/A | 52,100 | N/A | N/A | 56,468 | N/A |
| 20261208 | 159910 | 에코글로우 | disclosure_violation | negative | N/A | 52,100 | N/A | N/A | 56,468 | N/A |
| 20261208 | 224060 | 더코디 | disclosure_violation | negative | N/A | 31,639 | N/A | N/A | 67,288 | N/A |
| 20261208 | 224060 | 더코디 | disclosure_violation | negative | N/A | 31,639 | N/A | N/A | 67,288 | N/A |
| 20261208 | 224060 | 더코디 | disclosure_violation | negative | N/A | 31,639 | N/A | N/A | 67,288 | N/A |
| 20261208 | 224060 | 더코디 | disclosure_violation | negative | N/A | 31,639 | N/A | N/A | 67,288 | N/A |
| 20261208 | 224060 | 더코디 | disclosure_violation | negative | N/A | 31,639 | N/A | N/A | 67,288 | N/A |
| 20261208 | 224060 | 더코디 | disclosure_violation | negative | N/A | 31,639 | N/A | N/A | 67,288 | N/A |
| 20261208 | 224060 | 더코디 | disclosure_violation | negative | N/A | 31,639 | N/A | N/A | 67,288 | N/A |
| 20261208 | 224060 | 더코디 | disclosure_violation | negative | N/A | 31,639 | N/A | N/A | 67,288 | N/A |
| 20261208 | 224060 | 더코디 | disclosure_violation | negative | N/A | 31,639 | N/A | N/A | 67,288 | N/A |
| 20261208 | 065420 | 에스아이리소스 | supply_contract | positive | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261208 | 187660 | 페니트리움바이오 | supply_contract | positive | N/A | 1,050,158 | N/A | N/A | 753,150 | N/A |
| 20261208 | 0220W0 | 한화머시너리앤서비스홀딩스 | lawsuit | negative | N/A | 1,175,641 | N/A | N/A | 810,569 | N/A |
| 20261208 | 078160 | 메디포스트 | merger | volatile | N/A | 35,884 | N/A | N/A | 51,020 | N/A |
| 20261208 | 078160 | 메디포스트 | merger | volatile | N/A | 35,884 | N/A | N/A | 51,020 | N/A |
| 20261208 | 078160 | 메디포스트 | merger | volatile | N/A | 35,884 | N/A | N/A | 51,020 | N/A |
| 20261208 | 078160 | 메디포스트 | merger | volatile | N/A | 35,884 | N/A | N/A | 51,020 | N/A |
| 20261208 | 078160 | 메디포스트 | merger | volatile | N/A | 35,884 | N/A | N/A | 51,020 | N/A |
| 20261208 | 078160 | 메디포스트 | merger | volatile | N/A | 35,884 | N/A | N/A | 51,020 | N/A |

## Next Step

The next step is to convert volume reaction labels into score adjustment signals and connect them to the daily candidate report.
