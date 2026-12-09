# V3 Ranker Backtest Report - 2026-12-09

This report simulates `v3_stability_ranker` on already-evaluated historical candidates.
It is diagnostic only and does not alter historical decisions, selected picks, or trading behavior.

## Summary

- Experimental score version: **v3_stability_ranker**
- Historical component coverage: **98.86%**
- Data status: **sufficient historical component coverage**
- Overall evaluated cases: **31729**
- Overall success rate: **48.90%**
- Current selected group success rate: **44.49%**
- Simulated v3 Top 10 success rate: **45.19%**
- Simulated v3 Top 20 success rate: **46.19%**
- Simulated v3 Top 50 success rate: **45.51%**
- Simulated v3 Top 20 benchmark-adjusted success rate: **48.19%**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_excess_t1_return | benchmark_adjusted_success_rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| Top 10 | 447 | 202 | 245 | 45.19% | -0.09% | 0.20% | 50.94% |
| Top 20 | 734 | 339 | 395 | 46.19% | -0.04% | 0.16% | 48.19% |
| Top 50 | 1402 | 638 | 764 | 45.51% | 0.01% | 0.17% | 49.53% |

## Notes

- V3 favors moderate confirmed momentum, stable liquidity, and lower reversal/noise risk.
- V3 is not public production scoring yet.
- No order placement or trading action is performed by this project.