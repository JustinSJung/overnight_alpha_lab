# Baseline Model Report

## Dataset Summary

- Total rows: 1858
- Trainable rows: 1858

## Status

Baseline model trained successfully.

## Features

- Numeric features: ['event_score', 'news_count', 'positive_keyword_count', 'negative_keyword_count', 'news_sentiment_score', 'news_attention_score']
- Categorical features: ['event_type', 'prediction_direction', 'initial_confidence']

## Accuracy

0.9158

## Classification Report

```text
              precision    recall  f1-score   support

           0       0.72      0.50      0.59        68
           1       0.93      0.97      0.95       490

    accuracy                           0.92       558
   macro avg       0.83      0.74      0.77       558
weighted avg       0.91      0.92      0.91       558

```