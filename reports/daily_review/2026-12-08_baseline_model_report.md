# Baseline Model Report

## Dataset Summary

- Total rows: 469
- Trainable rows: 469

## Status

Baseline model trained successfully.

## Features

- Numeric features: ['event_score', 'news_count', 'positive_keyword_count', 'negative_keyword_count', 'news_sentiment_score', 'news_attention_score']
- Categorical features: ['event_type', 'prediction_direction', 'initial_confidence']

## Accuracy

0.8156

## Classification Report

```text
              precision    recall  f1-score   support

           0       0.81      0.95      0.88        97
           1       0.82      0.52      0.64        44

    accuracy                           0.82       141
   macro avg       0.82      0.74      0.76       141
weighted avg       0.82      0.82      0.80       141

```