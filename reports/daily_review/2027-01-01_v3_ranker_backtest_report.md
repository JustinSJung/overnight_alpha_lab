# V3 Ranker Backtest Report - 2027-01-01

This report simulates `v3_stability_ranker` on already-evaluated historical candidates.
It is diagnostic only and does not alter historical decisions, selected picks, or trading behavior.

## Summary

- Experimental score version: **v3_stability_ranker**
- Historical component coverage: **99.10%**
- Data status: **sufficient historical component coverage**
- Overall evaluated cases: **35398**
- Overall success rate: **48.36%**
- Current selected group success rate: **46.77%**
- Simulated v3 Top 10 success rate: **48.92%**
- Simulated v3 Top 20 success rate: **47.78%**
- Simulated v3 Top 50 success rate: **46.76%**
- Simulated v3 Top 20 benchmark-adjusted success rate: **49.47%**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_excess_t1_return | benchmark_adjusted_success_rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| Top 10 | 464 | 227 | 237 | 48.92% | 0.05% | 0.27% | 52.23% |
| Top 20 | 810 | 387 | 423 | 47.78% | 0.06% | 0.11% | 49.47% |
| Top 50 | 1619 | 757 | 862 | 46.76% | 0.01% | 0.09% | 49.28% |

## Notes

- V3 favors moderate confirmed momentum, stable liquidity, and lower reversal/noise risk.
- V3 is not public production scoring yet.
- No order placement or trading action is performed by this project.