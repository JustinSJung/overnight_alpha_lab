# V3 Ranker Backtest Report - 2026-12-18

This report simulates `v3_stability_ranker` on already-evaluated historical candidates.
It is diagnostic only and does not alter historical decisions, selected picks, or trading behavior.

## Summary

- Experimental score version: **v3_stability_ranker**
- Historical component coverage: **98.98%**
- Data status: **sufficient historical component coverage**
- Overall evaluated cases: **33206**
- Overall success rate: **48.92%**
- Current selected group success rate: **45.61%**
- Simulated v3 Top 10 success rate: **45.68%**
- Simulated v3 Top 20 success rate: **46.51%**
- Simulated v3 Top 50 success rate: **45.54%**
- Simulated v3 Top 20 benchmark-adjusted success rate: **47.30%**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_excess_t1_return | benchmark_adjusted_success_rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| Top 10 | 440 | 201 | 239 | 45.68% | -0.10% | 0.10% | 48.74% |
| Top 20 | 746 | 347 | 399 | 46.51% | -0.01% | 0.05% | 47.30% |
| Top 50 | 1445 | 658 | 787 | 45.54% | -0.01% | 0.08% | 48.71% |

## Notes

- V3 favors moderate confirmed momentum, stable liquidity, and lower reversal/noise risk.
- V3 is not public production scoring yet.
- No order placement or trading action is performed by this project.