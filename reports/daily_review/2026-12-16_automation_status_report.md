# Automation Status Report - 2026-12-16

Generated at: 2026-12-16 10:33:41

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
| Raw DART disclosures | 1456 |
| Parsed DART disclosures | 1456 |
| Selected key events | 80 |
| Scored key events | 80 |
| News feature rows | 80 |
| Error note rows | 175 |
| ML dataset rows | 352 |

## Prediction Result Summary

| Result | Rows |
|---|---:|
| Pending | 0 |
| Success | 82 |
| Failure | 270 |
| Trainable rows | 352 |

## Latest Files

- raw_dart: `data/raw/dart_disclosures_20261215.csv`
- parsed_dart: `data/processed/parsed_dart_disclosures_20261215.csv`
- selected_events: `data/processed/selected_key_events_20261215.csv`
- scored_events: `data/processed/scored_key_events_20261216.csv`
- news_features: `data/processed/event_news_features_20261216.csv`
- ml_dataset: `data/processed/ml_dataset_20261216.csv`
- error_notes: `data/predictions/error_notes_20261216.csv`
- daily_prediction_report: `reports/daily_prediction/2026-12-16_volume_market_adjusted_daily_candidates.md`
- baseline_model_report: `reports/daily_review/2026-12-16_baseline_model_report.md`

## Interpretation

The dataset has enough trainable rows for baseline model training. Model performance should be reviewed carefully.

## Next Step

Continue running the scheduled pipeline or catch-up script. As pending rows are converted into success or failure, the training dataset will grow.
