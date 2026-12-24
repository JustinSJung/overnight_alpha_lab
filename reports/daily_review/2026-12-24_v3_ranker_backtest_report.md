# V3 Ranker Backtest Report - 2026-12-24

This report simulates `v3_stability_ranker` on already-evaluated historical candidates.
It is diagnostic only and does not alter historical decisions, selected picks, or trading behavior.

## Summary

- Experimental score version: **v3_stability_ranker**
- Historical component coverage: **99.03%**
- Data status: **sufficient historical component coverage**
- Overall evaluated cases: **34493**
- Overall success rate: **48.71%**
- Current selected group success rate: **45.94%**
- Simulated v3 Top 10 success rate: **48.16%**
- Simulated v3 Top 20 success rate: **47.48%**
- Simulated v3 Top 50 success rate: **46.78%**
- Simulated v3 Top 20 benchmark-adjusted success rate: **48.39%**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_excess_t1_return | benchmark_adjusted_success_rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| Top 10 | 463 | 223 | 240 | 48.16% | 0.05% | 0.26% | 50.17% |
| Top 20 | 794 | 377 | 417 | 47.48% | 0.05% | 0.11% | 48.39% |
| Top 50 | 1539 | 720 | 819 | 46.78% | 0.01% | 0.14% | 49.67% |

## Notes

- V3 favors moderate confirmed momentum, stable liquidity, and lower reversal/noise risk.
- V3 is not public production scoring yet.
- No order placement or trading action is performed by this project.