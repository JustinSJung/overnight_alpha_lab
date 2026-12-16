# V3 Ranker Backtest Report - 2026-12-16

This report simulates `v3_stability_ranker` on already-evaluated historical candidates.
It is diagnostic only and does not alter historical decisions, selected picks, or trading behavior.

## Summary

- Experimental score version: **v3_stability_ranker**
- Historical component coverage: **98.96%**
- Data status: **sufficient historical component coverage**
- Overall evaluated cases: **33493**
- Overall success rate: **48.99%**
- Current selected group success rate: **45.62%**
- Simulated v3 Top 10 success rate: **45.78%**
- Simulated v3 Top 20 success rate: **46.47%**
- Simulated v3 Top 50 success rate: **45.64%**
- Simulated v3 Top 20 benchmark-adjusted success rate: **46.20%**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_excess_t1_return | benchmark_adjusted_success_rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| Top 10 | 450 | 206 | 244 | 45.78% | -0.07% | 0.06% | 47.50% |
| Top 20 | 764 | 355 | 409 | 46.47% | -0.03% | -0.00% | 46.20% |
| Top 50 | 1479 | 675 | 804 | 45.64% | -0.03% | 0.05% | 48.16% |

## Notes

- V3 favors moderate confirmed momentum, stable liquidity, and lower reversal/noise risk.
- V3 is not public production scoring yet.
- No order placement or trading action is performed by this project.