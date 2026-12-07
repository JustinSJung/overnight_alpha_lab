# Baseline Model Report

## Dataset Summary

- Total rows: 435
- Trainable rows: 435

## Status

Baseline model trained successfully.

## Features

- Numeric features: ['event_score', 'news_count', 'positive_keyword_count', 'negative_keyword_count', 'news_sentiment_score', 'news_attention_score']
- Categorical features: ['event_type', 'prediction_direction', 'initial_confidence']

## Accuracy

0.9389

## Classification Report

```text
              precision    recall  f1-score   support

           0       0.97      0.97      0.97       116
           1       0.73      0.73      0.73        15

    accuracy                           0.94       131
   macro avg       0.85      0.85      0.85       131
weighted avg       0.94      0.94      0.94       131

```