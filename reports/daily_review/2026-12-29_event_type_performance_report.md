# Event-Type Performance Report - 2026-12-29

Generated at: 2026-12-29 06:54:04

## Purpose

This report summarizes prediction performance by disclosure event type. It helps identify which event types have historically produced stronger or weaker prediction results.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Overall Summary

- Total error-note rows: **19194**
- Evaluated rows: **16092**
- Success rows: **7654**
- Failure rows: **8438**
- Pending rows: **3102**
- Overall success rate: **47.56%**

## Best Event Types So Far

- `convertible_bond`: success rate 57.62% from 2060 evaluated cases.
- `paid_in_capital_increase`: success rate 54.75% from 3629 evaluated cases.
- `lawsuit`: success rate 53.26% from 766 evaluated cases.

## Weak Event Types So Far

- `earnings_guidance`: success rate 28.04% from 107 evaluated cases.
- `spin_off`: success rate 37.57% from 173 evaluated cases.
- `supply_contract`: success rate 39.28% from 2691 evaluated cases.

## Event-Type Performance Table

| Event Type | Total | Evaluated | Success | Failure | Pending | Success Rate | Avg Next Open | Avg Next Close | Bias |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| major_shareholder_change | 4860 | 4063 | 1707 | 2356 | 797 | 42.01% | -10.30% | -0.49% | conservative |
| paid_in_capital_increase | 4249 | 3629 | 1987 | 1642 | 620 | 54.75% | -7.20% | -0.22% | positive |
| supply_contract | 3278 | 2691 | 1057 | 1634 | 587 | 39.28% | -2.20% | -0.43% | conservative |
| convertible_bond | 2481 | 2060 | 1187 | 873 | 421 | 57.62% | -9.75% | 0.05% | positive |
| merger | 1417 | 1223 | 565 | 658 | 194 | 46.20% | -2.54% | 3.67% | conservative |
| investment_decision | 943 | 775 | 375 | 400 | 168 | 48.39% | -4.25% | 0.02% | conservative |
| lawsuit | 925 | 766 | 408 | 358 | 159 | 53.26% | -16.33% | -0.37% | positive |
| disclosure_violation | 277 | 203 | 85 | 118 | 74 | 41.87% | -24.14% | -0.77% | conservative |
| bond_with_warrant | 220 | 201 | 92 | 109 | 19 | 45.77% | -3.53% | -0.55% | conservative |
| bonus_issue | 208 | 201 | 96 | 105 | 7 | 47.76% | 1.86% | 0.36% | conservative |
| spin_off | 216 | 173 | 65 | 108 | 43 | 37.57% | -17.78% | 0.77% | conservative |
| earnings_guidance | 120 | 107 | 30 | 77 | 13 | 28.04% | 0.18% | -1.29% | conservative |

## How to Read This Report

- Total: total error-note rows for the event type.
- Evaluated: rows with success or failure status.
- Pending: rows waiting for next trading day price data.
- Success Rate: success / evaluated rows.
- Avg Next Open: average next-day open return.
- Avg Next Close: average next-day close return.
- Bias: confidence adjustment direction based on historical error notes.

## Next Step

The next step is to use this report to improve event-type weights in the daily recommender.
