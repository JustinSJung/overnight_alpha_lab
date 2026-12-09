# Baseline Model Report

## Dataset Summary

- Total rows: 1657
- Trainable rows: 1657

## Status

Baseline model trained successfully.

## Features

- Numeric features: ['event_score', 'news_count', 'positive_keyword_count', 'negative_keyword_count', 'news_sentiment_score', 'news_attention_score']
- Categorical features: ['event_type', 'prediction_direction', 'initial_confidence']

## Accuracy

0.9357

## Classification Report

```text
              precision    recall  f1-score   support

           0       0.74      0.91      0.81        77
           1       0.98      0.94      0.96       421

    accuracy                           0.94       498
   macro avg       0.86      0.92      0.89       498
weighted avg       0.94      0.94      0.94       498

```