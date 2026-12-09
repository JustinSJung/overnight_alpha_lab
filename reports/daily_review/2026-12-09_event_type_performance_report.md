# Event-Type Performance Report - 2026-12-09

Generated at: 2026-12-09 07:28:20

## Purpose

This report summarizes prediction performance by disclosure event type. It helps identify which event types have historically produced stronger or weaker prediction results.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Overall Summary

- Total error-note rows: **15696**
- Evaluated rows: **13083**
- Success rows: **6149**
- Failure rows: **6934**
- Pending rows: **2613**
- Overall success rate: **47.00%**

## Best Event Types So Far

- `convertible_bond`: success rate 57.29% from 1618 evaluated cases.
- `paid_in_capital_increase`: success rate 54.63% from 3033 evaluated cases.
- `bonus_issue`: success rate 54.09% from 159 evaluated cases.

## Weak Event Types So Far

- `earnings_guidance`: success rate 27.45% from 102 evaluated cases.
- `spin_off`: success rate 34.87% from 152 evaluated cases.
- `bond_with_warrant`: success rate 37.21% from 172 evaluated cases.

## Event-Type Performance Table

| Event Type | Total | Evaluated | Success | Failure | Pending | Success Rate | Avg Next Open | Avg Next Close | Bias |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| major_shareholder_change | 3894 | 3201 | 1257 | 1944 | 693 | 39.27% | -12.28% | -0.54% | conservative |
| paid_in_capital_increase | 3614 | 3033 | 1657 | 1376 | 581 | 54.63% | -7.38% | -0.10% | positive |
| supply_contract | 2454 | 2059 | 825 | 1234 | 395 | 40.07% | -2.03% | -0.48% | conservative |
| convertible_bond | 1991 | 1618 | 927 | 691 | 373 | 57.29% | -7.88% | 0.35% | positive |
| merger | 1203 | 1042 | 491 | 551 | 161 | 47.12% | -2.15% | 4.20% | conservative |
| lawsuit | 854 | 711 | 376 | 335 | 143 | 52.88% | -16.91% | -0.23% | positive |
| investment_decision | 779 | 652 | 307 | 345 | 127 | 47.09% | -4.38% | 0.17% | conservative |
| disclosure_violation | 256 | 182 | 78 | 104 | 74 | 42.86% | -23.11% | -0.88% | conservative |
| bond_with_warrant | 184 | 172 | 64 | 108 | 12 | 37.21% | -3.76% | 0.21% | conservative |
| bonus_issue | 166 | 159 | 86 | 73 | 7 | 54.09% | 2.20% | 0.77% | positive |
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
