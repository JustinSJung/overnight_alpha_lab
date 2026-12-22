# Performance Decision Audit - 2026-12-22

This audit is diagnostic only. It does not change candidate generation, ranking weights, or selected picks.

## Summary

- Raw success rate: **48.49%** (33632 evaluated)
- Benchmark-adjusted success rate: **54.58%** (22048 evaluated)
- Selected raw success rate: **45.65%**
- Non-selected raw success rate: **48.6%**
- Selected benchmark-adjusted success rate: **46.46%**
- Non-selected benchmark-adjusted success rate: **54.83%**
- Benchmark coverage: **65.56%**
- Diagnosis: **market_relative_signal_only**
- Public metric recommendation: **overall_candidate_pool_with_market_relative_context**

## Interpretation

Raw success means the next-day close return was positive. Benchmark-adjusted success means the candidate beat the relevant market benchmark. In a weak market, raw returns can look poor while benchmark-adjusted results still show useful relative strength.

## Candidate Count Buckets

50-99: 49.78% (227 eval); 100-199: 50.0% (58 eval); 200+: 48.48% (33347 eval)

## Return Horizons

- Close T+1 success rate: **42.3%**
- Close T+3 success rate: **40.41%**
- Close T+5 success rate: **39.98%**
- Excess T+1 success rate: **45.1%**
- Excess T+3 success rate: **48.26%**
- Excess T+5 success rate: **49.74%**

## Decision Guardrail

Do not introduce a new ranker or tune score weights from this audit alone. Use it to decide whether public wording should emphasize raw candidate performance, selected group quality, or market-relative performance.
