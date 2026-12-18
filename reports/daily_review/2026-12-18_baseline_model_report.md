# Baseline Model Report

## Dataset Summary

- Total rows: 862
- Trainable rows: 862

## Status

Baseline model trained successfully.

## Features

- Numeric features: ['event_score', 'news_count', 'positive_keyword_count', 'negative_keyword_count', 'news_sentiment_score', 'news_attention_score']
- Categorical features: ['event_type', 'prediction_direction', 'initial_confidence']

## Accuracy

0.9382

## Classification Report

```text
              precision    recall  f1-score   support

           0       0.97      0.93      0.95       149
           1       0.91      0.95      0.93       110

    accuracy                           0.94       259
   macro avg       0.94      0.94      0.94       259
weighted avg       0.94      0.94      0.94       259

```