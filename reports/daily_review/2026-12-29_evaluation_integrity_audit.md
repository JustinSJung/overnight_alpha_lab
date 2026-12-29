# Evaluation Integrity Audit - 2026-12-29

This report audits duplicate inflation, score-version drift, benchmark coverage, and learned-rule activation. It is not investment advice.

## Duplicate and Leakage Audit

- Total evaluation rows: **3320584**
- Unique evaluation keys: **80480**
- Duplicate rows by candidate key: **3240104**
- Duplicate rate: **97.58%**
- Exact same-day duplicate rows: **1425732**
- Same stock_code + signal_date repeated keys: **79092**
- Same candidate re-evaluated across multiple files: **79093**
- Cumulative evaluated cases may be inflated: **True**

Recommended safe deduplication key: `candidate_id` when available; otherwise `stock_code + signal_date + prediction_date + score_version`.

### Duplicate Examples

| stock_code | signal_date | prediction_date | evaluation_date | score_version | candidate_id | source_file | prediction_result |
|---|---|---|---|---|---|---|---|
| 189330 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 020560 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 322780 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 189330 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 020560 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 322780 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 189330 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 020560 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 322780 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 189330 |  |  | 2026-07-20 |  | 36aaea07ab7c2d86 | data/predictions/price_candidate_evaluation_20260720.csv | success |
| 020560 |  |  | 2026-07-20 |  | fd0308f1ee2cdc9e | data/predictions/price_candidate_evaluation_20260720.csv | failure |
| 069460 |  |  | 2026-07-20 |  | 6ddc663d233d1452 | data/predictions/price_candidate_evaluation_20260720.csv | pending |

## v1 vs v2 Performance

| score_version | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| v1/unknown | 259 | 131 | 128 | 50.58 | -0.0136 | -0.0151 | -0.0326 |
| v2_conservative_ranker | 34152 | 16662 | 17490 | 48.79 | -0.0002 | -0.001 | -0.0008 |

## v2 Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits v2 performance above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| buy | 5717 | 2503 | 3214 | 43.78 | -0.0014 | -0.0025 | -0.0037 |
| avoid | 28435 | 14159 | 14276 | 49.79 | 0.0001 | -0.0008 | -0.0002 |

## v2 Rank Bucket Performance

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| Top 10 | 663 | 288 | 375 | 43.44 | -0.0007 | -0.0055 | -0.0053 |
| Top 20 | 1269 | 576 | 693 | 45.39 | 0.0001 | -0.0027 | -0.0023 |
| Top 50 | 2613 | 1187 | 1426 | 45.43 | -0.0004 | -0.0022 | -0.0032 |
| Top 100 | 3804 | 1698 | 2106 | 44.64 | -0.0008 | -0.0028 | -0.0051 |

Ranking status: **Ranking inverted**
Score decile diagnosis: **Ranking flat/random**

## v2 Score Deciles

| decile | evaluated_count | success_count | failure_count | success_rate | avg_final_price_signal_score_v2 | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|---|
| D1 | 3416 | 1622 | 1794 | 47.48 | 21.97 | 0.0028 | 0.0052 | 0.0106 |
| D2 | 3415 | 1695 | 1720 | 49.63 | 26.94 | -0.0005 | -0.0003 | 0.004 |
| D3 | 3415 | 1678 | 1737 | 49.14 | 29.36 | -0.0006 | 0.0004 | 0.0024 |
| D4 | 3415 | 1652 | 1763 | 48.37 | 31.51 | 0.0009 | -0.0019 | -0.0007 |
| D5 | 3415 | 1696 | 1719 | 49.66 | 33.51 | 0.0001 | -0.0012 | -0.0022 |
| D6 | 3415 | 1764 | 1651 | 51.65 | 35.39 | -0.0008 | -0.0014 | -0.0019 |
| D7 | 3415 | 1781 | 1634 | 52.15 | 37.19 | -0.0009 | -0.0028 | -0.0061 |
| D8 | 3415 | 1730 | 1685 | 50.66 | 38.84 | -0.0005 | -0.0022 | -0.0044 |
| D9 | 3415 | 1595 | 1820 | 46.71 | 54.92 | -0.0005 | -0.0052 | -0.0082 |
| D10 | 3416 | 1449 | 1967 | 42.42 | 69.6 | -0.0017 | -0.001 | -0.0021 |

## v2 Component Failure Associations

| component | success_avg | failure_avg | failure_minus_success |
|---|---|---|---|
| base_momentum_score | 42.797 | 43.5429 | 0.7459 |
| volume_confirmation_score | -0.9149 | -0.7689 | 0.146 |
| liquidity_score | 2.2206 | 2.1611 | -0.0596 |
| overextension_penalty | 0.9013 | 0.7994 | -0.1019 |
| reversal_risk_penalty | 0.6573 | 0.619 | -0.0383 |
| news_risk_penalty | 0.0848 | 0.0877 | 0.0028 |
| attention_noise_penalty | 0.2013 | 0.2084 | 0.007 |
| market_regime_penalty | 0.0448 | 0.0391 | -0.0057 |

## Benchmark-Adjusted Evaluation Audit

- Benchmark-adjusted evaluated cases: **21395**
- Benchmark-adjusted coverage: **26.58%**
- Benchmark-adjusted success rate: **52.67%**
- Benchmark rows available: **84**
- Benchmark status: **Partial**
- Latest market index file: `data/raw/market_index_20261229.csv`
- Latest market index date: **2026-12-29**
- Latest price signal date: **2026-12-28**
- Latest candidate signal date: **2026-12-28**
- Finding: Benchmark-adjusted evaluation is partially available.

## Learning Loop Audit

- Active learned rules: **6**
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