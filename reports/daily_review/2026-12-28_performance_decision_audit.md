# Performance Decision Audit - 2026-12-28

This audit is diagnostic only. It does not change candidate generation, ranking weights, or selected picks.

## Summary

- Raw success rate: **48.95%** (36027 evaluated)
- Benchmark-adjusted success rate: **52.55%** (21819 evaluated)
- Selected raw success rate: **45.51%**
- Non-selected raw success rate: **49.08%**
- Selected benchmark-adjusted success rate: **48.76%**
- Non-selected benchmark-adjusted success rate: **52.67%**
- Benchmark coverage: **60.56%**
- Diagnosis: **market_relative_signal_only**
- Public metric recommendation: **overall_candidate_pool_with_market_relative_context**

## Interpretation

Raw success means the next-day close return was positive. Benchmark-adjusted success means the candidate beat the relevant market benchmark. In a weak market, raw returns can look poor while benchmark-adjusted results still show useful relative strength.

## Candidate Count Buckets

50-99: 49.78% (227 eval); 100-199: 50.0% (58 eval); 200+: 48.95% (35742 eval)

## Return Horizons

- Close T+1 success rate: **42.16%**
- Close T+3 success rate: **40.49%**
- Close T+5 success rate: **40.0%**
- Excess T+1 success rate: **47.89%**
- Excess T+3 success rate: **52.04%**
- Excess T+5 success rate: **51.53%**

## Decision Guardrail

Do not introduce a new ranker or tune score weights from this audit alone. Use it to decide whether public wording should emphasize raw candidate performance, selected group quality, or market-relative performance.
