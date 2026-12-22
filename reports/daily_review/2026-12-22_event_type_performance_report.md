# Event-Type Performance Report - 2026-12-22

Generated at: 2026-12-22 06:05:36

## Purpose

This report summarizes prediction performance by disclosure event type. It helps identify which event types have historically produced stronger or weaker prediction results.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Overall Summary

- Total error-note rows: **18224**
- Evaluated rows: **15434**
- Success rows: **7379**
- Failure rows: **8055**
- Pending rows: **2790**
- Overall success rate: **47.81%**

## Best Event Types So Far

- `convertible_bond`: success rate 58.90% from 1910 evaluated cases.
- `paid_in_capital_increase`: success rate 54.46% from 3542 evaluated cases.
- `lawsuit`: success rate 52.67% from 750 evaluated cases.

## Weak Event Types So Far

- `earnings_guidance`: success rate 27.18% from 103 evaluated cases.
- `spin_off`: success rate 37.43% from 171 evaluated cases.
- `supply_contract`: success rate 39.61% from 2527 evaluated cases.

## Event-Type Performance Table

| Event Type | Total | Evaluated | Success | Failure | Pending | Success Rate | Avg Next Open | Avg Next Close | Bias |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| major_shareholder_change | 4645 | 3905 | 1685 | 2220 | 740 | 43.15% | -10.22% | -0.52% | conservative |
| paid_in_capital_increase | 4148 | 3542 | 1929 | 1613 | 606 | 54.46% | -7.04% | -0.17% | positive |
| supply_contract | 2981 | 2527 | 1001 | 1526 | 454 | 39.61% | -2.27% | -0.46% | conservative |
| convertible_bond | 2299 | 1910 | 1125 | 785 | 389 | 58.90% | -7.27% | 0.10% | positive |
| merger | 1359 | 1174 | 527 | 647 | 185 | 44.89% | -2.15% | 3.61% | conservative |
| investment_decision | 887 | 756 | 361 | 395 | 131 | 47.75% | -4.37% | 0.01% | conservative |
| lawsuit | 894 | 750 | 395 | 355 | 144 | 52.67% | -16.55% | -0.21% | positive |
| disclosure_violation | 276 | 202 | 84 | 118 | 74 | 41.58% | -24.24% | -0.74% | conservative |
| bond_with_warrant | 214 | 201 | 92 | 109 | 13 | 45.77% | -3.53% | -0.55% | conservative |
| bonus_issue | 200 | 193 | 88 | 105 | 7 | 45.60% | 1.76% | 0.33% | conservative |
| spin_off | 207 | 171 | 64 | 107 | 36 | 37.43% | -17.98% | 0.83% | conservative |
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
