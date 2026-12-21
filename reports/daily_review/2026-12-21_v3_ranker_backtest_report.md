# V3 Ranker Backtest Report - 2026-12-21

This report simulates `v3_stability_ranker` on already-evaluated historical candidates.
It is diagnostic only and does not alter historical decisions, selected picks, or trading behavior.

## Summary

- Experimental score version: **v3_stability_ranker**
- Historical component coverage: **99.00%**
- Data status: **sufficient historical component coverage**
- Overall evaluated cases: **32557**
- Overall success rate: **48.73%**
- Current selected group success rate: **45.45%**
- Simulated v3 Top 10 success rate: **46.15%**
- Simulated v3 Top 20 success rate: **47.15%**
- Simulated v3 Top 50 success rate: **46.28%**
- Simulated v3 Top 20 benchmark-adjusted success rate: **45.80%**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_excess_t1_return | benchmark_adjusted_success_rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| Top 10 | 429 | 198 | 231 | 46.15% | -0.10% | 0.04% | 47.60% |
| Top 20 | 738 | 348 | 390 | 47.15% | -0.00% | -0.02% | 45.80% |
| Top 50 | 1413 | 654 | 759 | 46.28% | -0.03% | 0.03% | 47.37% |

## Notes

- V3 favors moderate confirmed momentum, stable liquidity, and lower reversal/noise risk.
- V3 is not public production scoring yet.
- No order placement or trading action is performed by this project.