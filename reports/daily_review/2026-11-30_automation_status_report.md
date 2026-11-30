# Automation Status Report - 2026-11-30

Generated at: 2026-11-30 05:06:37

## Execution Summary

| Item | Status |
|---|---|
| Raw DART disclosure file | YES |
| Parsed DART file | YES |
| Selected key events file | YES |
| Scored key events file | YES |
| News features file | YES |
| Error notes file | YES |
| ML dataset file | YES |
| Baseline model report | YES |

## Data Summary

| Dataset | Rows |
|---|---:|
| Raw DART disclosures | 2098 |
| Parsed DART disclosures | 2098 |
| Selected key events | 96 |
| Scored key events | 96 |
| News feature rows | 96 |
| Error note rows | 245 |
| ML dataset rows | 944 |

## Prediction Result Summary

| Result | Rows |
|---|---:|
| Pending | 0 |
| Success | 395 |
| Failure | 549 |
| Trainable rows | 944 |

## Latest Files

- raw_dart: `data/raw/dart_disclosures_20261127.csv`
- parsed_dart: `data/processed/parsed_dart_disclosures_20261127.csv`
- selected_events: `data/processed/selected_key_events_20261127.csv`
- scored_events: `data/processed/scored_key_events_20261130.csv`
- news_features: `data/processed/event_news_features_20261130.csv`
- ml_dataset: `data/processed/ml_dataset_20261130.csv`
- error_notes: `data/predictions/error_notes_20261130.csv`
- daily_prediction_report: `reports/daily_prediction/2026-11-30_volume_market_adjusted_daily_candidates.md`
- baseline_model_report: `reports/daily_review/2026-11-30_baseline_model_report.md`

## Interpretation

The dataset has enough trainable rows for baseline model training. Model performance should be reviewed carefully.

## Next Step

Continue running the scheduled pipeline or catch-up script. As pending rows are converted into success or failure, the training dataset will grow.
