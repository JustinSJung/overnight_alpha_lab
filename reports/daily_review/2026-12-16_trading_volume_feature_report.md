# Trading Volume Feature Report - 2026-12-16

Generated at: 2026-12-16 10:33:38

Source ML dataset: `data/processed/ml_dataset_20261216.csv`

## Purpose

This report measures whether disclosure events were followed by meaningful trading volume changes.

Trading volume helps distinguish events that attracted market attention from events that had weak market response.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Summary

- Total rows: **26438**
- Rows with price file found: **26438**

## Volume Reaction Label Counts

- insufficient_volume_baseline: **26438**

## Interpretation

- `extreme_volume_spike`: event or next-day volume was at least 5x the 20-day average.
- `strong_volume_spike`: event or next-day volume was at least 3x the 20-day average.
- `moderate_volume_increase`: event or next-day volume was at least 1.5x the 20-day average.
- `normal_or_weak_volume`: volume reaction was not meaningfully higher than baseline.
- `price_file_missing`: price data was not available for that stock.

## Sample Rows

| event_date | stock_code | corp_name | event_type | prediction_direction | volume_reaction_label | event_day_volume | avg_volume_20d_before | event_volume_ratio_20d | next_day_volume | next_volume_ratio_20d |
|---|---|---|---|---|---|---|---|---|---|---|
| 20261215 | 246960 | SCL사이언스 | merger | volatile | N/A | 34,644 | N/A | N/A | 219,039 | N/A |
| 20261215 | 277880 | 티에스아이 | supply_contract | positive | N/A | 32,939 | N/A | N/A | 55,208 | N/A |
| 20261215 | 277880 | 티에스아이 | supply_contract | positive | N/A | 32,939 | N/A | N/A | 55,208 | N/A |
| 20261215 | 277880 | 티에스아이 | supply_contract | positive | N/A | 32,939 | N/A | N/A | 55,208 | N/A |
| 20261215 | 277880 | 티에스아이 | supply_contract | positive | N/A | 32,939 | N/A | N/A | 55,208 | N/A |
| 20261215 | 277880 | 티에스아이 | supply_contract | positive | N/A | 32,939 | N/A | N/A | 55,208 | N/A |
| 20261215 | 277880 | 티에스아이 | supply_contract | positive | N/A | 32,939 | N/A | N/A | 55,208 | N/A |
| 20261215 | 277880 | 티에스아이 | supply_contract | positive | N/A | 32,939 | N/A | N/A | 55,208 | N/A |
| 20261215 | 277880 | 티에스아이 | supply_contract | positive | N/A | 32,939 | N/A | N/A | 55,208 | N/A |
| 20261215 | 277880 | 티에스아이 | supply_contract | positive | N/A | 32,939 | N/A | N/A | 55,208 | N/A |
| 20261215 | 317770 | 엑스페릭스 | convertible_bond | negative | N/A | 168,391 | N/A | N/A | 43,451 | N/A |
| 20261215 | 317770 | 엑스페릭스 | convertible_bond | negative | N/A | 168,391 | N/A | N/A | 43,451 | N/A |
| 20261215 | 317770 | 엑스페릭스 | convertible_bond | negative | N/A | 168,391 | N/A | N/A | 43,451 | N/A |
| 20261215 | 317770 | 엑스페릭스 | convertible_bond | negative | N/A | 168,391 | N/A | N/A | 43,451 | N/A |
| 20261215 | 331920 | 셀레믹스 | major_shareholder_change | volatile | N/A | 108,864 | N/A | N/A | 49,950 | N/A |
| 20261215 | 331920 | 셀레믹스 | major_shareholder_change | volatile | N/A | 108,864 | N/A | N/A | 49,950 | N/A |
| 20261215 | 331920 | 셀레믹스 | major_shareholder_change | volatile | N/A | 108,864 | N/A | N/A | 49,950 | N/A |
| 20261215 | 331920 | 셀레믹스 | major_shareholder_change | volatile | N/A | 108,864 | N/A | N/A | 49,950 | N/A |
| 20261215 | 064290 | 인텍플러스 | supply_contract | positive | N/A | 474,110 | N/A | N/A | 508,007 | N/A |
| 20261215 | 064290 | 인텍플러스 | supply_contract | positive | N/A | 474,110 | N/A | N/A | 508,007 | N/A |
| 20261215 | 064290 | 인텍플러스 | supply_contract | positive | N/A | 474,110 | N/A | N/A | 508,007 | N/A |
| 20261215 | 064290 | 인텍플러스 | supply_contract | positive | N/A | 474,110 | N/A | N/A | 508,007 | N/A |
| 20261215 | 064290 | 인텍플러스 | supply_contract | positive | N/A | 474,110 | N/A | N/A | 508,007 | N/A |
| 20261215 | 064290 | 인텍플러스 | supply_contract | positive | N/A | 474,110 | N/A | N/A | 508,007 | N/A |
| 20261215 | 064290 | 인텍플러스 | supply_contract | positive | N/A | 474,110 | N/A | N/A | 508,007 | N/A |
| 20261215 | 064290 | 인텍플러스 | supply_contract | positive | N/A | 474,110 | N/A | N/A | 508,007 | N/A |
| 20261215 | 064290 | 인텍플러스 | supply_contract | positive | N/A | 474,110 | N/A | N/A | 508,007 | N/A |
| 20261215 | 064290 | 인텍플러스 | supply_contract | positive | N/A | 474,110 | N/A | N/A | 508,007 | N/A |
| 20261215 | 064290 | 인텍플러스 | supply_contract | positive | N/A | 474,110 | N/A | N/A | 508,007 | N/A |
| 20261215 | 064290 | 인텍플러스 | supply_contract | positive | N/A | 474,110 | N/A | N/A | 508,007 | N/A |

## Next Step

The next step is to convert volume reaction labels into score adjustment signals and connect them to the daily candidate report.
