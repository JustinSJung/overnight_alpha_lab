# Automation Status Report - 2026-12-11

Generated at: 2026-12-11 12:19:26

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
| Raw DART disclosures | 906 |
| Parsed DART disclosures | 906 |
| Selected key events | 88 |
| Scored key events | 88 |
| News feature rows | 88 |
| Error note rows | 279 |
| ML dataset rows | 2433 |

## Prediction Result Summary

| Result | Rows |
|---|---:|
| Pending | 0 |
| Success | 2254 |
| Failure | 179 |
| Trainable rows | 2433 |

## Latest Files

- raw_dart: `data/raw/dart_disclosures_20261210.csv`
- parsed_dart: `data/processed/parsed_dart_disclosures_20261210.csv`
- selected_events: `data/processed/selected_key_events_20261210.csv`
- scored_events: `data/processed/scored_key_events_20261211.csv`
- news_features: `data/processed/event_news_features_20261211.csv`
- ml_dataset: `data/processed/ml_dataset_20261211.csv`
- error_notes: `data/predictions/error_notes_20261211.csv`
- daily_prediction_report: `reports/daily_prediction/2026-12-11_volume_market_adjusted_daily_candidates.md`
- baseline_model_report: `reports/daily_review/2026-12-11_baseline_model_report.md`

## Interpretation

The dataset has enough trainable rows for baseline model training. Model performance should be reviewed carefully.

## Next Step

Continue running the scheduled pipeline or catch-up script. As pending rows are converted into success or failure, the training dataset will grow.
