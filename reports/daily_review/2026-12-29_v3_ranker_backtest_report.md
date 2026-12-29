# V3 Ranker Backtest Report - 2026-12-29

This report simulates `v3_stability_ranker` on already-evaluated historical candidates.
It is diagnostic only and does not alter historical decisions, selected picks, or trading behavior.

## Summary

- Experimental score version: **v3_stability_ranker**
- Historical component coverage: **99.07%**
- Data status: **sufficient historical component coverage**
- Overall evaluated cases: **34152**
- Overall success rate: **48.79%**
- Current selected group success rate: **45.18%**
- Simulated v3 Top 10 success rate: **48.57%**
- Simulated v3 Top 20 success rate: **47.52%**
- Simulated v3 Top 50 success rate: **45.98%**
- Simulated v3 Top 20 benchmark-adjusted success rate: **50.47%**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_excess_t1_return | benchmark_adjusted_success_rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| Top 10 | 453 | 220 | 233 | 48.57% | 0.03% | 0.41% | 53.90% |
| Top 20 | 785 | 373 | 412 | 47.52% | 0.07% | 0.20% | 50.47% |
| Top 50 | 1555 | 715 | 840 | 45.98% | 0.01% | 0.18% | 50.63% |

## Notes

- V3 favors moderate confirmed momentum, stable liquidity, and lower reversal/noise risk.
- V3 is not public production scoring yet.
- No order placement or trading action is performed by this project.