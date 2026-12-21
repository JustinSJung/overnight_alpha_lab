# Automation Status Report - 2026-12-21

Generated at: 2026-12-21 03:25:39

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
| Raw DART disclosures | 697 |
| Parsed DART disclosures | 697 |
| Selected key events | 129 |
| Scored key events | 129 |
| News feature rows | 129 |
| Error note rows | 429 |
| ML dataset rows | 207 |

## Prediction Result Summary

| Result | Rows |
|---|---:|
| Pending | 0 |
| Success | 0 |
| Failure | 0 |
| Trainable rows | 0 |

## Latest Files

- raw_dart: `data/raw/dart_disclosures_20261218.csv`
- parsed_dart: `data/processed/parsed_dart_disclosures_20261218.csv`
- selected_events: `data/processed/selected_key_events_20261218.csv`
- scored_events: `data/processed/scored_key_events_20261221.csv`
- news_features: `data/processed/event_news_features_20261221.csv`
- ml_dataset: `data/processed/ml_dataset_20261221.csv`
- error_notes: `data/predictions/error_notes_20261221.csv`
- daily_prediction_report: `reports/daily_prediction/2026-12-21_volume_market_adjusted_daily_candidates.md`
- baseline_model_report: `reports/daily_review/2026-12-21_baseline_model_report.md`

## Interpretation

The ML dataset exists, but there are no trainable rows yet. Most events are still pending because next trading day price data may not be available.

## Next Step

Continue running the scheduled pipeline or catch-up script. As pending rows are converted into success or failure, the training dataset will grow.
