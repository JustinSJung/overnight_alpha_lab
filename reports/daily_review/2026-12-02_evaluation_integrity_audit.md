# Evaluation Integrity Audit - 2026-12-02

This report audits duplicate inflation, score-version drift, benchmark coverage, and learned-rule activation. It is not investment advice.

## Duplicate and Leakage Audit

- Total evaluation rows: **2044303**
- Unique evaluation keys: **61887**
- Duplicate rows by candidate key: **1982416**
- Duplicate rate: **96.97%**
- Exact same-day duplicate rows: **864388**
- Same stock_code + signal_date repeated keys: **60619**
- Same candidate re-evaluated across multiple files: **60620**
- Cumulative evaluated cases may be inflated: **True**

Recommended safe deduplication key: `candidate_id` when available; otherwise `stock_code + signal_date + prediction_date + score_version`.

### Duplicate Examples

| stock_code | signal_date | prediction_date | evaluation_date | score_version | candidate_id | source_file | prediction_result |
|---|---|---|---|---|---|---|---|
| 018260 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 013720 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 000720 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 018260 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 013720 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 000720 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 013720 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 018260 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 000720 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 018260 |  |  | 2026-07-20 |  | 476b1756c9ec8f64 | data/predictions/price_candidate_evaluation_20260720.csv | pending |
| 069460 |  |  | 2026-07-20 |  | 6ddc663d233d1452 | data/predictions/price_candidate_evaluation_20260720.csv | pending |
| 013720 |  |  | 2026-07-20 |  | 9fea8ac7ec222eec | data/predictions/price_candidate_evaluation_20260720.csv | success |

## v1 vs v2 Performance

| score_version | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| v1/unknown | 259 | 131 | 128 | 50.58 | -0.0136 | -0.0151 | -0.0326 |
| v2_conservative_ranker | 30850 | 15097 | 15753 | 48.94 | -0.0001 | -0.0015 | -0.0064 |

## v2 Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits v2 performance above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| buy | 3338 | 1435 | 1903 | 42.99 | -0.0019 | -0.009 | -0.0177 |
| avoid | 27512 | 13662 | 13850 | 49.66 | 0.0001 | -0.0006 | -0.0051 |

## v2 Rank Bucket Performance

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| Top 10 | 689 | 287 | 402 | 41.65 | -0.0009 | -0.0076 | -0.0103 |
| Top 20 | 1320 | 577 | 743 | 43.71 | -0.0007 | -0.0071 | -0.0089 |
| Top 50 | 2484 | 1095 | 1389 | 44.08 | -0.0011 | -0.0057 | -0.0101 |
| Top 100 | 3078 | 1334 | 1744 | 43.34 | -0.0015 | -0.0077 | -0.0154 |

Ranking status: **Ranking inverted**
Score decile diagnosis: **Ranking flat/random**

## v2 Score Deciles

| decile | evaluated_count | success_count | failure_count | success_rate | avg_final_price_signal_score_v2 | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|---|
| D1 | 3085 | 1445 | 1640 | 46.84 | 21.59 | 0.0043 | 0.0095 | 0.0077 |
| D2 | 3085 | 1510 | 1575 | 48.95 | 26.52 | 0.0004 | 0.0014 | -0.0021 |
| D3 | 3085 | 1517 | 1568 | 49.17 | 28.76 | -0.0012 | 0.0004 | -0.0041 |
| D4 | 3085 | 1514 | 1571 | 49.08 | 30.75 | 0.0002 | 0.0007 | -0.0028 |
| D5 | 3085 | 1511 | 1574 | 48.98 | 32.64 | 0.0007 | -0.002 | -0.0054 |
| D6 | 3085 | 1578 | 1507 | 51.15 | 34.45 | -0.0007 | -0.0032 | -0.0067 |
| D7 | 3085 | 1586 | 1499 | 51.41 | 36.2 | -0.0017 | -0.0041 | -0.0105 |
| D8 | 3085 | 1572 | 1513 | 50.96 | 37.9 | -0.0004 | -0.0033 | -0.0084 |
| D9 | 3085 | 1530 | 1555 | 49.59 | 41.6 | -0.0005 | -0.0067 | -0.015 |
| D10 | 3085 | 1334 | 1751 | 43.24 | 66.43 | -0.0019 | -0.0083 | -0.0168 |

## v2 Component Failure Associations

| component | success_avg | failure_avg | failure_minus_success |
|---|---|---|---|
| base_momentum_score | 40.9856 | 41.4342 | 0.4486 |
| volume_confirmation_score | -1.0714 | -0.9228 | 0.1486 |
| liquidity_score | 2.1882 | 2.1209 | -0.0673 |
| overextension_penalty | 0.8448 | 0.7422 | -0.1026 |
| reversal_risk_penalty | 0.668 | 0.6345 | -0.0335 |
| news_risk_penalty | 0.0894 | 0.1052 | 0.0158 |
| attention_noise_penalty | 0.2091 | 0.2144 | 0.0052 |
| market_regime_penalty | 0.0474 | 0.0409 | -0.0065 |

## Benchmark-Adjusted Evaluation Audit

- Benchmark-adjusted evaluated cases: **23316**
- Benchmark-adjusted coverage: **37.68%**
- Benchmark-adjusted success rate: **52.03%**
- Benchmark rows available: **82**
- Benchmark status: **Partial**
- Latest market index file: `data/raw/market_index_20261202.csv`
- Latest market index date: **2026-12-02**
- Latest price signal date: **2026-12-02**
- Latest candidate signal date: **2026-12-02**
- Finding: Benchmark-adjusted evaluation is partially available.

## Learning Loop Audit

- Active learned rules: **7**
- Eligible groups: **12**
- Groups close to activation: **3**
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