# Evaluation Integrity Audit - 2026-12-07

This report audits duplicate inflation, score-version drift, benchmark coverage, and learned-rule activation. It is not investment advice.

## Duplicate and Leakage Audit

- Total evaluation rows: **2234758**
- Unique evaluation keys: **64443**
- Duplicate rows by candidate key: **2170315**
- Duplicate rate: **97.12%**
- Exact same-day duplicate rows: **954440**
- Same stock_code + signal_date repeated keys: **64436**
- Same candidate re-evaluated across multiple files: **64437**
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
| v2_conservative_ranker | 31065 | 15146 | 15919 | 48.76 | -0.0003 | -0.0013 | -0.0015 |

## v2 Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits v2 performance above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| buy | 3714 | 1583 | 2131 | 42.62 | -0.0034 | -0.0077 | -0.0165 |
| avoid | 27351 | 13563 | 13788 | 49.59 | 0.0001 | -0.0005 | 0.0001 |

## v2 Rank Bucket Performance

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| Top 10 | 675 | 285 | 390 | 42.22 | -0.0014 | -0.0083 | -0.0096 |
| Top 20 | 1293 | 576 | 717 | 44.55 | -0.0008 | -0.0075 | -0.0086 |
| Top 50 | 2477 | 1109 | 1368 | 44.77 | -0.0013 | -0.0059 | -0.0096 |
| Top 100 | 3158 | 1381 | 1777 | 43.73 | -0.002 | -0.0072 | -0.0143 |

Ranking status: **Ranking inverted**
Score decile diagnosis: **Ranking flat/random**

## v2 Score Deciles

| decile | evaluated_count | success_count | failure_count | success_rate | avg_final_price_signal_score_v2 | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|---|
| D1 | 3107 | 1459 | 1648 | 46.96 | 21.46 | 0.0039 | 0.0089 | 0.0189 |
| D2 | 3106 | 1504 | 1602 | 48.42 | 26.51 | 0.0006 | 0.0023 | 0.0083 |
| D3 | 3107 | 1529 | 1578 | 49.21 | 28.79 | -0.0007 | 0.0011 | 0.002 |
| D4 | 3106 | 1506 | 1600 | 48.49 | 30.81 | 0.0006 | 0.0006 | 0.003 |
| D5 | 3107 | 1531 | 1576 | 49.28 | 32.72 | 0.0003 | -0.0024 | -0.0045 |
| D6 | 3106 | 1586 | 1520 | 51.06 | 34.56 | -0.0007 | -0.0023 | -0.002 |
| D7 | 3106 | 1595 | 1511 | 51.35 | 36.34 | -0.0016 | -0.004 | -0.0079 |
| D8 | 3107 | 1580 | 1527 | 50.85 | 38.05 | -0.0009 | -0.0041 | -0.0077 |
| D9 | 3106 | 1517 | 1589 | 48.84 | 44.06 | -0.0014 | -0.0078 | -0.0149 |
| D10 | 3107 | 1339 | 1768 | 43.1 | 67.13 | -0.003 | -0.0058 | -0.0143 |

## v2 Component Failure Associations

| component | success_avg | failure_avg | failure_minus_success |
|---|---|---|---|
| base_momentum_score | 41.312 | 41.8953 | 0.5833 |
| volume_confirmation_score | -1.0412 | -0.8887 | 0.1525 |
| liquidity_score | 2.1941 | 2.1246 | -0.0695 |
| overextension_penalty | 0.8914 | 0.7879 | -0.1035 |
| reversal_risk_penalty | 0.6861 | 0.6547 | -0.0314 |
| news_risk_penalty | 0.0869 | 0.1039 | 0.017 |
| attention_noise_penalty | 0.208 | 0.2166 | 0.0086 |
| market_regime_penalty | 0.0491 | 0.041 | -0.0082 |

## Benchmark-Adjusted Evaluation Audit

- Benchmark-adjusted evaluated cases: **23212**
- Benchmark-adjusted coverage: **36.02%**
- Benchmark-adjusted success rate: **52.69%**
- Benchmark rows available: **84**
- Benchmark status: **Partial**
- Latest market index file: `data/raw/market_index_20261207.csv`
- Latest market index date: **2026-12-07**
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