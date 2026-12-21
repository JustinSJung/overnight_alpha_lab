# Evaluation Integrity Audit - 2026-12-21

This report audits duplicate inflation, score-version drift, benchmark coverage, and learned-rule activation. It is not investment advice.

## Duplicate and Leakage Audit

- Total evaluation rows: **2930489**
- Unique evaluation keys: **75003**
- Duplicate rows by candidate key: **2855486**
- Duplicate rate: **97.44%**
- Exact same-day duplicate rows: **1264427**
- Same stock_code + signal_date repeated keys: **73661**
- Same candidate re-evaluated across multiple files: **73662**
- Cumulative evaluated cases may be inflated: **True**

Recommended safe deduplication key: `candidate_id` when available; otherwise `stock_code + signal_date + prediction_date + score_version`.

### Duplicate Examples

| stock_code | signal_date | prediction_date | evaluation_date | score_version | candidate_id | source_file | prediction_result |
|---|---|---|---|---|---|---|---|
| 038530 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 419540 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 101970 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 038530 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 419540 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 101970 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 419540 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 101970 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 038530 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 038530 |  |  | 2026-07-20 |  | a21abe17269c1a0d | data/predictions/price_candidate_evaluation_20260720.csv | failure |
| 419540 |  |  | 2026-07-20 |  | fc9e96db954ab6fd | data/predictions/price_candidate_evaluation_20260720.csv | success |
| 101970 |  |  | 2026-07-20 |  | dd1b5a251ebc1581 | data/predictions/price_candidate_evaluation_20260720.csv | pending |

## v1 vs v2 Performance

| score_version | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| v1/unknown | 259 | 131 | 128 | 50.58 | -0.0136 | -0.0151 | -0.0326 |
| v2_conservative_ranker | 32557 | 15864 | 16693 | 48.73 | -0.0001 | -0.0004 | 0.0001 |

## v2 Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits v2 performance above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| buy | 4845 | 2126 | 2719 | 43.88 | -0.0019 | -0.0038 | -0.0072 |
| avoid | 27712 | 13738 | 13974 | 49.57 | 0.0002 | 0.0002 | 0.0013 |

## v2 Rank Bucket Performance

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| Top 10 | 652 | 291 | 361 | 44.63 | -0.001 | -0.0059 | -0.0064 |
| Top 20 | 1247 | 568 | 679 | 45.55 | -0.0004 | -0.0038 | -0.0046 |
| Top 50 | 2474 | 1126 | 1348 | 45.51 | -0.0009 | -0.0035 | -0.0055 |
| Top 100 | 3472 | 1554 | 1918 | 44.76 | -0.0014 | -0.0046 | -0.009 |

Ranking status: **Ranking inverted**
Score decile diagnosis: **Ranking flat/random**

## v2 Score Deciles

| decile | evaluated_count | success_count | failure_count | success_rate | avg_final_price_signal_score_v2 | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|---|
| D1 | 3256 | 1516 | 1740 | 46.56 | 21.59 | 0.0045 | 0.0087 | 0.0168 |
| D2 | 3256 | 1621 | 1635 | 49.79 | 26.64 | -0.0006 | 0.002 | 0.0081 |
| D3 | 3255 | 1597 | 1658 | 49.06 | 29.02 | -0.0003 | 0.0022 | 0.0056 |
| D4 | 3256 | 1583 | 1673 | 48.62 | 31.13 | 0.0006 | -0.0005 | 0.0012 |
| D5 | 3256 | 1631 | 1625 | 50.09 | 33.11 | -0.0009 | -0.0025 | -0.0046 |
| D6 | 3255 | 1626 | 1629 | 49.95 | 34.99 | 0.0001 | 0.0003 | 0.0014 |
| D7 | 3256 | 1686 | 1570 | 51.78 | 36.81 | -0.0005 | -0.003 | -0.0062 |
| D8 | 3255 | 1658 | 1597 | 50.94 | 38.51 | -0.0013 | -0.0025 | -0.0062 |
| D9 | 3256 | 1540 | 1716 | 47.3 | 50.61 | -0.0008 | -0.0065 | -0.0112 |
| D10 | 3256 | 1406 | 1850 | 43.18 | 68.62 | -0.0021 | -0.0022 | -0.0051 |

## v2 Component Failure Associations

| component | success_avg | failure_avg | failure_minus_success |
|---|---|---|---|
| base_momentum_score | 42.2442 | 42.8157 | 0.5715 |
| volume_confirmation_score | -0.9476 | -0.8173 | 0.1303 |
| liquidity_score | 2.2148 | 2.1463 | -0.0685 |
| overextension_penalty | 0.8848 | 0.7875 | -0.0973 |
| reversal_risk_penalty | 0.6874 | 0.6515 | -0.0359 |
| news_risk_penalty | 0.0852 | 0.0903 | 0.0051 |
| attention_noise_penalty | 0.205 | 0.2193 | 0.0143 |
| market_regime_penalty | 0.0459 | 0.0397 | -0.0062 |

## Benchmark-Adjusted Evaluation Audit

- Benchmark-adjusted evaluated cases: **21607**
- Benchmark-adjusted coverage: **28.81%**
- Benchmark-adjusted success rate: **54.65%**
- Benchmark rows available: **86**
- Benchmark status: **Partial**
- Latest market index file: `data/raw/market_index_20261221.csv`
- Latest market index date: **2026-12-21**
- Latest price signal date: **2026-12-18**
- Latest candidate signal date: **2026-12-18**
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