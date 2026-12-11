# Evaluation Integrity Audit - 2026-12-11

This report audits duplicate inflation, score-version drift, benchmark coverage, and learned-rule activation. It is not investment advice.

## Duplicate and Leakage Audit

- Total evaluation rows: **2499638**
- Unique evaluation keys: **68390**
- Duplicate rows by candidate key: **2431248**
- Duplicate rate: **97.26%**
- Exact same-day duplicate rows: **1075107**
- Same stock_code + signal_date repeated keys: **67087**
- Same candidate re-evaluated across multiple files: **67088**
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
| v2_conservative_ranker | 32276 | 15832 | 16444 | 49.05 | -0.0004 | -0.001 | -0.0005 |

## v2 Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits v2 performance above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| buy | 4337 | 1902 | 2435 | 43.86 | -0.0022 | -0.0028 | -0.0074 |
| avoid | 27939 | 13930 | 14009 | 49.86 | -0.0002 | -0.0007 | 0.0004 |

## v2 Rank Bucket Performance

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| Top 10 | 682 | 299 | 383 | 43.84 | -0.0007 | -0.0054 | -0.0056 |
| Top 20 | 1300 | 587 | 713 | 45.15 | -0.0003 | -0.0047 | -0.0041 |
| Top 50 | 2484 | 1123 | 1361 | 45.21 | -0.001 | -0.0031 | -0.0045 |
| Top 100 | 3310 | 1468 | 1842 | 44.35 | -0.0016 | -0.0043 | -0.0082 |

Ranking status: **Ranking inverted**
Score decile diagnosis: **Ranking flat/random**

## v2 Score Deciles

| decile | evaluated_count | success_count | failure_count | success_rate | avg_final_price_signal_score_v2 | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|---|
| D1 | 3228 | 1519 | 1709 | 47.06 | 21.66 | 0.0044 | 0.0103 | 0.0215 |
| D2 | 3228 | 1598 | 1630 | 49.5 | 26.64 | -0.0006 | 0.0011 | 0.0079 |
| D3 | 3227 | 1582 | 1645 | 49.02 | 28.95 | -0.0006 | 0.0014 | 0.0031 |
| D4 | 3228 | 1571 | 1657 | 48.67 | 31.02 | 0.0004 | -0.0004 | 0.0017 |
| D5 | 3227 | 1632 | 1595 | 50.57 | 32.95 | -0.0011 | -0.0038 | -0.005 |
| D6 | 3228 | 1638 | 1590 | 50.74 | 34.8 | -0.0008 | -0.0029 | -0.0026 |
| D7 | 3227 | 1689 | 1538 | 52.34 | 36.59 | -0.002 | -0.004 | -0.0084 |
| D8 | 3228 | 1639 | 1589 | 50.77 | 38.29 | -0.0012 | -0.0049 | -0.0078 |
| D9 | 3227 | 1563 | 1664 | 48.44 | 47.36 | -0.0006 | -0.0056 | -0.0117 |
| D10 | 3228 | 1401 | 1827 | 43.4 | 68.05 | -0.0024 | -0.0014 | -0.005 |

## v2 Component Failure Associations

| component | success_avg | failure_avg | failure_minus_success |
|---|---|---|---|
| base_momentum_score | 41.7769 | 42.3399 | 0.563 |
| volume_confirmation_score | -0.9688 | -0.8376 | 0.1312 |
| liquidity_score | 2.2082 | 2.1376 | -0.0706 |
| overextension_penalty | 0.8791 | 0.778 | -0.1011 |
| reversal_risk_penalty | 0.6823 | 0.6461 | -0.0362 |
| news_risk_penalty | 0.0832 | 0.0983 | 0.0151 |
| attention_noise_penalty | 0.1992 | 0.2163 | 0.0171 |
| market_regime_penalty | 0.0472 | 0.0386 | -0.0087 |

## Benchmark-Adjusted Evaluation Audit

- Benchmark-adjusted evaluated cases: **24434**
- Benchmark-adjusted coverage: **35.73%**
- Benchmark-adjusted success rate: **52.53%**
- Benchmark rows available: **90**
- Benchmark status: **Partial**
- Latest market index file: `data/raw/market_index_20261211.csv`
- Latest market index date: **2026-12-11**
- Latest price signal date: **2026-12-11**
- Latest candidate signal date: **2026-12-11**
- Finding: Benchmark-adjusted evaluation is partially available.

## Learning Loop Audit

- Active learned rules: **8**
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