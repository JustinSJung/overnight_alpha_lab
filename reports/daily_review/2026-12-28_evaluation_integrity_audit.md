# Evaluation Integrity Audit - 2026-12-28

This report audits duplicate inflation, score-version drift, benchmark coverage, and learned-rule activation. It is not investment advice.

## Duplicate and Leakage Audit

- Total evaluation rows: **3240633**
- Unique evaluation keys: **79093**
- Duplicate rows by candidate key: **3161540**
- Duplicate rate: **97.56%**
- Exact same-day duplicate rows: **1392277**
- Same stock_code + signal_date repeated keys: **79092**
- Same candidate re-evaluated across multiple files: **79093**
- Cumulative evaluated cases may be inflated: **True**

Recommended safe deduplication key: `candidate_id` when available; otherwise `stock_code + signal_date + prediction_date + score_version`.

### Duplicate Examples

| stock_code | signal_date | prediction_date | evaluation_date | score_version | candidate_id | source_file | prediction_result |
|---|---|---|---|---|---|---|---|
| 004990 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 001470 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 066430 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 004990 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 001470 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 066430 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 001470 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 004990 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 066430 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 004990 |  |  | 2026-07-20 |  | 65698458accec52f | data/predictions/price_candidate_evaluation_20260720.csv | pending |
| 001470 |  |  | 2026-07-20 |  | dbc380342d6e7c72 | data/predictions/price_candidate_evaluation_20260720.csv | pending |
| 069460 |  |  | 2026-07-20 |  | 6ddc663d233d1452 | data/predictions/price_candidate_evaluation_20260720.csv | pending |

## v1 vs v2 Performance

| score_version | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| v1/unknown | 259 | 131 | 128 | 50.58 | -0.0136 | -0.0151 | -0.0326 |
| v2_conservative_ranker | 35768 | 17505 | 18263 | 48.94 | -0.0003 | -0.0011 | -0.0008 |

## v2 Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits v2 performance above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| buy | 5532 | 2459 | 3073 | 44.45 | -0.0015 | -0.0029 | -0.0048 |
| avoid | 30236 | 15046 | 15190 | 49.76 | -0.0 | -0.0008 | -0.0002 |

## v2 Rank Bucket Performance

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| Top 10 | 689 | 304 | 385 | 44.12 | -0.0005 | -0.0052 | -0.005 |
| Top 20 | 1317 | 601 | 716 | 45.63 | -0.0001 | -0.0032 | -0.0026 |
| Top 50 | 2674 | 1215 | 1459 | 45.44 | -0.0007 | -0.0026 | -0.0036 |
| Top 100 | 3839 | 1719 | 2120 | 44.78 | -0.001 | -0.0034 | -0.0065 |

Ranking status: **Ranking inverted**
Score decile diagnosis: **Ranking flat/random**

## v2 Score Deciles

| decile | evaluated_count | success_count | failure_count | success_rate | avg_final_price_signal_score_v2 | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|---|
| D1 | 3577 | 1673 | 1904 | 46.77 | 21.81 | 0.0032 | 0.0057 | 0.0131 |
| D2 | 3577 | 1784 | 1793 | 49.87 | 26.82 | -0.0008 | -0.0002 | 0.0043 |
| D3 | 3577 | 1757 | 1820 | 49.12 | 29.19 | -0.0004 | 0.0006 | 0.0029 |
| D4 | 3576 | 1731 | 1845 | 48.41 | 31.32 | 0.001 | -0.0002 | 0.0006 |
| D5 | 3577 | 1777 | 1800 | 49.68 | 33.29 | -0.0001 | -0.0029 | -0.0046 |
| D6 | 3577 | 1831 | 1746 | 51.19 | 35.16 | -0.001 | -0.0012 | -0.0008 |
| D7 | 3576 | 1869 | 1707 | 52.27 | 36.96 | -0.0006 | -0.0024 | -0.0058 |
| D8 | 3577 | 1839 | 1738 | 51.41 | 38.63 | -0.0016 | -0.0036 | -0.0066 |
| D9 | 3577 | 1676 | 1901 | 46.85 | 51.96 | -0.0007 | -0.0056 | -0.0098 |
| D10 | 3577 | 1568 | 2009 | 43.84 | 68.93 | -0.0014 | -0.0013 | -0.0028 |

## v2 Component Failure Associations

| component | success_avg | failure_avg | failure_minus_success |
|---|---|---|---|
| base_momentum_score | 42.4299 | 43.0117 | 0.5818 |
| volume_confirmation_score | -0.9392 | -0.8089 | 0.1303 |
| liquidity_score | 2.2159 | 2.1506 | -0.0654 |
| overextension_penalty | 0.8763 | 0.7863 | -0.0899 |
| reversal_risk_penalty | 0.6548 | 0.6314 | -0.0235 |
| news_risk_penalty | 0.0817 | 0.0869 | 0.0051 |
| attention_noise_penalty | 0.2073 | 0.2205 | 0.0132 |
| market_regime_penalty | 0.0472 | 0.0417 | -0.0055 |

## Benchmark-Adjusted Evaluation Audit

- Benchmark-adjusted evaluated cases: **21819**
- Benchmark-adjusted coverage: **27.59%**
- Benchmark-adjusted success rate: **52.55%**
- Benchmark rows available: **84**
- Benchmark status: **Partial**
- Latest market index file: `data/raw/market_index_20261228.csv`
- Latest market index date: **2026-12-28**
- Latest price signal date: **2026-12-24**
- Latest candidate signal date: **2026-12-24**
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