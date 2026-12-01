# Evaluation Integrity Audit - 2026-12-01

This report audits duplicate inflation, score-version drift, benchmark coverage, and learned-rule activation. It is not investment advice.

## Duplicate and Leakage Audit

- Total evaluation rows: **1982945**
- Unique evaluation keys: **60620**
- Duplicate rows by candidate key: **1922325**
- Duplicate rate: **96.94%**
- Exact same-day duplicate rows: **836022**
- Same stock_code + signal_date repeated keys: **59356**
- Same candidate re-evaluated across multiple files: **59357**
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
| v2_conservative_ranker | 29507 | 14405 | 15102 | 48.82 | 0.0002 | -0.0022 | -0.0086 |

## v2 Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits v2 performance above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| buy | 3002 | 1315 | 1687 | 43.8 | -0.0013 | -0.0083 | -0.0176 |
| avoid | 26505 | 13090 | 13415 | 49.39 | 0.0004 | -0.0015 | -0.0076 |

## v2 Rank Bucket Performance

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| Top 10 | 658 | 280 | 378 | 42.55 | -0.0004 | -0.0062 | -0.0082 |
| Top 20 | 1257 | 556 | 701 | 44.23 | -0.0003 | -0.0054 | -0.0071 |
| Top 50 | 2344 | 1038 | 1306 | 44.28 | -0.0009 | -0.0051 | -0.0105 |
| Top 100 | 2879 | 1253 | 1626 | 43.52 | -0.001 | -0.0068 | -0.0149 |

Ranking status: **Ranking inverted**
Score decile diagnosis: **Ranking flat/random**

## v2 Score Deciles

| decile | evaluated_count | success_count | failure_count | success_rate | avg_final_price_signal_score_v2 | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|---|
| D1 | 2951 | 1362 | 1589 | 46.15 | 21.3 | 0.005 | 0.0072 | 0.0038 |
| D2 | 2951 | 1443 | 1508 | 48.9 | 26.33 | 0.0003 | -0.0008 | -0.0053 |
| D3 | 2950 | 1451 | 1499 | 49.19 | 28.57 | -0.0003 | 0.0 | -0.0052 |
| D4 | 2951 | 1439 | 1512 | 48.76 | 30.56 | 0.0 | 0.0004 | -0.0051 |
| D5 | 2951 | 1455 | 1496 | 49.31 | 32.44 | 0.0004 | -0.0039 | -0.01 |
| D6 | 2950 | 1494 | 1456 | 50.64 | 34.25 | -0.0003 | -0.0031 | -0.0091 |
| D7 | 2951 | 1502 | 1449 | 50.9 | 36.03 | -0.0014 | -0.0044 | -0.011 |
| D8 | 2950 | 1474 | 1476 | 49.97 | 37.77 | 0.0006 | -0.003 | -0.0097 |
| D9 | 2951 | 1490 | 1461 | 50.49 | 40.19 | -0.0008 | -0.0062 | -0.0162 |
| D10 | 2951 | 1295 | 1656 | 43.88 | 66.05 | -0.0014 | -0.0083 | -0.0175 |

## v2 Component Failure Associations

| component | success_avg | failure_avg | failure_minus_success |
|---|---|---|---|
| base_momentum_score | 40.7731 | 41.1211 | 0.348 |
| volume_confirmation_score | -1.0644 | -0.931 | 0.1334 |
| liquidity_score | 2.1893 | 2.1178 | -0.0715 |
| overextension_penalty | 0.838 | 0.7587 | -0.0793 |
| reversal_risk_penalty | 0.6832 | 0.665 | -0.0182 |
| news_risk_penalty | 0.0871 | 0.1024 | 0.0152 |
| attention_noise_penalty | 0.2013 | 0.2152 | 0.0138 |
| market_regime_penalty | 0.0483 | 0.0415 | -0.0069 |

## Benchmark-Adjusted Evaluation Audit

- Benchmark-adjusted evaluated cases: **22664**
- Benchmark-adjusted coverage: **37.39%**
- Benchmark-adjusted success rate: **51.99%**
- Benchmark rows available: **82**
- Benchmark status: **Partial**
- Latest market index file: `data/raw/market_index_20261201.csv`
- Latest market index date: **2026-12-01**
- Latest price signal date: **2026-12-01**
- Latest candidate signal date: **2026-12-01**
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