# Performance Decision Audit - 2026-11-30

This audit is diagnostic only. It does not change candidate generation, ranking weights, or selected picks.

## Summary

- Raw success rate: **49.76%** (28969 evaluated)
- Benchmark-adjusted success rate: **51.65%** (21715 evaluated)
- Selected raw success rate: **43.67%**
- Non-selected raw success rate: **50.04%**
- Selected benchmark-adjusted success rate: **52.48%**
- Non-selected benchmark-adjusted success rate: **51.62%**
- Benchmark coverage: **74.96%**
- Diagnosis: **market_relative_signal_only**
- Public metric recommendation: **selected_group_benchmark_adjusted_success_rate**

## Interpretation

Raw success means the next-day close return was positive. Benchmark-adjusted success means the candidate beat the relevant market benchmark. In a weak market, raw returns can look poor while benchmark-adjusted results still show useful relative strength.

## Candidate Count Buckets

50-99: 50.75% (201 eval); 100-199: 50.0% (58 eval); 200+: 49.75% (28710 eval)

## Return Horizons

- Close T+1 success rate: **40.58%**
- Close T+3 success rate: **36.59%**
- Close T+5 success rate: **33.62%**
- Excess T+1 success rate: **50.68%**
- Excess T+3 success rate: **54.68%**
- Excess T+5 success rate: **54.97%**

## Decision Guardrail

Do not introduce a new ranker or tune score weights from this audit alone. Use it to decide whether public wording should emphasize raw candidate performance, selected group quality, or market-relative performance.
