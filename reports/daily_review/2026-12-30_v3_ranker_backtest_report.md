# V3 Ranker Backtest Report - 2026-12-30

This report simulates `v3_stability_ranker` on already-evaluated historical candidates.
It is diagnostic only and does not alter historical decisions, selected picks, or trading behavior.

## Summary

- Experimental score version: **v3_stability_ranker**
- Historical component coverage: **99.08%**
- Data status: **sufficient historical component coverage**
- Overall evaluated cases: **34344**
- Overall success rate: **48.64%**
- Current selected group success rate: **45.51%**
- Simulated v3 Top 10 success rate: **48.53%**
- Simulated v3 Top 20 success rate: **47.64%**
- Simulated v3 Top 50 success rate: **46.33%**
- Simulated v3 Top 20 benchmark-adjusted success rate: **48.51%**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_excess_t1_return | benchmark_adjusted_success_rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| Top 10 | 443 | 215 | 228 | 48.53% | 0.02% | 0.27% | 50.86% |
| Top 20 | 783 | 373 | 410 | 47.64% | 0.04% | 0.13% | 48.51% |
| Top 50 | 1567 | 726 | 841 | 46.33% | 0.00% | 0.08% | 48.62% |

## Notes

- V3 favors moderate confirmed momentum, stable liquidity, and lower reversal/noise risk.
- V3 is not public production scoring yet.
- No order placement or trading action is performed by this project.