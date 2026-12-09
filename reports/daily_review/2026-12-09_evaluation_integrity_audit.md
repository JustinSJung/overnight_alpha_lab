# Evaluation Integrity Audit - 2026-12-09

This report audits duplicate inflation, score-version drift, benchmark coverage, and learned-rule activation. It is not investment advice.

## Duplicate and Leakage Audit

- Total evaluation rows: **2365218**
- Unique evaluation keys: **65791**
- Duplicate rows by candidate key: **2299427**
- Duplicate rate: **97.22%**
- Exact same-day duplicate rows: **1014039**
- Same stock_code + signal_date repeated keys: **65726**
- Same candidate re-evaluated across multiple files: **65727**
- Cumulative evaluated cases may be inflated: **True**

Recommended safe deduplication key: `candidate_id` when available; otherwise `stock_code + signal_date + prediction_date + score_version`.

### Duplicate Examples

| stock_code | signal_date | prediction_date | evaluation_date | score_version | candidate_id | source_file | prediction_result |
|---|---|---|---|---|---|---|---|
| 006730 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 088790 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 018260 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 006730 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 088790 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 018260 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 088790 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 006730 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 018260 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 006730 |  |  | 2026-07-20 |  | dde001888090afdc | data/predictions/price_candidate_evaluation_20260720.csv | failure |
| 088790 |  |  | 2026-07-20 |  | 995995047c138c16 | data/predictions/price_candidate_evaluation_20260720.csv | pending |
| 018260 |  |  | 2026-07-20 |  | 476b1756c9ec8f64 | data/predictions/price_candidate_evaluation_20260720.csv | pending |

## v1 vs v2 Performance

| score_version | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| v1/unknown | 259 | 131 | 128 | 50.58 | -0.0136 | -0.0151 | -0.0326 |
| v2_conservative_ranker | 31729 | 15514 | 16215 | 48.9 | -0.0001 | -0.0012 | -0.0009 |

## v2 Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits v2 performance above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| buy | 4045 | 1800 | 2245 | 44.5 | -0.0016 | -0.0056 | -0.0125 |
| avoid | 27684 | 13714 | 13970 | 49.54 | 0.0001 | -0.0005 | 0.0005 |

## v2 Rank Bucket Performance

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| Top 10 | 699 | 301 | 398 | 43.06 | -0.0006 | -0.0061 | -0.0081 |
| Top 20 | 1339 | 597 | 742 | 44.59 | -0.0003 | -0.0053 | -0.007 |
| Top 50 | 2567 | 1154 | 1413 | 44.96 | -0.0008 | -0.004 | -0.0082 |
| Top 100 | 3315 | 1465 | 1850 | 44.19 | -0.0013 | -0.0055 | -0.0122 |

Ranking status: **Ranking inverted**
Score decile diagnosis: **Ranking flat/random**

## v2 Score Deciles

| decile | evaluated_count | success_count | failure_count | success_rate | avg_final_price_signal_score_v2 | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|---|
| D1 | 3173 | 1497 | 1676 | 47.18 | 21.63 | 0.0041 | 0.0092 | 0.0197 |
| D2 | 3173 | 1546 | 1627 | 48.72 | 26.61 | 0.0003 | 0.002 | 0.0077 |
| D3 | 3173 | 1547 | 1626 | 48.76 | 28.89 | -0.0006 | 0.0014 | 0.0027 |
| D4 | 3173 | 1548 | 1625 | 48.79 | 30.92 | 0.0003 | -0.0001 | 0.0022 |
| D5 | 3173 | 1573 | 1600 | 49.57 | 32.84 | -0.0001 | -0.0028 | -0.0039 |
| D6 | 3172 | 1617 | 1555 | 50.98 | 34.69 | -0.0005 | -0.0025 | -0.0021 |
| D7 | 3173 | 1618 | 1555 | 50.99 | 36.47 | -0.0013 | -0.0032 | -0.0075 |
| D8 | 3173 | 1620 | 1553 | 51.06 | 38.18 | -0.001 | -0.0047 | -0.0068 |
| D9 | 3173 | 1537 | 1636 | 48.44 | 45.81 | -0.0004 | -0.0072 | -0.0132 |
| D10 | 3173 | 1411 | 1762 | 44.47 | 67.47 | -0.0016 | -0.0038 | -0.0104 |

## v2 Component Failure Associations

| component | success_avg | failure_avg | failure_minus_success |
|---|---|---|---|
| base_momentum_score | 41.5975 | 42.0228 | 0.4253 |
| volume_confirmation_score | -0.9979 | -0.8751 | 0.1229 |
| liquidity_score | 2.2036 | 2.1354 | -0.0683 |
| overextension_penalty | 0.8721 | 0.776 | -0.0961 |
| reversal_risk_penalty | 0.6754 | 0.6383 | -0.0371 |
| news_risk_penalty | 0.0902 | 0.1058 | 0.0155 |
| attention_noise_penalty | 0.1985 | 0.215 | 0.0165 |
| market_regime_penalty | 0.0467 | 0.0387 | -0.0079 |

## Benchmark-Adjusted Evaluation Audit

- Benchmark-adjusted evaluated cases: **23516**
- Benchmark-adjusted coverage: **35.74%**
- Benchmark-adjusted success rate: **52.94%**
- Benchmark rows available: **86**
- Benchmark status: **Partial**
- Latest market index file: `data/raw/market_index_20261209.csv`
- Latest market index date: **2026-12-09**
- Latest price signal date: **2026-12-09**
- Latest candidate signal date: **2026-12-09**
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