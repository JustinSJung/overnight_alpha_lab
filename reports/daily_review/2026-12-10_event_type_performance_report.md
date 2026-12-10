# Event-Type Performance Report - 2026-12-10

Generated at: 2026-12-10 11:00:11

## Purpose

This report summarizes prediction performance by disclosure event type. It helps identify which event types have historically produced stronger or weaker prediction results.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Overall Summary

- Total error-note rows: **15847**
- Evaluated rows: **13233**
- Success rows: **6226**
- Failure rows: **7007**
- Pending rows: **2614**
- Overall success rate: **47.05%**

## Best Event Types So Far

- `convertible_bond`: success rate 57.06% from 1628 evaluated cases.
- `bonus_issue`: success rate 54.37% from 160 evaluated cases.
- `paid_in_capital_increase`: success rate 54.17% from 3066 evaluated cases.

## Weak Event Types So Far

- `earnings_guidance`: success rate 27.45% from 102 evaluated cases.
- `spin_off`: success rate 34.87% from 152 evaluated cases.
- `bond_with_warrant`: success rate 37.21% from 172 evaluated cases.

## Event-Type Performance Table

| Event Type | Total | Evaluated | Success | Failure | Pending | Success Rate | Avg Next Open | Avg Next Close | Bias |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| major_shareholder_change | 3949 | 3256 | 1297 | 1959 | 693 | 39.83% | -12.04% | -0.43% | conservative |
| paid_in_capital_increase | 3648 | 3066 | 1661 | 1405 | 582 | 54.17% | -7.31% | -0.06% | positive |
| supply_contract | 2495 | 2100 | 850 | 1250 | 395 | 40.48% | -1.98% | -0.44% | conservative |
| convertible_bond | 2001 | 1628 | 929 | 699 | 373 | 57.06% | -7.83% | 0.37% | positive |
| merger | 1206 | 1045 | 491 | 554 | 161 | 46.99% | -2.34% | 4.19% | conservative |
| lawsuit | 854 | 711 | 376 | 335 | 143 | 52.88% | -16.91% | -0.23% | positive |
| investment_decision | 782 | 655 | 309 | 346 | 127 | 47.18% | -4.35% | 0.16% | conservative |
| disclosure_violation | 260 | 186 | 81 | 105 | 74 | 43.55% | -22.58% | -0.93% | conservative |
| bond_with_warrant | 184 | 172 | 64 | 108 | 12 | 37.21% | -3.76% | 0.21% | conservative |
| bonus_issue | 167 | 160 | 87 | 73 | 7 | 54.37% | 2.21% | 0.81% | positive |
| spin_off | 188 | 152 | 53 | 99 | 36 | 34.87% | -17.59% | 0.79% | conservative |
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
