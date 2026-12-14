# Evaluation Integrity Audit - 2026-12-14

This report audits duplicate inflation, score-version drift, benchmark coverage, and learned-rule activation. It is not investment advice.

## Duplicate and Leakage Audit

- Total evaluation rows: **2568804**
- Unique evaluation keys: **69695**
- Duplicate rows by candidate key: **2499109**
- Duplicate rate: **97.29%**
- Exact same-day duplicate rows: **1105702**
- Same stock_code + signal_date repeated keys: **68389**
- Same candidate re-evaluated across multiple files: **68390**
- Cumulative evaluated cases may be inflated: **True**

Recommended safe deduplication key: `candidate_id` when available; otherwise `stock_code + signal_date + prediction_date + score_version`.

### Duplicate Examples

| stock_code | signal_date | prediction_date | evaluation_date | score_version | candidate_id | source_file | prediction_result |
|---|---|---|---|---|---|---|---|
| 276730 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 115480 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 001470 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 276730 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 115480 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 001470 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 276730 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 001470 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 115480 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 276730 |  |  | 2026-07-20 |  | ab2530577956c747 | data/predictions/price_candidate_evaluation_20260720.csv | pending |
| 115480 |  |  | 2026-07-20 |  | 99324e77405de44c | data/predictions/price_candidate_evaluation_20260720.csv | pending |
| 001470 |  |  | 2026-07-20 |  | dbc380342d6e7c72 | data/predictions/price_candidate_evaluation_20260720.csv | pending |

## v1 vs v2 Performance

| score_version | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| v1/unknown | 259 | 131 | 128 | 50.58 | -0.0136 | -0.0151 | -0.0326 |
| v2_conservative_ranker | 32447 | 15897 | 16550 | 48.99 | -0.0003 | -0.001 | -0.0003 |

## v2 Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits v2 performance above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| buy | 4456 | 1984 | 2472 | 44.52 | -0.0018 | -0.0028 | -0.005 |
| avoid | 27991 | 13913 | 14078 | 49.71 | -0.0 | -0.0008 | 0.0004 |

## v2 Rank Bucket Performance

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| Top 10 | 693 | 310 | 383 | 44.73 | 0.0006 | -0.0034 | -0.0026 |
| Top 20 | 1301 | 591 | 710 | 45.43 | -0.0 | -0.0034 | -0.002 |
| Top 50 | 2473 | 1128 | 1345 | 45.61 | -0.0007 | -0.0028 | -0.0036 |
| Top 100 | 3337 | 1493 | 1844 | 44.74 | -0.0014 | -0.0042 | -0.0076 |

Ranking status: **Ranking inverted**
Score decile diagnosis: **Ranking flat/random**

## v2 Score Deciles

| decile | evaluated_count | success_count | failure_count | success_rate | avg_final_price_signal_score_v2 | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|---|
| D1 | 3245 | 1531 | 1714 | 47.18 | 21.6 | 0.0036 | 0.0082 | 0.0177 |
| D2 | 3245 | 1599 | 1646 | 49.28 | 26.64 | -0.0005 | 0.0009 | 0.0072 |
| D3 | 3244 | 1585 | 1659 | 48.86 | 28.97 | -0.0004 | 0.0016 | 0.0026 |
| D4 | 3245 | 1581 | 1664 | 48.72 | 31.05 | 0.0001 | -0.0012 | 0.0012 |
| D5 | 3245 | 1634 | 1611 | 50.35 | 33.0 | -0.0008 | -0.0031 | -0.0047 |
| D6 | 3244 | 1644 | 1600 | 50.68 | 34.85 | -0.0002 | -0.0022 | -0.0004 |
| D7 | 3245 | 1664 | 1581 | 51.28 | 36.63 | -0.001 | -0.0034 | -0.0077 |
| D8 | 3244 | 1672 | 1572 | 51.54 | 38.33 | -0.0015 | -0.0048 | -0.0074 |
| D9 | 3245 | 1568 | 1677 | 48.32 | 48.0 | -0.0001 | -0.0051 | -0.0101 |
| D10 | 3245 | 1419 | 1826 | 43.73 | 68.18 | -0.0022 | -0.0014 | -0.0023 |

## v2 Component Failure Associations

| component | success_avg | failure_avg | failure_minus_success |
|---|---|---|---|
| base_momentum_score | 41.8955 | 42.3832 | 0.4877 |
| volume_confirmation_score | -0.9657 | -0.8384 | 0.1272 |
| liquidity_score | 2.2093 | 2.1387 | -0.0707 |
| overextension_penalty | 0.8567 | 0.7786 | -0.0781 |
| reversal_risk_penalty | 0.6794 | 0.6421 | -0.0373 |
| news_risk_penalty | 0.0864 | 0.0953 | 0.0089 |
| attention_noise_penalty | 0.2044 | 0.2198 | 0.0155 |
| market_regime_penalty | 0.0492 | 0.0402 | -0.0089 |

## Benchmark-Adjusted Evaluation Audit

- Benchmark-adjusted evaluated cases: **23377**
- Benchmark-adjusted coverage: **33.54%**
- Benchmark-adjusted success rate: **54.21%**
- Benchmark rows available: **86**
- Benchmark status: **Partial**
- Latest market index file: `data/raw/market_index_20261214.csv`
- Latest market index date: **2026-12-14**
- Latest price signal date: **2026-12-14**
- Latest candidate signal date: **2026-12-14**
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