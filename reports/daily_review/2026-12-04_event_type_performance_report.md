# Event-Type Performance Report - 2026-12-04

Generated at: 2026-12-04 11:58:46

## Purpose

This report summarizes prediction performance by disclosure event type. It helps identify which event types have historically produced stronger or weaker prediction results.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Overall Summary

- Total error-note rows: **15015**
- Evaluated rows: **12402**
- Success rows: **5801**
- Failure rows: **6601**
- Pending rows: **2613**
- Overall success rate: **46.77%**

## Best Event Types So Far

- `convertible_bond`: success rate 56.74% from 1535 evaluated cases.
- `paid_in_capital_increase`: success rate 54.40% from 2884 evaluated cases.
- `investment_decision`: success rate 49.75% from 607 evaluated cases.

## Weak Event Types So Far

- `earnings_guidance`: success rate 27.45% from 102 evaluated cases.
- `bond_with_warrant`: success rate 36.84% from 171 evaluated cases.
- `spin_off`: success rate 39.02% from 123 evaluated cases.

## Event-Type Performance Table

| Event Type | Total | Evaluated | Success | Failure | Pending | Success Rate | Avg Next Open | Avg Next Close | Bias |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| major_shareholder_change | 3785 | 3092 | 1212 | 1880 | 693 | 39.20% | -12.46% | -0.62% | conservative |
| paid_in_capital_increase | 3465 | 2884 | 1569 | 1315 | 581 | 54.40% | -7.30% | -0.12% | positive |
| supply_contract | 2362 | 1967 | 773 | 1194 | 395 | 39.30% | -2.00% | -0.52% | conservative |
| convertible_bond | 1908 | 1535 | 871 | 664 | 373 | 56.74% | -7.87% | 0.33% | positive |
| merger | 1133 | 972 | 476 | 496 | 161 | 48.97% | -2.21% | 4.52% | conservative |
| lawsuit | 779 | 636 | 313 | 323 | 143 | 49.21% | -18.62% | -0.17% | conservative |
| investment_decision | 734 | 607 | 302 | 305 | 127 | 49.75% | -4.74% | 0.17% | conservative |
| bond_with_warrant | 183 | 171 | 63 | 108 | 12 | 36.84% | -3.76% | 0.21% | conservative |
| disclosure_violation | 242 | 168 | 74 | 94 | 74 | 44.05% | -20.22% | -0.82% | conservative |
| bonus_issue | 152 | 145 | 72 | 73 | 7 | 49.66% | 2.43% | 0.29% | conservative |
| spin_off | 159 | 123 | 48 | 75 | 36 | 39.02% | -20.11% | 0.81% | conservative |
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
