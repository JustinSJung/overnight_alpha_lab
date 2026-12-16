# Baseline Model Report

## Dataset Summary

- Total rows: 352
- Trainable rows: 352

## Status

Baseline model trained successfully.

## Features

- Numeric features: ['event_score', 'news_count', 'positive_keyword_count', 'negative_keyword_count', 'news_sentiment_score', 'news_attention_score']
- Categorical features: ['event_type', 'prediction_direction', 'initial_confidence']

## Accuracy

0.7264

## Classification Report

```text
              precision    recall  f1-score   support

           0       0.79      0.88      0.83        81
           1       0.38      0.24      0.29        25

    accuracy                           0.73       106
   macro avg       0.58      0.56      0.56       106
weighted avg       0.69      0.73      0.70       106

```