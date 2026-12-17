# V3 Ranker Backtest Report - 2026-12-17

This report simulates `v3_stability_ranker` on already-evaluated historical candidates.
It is diagnostic only and does not alter historical decisions, selected picks, or trading behavior.

## Summary

- Experimental score version: **v3_stability_ranker**
- Historical component coverage: **98.96%**
- Data status: **sufficient historical component coverage**
- Overall evaluated cases: **33524**
- Overall success rate: **48.95%**
- Current selected group success rate: **45.81%**
- Simulated v3 Top 10 success rate: **46.52%**
- Simulated v3 Top 20 success rate: **47.49%**
- Simulated v3 Top 50 success rate: **46.03%**
- Simulated v3 Top 20 benchmark-adjusted success rate: **46.61%**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_excess_t1_return | benchmark_adjusted_success_rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| Top 10 | 445 | 207 | 238 | 46.52% | -0.06% | 0.05% | 47.86% |
| Top 20 | 756 | 359 | 397 | 47.49% | -0.01% | 0.01% | 46.61% |
| Top 50 | 1473 | 678 | 795 | 46.03% | -0.03% | 0.03% | 48.10% |

## Notes

- V3 favors moderate confirmed momentum, stable liquidity, and lower reversal/noise risk.
- V3 is not public production scoring yet.
- No order placement or trading action is performed by this project.