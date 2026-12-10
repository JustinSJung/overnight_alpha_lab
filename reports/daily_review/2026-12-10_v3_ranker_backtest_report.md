# V3 Ranker Backtest Report - 2026-12-10

This report simulates `v3_stability_ranker` on already-evaluated historical candidates.
It is diagnostic only and does not alter historical decisions, selected picks, or trading behavior.

## Summary

- Experimental score version: **v3_stability_ranker**
- Historical component coverage: **98.88%**
- Data status: **sufficient historical component coverage**
- Overall evaluated cases: **32054**
- Overall success rate: **48.75%**
- Current selected group success rate: **44.67%**
- Simulated v3 Top 10 success rate: **44.80%**
- Simulated v3 Top 20 success rate: **46.17%**
- Simulated v3 Top 50 success rate: **46.04%**
- Simulated v3 Top 20 benchmark-adjusted success rate: **46.06%**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_excess_t1_return | benchmark_adjusted_success_rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| Top 10 | 442 | 198 | 244 | 44.80% | -0.12% | 0.06% | 48.75% |
| Top 20 | 732 | 338 | 394 | 46.17% | -0.07% | 0.00% | 46.06% |
| Top 50 | 1401 | 645 | 756 | 46.04% | -0.00% | 0.03% | 47.90% |

## Notes

- V3 favors moderate confirmed momentum, stable liquidity, and lower reversal/noise risk.
- V3 is not public production scoring yet.
- No order placement or trading action is performed by this project.