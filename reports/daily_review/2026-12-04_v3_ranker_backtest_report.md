# V3 Ranker Backtest Report - 2026-12-04

This report simulates `v3_stability_ranker` on already-evaluated historical candidates.
It is diagnostic only and does not alter historical decisions, selected picks, or trading behavior.

## Summary

- Experimental score version: **v3_stability_ranker**
- Historical component coverage: **98.84%**
- Data status: **sufficient historical component coverage**
- Overall evaluated cases: **31359**
- Overall success rate: **48.70%**
- Current selected group success rate: **44.13%**
- Simulated v3 Top 10 success rate: **44.29%**
- Simulated v3 Top 20 success rate: **44.49%**
- Simulated v3 Top 50 success rate: **44.42%**
- Simulated v3 Top 20 benchmark-adjusted success rate: **50.65%**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_excess_t1_return | benchmark_adjusted_success_rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| Top 10 | 438 | 194 | 244 | 44.29% | -0.09% | 0.39% | 53.43% |
| Top 20 | 726 | 323 | 403 | 44.49% | -0.07% | 0.31% | 50.65% |
| Top 50 | 1371 | 609 | 762 | 44.42% | -0.06% | 0.32% | 51.86% |

## Notes

- V3 favors moderate confirmed momentum, stable liquidity, and lower reversal/noise risk.
- V3 is not public production scoring yet.
- No order placement or trading action is performed by this project.