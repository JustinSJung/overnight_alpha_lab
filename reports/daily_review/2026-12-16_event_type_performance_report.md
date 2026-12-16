# Event-Type Performance Report - 2026-12-16

Generated at: 2026-12-16 10:33:46

## Purpose

This report summarizes prediction performance by disclosure event type. It helps identify which event types have historically produced stronger or weaker prediction results.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Overall Summary

- Total error-note rows: **16953**
- Evaluated rows: **14164**
- Success rows: **6760**
- Failure rows: **7404**
- Pending rows: **2789**
- Overall success rate: **47.73%**

## Best Event Types So Far

- `convertible_bond`: success rate 57.44% from 1795 evaluated cases.
- `bonus_issue`: success rate 54.66% from 161 evaluated cases.
- `paid_in_capital_increase`: success rate 54.20% from 3301 evaluated cases.

## Weak Event Types So Far

- `earnings_guidance`: success rate 27.45% from 102 evaluated cases.
- `spin_off`: success rate 36.25% from 160 evaluated cases.
- `bond_with_warrant`: success rate 38.42% from 177 evaluated cases.

## Event-Type Performance Table

| Event Type | Total | Evaluated | Success | Failure | Pending | Success Rate | Avg Next Open | Avg Next Close | Bias |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| major_shareholder_change | 4234 | 3494 | 1461 | 2033 | 740 | 41.81% | -11.32% | -0.20% | conservative |
| paid_in_capital_increase | 3907 | 3301 | 1789 | 1512 | 606 | 54.20% | -7.25% | -0.06% | positive |
| supply_contract | 2692 | 2238 | 903 | 1335 | 454 | 40.35% | -2.01% | -0.47% | conservative |
| convertible_bond | 2184 | 1795 | 1031 | 764 | 389 | 57.44% | -7.59% | 0.32% | positive |
| merger | 1294 | 1110 | 522 | 588 | 184 | 47.03% | -2.27% | 3.84% | conservative |
| lawsuit | 873 | 729 | 384 | 345 | 144 | 52.67% | -16.75% | -0.21% | positive |
| investment_decision | 836 | 705 | 347 | 358 | 131 | 49.22% | -4.39% | -0.02% | conservative |
| disclosure_violation | 266 | 192 | 81 | 111 | 74 | 42.19% | -24.48% | -0.89% | conservative |
| bond_with_warrant | 190 | 177 | 68 | 109 | 13 | 38.42% | -3.72% | 0.09% | conservative |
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
