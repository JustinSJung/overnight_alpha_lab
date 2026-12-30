# Trading Volume Feature Report - 2026-12-30

Generated at: 2026-12-30 06:01:12

Source ML dataset: `data/processed/ml_dataset_20261230.csv`

## Purpose

This report measures whether disclosure events were followed by meaningful trading volume changes.

Trading volume helps distinguish events that attracted market attention from events that had weak market response.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Summary

- Total rows: **482**
- Rows with price file found: **481**

## Volume Reaction Label Counts

- insufficient_volume_baseline: **481**
- price_file_missing: **1**

## Interpretation

- `extreme_volume_spike`: event or next-day volume was at least 5x the 20-day average.
- `strong_volume_spike`: event or next-day volume was at least 3x the 20-day average.
- `moderate_volume_increase`: event or next-day volume was at least 1.5x the 20-day average.
- `normal_or_weak_volume`: volume reaction was not meaningfully higher than baseline.
- `price_file_missing`: price data was not available for that stock.

## Sample Rows

| event_date | stock_code | corp_name | event_type | prediction_direction | volume_reaction_label | event_day_volume | avg_volume_20d_before | event_volume_ratio_20d | next_day_volume | next_volume_ratio_20d |
|---|---|---|---|---|---|---|---|---|---|---|
| 20261229 | 203400 | 에이비온 | major_shareholder_change | volatile | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261229 | 012630 | HDC | supply_contract | positive | N/A | 66,133 | N/A | N/A | 93,730 | N/A |
| 20261229 | 294870 | IPARK현대산업개발 | supply_contract | positive | N/A | 215,114 | N/A | N/A | 186,028 | N/A |
| 20261229 | 348950 | 제이알글로벌리츠 | investment_decision | volatile | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261229 | 065660 | 안트로젠 | investment_decision | volatile | N/A | 25,143 | N/A | N/A | 20,254 | N/A |
| 20261229 | 458650 | 성우 | major_shareholder_change | volatile | N/A | 22,578 | N/A | N/A | 11,926 | N/A |
| 20261229 | 013580 | 계룡건설산업 | supply_contract | positive | N/A | 53,704 | N/A | N/A | 120,272 | N/A |
| 20261229 | 013580 | 계룡건설산업 | supply_contract | positive | N/A | 53,704 | N/A | N/A | 120,272 | N/A |
| 20261229 | 013580 | 계룡건설산업 | supply_contract | positive | N/A | 53,704 | N/A | N/A | 120,272 | N/A |
| 20261229 | 013580 | 계룡건설산업 | supply_contract | positive | N/A | 53,704 | N/A | N/A | 120,272 | N/A |
| 20261229 | 013580 | 계룡건설산업 | supply_contract | positive | N/A | 53,704 | N/A | N/A | 120,272 | N/A |
| 20261229 | 013580 | 계룡건설산업 | supply_contract | positive | N/A | 53,704 | N/A | N/A | 120,272 | N/A |
| 20261229 | 013580 | 계룡건설산업 | supply_contract | positive | N/A | 53,704 | N/A | N/A | 120,272 | N/A |
| 20261229 | 013580 | 계룡건설산업 | supply_contract | positive | N/A | 53,704 | N/A | N/A | 120,272 | N/A |
| 20261229 | 013580 | 계룡건설산업 | supply_contract | positive | N/A | 53,704 | N/A | N/A | 120,272 | N/A |
| 20261229 | 013580 | 계룡건설산업 | supply_contract | positive | N/A | 53,704 | N/A | N/A | 120,272 | N/A |
| 20261229 | 013580 | 계룡건설산업 | supply_contract | positive | N/A | 53,704 | N/A | N/A | 120,272 | N/A |
| 20261229 | 013580 | 계룡건설산업 | supply_contract | positive | N/A | 53,704 | N/A | N/A | 120,272 | N/A |
| 20261229 | 013580 | 계룡건설산업 | supply_contract | positive | N/A | 53,704 | N/A | N/A | 120,272 | N/A |
| 20261229 | 013580 | 계룡건설산업 | supply_contract | positive | N/A | 53,704 | N/A | N/A | 120,272 | N/A |
| 20261229 | 013580 | 계룡건설산업 | supply_contract | positive | N/A | 53,704 | N/A | N/A | 120,272 | N/A |
| 20261229 | 013580 | 계룡건설산업 | supply_contract | positive | N/A | 53,704 | N/A | N/A | 120,272 | N/A |
| 20261229 | 307180 | 아이엘 | convertible_bond | negative | N/A | 568,348 | N/A | N/A | 337,058 | N/A |
| 20261229 | 412350 | 레이저쎌 | supply_contract | positive | N/A | 204,275 | N/A | N/A | 149,502 | N/A |
| 20261229 | 412350 | 레이저쎌 | supply_contract | positive | N/A | 204,275 | N/A | N/A | 149,502 | N/A |
| 20261229 | 412350 | 레이저쎌 | supply_contract | positive | N/A | 204,275 | N/A | N/A | 149,502 | N/A |
| 20261229 | 412350 | 레이저쎌 | supply_contract | positive | N/A | 204,275 | N/A | N/A | 149,502 | N/A |
| 20261229 | 001470 | 삼부토건 | supply_contract | positive | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261229 | 005960 | 동부건설 | supply_contract | positive | N/A | 46,497 | N/A | N/A | 41,359 | N/A |
| 20261229 | 005960 | 동부건설 | supply_contract | positive | N/A | 46,497 | N/A | N/A | 41,359 | N/A |

## Next Step

The next step is to convert volume reaction labels into score adjustment signals and connect them to the daily candidate report.
