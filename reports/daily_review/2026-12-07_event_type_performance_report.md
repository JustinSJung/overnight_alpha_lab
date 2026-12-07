# Event-Type Performance Report - 2026-12-07

Generated at: 2026-12-07 05:17:14

## Purpose

This report summarizes prediction performance by disclosure event type. It helps identify which event types have historically produced stronger or weaker prediction results.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Overall Summary

- Total error-note rows: **15160**
- Evaluated rows: **12547**
- Success rows: **5852**
- Failure rows: **6695**
- Pending rows: **2613**
- Overall success rate: **46.64%**

## Best Event Types So Far

- `convertible_bond`: success rate 56.34% from 1546 evaluated cases.
- `paid_in_capital_increase`: success rate 54.02% from 2912 evaluated cases.
- `bonus_issue`: success rate 49.66% from 145 evaluated cases.

## Weak Event Types So Far

- `earnings_guidance`: success rate 27.45% from 102 evaluated cases.
- `bond_with_warrant`: success rate 36.84% from 171 evaluated cases.
- `spin_off`: success rate 39.20% from 125 evaluated cases.

## Event-Type Performance Table

| Event Type | Total | Evaluated | Success | Failure | Pending | Success Rate | Avg Next Open | Avg Next Close | Bias |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| major_shareholder_change | 3820 | 3127 | 1229 | 1898 | 693 | 39.30% | -12.47% | -0.59% | conservative |
| paid_in_capital_increase | 3493 | 2912 | 1573 | 1339 | 581 | 54.02% | -7.32% | -0.09% | positive |
| supply_contract | 2403 | 2008 | 796 | 1212 | 395 | 39.64% | -1.95% | -0.50% | conservative |
| convertible_bond | 1919 | 1546 | 871 | 675 | 373 | 56.34% | -7.82% | 0.43% | positive |
| merger | 1135 | 974 | 476 | 498 | 161 | 48.87% | -2.21% | 4.51% | conservative |
| lawsuit | 788 | 645 | 314 | 331 | 143 | 48.68% | -18.51% | -0.16% | conservative |
| investment_decision | 744 | 617 | 303 | 314 | 127 | 49.11% | -4.63% | 0.19% | conservative |
| disclosure_violation | 249 | 175 | 78 | 97 | 74 | 44.57% | -20.60% | -0.94% | conservative |
| bond_with_warrant | 183 | 171 | 63 | 108 | 12 | 36.84% | -3.76% | 0.21% | conservative |
| bonus_issue | 152 | 145 | 72 | 73 | 7 | 49.66% | 2.43% | 0.29% | conservative |
| spin_off | 161 | 125 | 49 | 76 | 36 | 39.20% | -20.59% | 0.77% | conservative |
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
