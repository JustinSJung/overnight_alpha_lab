# Trading Volume Feature Report - 2026-12-01

Generated at: 2026-12-01 11:32:53

Source ML dataset: `data/processed/ml_dataset_20261201.csv`

## Purpose

This report measures whether disclosure events were followed by meaningful trading volume changes.

Trading volume helps distinguish events that attracted market attention from events that had weak market response.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Summary

- Total rows: **4500714**
- Rows with price file found: **4500714**

## Volume Reaction Label Counts

- insufficient_volume_baseline: **4500714**

## Interpretation

- `extreme_volume_spike`: event or next-day volume was at least 5x the 20-day average.
- `strong_volume_spike`: event or next-day volume was at least 3x the 20-day average.
- `moderate_volume_increase`: event or next-day volume was at least 1.5x the 20-day average.
- `normal_or_weak_volume`: volume reaction was not meaningfully higher than baseline.
- `price_file_missing`: price data was not available for that stock.

## Sample Rows

| event_date | stock_code | corp_name | event_type | prediction_direction | volume_reaction_label | event_day_volume | avg_volume_20d_before | event_volume_ratio_20d | next_day_volume | next_volume_ratio_20d |
|---|---|---|---|---|---|---|---|---|---|---|
| 20261130 | 288980 | 모아데이타 | major_shareholder_change | volatile | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261130 | 166480 | 코아스템켐온 | investment_decision | volatile | N/A | 62,633 | N/A | N/A | 70,787 | N/A |
| 20261130 | 166480 | 코아스템켐온 | investment_decision | volatile | N/A | 62,633 | N/A | N/A | 70,787 | N/A |
| 20261130 | 166480 | 코아스템켐온 | investment_decision | volatile | N/A | 62,633 | N/A | N/A | 70,787 | N/A |
| 20261130 | 166480 | 코아스템켐온 | investment_decision | volatile | N/A | 62,633 | N/A | N/A | 70,787 | N/A |
| 20261130 | 166480 | 코아스템켐온 | investment_decision | volatile | N/A | 62,633 | N/A | N/A | 70,787 | N/A |
| 20261130 | 166480 | 코아스템켐온 | investment_decision | volatile | N/A | 62,633 | N/A | N/A | 70,787 | N/A |
| 20261130 | 166480 | 코아스템켐온 | investment_decision | volatile | N/A | 62,633 | N/A | N/A | 70,787 | N/A |
| 20261130 | 166480 | 코아스템켐온 | investment_decision | volatile | N/A | 62,633 | N/A | N/A | 70,787 | N/A |
| 20261130 | 166480 | 코아스템켐온 | investment_decision | volatile | N/A | 62,633 | N/A | N/A | 70,787 | N/A |
| 20261130 | 054220 | 비츠로시스 | supply_contract | positive | N/A | 120,864 | N/A | N/A | 44,759 | N/A |
| 20261130 | 054220 | 비츠로시스 | supply_contract | positive | N/A | 120,864 | N/A | N/A | 44,759 | N/A |
| 20261130 | 054220 | 비츠로시스 | supply_contract | positive | N/A | 120,864 | N/A | N/A | 44,759 | N/A |
| 20261130 | 054220 | 비츠로시스 | supply_contract | positive | N/A | 120,864 | N/A | N/A | 44,759 | N/A |
| 20261130 | 054220 | 비츠로시스 | supply_contract | positive | N/A | 120,864 | N/A | N/A | 44,759 | N/A |
| 20261130 | 054220 | 비츠로시스 | supply_contract | positive | N/A | 120,864 | N/A | N/A | 44,759 | N/A |
| 20261130 | 054220 | 비츠로시스 | supply_contract | positive | N/A | 120,864 | N/A | N/A | 44,759 | N/A |
| 20261130 | 054220 | 비츠로시스 | supply_contract | positive | N/A | 120,864 | N/A | N/A | 44,759 | N/A |
| 20261130 | 054220 | 비츠로시스 | supply_contract | positive | N/A | 120,864 | N/A | N/A | 44,759 | N/A |
| 20261130 | 054220 | 비츠로시스 | supply_contract | positive | N/A | 120,864 | N/A | N/A | 44,759 | N/A |
| 20261130 | 054220 | 비츠로시스 | supply_contract | positive | N/A | 120,864 | N/A | N/A | 44,759 | N/A |
| 20261130 | 054220 | 비츠로시스 | supply_contract | positive | N/A | 120,864 | N/A | N/A | 44,759 | N/A |
| 20261130 | 054220 | 비츠로시스 | supply_contract | positive | N/A | 120,864 | N/A | N/A | 44,759 | N/A |
| 20261130 | 054220 | 비츠로시스 | supply_contract | positive | N/A | 120,864 | N/A | N/A | 44,759 | N/A |
| 20261130 | 054220 | 비츠로시스 | supply_contract | positive | N/A | 120,864 | N/A | N/A | 44,759 | N/A |
| 20261130 | 054220 | 비츠로시스 | supply_contract | positive | N/A | 120,864 | N/A | N/A | 44,759 | N/A |
| 20261130 | 054220 | 비츠로시스 | supply_contract | positive | N/A | 120,864 | N/A | N/A | 44,759 | N/A |
| 20261130 | 054220 | 비츠로시스 | supply_contract | positive | N/A | 120,864 | N/A | N/A | 44,759 | N/A |
| 20261130 | 054220 | 비츠로시스 | supply_contract | positive | N/A | 120,864 | N/A | N/A | 44,759 | N/A |
| 20261130 | 054220 | 비츠로시스 | supply_contract | positive | N/A | 120,864 | N/A | N/A | 44,759 | N/A |

## Next Step

The next step is to convert volume reaction labels into score adjustment signals and connect them to the daily candidate report.
