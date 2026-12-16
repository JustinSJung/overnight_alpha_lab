# Performance Decision Audit - 2026-12-16

This audit is diagnostic only. It does not change candidate generation, ranking weights, or selected picks.

## Summary

- Raw success rate: **49.0%** (33752 evaluated)
- Benchmark-adjusted success rate: **54.11%** (23114 evaluated)
- Selected raw success rate: **45.62%**
- Non-selected raw success rate: **49.14%**
- Selected benchmark-adjusted success rate: **47.68%**
- Non-selected benchmark-adjusted success rate: **54.31%**
- Benchmark coverage: **68.48%**
- Diagnosis: **market_relative_signal_only**
- Public metric recommendation: **overall_candidate_pool_with_market_relative_context**

## Interpretation

Raw success means the next-day close return was positive. Benchmark-adjusted success means the candidate beat the relevant market benchmark. In a weak market, raw returns can look poor while benchmark-adjusted results still show useful relative strength.

## Candidate Count Buckets

50-99: 50.22% (227 eval); 100-199: 50.0% (58 eval); 200+: 48.99% (33467 eval)

## Return Horizons

- Close T+1 success rate: **41.91%**
- Close T+3 success rate: **40.31%**
- Close T+5 success rate: **39.78%**
- Excess T+1 success rate: **46.3%**
- Excess T+3 success rate: **49.94%**
- Excess T+5 success rate: **50.18%**

## Decision Guardrail

Do not introduce a new ranker or tune score weights from this audit alone. Use it to decide whether public wording should emphasize raw candidate performance, selected group quality, or market-relative performance.
