# V3 Ranker Backtest Report - 2026-12-14

This report simulates `v3_stability_ranker` on already-evaluated historical candidates.
It is diagnostic only and does not alter historical decisions, selected picks, or trading behavior.

## Summary

- Experimental score version: **v3_stability_ranker**
- Historical component coverage: **98.92%**
- Data status: **sufficient historical component coverage**
- Overall evaluated cases: **32447**
- Overall success rate: **48.99%**
- Current selected group success rate: **45.30%**
- Simulated v3 Top 10 success rate: **46.15%**
- Simulated v3 Top 20 success rate: **46.82%**
- Simulated v3 Top 50 success rate: **45.69%**
- Simulated v3 Top 20 benchmark-adjusted success rate: **45.09%**

## Rank Buckets

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_excess_t1_return | benchmark_adjusted_success_rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| Top 10 | 429 | 198 | 231 | 46.15% | -0.12% | -0.06% | 47.23% |
| Top 20 | 724 | 339 | 385 | 46.82% | -0.06% | -0.12% | 45.09% |
| Top 50 | 1403 | 641 | 762 | 45.69% | -0.03% | -0.02% | 47.52% |

## Notes

- V3 favors moderate confirmed momentum, stable liquidity, and lower reversal/noise risk.
- V3 is not public production scoring yet.
- No order placement or trading action is performed by this project.