# Event-Type Performance Report - 2026-12-17

Generated at: 2026-12-17 04:17:54

## Purpose

This report summarizes prediction performance by disclosure event type. It helps identify which event types have historically produced stronger or weaker prediction results.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Overall Summary

- Total error-note rows: **17257**
- Evaluated rows: **14468**
- Success rows: **6897**
- Failure rows: **7571**
- Pending rows: **2789**
- Overall success rate: **47.67%**

## Best Event Types So Far

- `convertible_bond`: success rate 57.33% from 1807 evaluated cases.
- `paid_in_capital_increase`: success rate 54.59% from 3389 evaluated cases.
- `lawsuit`: success rate 52.79% from 735 evaluated cases.

## Weak Event Types So Far

- `earnings_guidance`: success rate 27.45% from 102 evaluated cases.
- `spin_off`: success rate 36.25% from 160 evaluated cases.
- `bond_with_warrant`: success rate 38.42% from 177 evaluated cases.

## Event-Type Performance Table

| Event Type | Total | Evaluated | Success | Failure | Pending | Success Rate | Avg Next Open | Avg Next Close | Bias |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| major_shareholder_change | 4325 | 3585 | 1510 | 2075 | 740 | 42.12% | -11.13% | -0.23% | conservative |
| paid_in_capital_increase | 3995 | 3389 | 1850 | 1539 | 606 | 54.59% | -7.01% | -0.08% | positive |
| supply_contract | 2754 | 2300 | 917 | 1383 | 454 | 39.87% | -2.03% | -0.49% | conservative |
| convertible_bond | 2196 | 1807 | 1036 | 771 | 389 | 57.33% | -7.59% | 0.33% | positive |
| merger | 1302 | 1118 | 525 | 593 | 184 | 46.96% | -2.26% | 3.80% | conservative |
| lawsuit | 879 | 735 | 388 | 347 | 144 | 52.79% | -16.61% | -0.19% | positive |
| investment_decision | 838 | 707 | 347 | 360 | 131 | 49.08% | -4.38% | -0.02% | conservative |
| disclosure_violation | 269 | 195 | 82 | 113 | 74 | 42.05% | -24.10% | -0.77% | conservative |
| bonus_issue | 200 | 193 | 88 | 105 | 7 | 45.60% | 1.76% | 0.33% | conservative |
| bond_with_warrant | 190 | 177 | 68 | 109 | 13 | 38.42% | -3.72% | 0.09% | conservative |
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
