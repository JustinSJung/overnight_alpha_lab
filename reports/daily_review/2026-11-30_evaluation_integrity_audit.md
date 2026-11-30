# Evaluation Integrity Audit - 2026-11-30

This report audits duplicate inflation, score-version drift, benchmark coverage, and learned-rule activation. It is not investment advice.

## Duplicate and Leakage Audit

- Total evaluation rows: **1922854**
- Unique evaluation keys: **59357**
- Duplicate rows by candidate key: **1863497**
- Duplicate rate: **96.91%**
- Exact same-day duplicate rows: **809189**
- Same stock_code + signal_date repeated keys: **58109**
- Same candidate re-evaluated across multiple files: **58110**
- Cumulative evaluated cases may be inflated: **True**

Recommended safe deduplication key: `candidate_id` when available; otherwise `stock_code + signal_date + prediction_date + score_version`.

### Duplicate Examples

| stock_code | signal_date | prediction_date | evaluation_date | score_version | candidate_id | source_file | prediction_result |
|---|---|---|---|---|---|---|---|
| 003490 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 288980 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 064400 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 003490 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 288980 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 064400 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 003490 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 288980 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 064400 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 003490 |  |  | 2026-07-20 |  | 3234aec8921157e1 | data/predictions/price_candidate_evaluation_20260720.csv | failure |
| 288980 |  |  | 2026-07-20 |  | 333a787914ba462d | data/predictions/price_candidate_evaluation_20260720.csv | failure |
| 069460 |  |  | 2026-07-20 |  | 6ddc663d233d1452 | data/predictions/price_candidate_evaluation_20260720.csv | pending |

## v1 vs v2 Performance

| score_version | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| v1/unknown | 259 | 131 | 128 | 50.58 | -0.0136 | -0.0151 | -0.0326 |
| v2_conservative_ranker | 28710 | 14284 | 14426 | 49.75 | -0.001 | -0.0082 | -0.0159 |

## v2 Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits v2 performance above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| buy | 2909 | 1247 | 1662 | 42.87 | -0.0022 | -0.0109 | -0.0201 |
| avoid | 25801 | 13037 | 12764 | 50.53 | -0.0008 | -0.0079 | -0.0154 |

## v2 Rank Bucket Performance

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| Top 10 | 663 | 282 | 381 | 42.53 | -0.0005 | -0.0077 | -0.0098 |
| Top 20 | 1267 | 555 | 712 | 43.8 | -0.0007 | -0.0075 | -0.0095 |
| Top 50 | 2321 | 1021 | 1300 | 43.99 | -0.0012 | -0.0076 | -0.0127 |
| Top 100 | 2828 | 1213 | 1615 | 42.89 | -0.0017 | -0.0093 | -0.0174 |

Ranking status: **Ranking inverted**
Score decile diagnosis: **Ranking flat/random**

## v2 Score Deciles

| decile | evaluated_count | success_count | failure_count | success_rate | avg_final_price_signal_score_v2 | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|---|
| D1 | 2871 | 1386 | 1485 | 48.28 | 21.49 | 0.0018 | -0.0064 | -0.0103 |
| D2 | 2871 | 1433 | 1438 | 49.91 | 26.49 | -0.0017 | -0.0097 | -0.0192 |
| D3 | 2871 | 1429 | 1442 | 49.77 | 28.71 | -0.0014 | -0.0063 | -0.0158 |
| D4 | 2871 | 1432 | 1439 | 49.88 | 30.67 | -0.0007 | -0.0058 | -0.0126 |
| D5 | 2871 | 1431 | 1440 | 49.84 | 32.55 | -0.0003 | -0.0092 | -0.0159 |
| D6 | 2871 | 1501 | 1370 | 52.28 | 34.35 | -0.001 | -0.0092 | -0.0159 |
| D7 | 2871 | 1491 | 1380 | 51.93 | 36.1 | -0.0028 | -0.0084 | -0.0158 |
| D8 | 2871 | 1483 | 1388 | 51.65 | 37.8 | -0.0004 | -0.0068 | -0.0139 |
| D9 | 2871 | 1466 | 1405 | 51.06 | 40.17 | -0.001 | -0.0097 | -0.0195 |
| D10 | 2871 | 1232 | 1639 | 42.91 | 65.95 | -0.0022 | -0.0109 | -0.0201 |

## v2 Component Failure Associations

| component | success_avg | failure_avg | failure_minus_success |
|---|---|---|---|
| base_momentum_score | 40.6041 | 41.1767 | 0.5726 |
| volume_confirmation_score | -1.0983 | -0.9468 | 0.1515 |
| liquidity_score | 2.1829 | 2.1157 | -0.0672 |
| overextension_penalty | 0.779 | 0.6892 | -0.0898 |
| reversal_risk_penalty | 0.6495 | 0.627 | -0.0225 |
| news_risk_penalty | 0.0892 | 0.1091 | 0.0199 |
| attention_noise_penalty | 0.2009 | 0.2184 | 0.0174 |
| market_regime_penalty | 0.0461 | 0.0402 | -0.0059 |

## Benchmark-Adjusted Evaluation Audit

- Benchmark-adjusted evaluated cases: **21715**
- Benchmark-adjusted coverage: **36.58%**
- Benchmark-adjusted success rate: **51.65%**
- Benchmark rows available: **82**
- Benchmark status: **Partial**
- Latest market index file: `data/raw/market_index_20261130.csv`
- Latest market index date: **2026-11-30**
- Latest price signal date: **2026-11-27**
- Latest candidate signal date: **2026-11-27**
- Finding: Benchmark-adjusted evaluation is partially available.

## Learning Loop Audit

- Active learned rules: **8**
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