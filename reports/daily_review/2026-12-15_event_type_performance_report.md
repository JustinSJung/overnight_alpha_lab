# Event-Type Performance Report - 2026-12-15

Generated at: 2026-12-15 16:40:25

## Purpose

This report summarizes prediction performance by disclosure event type. It helps identify which event types have historically produced stronger or weaker prediction results.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Overall Summary

- Total error-note rows: **16778**
- Evaluated rows: **13989**
- Success rows: **6692**
- Failure rows: **7297**
- Pending rows: **2789**
- Overall success rate: **47.84%**

## Best Event Types So Far

- `convertible_bond`: success rate 57.28% from 1779 evaluated cases.
- `bonus_issue`: success rate 54.66% from 161 evaluated cases.
- `paid_in_capital_increase`: success rate 54.38% from 3277 evaluated cases.

## Weak Event Types So Far

- `earnings_guidance`: success rate 27.45% from 102 evaluated cases.
- `spin_off`: success rate 36.25% from 160 evaluated cases.
- `bond_with_warrant`: success rate 38.64% from 176 evaluated cases.

## Event-Type Performance Table

| Event Type | Total | Evaluated | Success | Failure | Pending | Success Rate | Avg Next Open | Avg Next Close | Bias |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| major_shareholder_change | 4187 | 3447 | 1439 | 2008 | 740 | 41.75% | -11.41% | -0.18% | conservative |
| paid_in_capital_increase | 3883 | 3277 | 1782 | 1495 | 606 | 54.38% | -7.12% | -0.06% | positive |
| supply_contract | 2633 | 2179 | 882 | 1297 | 454 | 40.48% | -1.95% | -0.47% | conservative |
| convertible_bond | 2168 | 1779 | 1019 | 760 | 389 | 57.28% | -7.63% | 0.37% | positive |
| merger | 1271 | 1087 | 519 | 568 | 184 | 47.75% | -2.30% | 3.95% | conservative |
| lawsuit | 872 | 728 | 384 | 344 | 144 | 52.75% | -16.77% | -0.22% | positive |
| investment_decision | 832 | 701 | 344 | 357 | 131 | 49.07% | -4.41% | -0.02% | conservative |
| disclosure_violation | 266 | 192 | 81 | 111 | 74 | 42.19% | -24.48% | -0.89% | conservative |
| bond_with_warrant | 189 | 176 | 68 | 108 | 13 | 38.64% | -3.74% | 0.09% | conservative |
| bonus_issue | 168 | 161 | 88 | 73 | 7 | 54.66% | 2.21% | 0.82% | positive |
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
