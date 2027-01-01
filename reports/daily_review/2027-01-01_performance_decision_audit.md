# Performance Decision Audit - 2027-01-01

This audit is diagnostic only. It does not change candidate generation, ranking weights, or selected picks.

## Summary

- Raw success rate: **48.37%** (35657 evaluated)
- Benchmark-adjusted success rate: **52.02%** (22007 evaluated)
- Selected raw success rate: **46.77%**
- Non-selected raw success rate: **48.43%**
- Selected benchmark-adjusted success rate: **49.51%**
- Non-selected benchmark-adjusted success rate: **52.11%**
- Benchmark coverage: **61.72%**
- Diagnosis: **market_relative_signal_only**
- Public metric recommendation: **overall_candidate_pool_with_market_relative_context**

## Interpretation

Raw success means the next-day close return was positive. Benchmark-adjusted success means the candidate beat the relevant market benchmark. In a weak market, raw returns can look poor while benchmark-adjusted results still show useful relative strength.

## Candidate Count Buckets

50-99: 49.78% (227 eval); 100-199: 50.0% (58 eval); 200+: 48.36% (35372 eval)

## Return Horizons

- Close T+1 success rate: **43.14%**
- Close T+3 success rate: **41.2%**
- Close T+5 success rate: **41.04%**
- Excess T+1 success rate: **48.1%**
- Excess T+3 success rate: **51.86%**
- Excess T+5 success rate: **50.9%**

## Decision Guardrail

Do not introduce a new ranker or tune score weights from this audit alone. Use it to decide whether public wording should emphasize raw candidate performance, selected group quality, or market-relative performance.
