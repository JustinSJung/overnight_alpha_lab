# Performance Decision Audit - 2026-12-03

This audit is diagnostic only. It does not change candidate generation, ranking weights, or selected picks.

## Summary

- Raw success rate: **49.03%** (31235 evaluated)
- Benchmark-adjusted success rate: **52.1%** (23564 evaluated)
- Selected raw success rate: **44.39%**
- Non-selected raw success rate: **49.24%**
- Selected benchmark-adjusted success rate: **49.86%**
- Non-selected benchmark-adjusted success rate: **52.17%**
- Benchmark coverage: **75.44%**
- Diagnosis: **market_relative_signal_only**
- Public metric recommendation: **overall_candidate_pool_with_market_relative_context**

## Interpretation

Raw success means the next-day close return was positive. Benchmark-adjusted success means the candidate beat the relevant market benchmark. In a weak market, raw returns can look poor while benchmark-adjusted results still show useful relative strength.

## Candidate Count Buckets

50-99: 50.75% (201 eval); 100-199: 50.0% (58 eval); 200+: 49.02% (30976 eval)

## Return Horizons

- Close T+1 success rate: **41.95%**
- Close T+3 success rate: **39.69%**
- Close T+5 success rate: **37.77%**
- Excess T+1 success rate: **48.49%**
- Excess T+3 success rate: **51.15%**
- Excess T+5 success rate: **50.87%**

## Decision Guardrail

Do not introduce a new ranker or tune score weights from this audit alone. Use it to decide whether public wording should emphasize raw candidate performance, selected group quality, or market-relative performance.
