# Event-Type Performance Report - 2026-12-03

Generated at: 2026-12-03 22:22:25

## Purpose

This report summarizes prediction performance by disclosure event type. It helps identify which event types have historically produced stronger or weaker prediction results.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Overall Summary

- Total error-note rows: **14800**
- Evaluated rows: **12187**
- Success rows: **5718**
- Failure rows: **6469**
- Pending rows: **2613**
- Overall success rate: **46.92%**

## Best Event Types So Far

- `convertible_bond`: success rate 56.17% from 1515 evaluated cases.
- `paid_in_capital_increase`: success rate 54.27% from 2836 evaluated cases.
- `merger`: success rate 51.41% from 924 evaluated cases.

## Weak Event Types So Far

- `earnings_guidance`: success rate 29.17% from 96 evaluated cases.
- `bond_with_warrant`: success rate 36.84% from 171 evaluated cases.
- `spin_off`: success rate 39.02% from 123 evaluated cases.

## Event-Type Performance Table

| Event Type | Total | Evaluated | Success | Failure | Pending | Success Rate | Avg Next Open | Avg Next Close | Bias |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| major_shareholder_change | 3749 | 3056 | 1195 | 1861 | 693 | 39.10% | -12.60% | -0.59% | conservative |
| paid_in_capital_increase | 3417 | 2836 | 1539 | 1297 | 581 | 54.27% | -7.42% | -0.20% | positive |
| supply_contract | 2323 | 1928 | 772 | 1156 | 395 | 40.04% | -2.06% | -0.45% | conservative |
| convertible_bond | 1888 | 1515 | 851 | 664 | 373 | 56.17% | -7.99% | 0.43% | positive |
| merger | 1085 | 924 | 475 | 449 | 161 | 51.41% | -2.34% | 4.73% | positive |
| lawsuit | 772 | 629 | 310 | 319 | 143 | 49.28% | -18.35% | -0.15% | conservative |
| investment_decision | 731 | 604 | 299 | 305 | 127 | 49.50% | -4.76% | 0.18% | conservative |
| bond_with_warrant | 183 | 171 | 63 | 108 | 12 | 36.84% | -3.76% | 0.21% | conservative |
| disclosure_violation | 238 | 164 | 70 | 94 | 74 | 42.68% | -20.75% | -0.79% | conservative |
| bonus_issue | 148 | 141 | 68 | 73 | 7 | 48.23% | 2.43% | 0.24% | conservative |
| spin_off | 159 | 123 | 48 | 75 | 36 | 39.02% | -20.11% | 0.81% | conservative |
| earnings_guidance | 107 | 96 | 28 | 68 | 11 | 29.17% | 0.03% | -1.54% | conservative |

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
