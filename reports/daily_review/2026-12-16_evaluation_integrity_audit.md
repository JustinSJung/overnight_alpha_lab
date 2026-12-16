# Evaluation Integrity Audit - 2026-12-16

This report audits duplicate inflation, score-version drift, benchmark coverage, and learned-rule activation. It is not investment advice.

## Duplicate and Leakage Audit

- Total evaluation rows: **2711078**
- Unique evaluation keys: **72323**
- Duplicate rows by candidate key: **2638755**
- Duplicate rate: **97.33%**
- Exact same-day duplicate rows: **1169567**
- Same stock_code + signal_date repeated keys: **71008**
- Same candidate re-evaluated across multiple files: **71009**
- Cumulative evaluated cases may be inflated: **True**

Recommended safe deduplication key: `candidate_id` when available; otherwise `stock_code + signal_date + prediction_date + score_version`.

### Duplicate Examples

| stock_code | signal_date | prediction_date | evaluation_date | score_version | candidate_id | source_file | prediction_result |
|---|---|---|---|---|---|---|---|
| 101970 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 000720 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 321370 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 101970 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 000720 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 321370 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 101970 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 321370 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 000720 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 101970 |  |  | 2026-07-20 |  | dd1b5a251ebc1581 | data/predictions/price_candidate_evaluation_20260720.csv | pending |
| 069460 |  |  | 2026-07-20 |  | 6ddc663d233d1452 | data/predictions/price_candidate_evaluation_20260720.csv | pending |
| 000720 |  |  | 2026-07-20 |  | 03e8ccf2ee7fbf0d | data/predictions/price_candidate_evaluation_20260720.csv | success |

## v1 vs v2 Performance

| score_version | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| v1/unknown | 259 | 131 | 128 | 50.58 | -0.0136 | -0.0151 | -0.0326 |
| v2_conservative_ranker | 33493 | 16407 | 17086 | 48.99 | -0.0002 | -0.0009 | -0.0004 |

## v2 Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits v2 performance above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| buy | 4870 | 2158 | 2712 | 44.31 | -0.0015 | -0.003 | -0.0051 |
| avoid | 28623 | 14249 | 14374 | 49.78 | -0.0 | -0.0005 | 0.0003 |

## v2 Rank Bucket Performance

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| Top 10 | 698 | 314 | 384 | 44.99 | 0.0004 | -0.0032 | -0.0024 |
| Top 20 | 1338 | 612 | 726 | 45.74 | 0.0001 | -0.0034 | -0.0023 |
| Top 50 | 2585 | 1177 | 1408 | 45.53 | -0.0003 | -0.0023 | -0.0031 |
| Top 100 | 3552 | 1595 | 1957 | 44.9 | -0.0009 | -0.0037 | -0.0068 |

Ranking status: **Ranking inverted**
Score decile diagnosis: **Ranking flat/random**

## v2 Score Deciles

| decile | evaluated_count | success_count | failure_count | success_rate | avg_final_price_signal_score_v2 | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|---|
| D1 | 3350 | 1578 | 1772 | 47.1 | 21.59 | 0.0038 | 0.008 | 0.0172 |
| D2 | 3349 | 1649 | 1700 | 49.24 | 26.66 | -0.0003 | 0.0014 | 0.0069 |
| D3 | 3349 | 1643 | 1706 | 49.06 | 28.99 | -0.0006 | 0.001 | 0.0025 |
| D4 | 3349 | 1641 | 1708 | 49.0 | 31.08 | 0.0002 | -0.0006 | 0.001 |
| D5 | 3350 | 1694 | 1656 | 50.57 | 33.05 | -0.001 | -0.0038 | -0.006 |
| D6 | 3349 | 1687 | 1662 | 50.37 | 34.93 | 0.0004 | -0.0002 | 0.0002 |
| D7 | 3349 | 1747 | 1602 | 52.16 | 36.74 | -0.0013 | -0.0032 | -0.0071 |
| D8 | 3349 | 1708 | 1641 | 51.0 | 38.46 | -0.0014 | -0.0036 | -0.0068 |
| D9 | 3349 | 1611 | 1738 | 48.1 | 49.85 | -0.0005 | -0.0058 | -0.0105 |
| D10 | 3350 | 1449 | 1901 | 43.25 | 68.47 | -0.0018 | -0.002 | -0.003 |

## v2 Component Failure Associations

| component | success_avg | failure_avg | failure_minus_success |
|---|---|---|---|
| base_momentum_score | 42.1404 | 42.7091 | 0.5687 |
| volume_confirmation_score | -0.9545 | -0.8203 | 0.1342 |
| liquidity_score | 2.2125 | 2.1467 | -0.0657 |
| overextension_penalty | 0.8789 | 0.806 | -0.073 |
| reversal_risk_penalty | 0.6873 | 0.654 | -0.0333 |
| news_risk_penalty | 0.0856 | 0.0939 | 0.0082 |
| attention_noise_penalty | 0.2039 | 0.221 | 0.0172 |
| market_regime_penalty | 0.0478 | 0.0409 | -0.0069 |

## Benchmark-Adjusted Evaluation Audit

- Benchmark-adjusted evaluated cases: **23114**
- Benchmark-adjusted coverage: **31.96%**
- Benchmark-adjusted success rate: **54.11%**
- Benchmark rows available: **86**
- Benchmark status: **Partial**
- Latest market index file: `data/raw/market_index_20261216.csv`
- Latest market index date: **2026-12-16**
- Latest price signal date: **2026-12-16**
- Latest candidate signal date: **2026-12-16**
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