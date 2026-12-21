# Event-Type Performance Report - 2026-12-21

Generated at: 2026-12-21 03:25:43

## Purpose

This report summarizes prediction performance by disclosure event type. It helps identify which event types have historically produced stronger or weaker prediction results.

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Overall Summary

- Total error-note rows: **17926**
- Evaluated rows: **15136**
- Success rows: **7233**
- Failure rows: **7903**
- Pending rows: **2790**
- Overall success rate: **47.79%**

## Best Event Types So Far

- `convertible_bond`: success rate 57.31% from 1832 evaluated cases.
- `paid_in_capital_increase`: success rate 54.28% from 3519 evaluated cases.
- `lawsuit`: success rate 52.43% from 742 evaluated cases.

## Weak Event Types So Far

- `earnings_guidance`: success rate 27.18% from 103 evaluated cases.
- `spin_off`: success rate 36.53% from 167 evaluated cases.
- `supply_contract`: success rate 39.92% from 2470 evaluated cases.

## Event-Type Performance Table

| Event Type | Total | Evaluated | Success | Failure | Pending | Success Rate | Avg Next Open | Avg Next Close | Bias |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| major_shareholder_change | 4585 | 3845 | 1673 | 2172 | 740 | 43.51% | -10.37% | -0.52% | conservative |
| paid_in_capital_increase | 4125 | 3519 | 1910 | 1609 | 606 | 54.28% | -7.06% | -0.16% | positive |
| supply_contract | 2924 | 2470 | 986 | 1484 | 454 | 39.92% | -2.23% | -0.45% | conservative |
| convertible_bond | 2221 | 1832 | 1050 | 782 | 389 | 57.31% | -7.43% | 0.33% | positive |
| merger | 1324 | 1139 | 527 | 612 | 185 | 46.27% | -2.21% | 3.73% | conservative |
| lawsuit | 886 | 742 | 389 | 353 | 144 | 52.43% | -16.59% | -0.18% | positive |
| investment_decision | 871 | 740 | 360 | 380 | 131 | 48.65% | -4.47% | 0.02% | conservative |
| disclosure_violation | 274 | 200 | 84 | 116 | 74 | 42.00% | -24.49% | -0.75% | conservative |
| bonus_issue | 200 | 193 | 88 | 105 | 7 | 45.60% | 1.76% | 0.33% | conservative |
| bond_with_warrant | 199 | 186 | 77 | 109 | 13 | 41.40% | -3.51% | 0.02% | conservative |
| spin_off | 203 | 167 | 61 | 106 | 36 | 36.53% | -18.35% | 1.06% | conservative |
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
