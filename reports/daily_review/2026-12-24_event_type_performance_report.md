# Event-Type Performance Report - 2026-12-24

Generated at: 2026-12-24 05:14:38

## Purpose

This report summarizes prediction performance by disclosure event type. It helps identify which event types have historically produced stronger or weaker prediction results.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Overall Summary

- Total error-note rows: **18576**
- Evaluated rows: **15785**
- Success rows: **7499**
- Failure rows: **8286**
- Pending rows: **2791**
- Overall success rate: **47.51%**

## Best Event Types So Far

- `convertible_bond`: success rate 59.20% from 1973 evaluated cases.
- `paid_in_capital_increase`: success rate 54.45% from 3598 evaluated cases.
- `lawsuit`: success rate 52.60% from 751 evaluated cases.

## Weak Event Types So Far

- `earnings_guidance`: success rate 27.18% from 103 evaluated cases.
- `spin_off`: success rate 37.57% from 173 evaluated cases.
- `supply_contract`: success rate 38.62% from 2623 evaluated cases.

## Event-Type Performance Table

| Event Type | Total | Evaluated | Success | Failure | Pending | Success Rate | Avg Next Open | Avg Next Close | Bias |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| major_shareholder_change | 4754 | 4014 | 1703 | 2311 | 740 | 42.43% | -10.05% | -0.50% | conservative |
| paid_in_capital_increase | 4204 | 3598 | 1959 | 1639 | 606 | 54.45% | -7.28% | -0.18% | positive |
| supply_contract | 3077 | 2623 | 1013 | 1610 | 454 | 38.62% | -2.23% | -0.48% | conservative |
| convertible_bond | 2362 | 1973 | 1168 | 805 | 389 | 59.20% | -7.34% | 0.10% | positive |
| merger | 1371 | 1186 | 534 | 652 | 185 | 45.03% | -2.19% | 3.63% | conservative |
| investment_decision | 898 | 767 | 369 | 398 | 131 | 48.11% | -4.30% | -0.02% | conservative |
| lawsuit | 895 | 751 | 395 | 356 | 144 | 52.60% | -16.53% | -0.20% | positive |
| disclosure_violation | 277 | 203 | 85 | 118 | 74 | 41.87% | -24.14% | -0.77% | conservative |
| bond_with_warrant | 214 | 201 | 92 | 109 | 13 | 45.77% | -3.53% | -0.55% | conservative |
| bonus_issue | 200 | 193 | 88 | 105 | 7 | 45.60% | 1.76% | 0.33% | conservative |
| spin_off | 210 | 173 | 65 | 108 | 37 | 37.57% | -17.78% | 0.77% | conservative |
| earnings_guidance | 114 | 103 | 28 | 75 | 11 | 27.18% | 0.12% | -1.51% | conservative |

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
