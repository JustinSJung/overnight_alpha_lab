# V3 Ranker Backtest Report - 2026-12-02

This report simulates `v3_stability_ranker` on already-evaluated historical candidates.
It is diagnostic only and does not alter historical decisions, selected picks, or trading behavior.

## Summary

- Experimental score version: **v3_stability_ranker**
- Historical component coverage: **98.79%**
- Data status: **sufficient historical component coverage**
- Overall evaluated cases: **30850**
- Overall success rate: **48.94%**
- Current selected group success rate: **43.58%**
- Simulated v3 Top 10 success rate: **44.42%**
- Simulated v3 Top 20 success rate: **45.70%**
- Simulated v3 Top 50 success rate: **44.79%**
- Simulated v3 Top 20 benchmark-adjusted success rate: **51.30%**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_excess_t1_return | benchmark_adjusted_success_rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| Top 10 | 421 | 187 | 234 | 44.42% | -0.14% | 0.37% | 54.51% |
| Top 20 | 698 | 319 | 379 | 45.70% | -0.06% | 0.26% | 51.30% |
| Top 50 | 1315 | 589 | 726 | 44.79% | -0.04% | 0.25% | 52.06% |

## Notes

- V3 favors moderate confirmed momentum, stable liquidity, and lower reversal/noise risk.
- V3 is not public production scoring yet.
- No order placement or trading action is performed by this project.