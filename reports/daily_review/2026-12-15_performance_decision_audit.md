# Performance Decision Audit - 2026-12-15

This audit is diagnostic only. It does not change candidate generation, ranking weights, or selected picks.

## Summary

- Raw success rate: **49.0%** (33270 evaluated)
- Benchmark-adjusted success rate: **54.29%** (23227 evaluated)
- Selected raw success rate: **45.78%**
- Non-selected raw success rate: **49.13%**
- Selected benchmark-adjusted success rate: **47.75%**
- Non-selected benchmark-adjusted success rate: **54.49%**
- Benchmark coverage: **69.81%**
- Diagnosis: **market_relative_signal_only**
- Public metric recommendation: **overall_candidate_pool_with_market_relative_context**

## Interpretation

Raw success means the next-day close return was positive. Benchmark-adjusted success means the candidate beat the relevant market benchmark. In a weak market, raw returns can look poor while benchmark-adjusted results still show useful relative strength.

## Candidate Count Buckets

50-99: 50.22% (227 eval); 100-199: 50.0% (58 eval); 200+: 48.99% (32985 eval)

## Return Horizons

- Close T+1 success rate: **42.13%**
- Close T+3 success rate: **40.13%**
- Close T+5 success rate: **39.85%**
- Excess T+1 success rate: **46.28%**
- Excess T+3 success rate: **49.83%**
- Excess T+5 success rate: **49.81%**

## Decision Guardrail

Do not introduce a new ranker or tune score weights from this audit alone. Use it to decide whether public wording should emphasize raw candidate performance, selected group quality, or market-relative performance.
