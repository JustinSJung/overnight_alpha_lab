# Baseline Model Report

## Dataset Summary

- Total rows: 1306
- Trainable rows: 1306

## Status

Baseline model trained successfully.

## Features

- Numeric features: ['event_score', 'news_count', 'positive_keyword_count', 'negative_keyword_count', 'news_sentiment_score', 'news_attention_score']
- Categorical features: ['event_type', 'prediction_direction', 'initial_confidence']

## Accuracy

0.852

## Classification Report

```text
              precision    recall  f1-score   support

           0       0.96      0.77      0.85       219
           1       0.76      0.96      0.85       173

    accuracy                           0.85       392
   macro avg       0.86      0.86      0.85       392
weighted avg       0.87      0.85      0.85       392

```