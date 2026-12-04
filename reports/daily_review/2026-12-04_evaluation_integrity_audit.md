# Evaluation Integrity Audit - 2026-12-04

This report audits duplicate inflation, score-version drift, benchmark coverage, and learned-rule activation. It is not investment advice.

## Duplicate and Leakage Audit

- Total evaluation rows: **2170844**
- Unique evaluation keys: **64437**
- Duplicate rows by candidate key: **2106407**
- Duplicate rate: **97.03%**
- Exact same-day duplicate rows: **924656**
- Same stock_code + signal_date repeated keys: **63161**
- Same candidate re-evaluated across multiple files: **63162**
- Cumulative evaluated cases may be inflated: **True**

Recommended safe deduplication key: `candidate_id` when available; otherwise `stock_code + signal_date + prediction_date + score_version`.

### Duplicate Examples

| stock_code | signal_date | prediction_date | evaluation_date | score_version | candidate_id | source_file | prediction_result |
|---|---|---|---|---|---|---|---|
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 142760 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 187870 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 047040 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 142760 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 187870 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 047040 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 142760 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 187870 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 047040 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 069460 |  |  | 2026-07-20 |  | 6ddc663d233d1452 | data/predictions/price_candidate_evaluation_20260720.csv | pending |
| 142760 |  |  | 2026-07-20 |  | c16f76d404f3524f | data/predictions/price_candidate_evaluation_20260720.csv | pending |
| 187870 |  |  | 2026-07-20 |  | d7198ed24f95f4db | data/predictions/price_candidate_evaluation_20260720.csv | success |

## v1 vs v2 Performance

| score_version | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| v1/unknown | 259 | 131 | 128 | 50.58 | -0.0136 | -0.0151 | -0.0326 |
| v2_conservative_ranker | 31359 | 15272 | 16087 | 48.7 | -0.0003 | -0.0011 | -0.001 |

## v2 Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits v2 performance above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| buy | 3777 | 1591 | 2186 | 42.12 | -0.0032 | -0.0072 | -0.0163 |
| avoid | 27582 | 13681 | 13901 | 49.6 | 0.0001 | -0.0003 | 0.0007 |

## v2 Rank Bucket Performance

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| Top 10 | 694 | 296 | 398 | 42.65 | -0.0008 | -0.0066 | -0.0085 |
| Top 20 | 1324 | 586 | 738 | 44.26 | -0.0005 | -0.0065 | -0.0079 |
| Top 50 | 2525 | 1120 | 1405 | 44.36 | -0.0014 | -0.0054 | -0.009 |
| Top 100 | 3220 | 1392 | 1828 | 43.23 | -0.002 | -0.0069 | -0.014 |

Ranking status: **Ranking inverted**
Score decile diagnosis: **Ranking flat/random**

## v2 Score Deciles

| decile | evaluated_count | success_count | failure_count | success_rate | avg_final_price_signal_score_v2 | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|---|
| D1 | 3136 | 1470 | 1666 | 46.88 | 21.42 | 0.0039 | 0.009 | 0.0197 |
| D2 | 3136 | 1527 | 1609 | 48.69 | 26.5 | 0.0001 | 0.0015 | 0.0084 |
| D3 | 3136 | 1557 | 1579 | 49.65 | 28.78 | -0.0008 | 0.0013 | 0.0027 |
| D4 | 3136 | 1525 | 1611 | 48.63 | 30.81 | 0.0004 | 0.0004 | 0.0028 |
| D5 | 3136 | 1567 | 1569 | 49.97 | 32.73 | -0.0002 | -0.0024 | -0.0037 |
| D6 | 3135 | 1604 | 1531 | 51.16 | 34.56 | -0.0008 | -0.0023 | -0.0017 |
| D7 | 3136 | 1611 | 1525 | 51.37 | 36.35 | -0.0016 | -0.0033 | -0.0074 |
| D8 | 3136 | 1576 | 1560 | 50.26 | 38.07 | -0.0005 | -0.0038 | -0.0067 |
| D9 | 3136 | 1495 | 1641 | 47.67 | 44.28 | -0.0011 | -0.0069 | -0.0137 |
| D10 | 3136 | 1340 | 1796 | 42.73 | 67.2 | -0.0026 | -0.0051 | -0.0139 |

## v2 Component Failure Associations

| component | success_avg | failure_avg | failure_minus_success |
|---|---|---|---|
| base_momentum_score | 41.3161 | 41.9875 | 0.6713 |
| volume_confirmation_score | -1.0312 | -0.8799 | 0.1513 |
| liquidity_score | 2.1958 | 2.1262 | -0.0697 |
| overextension_penalty | 0.9098 | 0.8104 | -0.0993 |
| reversal_risk_penalty | 0.6976 | 0.663 | -0.0346 |
| news_risk_penalty | 0.0891 | 0.105 | 0.0159 |
| attention_noise_penalty | 0.2083 | 0.2215 | 0.0132 |
| market_regime_penalty | 0.0487 | 0.0423 | -0.0064 |

## Benchmark-Adjusted Evaluation Audit

- Benchmark-adjusted evaluated cases: **24018**
- Benchmark-adjusted coverage: **37.27%**
- Benchmark-adjusted success rate: **52.34%**
- Benchmark rows available: **86**
- Benchmark status: **Partial**
- Latest market index file: `data/raw/market_index_20261204.csv`
- Latest market index date: **2026-12-04**
- Latest price signal date: **2026-12-04**
- Latest candidate signal date: **2026-12-04**
- Finding: Benchmark-adjusted evaluation is partially available.

## Learning Loop Audit

- Active learned rules: **7**
- Eligible groups: **12**
- Groups close to activation: **2**
- Criteria: DART/error-note event_type groups, minimum 5 evaluated rows, neutral 45%-55% success gives zero adjustment.
- Finding: Some learned event rules are active.

## Dashboard Status Flags

- Duplicate status: **Possible duplicates**
- Benchmark status: **Partial**
- Ranking status: **Ranking inverted**

## Next Diagnostic Recommendations

- Deduplicate cumulative dashboard learning metrics by the recommended candidate-level key before interpreting reliability.
- Refresh or extend market index data past the latest candidate dates before expecting benchmark-adjusted coverage.
- Add price-signal component groups as a separate learning loop rather than relying on DART event_type learned rules.
- Do not change v2 score weights until duplicate inflation and benchmark coverage are handled.