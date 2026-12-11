# Event-Type Performance Report - 2026-12-11

Generated at: 2026-12-11 12:19:30

## Purpose

This report summarizes prediction performance by disclosure event type. It helps identify which event types have historically produced stronger or weaker prediction results.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Overall Summary

- Total error-note rows: **16126**
- Evaluated rows: **13512**
- Success rows: **6406**
- Failure rows: **7106**
- Pending rows: **2614**
- Overall success rate: **47.41%**

## Best Event Types So Far

- `convertible_bond`: success rate 57.13% from 1649 evaluated cases.
- `paid_in_capital_increase`: success rate 55.21% from 3170 evaluated cases.
- `bonus_issue`: success rate 54.37% from 160 evaluated cases.

## Weak Event Types So Far

- `earnings_guidance`: success rate 27.45% from 102 evaluated cases.
- `spin_off`: success rate 35.29% from 153 evaluated cases.
- `bond_with_warrant`: success rate 38.64% from 176 evaluated cases.

## Event-Type Performance Table

| Event Type | Total | Evaluated | Success | Failure | Pending | Success Rate | Avg Next Open | Avg Next Close | Bias |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| major_shareholder_change | 3988 | 3295 | 1316 | 1979 | 693 | 39.94% | -11.95% | -0.42% | conservative |
| paid_in_capital_increase | 3752 | 3170 | 1750 | 1420 | 582 | 55.21% | -7.28% | -0.22% | positive |
| supply_contract | 2539 | 2144 | 857 | 1287 | 395 | 39.97% | -1.98% | -0.52% | conservative |
| convertible_bond | 2022 | 1649 | 942 | 707 | 373 | 57.13% | -7.87% | 0.36% | positive |
| merger | 1241 | 1080 | 518 | 562 | 161 | 47.96% | -2.30% | 3.97% | conservative |
| lawsuit | 860 | 717 | 380 | 337 | 143 | 53.00% | -16.77% | -0.24% | positive |
| investment_decision | 803 | 676 | 325 | 351 | 127 | 48.08% | -4.44% | 0.01% | conservative |
| disclosure_violation | 264 | 190 | 81 | 109 | 74 | 42.63% | -23.69% | -0.90% | conservative |
| bond_with_warrant | 188 | 176 | 68 | 108 | 12 | 38.64% | -3.74% | 0.09% | conservative |
| bonus_issue | 167 | 160 | 87 | 73 | 7 | 54.37% | 2.21% | 0.81% | positive |
| spin_off | 189 | 153 | 54 | 99 | 36 | 35.29% | -17.48% | 0.69% | conservative |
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
