# Trading Volume Feature Report - 2026-12-22

Generated at: 2026-12-22 06:05:23

Source ML dataset: `data/processed/ml_dataset_20261222.csv`

## Purpose

This report measures whether disclosure events were followed by meaningful trading volume changes.

Trading volume helps distinguish events that attracted market attention from events that had weak market response.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Summary

- Total rows: **119944**
- Rows with price file found: **119944**

## Volume Reaction Label Counts

- insufficient_volume_baseline: **119944**

## Interpretation

- `extreme_volume_spike`: event or next-day volume was at least 5x the 20-day average.
- `strong_volume_spike`: event or next-day volume was at least 3x the 20-day average.
- `moderate_volume_increase`: event or next-day volume was at least 1.5x the 20-day average.
- `normal_or_weak_volume`: volume reaction was not meaningfully higher than baseline.
- `price_file_missing`: price data was not available for that stock.

## Sample Rows

| event_date | stock_code | corp_name | event_type | prediction_direction | volume_reaction_label | event_day_volume | avg_volume_20d_before | event_volume_ratio_20d | next_day_volume | next_volume_ratio_20d |
|---|---|---|---|---|---|---|---|---|---|---|
| 20261221 | 066790 | 씨씨에스 | lawsuit | negative | N/A | 0 | N/A | N/A | 0 | N/A |
| 20261221 | 191410 | 육일씨엔에쓰 | major_shareholder_change | volatile | N/A | 117,484 | N/A | N/A | 119,711 | N/A |
| 20261221 | 007460 | 에이프로젠 | paid_in_capital_increase | negative | N/A | 93,668 | N/A | N/A | 138,077 | N/A |
| 20261221 | 007460 | 에이프로젠 | paid_in_capital_increase | negative | N/A | 93,668 | N/A | N/A | 138,077 | N/A |
| 20261221 | 007460 | 에이프로젠 | paid_in_capital_increase | negative | N/A | 93,668 | N/A | N/A | 138,077 | N/A |
| 20261221 | 007460 | 에이프로젠 | paid_in_capital_increase | negative | N/A | 93,668 | N/A | N/A | 138,077 | N/A |
| 20261221 | 007460 | 에이프로젠 | paid_in_capital_increase | negative | N/A | 93,668 | N/A | N/A | 138,077 | N/A |
| 20261221 | 007460 | 에이프로젠 | paid_in_capital_increase | negative | N/A | 93,668 | N/A | N/A | 138,077 | N/A |
| 20261221 | 007460 | 에이프로젠 | paid_in_capital_increase | negative | N/A | 93,668 | N/A | N/A | 138,077 | N/A |
| 20261221 | 007460 | 에이프로젠 | paid_in_capital_increase | negative | N/A | 93,668 | N/A | N/A | 138,077 | N/A |
| 20261221 | 007460 | 에이프로젠 | paid_in_capital_increase | negative | N/A | 93,668 | N/A | N/A | 138,077 | N/A |
| 20261221 | 007460 | 에이프로젠 | paid_in_capital_increase | negative | N/A | 93,668 | N/A | N/A | 138,077 | N/A |
| 20261221 | 007460 | 에이프로젠 | paid_in_capital_increase | negative | N/A | 93,668 | N/A | N/A | 138,077 | N/A |
| 20261221 | 007460 | 에이프로젠 | paid_in_capital_increase | negative | N/A | 93,668 | N/A | N/A | 138,077 | N/A |
| 20261221 | 007460 | 에이프로젠 | paid_in_capital_increase | negative | N/A | 93,668 | N/A | N/A | 138,077 | N/A |
| 20261221 | 007460 | 에이프로젠 | paid_in_capital_increase | negative | N/A | 93,668 | N/A | N/A | 138,077 | N/A |
| 20261221 | 007460 | 에이프로젠 | paid_in_capital_increase | negative | N/A | 93,668 | N/A | N/A | 138,077 | N/A |
| 20261221 | 007460 | 에이프로젠 | paid_in_capital_increase | negative | N/A | 93,668 | N/A | N/A | 138,077 | N/A |
| 20261221 | 007460 | 에이프로젠 | paid_in_capital_increase | negative | N/A | 93,668 | N/A | N/A | 138,077 | N/A |
| 20261221 | 007460 | 에이프로젠 | paid_in_capital_increase | negative | N/A | 93,668 | N/A | N/A | 138,077 | N/A |
| 20261221 | 007460 | 에이프로젠 | paid_in_capital_increase | negative | N/A | 93,668 | N/A | N/A | 138,077 | N/A |
| 20261221 | 007460 | 에이프로젠 | paid_in_capital_increase | negative | N/A | 93,668 | N/A | N/A | 138,077 | N/A |
| 20261221 | 007460 | 에이프로젠 | paid_in_capital_increase | negative | N/A | 93,668 | N/A | N/A | 138,077 | N/A |
| 20261221 | 007460 | 에이프로젠 | paid_in_capital_increase | negative | N/A | 93,668 | N/A | N/A | 138,077 | N/A |
| 20261221 | 007460 | 에이프로젠 | paid_in_capital_increase | negative | N/A | 93,668 | N/A | N/A | 138,077 | N/A |
| 20261221 | 007460 | 에이프로젠 | paid_in_capital_increase | negative | N/A | 93,668 | N/A | N/A | 138,077 | N/A |
| 20261221 | 007460 | 에이프로젠 | paid_in_capital_increase | negative | N/A | 93,668 | N/A | N/A | 138,077 | N/A |
| 20261221 | 007460 | 에이프로젠 | paid_in_capital_increase | negative | N/A | 93,668 | N/A | N/A | 138,077 | N/A |
| 20261221 | 007460 | 에이프로젠 | paid_in_capital_increase | negative | N/A | 93,668 | N/A | N/A | 138,077 | N/A |
| 20261221 | 007460 | 에이프로젠 | paid_in_capital_increase | negative | N/A | 93,668 | N/A | N/A | 138,077 | N/A |

## Next Step

The next step is to convert volume reaction labels into score adjustment signals and connect them to the daily candidate report.
