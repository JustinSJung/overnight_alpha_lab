# Evaluation Integrity Audit - 2026-12-08

This report audits duplicate inflation, score-version drift, benchmark coverage, and learned-rule activation. It is not investment advice.

## Duplicate and Leakage Audit

- Total evaluation rows: **2299956**
- Unique evaluation keys: **65727**
- Duplicate rows by candidate key: **2234229**
- Duplicate rate: **97.14%**
- Exact same-day duplicate rows: **983930**
- Same stock_code + signal_date repeated keys: **64442**
- Same candidate re-evaluated across multiple files: **64443**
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
| v2_conservative_ranker | 31113 | 15176 | 15937 | 48.78 | 0.0 | -0.0011 | -0.0007 |

## v2 Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits v2 performance above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| buy | 3936 | 1771 | 2165 | 44.99 | -0.0015 | -0.0053 | -0.0119 |
| avoid | 27177 | 13405 | 13772 | 49.32 | 0.0002 | -0.0005 | 0.0006 |

## v2 Rank Bucket Performance

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| Top 10 | 675 | 288 | 387 | 42.67 | -0.001 | -0.0069 | -0.0082 |
| Top 20 | 1294 | 578 | 716 | 44.67 | -0.0008 | -0.0057 | -0.0072 |
| Top 50 | 2495 | 1127 | 1368 | 45.17 | -0.0009 | -0.0042 | -0.0081 |
| Top 100 | 3219 | 1439 | 1780 | 44.7 | -0.0014 | -0.0055 | -0.0119 |

Ranking status: **Ranking inverted**
Score decile diagnosis: **Ranking flat/random**

## v2 Score Deciles

| decile | evaluated_count | success_count | failure_count | success_rate | avg_final_price_signal_score_v2 | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|---|
| D1 | 3112 | 1468 | 1644 | 47.17 | 21.53 | 0.0038 | 0.0086 | 0.0187 |
| D2 | 3111 | 1503 | 1608 | 48.31 | 26.57 | 0.0003 | 0.0024 | 0.0089 |
| D3 | 3111 | 1508 | 1603 | 48.47 | 28.87 | -0.0004 | 0.0019 | 0.0034 |
| D4 | 3111 | 1503 | 1608 | 48.31 | 30.92 | 0.0008 | 0.0004 | 0.003 |
| D5 | 3112 | 1544 | 1568 | 49.61 | 32.85 | 0.0002 | -0.0025 | -0.0033 |
| D6 | 3111 | 1574 | 1537 | 50.59 | 34.69 | -0.0 | -0.0018 | -0.0018 |
| D7 | 3111 | 1581 | 1530 | 50.82 | 36.47 | -0.0017 | -0.0038 | -0.0083 |
| D8 | 3111 | 1581 | 1530 | 50.82 | 38.17 | -0.0007 | -0.0052 | -0.007 |
| D9 | 3111 | 1506 | 1605 | 48.41 | 45.56 | -0.0005 | -0.0078 | -0.0138 |
| D10 | 3112 | 1408 | 1704 | 45.24 | 67.44 | -0.0014 | -0.0032 | -0.0096 |

## v2 Component Failure Associations

| component | success_avg | failure_avg | failure_minus_success |
|---|---|---|---|
| base_momentum_score | 41.666 | 41.9644 | 0.2984 |
| volume_confirmation_score | -0.9881 | -0.8666 | 0.1215 |
| liquidity_score | 2.2059 | 2.1293 | -0.0765 |
| overextension_penalty | 0.9089 | 0.7837 | -0.1252 |
| reversal_risk_penalty | 0.6912 | 0.6588 | -0.0324 |
| news_risk_penalty | 0.0901 | 0.1019 | 0.0118 |
| attention_noise_penalty | 0.1968 | 0.2216 | 0.0248 |
| market_regime_penalty | 0.0474 | 0.0402 | -0.0073 |

## Benchmark-Adjusted Evaluation Audit

- Benchmark-adjusted evaluated cases: **23199**
- Benchmark-adjusted coverage: **35.3%**
- Benchmark-adjusted success rate: **52.95%**
- Benchmark rows available: **84**
- Benchmark status: **Partial**
- Latest market index file: `data/raw/market_index_20261208.csv`
- Latest market index date: **2026-12-08**
- Latest price signal date: **2026-12-08**
- Latest candidate signal date: **2026-12-08**
- Finding: Benchmark-adjusted evaluation is partially available.

## Learning Loop Audit

- Active learned rules: **7**
- Eligible groups: **12**
- Groups close to activation: **4**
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