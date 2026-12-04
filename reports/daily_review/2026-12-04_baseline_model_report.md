# Baseline Model Report

## Dataset Summary

- Total rows: 1242
- Trainable rows: 1242

## Status

Baseline model trained successfully.

## Features

- Numeric features: ['event_score', 'news_count', 'positive_keyword_count', 'negative_keyword_count', 'news_sentiment_score', 'news_attention_score']
- Categorical features: ['event_type', 'prediction_direction', 'initial_confidence']

## Accuracy

0.9464

## Classification Report

```text
              precision    recall  f1-score   support

           0       0.99      0.94      0.97       302
           1       0.80      0.96      0.87        71

    accuracy                           0.95       373
   macro avg       0.89      0.95      0.92       373
weighted avg       0.95      0.95      0.95       373

```