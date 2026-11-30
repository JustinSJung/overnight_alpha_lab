# Event-Type Performance Report - 2026-11-30

Generated at: 2026-11-30 05:06:40

## Purpose

This report summarizes prediction performance by disclosure event type. It helps identify which event types have historically produced stronger or weaker prediction results.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Overall Summary

- Total error-note rows: **13986**
- Evaluated rows: **11715**
- Success rows: **5567**
- Failure rows: **6148**
- Pending rows: **2271**
- Overall success rate: **47.52%**

## Best Event Types So Far

- `convertible_bond`: success rate 57.48% from 1463 evaluated cases.
- `paid_in_capital_increase`: success rate 55.20% from 2741 evaluated cases.
- `bonus_issue`: success rate 52.71% from 129 evaluated cases.

## Weak Event Types So Far

- `earnings_guidance`: success rate 29.17% from 96 evaluated cases.
- `supply_contract`: success rate 38.16% from 1811 evaluated cases.
- `spin_off`: success rate 39.02% from 123 evaluated cases.

## Event-Type Performance Table

| Event Type | Total | Evaluated | Success | Failure | Pending | Success Rate | Avg Next Open | Avg Next Close | Bias |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| major_shareholder_change | 3570 | 2936 | 1176 | 1760 | 634 | 40.05% | -13.12% | -0.64% | conservative |
| paid_in_capital_increase | 3262 | 2741 | 1513 | 1228 | 521 | 55.20% | -7.53% | -0.14% | positive |
| supply_contract | 2137 | 1811 | 691 | 1120 | 326 | 38.16% | -2.21% | -0.53% | conservative |
| convertible_bond | 1796 | 1463 | 841 | 622 | 333 | 57.48% | -7.66% | 0.40% | positive |
| merger | 1017 | 921 | 475 | 446 | 96 | 51.57% | -2.36% | 4.74% | positive |
| lawsuit | 727 | 606 | 309 | 297 | 121 | 50.99% | -15.58% | -0.15% | positive |
| investment_decision | 680 | 565 | 285 | 280 | 115 | 50.44% | -5.17% | 0.21% | positive |
| disclosure_violation | 234 | 164 | 70 | 94 | 70 | 42.68% | -20.75% | -0.79% | conservative |
| bond_with_warrant | 172 | 160 | 63 | 97 | 12 | 39.38% | -3.96% | 0.14% | conservative |
| bonus_issue | 132 | 129 | 68 | 61 | 3 | 52.71% | 2.63% | 0.58% | positive |
| spin_off | 159 | 123 | 48 | 75 | 36 | 39.02% | -20.11% | 0.81% | conservative |
| earnings_guidance | 100 | 96 | 28 | 68 | 4 | 29.17% | 0.03% | -1.54% | conservative |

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
