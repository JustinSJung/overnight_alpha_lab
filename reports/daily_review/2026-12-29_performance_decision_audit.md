# Performance Decision Audit - 2026-12-29

This audit is diagnostic only. It does not change candidate generation, ranking weights, or selected picks.

## Summary

- Raw success rate: **48.8%** (34411 evaluated)
- Benchmark-adjusted success rate: **52.67%** (21395 evaluated)
- Selected raw success rate: **45.18%**
- Non-selected raw success rate: **48.94%**
- Selected benchmark-adjusted success rate: **49.64%**
- Non-selected benchmark-adjusted success rate: **52.77%**
- Benchmark coverage: **62.17%**
- Diagnosis: **market_relative_signal_only**
- Public metric recommendation: **overall_candidate_pool_with_market_relative_context**

## Interpretation

Raw success means the next-day close return was positive. Benchmark-adjusted success means the candidate beat the relevant market benchmark. In a weak market, raw returns can look poor while benchmark-adjusted results still show useful relative strength.

## Candidate Count Buckets

50-99: 49.78% (227 eval); 100-199: 50.0% (58 eval); 200+: 48.79% (34126 eval)

## Return Horizons

- Close T+1 success rate: **42.07%**
- Close T+3 success rate: **40.72%**
- Close T+5 success rate: **40.36%**
- Excess T+1 success rate: **48.05%**
- Excess T+3 success rate: **52.32%**
- Excess T+5 success rate: **52.04%**

## Decision Guardrail

Do not introduce a new ranker or tune score weights from this audit alone. Use it to decide whether public wording should emphasize raw candidate performance, selected group quality, or market-relative performance.
