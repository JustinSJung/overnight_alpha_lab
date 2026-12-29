# Baseline Model Report

## Dataset Summary

- Total rows: 1695
- Trainable rows: 1695

## Status

Baseline model trained successfully.

## Features

- Numeric features: ['event_score', 'news_count', 'positive_keyword_count', 'negative_keyword_count', 'news_sentiment_score', 'news_attention_score']
- Categorical features: ['event_type', 'prediction_direction', 'initial_confidence']

## Accuracy

0.9646

## Classification Report

```text
              precision    recall  f1-score   support

           0       0.95      0.94      0.95       171
           1       0.97      0.98      0.97       338

    accuracy                           0.96       509
   macro avg       0.96      0.96      0.96       509
weighted avg       0.96      0.96      0.96       509

```