# Performance Decision Audit - 2026-12-10

This audit is diagnostic only. It does not change candidate generation, ranking weights, or selected picks.

## Summary

- Raw success rate: **48.76%** (32313 evaluated)
- Benchmark-adjusted success rate: **52.77%** (23991 evaluated)
- Selected raw success rate: **44.67%**
- Non-selected raw success rate: **48.94%**
- Selected benchmark-adjusted success rate: **48.38%**
- Non-selected benchmark-adjusted success rate: **52.91%**
- Benchmark coverage: **74.25%**
- Diagnosis: **market_relative_signal_only**
- Public metric recommendation: **overall_candidate_pool_with_market_relative_context**

## Interpretation

Raw success means the next-day close return was positive. Benchmark-adjusted success means the candidate beat the relevant market benchmark. In a weak market, raw returns can look poor while benchmark-adjusted results still show useful relative strength.

## Candidate Count Buckets

50-99: 51.1% (227 eval); 100-199: 50.0% (58 eval); 200+: 48.74% (32028 eval)

## Return Horizons

- Close T+1 success rate: **42.11%**
- Close T+3 success rate: **40.02%**
- Close T+5 success rate: **39.24%**
- Excess T+1 success rate: **46.88%**
- Excess T+3 success rate: **51.33%**
- Excess T+5 success rate: **51.63%**

## Decision Guardrail

Do not introduce a new ranker or tune score weights from this audit alone. Use it to decide whether public wording should emphasize raw candidate performance, selected group quality, or market-relative performance.
