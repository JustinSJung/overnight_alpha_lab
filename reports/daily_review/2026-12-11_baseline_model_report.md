# Baseline Model Report

## Dataset Summary

- Total rows: 2433
- Trainable rows: 2433

## Status

Baseline model trained successfully.

## Features

- Numeric features: ['event_score', 'news_count', 'positive_keyword_count', 'negative_keyword_count', 'news_sentiment_score', 'news_attention_score']
- Categorical features: ['event_type', 'prediction_direction', 'initial_confidence']

## Accuracy

0.9438

## Classification Report

```text
              precision    recall  f1-score   support

           0       0.71      0.41      0.52        54
           1       0.95      0.99      0.97       676

    accuracy                           0.94       730
   macro avg       0.83      0.70      0.74       730
weighted avg       0.94      0.94      0.94       730

```