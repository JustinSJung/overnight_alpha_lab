# Performance Decision Audit - 2026-12-14

This audit is diagnostic only. It does not change candidate generation, ranking weights, or selected picks.

## Summary

- Raw success rate: **49.01%** (32706 evaluated)
- Benchmark-adjusted success rate: **54.21%** (23377 evaluated)
- Selected raw success rate: **45.3%**
- Non-selected raw success rate: **49.16%**
- Selected benchmark-adjusted success rate: **47.38%**
- Non-selected benchmark-adjusted success rate: **54.41%**
- Benchmark coverage: **71.48%**
- Diagnosis: **market_relative_signal_only**
- Public metric recommendation: **overall_candidate_pool_with_market_relative_context**

## Interpretation

Raw success means the next-day close return was positive. Benchmark-adjusted success means the candidate beat the relevant market benchmark. In a weak market, raw returns can look poor while benchmark-adjusted results still show useful relative strength.

## Candidate Count Buckets

50-99: 49.78% (227 eval); 100-199: 50.0% (58 eval); 200+: 49.0% (32421 eval)

## Return Horizons

- Close T+1 success rate: **42.22%**
- Close T+3 success rate: **40.27%**
- Close T+5 success rate: **39.92%**
- Excess T+1 success rate: **45.99%**
- Excess T+3 success rate: **49.54%**
- Excess T+5 success rate: **50.03%**

## Decision Guardrail

Do not introduce a new ranker or tune score weights from this audit alone. Use it to decide whether public wording should emphasize raw candidate performance, selected group quality, or market-relative performance.
