# V3 Ranker Backtest Report - 2026-12-08

This report simulates `v3_stability_ranker` on already-evaluated historical candidates.
It is diagnostic only and does not alter historical decisions, selected picks, or trading behavior.

## Summary

- Experimental score version: **v3_stability_ranker**
- Historical component coverage: **98.86%**
- Data status: **sufficient historical component coverage**
- Overall evaluated cases: **31113**
- Overall success rate: **48.78%**
- Current selected group success rate: **44.53%**
- Simulated v3 Top 10 success rate: **45.77%**
- Simulated v3 Top 20 success rate: **46.45%**
- Simulated v3 Top 50 success rate: **45.70%**
- Simulated v3 Top 20 benchmark-adjusted success rate: **47.38%**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_excess_t1_return | benchmark_adjusted_success_rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| Top 10 | 437 | 200 | 237 | 45.77% | -0.11% | 0.23% | 50.00% |
| Top 20 | 719 | 334 | 385 | 46.45% | -0.08% | 0.19% | 47.38% |
| Top 50 | 1372 | 627 | 745 | 45.70% | -0.03% | 0.16% | 48.98% |

## Notes

- V3 favors moderate confirmed momentum, stable liquidity, and lower reversal/noise risk.
- V3 is not public production scoring yet.
- No order placement or trading action is performed by this project.