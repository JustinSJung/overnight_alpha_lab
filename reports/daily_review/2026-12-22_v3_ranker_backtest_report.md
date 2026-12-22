# V3 Ranker Backtest Report - 2026-12-22

This report simulates `v3_stability_ranker` on already-evaluated historical candidates.
It is diagnostic only and does not alter historical decisions, selected picks, or trading behavior.

## Summary

- Experimental score version: **v3_stability_ranker**
- Historical component coverage: **99.02%**
- Data status: **sufficient historical component coverage**
- Overall evaluated cases: **33373**
- Overall success rate: **48.47%**
- Current selected group success rate: **45.65%**
- Simulated v3 Top 10 success rate: **48.19%**
- Simulated v3 Top 20 success rate: **47.36%**
- Simulated v3 Top 50 success rate: **45.80%**
- Simulated v3 Top 20 benchmark-adjusted success rate: **45.92%**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_excess_t1_return | benchmark_adjusted_success_rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| Top 10 | 442 | 213 | 229 | 48.19% | 0.02% | 0.09% | 48.19% |
| Top 20 | 758 | 359 | 399 | 47.36% | 0.05% | -0.03% | 45.92% |
| Top 50 | 1463 | 670 | 793 | 45.80% | -0.01% | -0.02% | 47.32% |

## Notes

- V3 favors moderate confirmed momentum, stable liquidity, and lower reversal/noise risk.
- V3 is not public production scoring yet.
- No order placement or trading action is performed by this project.