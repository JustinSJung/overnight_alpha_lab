# V3 Ranker Backtest Report - 2026-12-07

This report simulates `v3_stability_ranker` on already-evaluated historical candidates.
It is diagnostic only and does not alter historical decisions, selected picks, or trading behavior.

## Summary

- Experimental score version: **v3_stability_ranker**
- Historical component coverage: **98.84%**
- Data status: **sufficient historical component coverage**
- Overall evaluated cases: **31065**
- Overall success rate: **48.76%**
- Current selected group success rate: **44.41%**
- Simulated v3 Top 10 success rate: **44.81%**
- Simulated v3 Top 20 success rate: **45.88%**
- Simulated v3 Top 50 success rate: **44.84%**
- Simulated v3 Top 20 benchmark-adjusted success rate: **48.83%**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_excess_t1_return | benchmark_adjusted_success_rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| Top 10 | 424 | 190 | 234 | 44.81% | -0.17% | 0.23% | 51.76% |
| Top 20 | 704 | 323 | 381 | 45.88% | -0.11% | 0.23% | 48.83% |
| Top 50 | 1347 | 604 | 743 | 44.84% | -0.07% | 0.22% | 50.18% |

## Notes

- V3 favors moderate confirmed momentum, stable liquidity, and lower reversal/noise risk.
- V3 is not public production scoring yet.
- No order placement or trading action is performed by this project.