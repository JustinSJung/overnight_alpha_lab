# V3 Ranker Backtest Report - 2026-12-15

This report simulates `v3_stability_ranker` on already-evaluated historical candidates.
It is diagnostic only and does not alter historical decisions, selected picks, or trading behavior.

## Summary

- Experimental score version: **v3_stability_ranker**
- Historical component coverage: **98.94%**
- Data status: **sufficient historical component coverage**
- Overall evaluated cases: **33011**
- Overall success rate: **48.99%**
- Current selected group success rate: **45.78%**
- Simulated v3 Top 10 success rate: **46.15%**
- Simulated v3 Top 20 success rate: **46.85%**
- Simulated v3 Top 50 success rate: **46.06%**
- Simulated v3 Top 20 benchmark-adjusted success rate: **45.95%**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_excess_t1_return | benchmark_adjusted_success_rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| Top 10 | 442 | 204 | 238 | 46.15% | -0.11% | -0.02% | 47.48% |
| Top 20 | 747 | 350 | 397 | 46.85% | -0.05% | -0.06% | 45.95% |
| Top 50 | 1446 | 666 | 780 | 46.06% | -0.03% | 0.03% | 48.54% |

## Notes

- V3 favors moderate confirmed momentum, stable liquidity, and lower reversal/noise risk.
- V3 is not public production scoring yet.
- No order placement or trading action is performed by this project.