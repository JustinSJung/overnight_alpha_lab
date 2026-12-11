# Performance Decision Audit - 2026-12-11

This audit is diagnostic only. It does not change candidate generation, ranking weights, or selected picks.

## Summary

- Raw success rate: **49.06%** (32535 evaluated)
- Benchmark-adjusted success rate: **52.53%** (24434 evaluated)
- Selected raw success rate: **44.95%**
- Non-selected raw success rate: **49.23%**
- Selected benchmark-adjusted success rate: **50.0%**
- Non-selected benchmark-adjusted success rate: **52.61%**
- Benchmark coverage: **75.1%**
- Diagnosis: **market_relative_signal_only**
- Public metric recommendation: **overall_candidate_pool_with_market_relative_context**

## Interpretation

Raw success means the next-day close return was positive. Benchmark-adjusted success means the candidate beat the relevant market benchmark. In a weak market, raw returns can look poor while benchmark-adjusted results still show useful relative strength.

## Candidate Count Buckets

50-99: 49.78% (227 eval); 100-199: 50.0% (58 eval); 200+: 49.06% (32250 eval)

## Return Horizons

- Close T+1 success rate: **41.66%**
- Close T+3 success rate: **40.02%**
- Close T+5 success rate: **39.24%**
- Excess T+1 success rate: **48.24%**
- Excess T+3 success rate: **51.32%**
- Excess T+5 success rate: **51.56%**

## Decision Guardrail

Do not introduce a new ranker or tune score weights from this audit alone. Use it to decide whether public wording should emphasize raw candidate performance, selected group quality, or market-relative performance.
