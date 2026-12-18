# Event-Type Performance Report - 2026-12-18

Generated at: 2026-12-18 03:40:17

## Purpose

This report summarizes prediction performance by disclosure event type. It helps identify which event types have historically produced stronger or weaker prediction results.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Overall Summary

- Total error-note rows: **17497**
- Evaluated rows: **14708**
- Success rows: **6982**
- Failure rows: **7726**
- Pending rows: **2789**
- Overall success rate: **47.47%**

## Best Event Types So Far

- `convertible_bond`: success rate 57.48% from 1818 evaluated cases.
- `paid_in_capital_increase`: success rate 54.64% from 3413 evaluated cases.
- `lawsuit`: success rate 52.50% from 739 evaluated cases.

## Weak Event Types So Far

- `earnings_guidance`: success rate 27.45% from 102 evaluated cases.
- `spin_off`: success rate 36.25% from 160 evaluated cases.
- `supply_contract`: success rate 38.99% from 2385 evaluated cases.

## Event-Type Performance Table

| Event Type | Total | Evaluated | Success | Failure | Pending | Success Rate | Avg Next Open | Avg Next Close | Bias |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| major_shareholder_change | 4400 | 3660 | 1538 | 2122 | 740 | 42.02% | -10.90% | -0.27% | conservative |
| paid_in_capital_increase | 4019 | 3413 | 1865 | 1548 | 606 | 54.64% | -7.04% | -0.08% | positive |
| supply_contract | 2839 | 2385 | 930 | 1455 | 454 | 38.99% | -2.33% | -0.49% | conservative |
| convertible_bond | 2207 | 1818 | 1045 | 773 | 389 | 57.48% | -7.52% | 0.32% | positive |
| merger | 1308 | 1124 | 525 | 599 | 184 | 46.71% | -2.25% | 3.78% | conservative |
| lawsuit | 883 | 739 | 388 | 351 | 144 | 52.50% | -16.52% | -0.18% | positive |
| investment_decision | 860 | 729 | 356 | 373 | 131 | 48.83% | -4.53% | -0.00% | conservative |
| disclosure_violation | 273 | 199 | 84 | 115 | 74 | 42.21% | -24.62% | -0.75% | conservative |
| bonus_issue | 200 | 193 | 88 | 105 | 7 | 45.60% | 1.76% | 0.33% | conservative |
| bond_with_warrant | 199 | 186 | 77 | 109 | 13 | 41.40% | -3.51% | 0.02% | conservative |
| spin_off | 196 | 160 | 58 | 102 | 36 | 36.25% | -16.64% | 0.97% | conservative |
| earnings_guidance | 113 | 102 | 28 | 74 | 11 | 27.45% | 0.09% | -1.52% | conservative |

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
