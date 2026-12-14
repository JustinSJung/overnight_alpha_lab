# Trading Volume Feature Report - 2026-12-14

Generated at: 2026-12-14 10:37:03

Source ML dataset: `data/processed/ml_dataset_20261214.csv`

## Purpose

This report measures whether disclosure events were followed by meaningful trading volume changes.

Trading volume helps distinguish events that attracted market attention from events that had weak market response.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Summary

- Total rows: **886868**
- Rows with price file found: **886868**

## Volume Reaction Label Counts

- insufficient_volume_baseline: **886868**

## Interpretation

- `extreme_volume_spike`: event or next-day volume was at least 5x the 20-day average.
- `strong_volume_spike`: event or next-day volume was at least 3x the 20-day average.
- `moderate_volume_increase`: event or next-day volume was at least 1.5x the 20-day average.
- `normal_or_weak_volume`: volume reaction was not meaningfully higher than baseline.
- `price_file_missing`: price data was not available for that stock.

## Sample Rows

| event_date | stock_code | corp_name | event_type | prediction_direction | volume_reaction_label | event_day_volume | avg_volume_20d_before | event_volume_ratio_20d | next_day_volume | next_volume_ratio_20d |
|---|---|---|---|---|---|---|---|---|---|---|
| 20261211 | 083790 | CG인바이츠 | major_shareholder_change | volatile | N/A | 288,891 | N/A | N/A | 152,639 | N/A |
| 20261211 | 366030 | 나인앤컴퍼니 | lawsuit | negative | N/A | 45,659 | N/A | N/A | 49,720 | N/A |
| 20261211 | 065420 | 에스아이리소스 | disclosure_violation | negative | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261211 | 065420 | 에스아이리소스 | disclosure_violation | negative | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261211 | 065420 | 에스아이리소스 | disclosure_violation | negative | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261211 | 065420 | 에스아이리소스 | disclosure_violation | negative | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261211 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261211 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261211 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261211 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261211 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261211 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261211 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261211 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261211 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261211 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261211 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261211 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261211 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261211 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261211 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261211 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261211 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261211 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261211 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261211 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261211 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261211 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261211 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261211 | 317240 | TS트릴리온 | paid_in_capital_increase | negative | N/A | 0 | N/A | N/A | 0 | N/A |

## Next Step

The next step is to convert volume reaction labels into score adjustment signals and connect them to the daily candidate report.
