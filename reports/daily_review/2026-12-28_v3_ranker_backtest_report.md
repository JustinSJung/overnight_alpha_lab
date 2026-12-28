# V3 Ranker Backtest Report - 2026-12-28

This report simulates `v3_stability_ranker` on already-evaluated historical candidates.
It is diagnostic only and does not alter historical decisions, selected picks, or trading behavior.

## Summary

- Experimental score version: **v3_stability_ranker**
- Historical component coverage: **99.05%**
- Data status: **sufficient historical component coverage**
- Overall evaluated cases: **35768**
- Overall success rate: **48.94%**
- Current selected group success rate: **45.51%**
- Simulated v3 Top 10 success rate: **48.38%**
- Simulated v3 Top 20 success rate: **47.24%**
- Simulated v3 Top 50 success rate: **46.44%**
- Simulated v3 Top 20 benchmark-adjusted success rate: **49.15%**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_excess_t1_return | benchmark_adjusted_success_rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| Top 10 | 463 | 224 | 239 | 48.38% | -0.00% | 0.35% | 51.70% |
| Top 20 | 796 | 376 | 420 | 47.24% | 0.02% | 0.17% | 49.15% |
| Top 50 | 1561 | 725 | 836 | 46.44% | -0.00% | 0.17% | 50.00% |

## Notes

- V3 favors moderate confirmed momentum, stable liquidity, and lower reversal/noise risk.
- V3 is not public production scoring yet.
- No order placement or trading action is performed by this project.