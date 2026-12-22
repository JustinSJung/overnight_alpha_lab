# Model Performance History Report - 2026-12-22

Generated at: 2026-12-22 06:05:31

## Purpose

This report summarizes cumulative model, prediction, market-adjusted, and trading-volume performance history.

It is designed to track whether the project is accumulating enough evaluated cases to support better model training and recommendation logic.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Summary Metrics

- ML dataset rows: **71719**
- Error-note rows: **18224**
- Market-adjusted evaluation rows: **17990**
- Market-adjusted score rows: **17990**
- Trading volume score rows: **128172**

- Prediction success: **7379**
- Prediction failure: **8055**
- Prediction pending: **2790**
- Prediction evaluated: **15434**
- Prediction success rate: **47.81%**

- Market-adjusted success: **0**
- Market-adjusted failure: **0**
- Market-driven weak success: **0**
- Market-adjusted pending: **2556**

- Total market-adjusted score adjustment: **0.00**
- Average market-adjusted score adjustment: **0.00**
- Total trading-volume score adjustment: **0.00**
- Average trading-volume score adjustment: **0.00**

## Data Accumulation by File Date

| source_date | row_count |
|---|---|
| 2026-06-18 | 54 |
| 2026-06-19 | 21 |
| 2026-06-24 | 11 |
| 2026-06-26 | 92 |
| 2026-06-27 | 92 |
| 2026-07-03 | 5 |
| 2026-07-06 | 87 |
| 2026-07-07 | 148 |
| 2026-07-09 | 162 |
| 2026-07-13 | 752 |
| 2026-07-15 | 87 |
| 2026-07-16 | 18 |
| 2026-07-20 | 39 |
| 2026-07-21 | 30 |
| 2026-07-22 | 279 |
| 2026-07-23 | 151 |
| 2026-07-24 | 3 |
| 2026-07-27 | 903 |
| 2026-07-28 | 31 |
| 2026-07-29 | 24 |
| 2026-07-30 | 280 |
| 2026-08-03 | 25 |
| 2026-08-04 | 223 |
| 2026-08-05 | 11 |
| 2026-08-06 | 25 |
| 2026-08-07 | 3 |
| 2026-08-10 | 363 |
| 2026-08-11 | 53 |
| 2026-08-12 | 109 |
| 2026-08-13 | 112 |

## Prediction Result Counts

| count |
|---|
| count    failure
count       8055
Name: 0, dtype: object |
| count    success
count       7379
Name: 1, dtype: object |
| count    pending
count       2790
Name: 2, dtype: object |

## Market-Adjusted Result Counts

| count |
|---|
| count    market_data_missing
count                  15434
Name: 0, dtype: object |
| count    pending
count       2556
Name: 1, dtype: object |

## Trading Volume Adjustment Counts

| count |
|---|
| count    neutral_volume_adjustment
count                       128172
Name: 0, dtype: object |

## Event-Type Performance Summary

| event_type | total | success | failure | pending | evaluated | success_rate |
|---|---|---|---|---|---|---|
| major_shareholder_change | 4645 | 1685 | 2220 | 740 | 3905 | 43.15% |
| paid_in_capital_increase | 4148 | 1929 | 1613 | 606 | 3542 | 54.46% |
| supply_contract | 2981 | 1001 | 1526 | 454 | 2527 | 39.61% |
| convertible_bond | 2299 | 1125 | 785 | 389 | 1910 | 58.90% |
| merger | 1359 | 527 | 647 | 185 | 1174 | 44.89% |
| investment_decision | 887 | 361 | 395 | 131 | 756 | 47.75% |
| lawsuit | 894 | 395 | 355 | 144 | 750 | 52.67% |
| disclosure_violation | 276 | 84 | 118 | 74 | 202 | 41.58% |
| bond_with_warrant | 214 | 92 | 109 | 13 | 201 | 45.77% |
| bonus_issue | 200 | 88 | 105 | 7 | 193 | 45.60% |
| spin_off | 207 | 64 | 107 | 36 | 171 | 37.43% |
| earnings_guidance | 114 | 28 | 75 | 11 | 103 | 27.18% |

## Automation History

