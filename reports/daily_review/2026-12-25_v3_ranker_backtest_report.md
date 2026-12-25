# V3 Ranker Backtest Report - 2026-12-25

This report simulates `v3_stability_ranker` on already-evaluated historical candidates.
It is diagnostic only and does not alter historical decisions, selected picks, or trading behavior.

## Summary

- Experimental score version: **v3_stability_ranker**
- Historical component coverage: **99.05%**
- Data status: **sufficient historical component coverage**
- Overall evaluated cases: **33656**
- Overall success rate: **48.81%**
- Current selected group success rate: **46.22%**
- Simulated v3 Top 10 success rate: **49.33%**
- Simulated v3 Top 20 success rate: **48.11%**
- Simulated v3 Top 50 success rate: **46.59%**
- Simulated v3 Top 20 benchmark-adjusted success rate: **48.65%**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_excess_t1_return | benchmark_adjusted_success_rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| Top 10 | 446 | 220 | 226 | 49.33% | 0.03% | 0.31% | 50.86% |
| Top 20 | 769 | 370 | 399 | 48.11% | 0.02% | 0.13% | 48.65% |
| Top 50 | 1496 | 697 | 799 | 46.59% | -0.02% | 0.13% | 49.24% |

## Notes

- V3 favors moderate confirmed momentum, stable liquidity, and lower reversal/noise risk.
- V3 is not public production scoring yet.
- No order placement or trading action is performed by this project.