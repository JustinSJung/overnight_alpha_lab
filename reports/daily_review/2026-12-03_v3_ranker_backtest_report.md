# V3 Ranker Backtest Report - 2026-12-03

This report simulates `v3_stability_ranker` on already-evaluated historical candidates.
It is diagnostic only and does not alter historical decisions, selected picks, or trading behavior.

## Summary

- Experimental score version: **v3_stability_ranker**
- Historical component coverage: **98.81%**
- Data status: **sufficient historical component coverage**
- Overall evaluated cases: **30976**
- Overall success rate: **49.02%**
- Current selected group success rate: **44.39%**
- Simulated v3 Top 10 success rate: **45.12%**
- Simulated v3 Top 20 success rate: **46.21%**
- Simulated v3 Top 50 success rate: **45.54%**
- Simulated v3 Top 20 benchmark-adjusted success rate: **48.42%**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_excess_t1_return | benchmark_adjusted_success_rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| Top 10 | 430 | 194 | 236 | 45.12% | -0.04% | 0.23% | 51.69% |
| Top 20 | 712 | 329 | 383 | 46.21% | 0.00% | 0.13% | 48.42% |
| Top 50 | 1344 | 612 | 732 | 45.54% | -0.00% | 0.15% | 49.65% |

## Notes

- V3 favors moderate confirmed momentum, stable liquidity, and lower reversal/noise risk.
- V3 is not public production scoring yet.
- No order placement or trading action is performed by this project.