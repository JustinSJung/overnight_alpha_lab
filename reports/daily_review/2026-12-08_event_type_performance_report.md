# Event-Type Performance Report - 2026-12-08

Generated at: 2026-12-08 08:27:38

## Purpose

This report summarizes prediction performance by disclosure event type. It helps identify which event types have historically produced stronger or weaker prediction results.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Overall Summary

- Total error-note rows: **15341**
- Evaluated rows: **12728**
- Success rows: **5937**
- Failure rows: **6791**
- Pending rows: **2613**
- Overall success rate: **46.65%**

## Best Event Types So Far

- `convertible_bond`: success rate 56.23% from 1558 evaluated cases.
- `paid_in_capital_increase`: success rate 53.85% from 2949 evaluated cases.
- `bonus_issue`: success rate 50.34% from 147 evaluated cases.

## Weak Event Types So Far

- `earnings_guidance`: success rate 27.45% from 102 evaluated cases.
- `bond_with_warrant`: success rate 37.21% from 172 evaluated cases.
- `major_shareholder_change`: success rate 39.41% from 3179 evaluated cases.

## Event-Type Performance Table

| Event Type | Total | Evaluated | Success | Failure | Pending | Success Rate | Avg Next Open | Avg Next Close | Bias |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| major_shareholder_change | 3872 | 3179 | 1253 | 1926 | 693 | 39.41% | -12.33% | -0.55% | conservative |
| paid_in_capital_increase | 3530 | 2949 | 1588 | 1361 | 581 | 53.85% | -7.30% | -0.08% | positive |
| supply_contract | 2433 | 2038 | 820 | 1218 | 395 | 40.24% | -2.00% | -0.48% | conservative |
| convertible_bond | 1931 | 1558 | 876 | 682 | 373 | 56.23% | -7.78% | 0.42% | positive |
| merger | 1155 | 994 | 481 | 513 | 161 | 48.39% | -2.24% | 4.43% | conservative |
| lawsuit | 793 | 650 | 315 | 335 | 143 | 48.46% | -18.40% | -0.16% | conservative |
| investment_decision | 759 | 632 | 307 | 325 | 127 | 48.58% | -4.56% | 0.22% | conservative |
| disclosure_violation | 249 | 175 | 78 | 97 | 74 | 44.57% | -20.60% | -0.94% | conservative |
| bond_with_warrant | 184 | 172 | 64 | 108 | 12 | 37.21% | -3.76% | 0.21% | conservative |
| bonus_issue | 154 | 147 | 74 | 73 | 7 | 50.34% | 2.40% | 0.36% | positive |
| spin_off | 168 | 132 | 53 | 79 | 36 | 40.15% | -20.26% | 0.86% | conservative |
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