| run_date | generated_at | raw_dart_rows | parsed_dart_rows | selected_event_rows | scored_event_rows | news_feature_rows | error_note_rows | ml_dataset_rows | pending_rows | success_rows | failure_rows | trainable_rows | baseline_model_report_exists | automation_status_report_exists | raw_dart_file | ml_dataset_file |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-10 | N/A | 560 | 560 | 69 | 69 | 69 | 197 | 101 | 0 | 0 | 0 | 0 | True | True | data/raw/dart_disclosures_20261109.csv | data/processed/ml_dataset_20261110.csv |
| 2026-11-11 | N/A | 620 | 620 | 78 | 78 | 78 | 206 | 1290 | 0 | 972 | 318 | 1290 | True | True | data/raw/dart_disclosures_20261110.csv | data/processed/ml_dataset_20261111.csv |
| 2026-11-12 | N/A | 588 | 588 | 62 | 62 | 62 | 146 | 434 | 0 | 184 | 250 | 434 | True | True | data/raw/dart_disclosures_20261111.csv | data/processed/ml_dataset_20261112.csv |
| 2026-11-13 | N/A | 977 | 977 | 78 | 78 | 78 | 347 | 4764 | 0 | 782 | 3982 | 4764 | True | True | data/raw/dart_disclosures_20261112.csv | data/processed/ml_dataset_20261113.csv |
| 2026-11-16 | N/A | 1733 | 1733 | 52 | 52 | 52 | 131 | 131 | 0 | 43 | 88 | 131 | True | True | data/raw/dart_disclosures_20261113.csv | data/processed/ml_dataset_20261116.csv |
| 2026-11-17 | N/A | 2415 | 2415 | 68 | 68 | 68 | 197 | 628 | 0 | 370 | 258 | 628 | True | True | data/raw/dart_disclosures_20261116.csv | data/processed/ml_dataset_20261117.csv |
| 2026-11-18 | N/A | 343 | 343 | 52 | 52 | 52 | 115 | 301 | 0 | 205 | 96 | 301 | True | True | data/raw/dart_disclosures_20261117.csv | data/processed/ml_dataset_20261118.csv |
| 2026-11-19 | N/A | 472 | 472 | 58 | 58 | 58 | 121 | 255 | 0 | 206 | 49 | 255 | True | True | data/raw/dart_disclosures_20261118.csv | data/processed/ml_dataset_20261119.csv |
| 2026-11-20 | N/A | 517 | 517 | 65 | 65 | 65 | 144 | 406 | 0 | 258 | 148 | 406 | True | True | data/raw/dart_disclosures_20261119.csv | data/processed/ml_dataset_20261120.csv |
| 2026-11-23 | N/A | 835 | 835 | 71 | 71 | 71 | 164 | 471 | 0 | 279 | 192 | 471 | True | True | data/raw/dart_disclosures_20261120.csv | data/processed/ml_dataset_20261123.csv |
| 2026-11-24 | N/A | 500 | 500 | 75 | 75 | 75 | 221 | 825 | 0 | 651 | 174 | 825 | True | True | data/raw/dart_disclosures_20261123.csv | data/processed/ml_dataset_20261124.csv |
| 2026-11-25 | N/A | 640 | 640 | 63 | 63 | 63 | 130 | 468 | 0 | 159 | 309 | 468 | True | True | data/raw/dart_disclosures_20261124.csv | data/processed/ml_dataset_20261125.csv |
| 2026-11-26 | N/A | 907 | 907 | 65 | 65 | 65 | 207 | 2861 | 0 | 2718 | 143 | 2861 | True | True | data/raw/dart_disclosures_20261125.csv | data/processed/ml_dataset_20261126.csv |
| 2026-11-27 | N/A | 1067 | 1067 | 73 | 73 | 73 | 207 | 723 | 0 | 141 | 582 | 723 | True | True | data/raw/dart_disclosures_20261126.csv | data/processed/ml_dataset_20261127.csv |
| 2026-11-30 | N/A | 2098 | 2098 | 96 | 96 | 96 | 245 | 944 | 0 | 395 | 549 | 944 | True | True | data/raw/dart_disclosures_20261127.csv | data/processed/ml_dataset_20261130.csv |
| 2026-12-01 | N/A | 1976 | 1976 | 153 | 153 | 153 | 472 | 4046 | 0 | 261 | 3785 | 4046 | True | True | data/raw/dart_disclosures_20261130.csv | data/processed/ml_dataset_20261201.csv |
| 2026-12-02 | N/A | 519 | 519 | 60 | 60 | 60 | 127 | 325 | 325 | 0 | 0 | 0 | True | True | data/raw/dart_disclosures_20261202.csv | data/processed/ml_dataset_20261202.csv |
| 2026-12-03 | N/A | 551 | 551 | 80 | 80 | 80 | 215 | 1242 | 1242 | 0 | 0 | 0 | True | True | data/raw/dart_disclosures_20261203.csv | data/processed/ml_dataset_20261203.csv |
| 2026-12-04 | N/A | 553 | 553 | 80 | 80 | 80 | 215 | 1242 | 0 | 235 | 1007 | 1242 | True | True | data/raw/dart_disclosures_20261203.csv | data/processed/ml_dataset_20261204.csv |
| 2026-12-07 | N/A | 741 | 741 | 77 | 77 | 77 | 145 | 435 | 0 | 51 | 384 | 435 | True | True | data/raw/dart_disclosures_20261204.csv | data/processed/ml_dataset_20261207.csv |
| 2026-12-08 | N/A | 528 | 528 | 87 | 87 | 87 | 181 | 469 | 0 | 147 | 322 | 469 | True | True | data/raw/dart_disclosures_20261207.csv | data/processed/ml_dataset_20261208.csv |
| 2026-12-09 | N/A | 498 | 498 | 77 | 77 | 77 | 355 | 1657 | 0 | 1402 | 255 | 1657 | True | True | data/raw/dart_disclosures_20261208.csv | data/processed/ml_dataset_20261209.csv |
| 2026-12-10 | N/A | 574 | 574 | 64 | 64 | 64 | 151 | 92 | 0 | 0 | 0 | 0 | True | True | data/raw/dart_disclosures_20261209.csv | data/processed/ml_dataset_20261210.csv |
| 2026-12-11 | N/A | 906 | 906 | 88 | 88 | 88 | 279 | 2433 | 0 | 2254 | 179 | 2433 | True | True | data/raw/dart_disclosures_20261210.csv | data/processed/ml_dataset_20261211.csv |
| 2026-12-14 | N/A | 1127 | 1127 | 91 | 91 | 91 | 477 | 1858 | 0 | 1632 | 226 | 1858 | True | True | data/raw/dart_disclosures_20261211.csv | data/processed/ml_dataset_20261214.csv |
| 2026-12-15 | N/A | 1447 | 1447 | 80 | 80 | 80 | 175 | 352 | 352 | 0 | 0 | 0 | True | True | data/raw/dart_disclosures_20261215.csv | data/processed/ml_dataset_20261215.csv |
| 2026-12-16 | N/A | 1456 | 1456 | 80 | 80 | 80 | 175 | 352 | 0 | 82 | 270 | 352 | True | True | data/raw/dart_disclosures_20261215.csv | data/processed/ml_dataset_20261216.csv |
| 2026-12-17 | N/A | 1535 | 1535 | 88 | 88 | 88 | 304 | 1306 | 0 | 577 | 729 | 1306 | True | True | data/raw/dart_disclosures_20261216.csv | data/processed/ml_dataset_20261217.csv |
| 2026-12-18 | N/A | 823 | 823 | 96 | 96 | 96 | 240 | 862 | 0 | 365 | 497 | 862 | True | True | data/raw/dart_disclosures_20261217.csv | data/processed/ml_dataset_20261218.csv |
| 2026-12-21 | N/A | 697 | 697 | 129 | 129 | 129 | 429 | 207 | 0 | 0 | 0 | 0 | True | True | data/raw/dart_disclosures_20261218.csv | data/processed/ml_dataset_20261221.csv |

## Interpretation

- A high pending count means the system needs more next-trading-day price data before performance can be judged.
- A low evaluated count means the model should remain conservative.
- Market-adjusted success is more meaningful than simple absolute-return success.
- Trading-volume score adjustment is useful only when enough price and volume history is available.
- The main goal at this stage is data accumulation and evaluation structure, not live trading performance.

## Next Step

The next step is to prepare the final MVP summary and clean up the README after Day 30.
