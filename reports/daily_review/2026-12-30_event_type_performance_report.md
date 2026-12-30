# Event-Type Performance Report - 2026-12-30

Generated at: 2026-12-30 06:01:20

## Purpose

This report summarizes prediction performance by disclosure event type. It helps identify which event types have historically produced stronger or weaker prediction results.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Overall Summary

- Total error-note rows: **19524**
- Evaluated rows: **16421**
- Success rows: **7824**
- Failure rows: **8597**
- Pending rows: **3103**
- Overall success rate: **47.65%**

## Best Event Types So Far

- `convertible_bond`: success rate 56.89% from 2097 evaluated cases.
- `paid_in_capital_increase`: success rate 54.77% from 3668 evaluated cases.
- `lawsuit`: success rate 53.26% from 768 evaluated cases.

## Weak Event Types So Far

- `earnings_guidance`: success rate 27.52% from 109 evaluated cases.
- `spin_off`: success rate 37.57% from 173 evaluated cases.
- `supply_contract`: success rate 39.47% from 2772 evaluated cases.

## Event-Type Performance Table

| Event Type | Total | Evaluated | Success | Failure | Pending | Success Rate | Avg Next Open | Avg Next Close | Bias |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| major_shareholder_change | 4944 | 4147 | 1759 | 2388 | 797 | 42.42% | -10.09% | -0.52% | conservative |
| paid_in_capital_increase | 4288 | 3668 | 2009 | 1659 | 620 | 54.77% | -7.38% | -0.24% | positive |
| supply_contract | 3359 | 2772 | 1094 | 1678 | 587 | 39.47% | -2.24% | -0.40% | conservative |
| convertible_bond | 2518 | 2097 | 1193 | 904 | 421 | 56.89% | -10.38% | 0.06% | positive |
| merger | 1464 | 1270 | 599 | 671 | 194 | 47.17% | -2.40% | 3.60% | conservative |
| investment_decision | 976 | 808 | 391 | 417 | 168 | 48.39% | -4.17% | 0.07% | conservative |
| lawsuit | 928 | 768 | 409 | 359 | 160 | 53.26% | -16.29% | -0.37% | positive |
| disclosure_violation | 279 | 205 | 86 | 119 | 74 | 41.95% | -23.90% | -0.78% | conservative |
| bonus_issue | 210 | 203 | 97 | 106 | 7 | 47.78% | 1.94% | 0.38% | conservative |
| bond_with_warrant | 220 | 201 | 92 | 109 | 19 | 45.77% | -3.53% | -0.55% | conservative |
| spin_off | 216 | 173 | 65 | 108 | 43 | 37.57% | -17.78% | 0.77% | conservative |
| earnings_guidance | 122 | 109 | 30 | 79 | 13 | 27.52% | 0.19% | -1.39% | conservative |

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
