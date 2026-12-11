# V3 Ranker Backtest Report - 2026-12-11

This report simulates `v3_stability_ranker` on already-evaluated historical candidates.
It is diagnostic only and does not alter historical decisions, selected picks, or trading behavior.

## Summary

- Experimental score version: **v3_stability_ranker**
- Historical component coverage: **98.90%**
- Data status: **sufficient historical component coverage**
- Overall evaluated cases: **32276**
- Overall success rate: **49.05%**
- Current selected group success rate: **44.95%**
- Simulated v3 Top 10 success rate: **44.50%**
- Simulated v3 Top 20 success rate: **45.17%**
- Simulated v3 Top 50 success rate: **44.94%**
- Simulated v3 Top 20 benchmark-adjusted success rate: **47.61%**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_excess_t1_return | benchmark_adjusted_success_rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| Top 10 | 427 | 190 | 237 | 44.50% | -0.13% | 0.22% | 49.82% |
| Top 20 | 715 | 323 | 392 | 45.17% | -0.11% | 0.20% | 47.61% |
| Top 50 | 1393 | 626 | 767 | 44.94% | -0.05% | 0.25% | 49.89% |

## Notes

- V3 favors moderate confirmed momentum, stable liquidity, and lower reversal/noise risk.
- V3 is not public production scoring yet.
- No order placement or trading action is performed by this project.