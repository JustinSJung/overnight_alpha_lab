# Evaluation Integrity Audit - 2026-12-15

This report audits duplicate inflation, score-version drift, benchmark coverage, and learned-rule activation. It is not investment advice.

## Duplicate and Leakage Audit

- Total evaluation rows: **2639284**
- Unique evaluation keys: **71009**
- Duplicate rows by candidate key: **2568275**
- Duplicate rate: **97.31%**
- Exact same-day duplicate rows: **1136635**
- Same stock_code + signal_date repeated keys: **69694**
- Same candidate re-evaluated across multiple files: **69695**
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
| v2_conservative_ranker | 33011 | 16171 | 16840 | 48.99 | -0.0002 | -0.0011 | -0.0003 |

## v2 Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits v2 performance above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| buy | 4695 | 2107 | 2588 | 44.88 | -0.0014 | -0.0032 | -0.0041 |
| avoid | 28316 | 14064 | 14252 | 49.67 | 0.0 | -0.0007 | 0.0002 |

## v2 Rank Bucket Performance

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| Top 10 | 688 | 311 | 377 | 45.2 | 0.0004 | -0.0032 | -0.0018 |
| Top 20 | 1318 | 605 | 713 | 45.9 | 0.0002 | -0.0033 | -0.0017 |
| Top 50 | 2535 | 1161 | 1374 | 45.8 | -0.0002 | -0.0023 | -0.0024 |
| Top 100 | 3452 | 1561 | 1891 | 45.22 | -0.0008 | -0.0039 | -0.0063 |

Ranking status: **Ranking inverted**
Score decile diagnosis: **Ranking flat/random**

## v2 Score Deciles

| decile | evaluated_count | success_count | failure_count | success_rate | avg_final_price_signal_score_v2 | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|---|
| D1 | 3302 | 1556 | 1746 | 47.12 | 21.58 | 0.0039 | 0.0078 | 0.0174 |
| D2 | 3301 | 1617 | 1684 | 48.99 | 26.64 | -0.0 | 0.0013 | 0.0074 |
| D3 | 3301 | 1622 | 1679 | 49.14 | 28.95 | -0.0007 | 0.0008 | 0.0021 |
| D4 | 3301 | 1609 | 1692 | 48.74 | 31.04 | 0.0004 | -0.0007 | 0.0011 |
| D5 | 3301 | 1663 | 1638 | 50.38 | 33.0 | -0.0006 | -0.003 | -0.0046 |
| D6 | 3301 | 1666 | 1635 | 50.47 | 34.87 | 0.0001 | -0.0012 | -0.0005 |
| D7 | 3301 | 1710 | 1591 | 51.8 | 36.69 | -0.0013 | -0.0042 | -0.0081 |
| D8 | 3301 | 1683 | 1618 | 50.98 | 38.41 | -0.0016 | -0.004 | -0.0072 |
| D9 | 3301 | 1593 | 1708 | 48.26 | 49.13 | -0.0002 | -0.0058 | -0.0101 |
| D10 | 3301 | 1452 | 1849 | 43.99 | 68.32 | -0.0016 | -0.0018 | -0.0015 |

## v2 Component Failure Associations

| component | success_avg | failure_avg | failure_minus_success |
|---|---|---|---|
| base_momentum_score | 42.067 | 42.5439 | 0.4769 |
| volume_confirmation_score | -0.9557 | -0.8356 | 0.1202 |
| liquidity_score | 2.2119 | 2.1435 | -0.0684 |
| overextension_penalty | 0.8754 | 0.8005 | -0.075 |
| reversal_risk_penalty | 0.6842 | 0.6525 | -0.0317 |
| news_risk_penalty | 0.0848 | 0.0943 | 0.0095 |
| attention_noise_penalty | 0.2022 | 0.2221 | 0.02 |
| market_regime_penalty | 0.048 | 0.041 | -0.007 |

## Benchmark-Adjusted Evaluation Audit

- Benchmark-adjusted evaluated cases: **23227**
- Benchmark-adjusted coverage: **32.71%**
- Benchmark-adjusted success rate: **54.29%**
- Benchmark rows available: **86**
- Benchmark status: **Partial**
- Latest market index file: `data/raw/market_index_20261215.csv`
- Latest market index date: **2026-12-15**
- Latest price signal date: **2026-12-15**
- Latest candidate signal date: **2026-12-15**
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