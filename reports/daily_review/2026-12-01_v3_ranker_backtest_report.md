# V3 Ranker Backtest Report - 2026-12-01

This report simulates `v3_stability_ranker` on already-evaluated historical candidates.
It is diagnostic only and does not alter historical decisions, selected picks, or trading behavior.

## Summary

- Experimental score version: **v3_stability_ranker**
- Historical component coverage: **98.76%**
- Data status: **sufficient historical component coverage**
- Overall evaluated cases: **29507**
- Overall success rate: **48.82%**
- Current selected group success rate: **44.09%**
- Simulated v3 Top 10 success rate: **45.72%**
- Simulated v3 Top 20 success rate: **46.35%**
- Simulated v3 Top 50 success rate: **44.65%**
- Simulated v3 Top 20 benchmark-adjusted success rate: **51.21%**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_excess_t1_return | benchmark_adjusted_success_rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| Top 10 | 409 | 187 | 222 | 45.72% | 0.00% | 0.31% | 54.98% |
| Top 20 | 671 | 311 | 360 | 46.35% | 0.07% | 0.29% | 51.21% |
| Top 50 | 1252 | 559 | 693 | 44.65% | 0.02% | 0.28% | 52.18% |

## Notes

- V3 favors moderate confirmed momentum, stable liquidity, and lower reversal/noise risk.
- V3 is not public production scoring yet.
- No order placement or trading action is performed by this project.