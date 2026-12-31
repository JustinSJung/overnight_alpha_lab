# V3 Ranker Backtest Report - 2026-12-31

This report simulates `v3_stability_ranker` on already-evaluated historical candidates.
It is diagnostic only and does not alter historical decisions, selected picks, or trading behavior.

## Summary

- Experimental score version: **v3_stability_ranker**
- Historical component coverage: **99.10%**
- Data status: **sufficient historical component coverage**
- Overall evaluated cases: **34418**
- Overall success rate: **48.20%**
- Current selected group success rate: **45.59%**
- Simulated v3 Top 10 success rate: **47.02%**
- Simulated v3 Top 20 success rate: **46.32%**
- Simulated v3 Top 50 success rate: **46.14%**
- Simulated v3 Top 20 benchmark-adjusted success rate: **49.29%**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_excess_t1_return | benchmark_adjusted_success_rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| Top 10 | 453 | 213 | 240 | 47.02% | -0.12% | 0.27% | 51.95% |
| Top 20 | 801 | 371 | 430 | 46.32% | -0.07% | 0.10% | 49.29% |
| Top 50 | 1606 | 741 | 865 | 46.14% | -0.04% | 0.07% | 49.10% |

## Notes

- V3 favors moderate confirmed momentum, stable liquidity, and lower reversal/noise risk.
- V3 is not public production scoring yet.
- No order placement or trading action is performed by this project.