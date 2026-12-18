# Automation Status Report - 2026-12-18

Generated at: 2026-12-18 03:40:15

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
| Raw DART disclosures | 823 |
| Parsed DART disclosures | 823 |
| Selected key events | 96 |
| Scored key events | 96 |
| News feature rows | 96 |
| Error note rows | 240 |
| ML dataset rows | 862 |

## Prediction Result Summary

| Result | Rows |
|---|---:|
| Pending | 0 |
| Success | 365 |
| Failure | 497 |
| Trainable rows | 862 |

## Latest Files

- raw_dart: `data/raw/dart_disclosures_20261217.csv`
- parsed_dart: `data/processed/parsed_dart_disclosures_20261217.csv`
- selected_events: `data/processed/selected_key_events_20261217.csv`
- scored_events: `data/processed/scored_key_events_20261218.csv`
- news_features: `data/processed/event_news_features_20261218.csv`
- ml_dataset: `data/processed/ml_dataset_20261218.csv`
- error_notes: `data/predictions/error_notes_20261218.csv`
- daily_prediction_report: `reports/daily_prediction/2026-12-18_volume_market_adjusted_daily_candidates.md`
- baseline_model_report: `reports/daily_review/2026-12-18_baseline_model_report.md`

## Interpretation

The dataset has enough trainable rows for baseline model training. Model performance should be reviewed carefully.

## Next Step

Continue running the scheduled pipeline or catch-up script. As pending rows are converted into success or failure, the training dataset will grow.
