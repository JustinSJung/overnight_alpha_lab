# Performance Decision Audit - 2026-12-02

This audit is diagnostic only. It does not change candidate generation, ranking weights, or selected picks.

## Summary

- Raw success rate: **48.95%** (31109 evaluated)
- Benchmark-adjusted success rate: **52.03%** (23316 evaluated)
- Selected raw success rate: **43.58%**
- Non-selected raw success rate: **49.19%**
- Selected benchmark-adjusted success rate: **50.51%**
- Non-selected benchmark-adjusted success rate: **52.07%**
- Benchmark coverage: **74.95%**
- Diagnosis: **market_relative_signal_only**
- Public metric recommendation: **overall_candidate_pool_with_market_relative_context**

## Interpretation

Raw success means the next-day close return was positive. Benchmark-adjusted success means the candidate beat the relevant market benchmark. In a weak market, raw returns can look poor while benchmark-adjusted results still show useful relative strength.

## Candidate Count Buckets

50-99: 50.75% (201 eval); 100-199: 50.0% (58 eval); 200+: 48.94% (30850 eval)

## Return Horizons

- Close T+1 success rate: **41.26%**
- Close T+3 success rate: **39.17%**
- Close T+5 success rate: **36.77%**
- Excess T+1 success rate: **49.07%**
- Excess T+3 success rate: **51.68%**
- Excess T+5 success rate: **51.69%**

## Decision Guardrail

Do not introduce a new ranker or tune score weights from this audit alone. Use it to decide whether public wording should emphasize raw candidate performance, selected group quality, or market-relative performance.
