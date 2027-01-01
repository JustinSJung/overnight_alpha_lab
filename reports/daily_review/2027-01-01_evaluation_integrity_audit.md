# Evaluation Integrity Audit - 2027-01-01

This report audits duplicate inflation, score-version drift, benchmark coverage, and learned-rule activation. It is not investment advice.

## Duplicate and Leakage Audit

- Total evaluation rows: **82774**
- Unique evaluation keys: **82774**
- Duplicate rows by candidate key: **0**
- Duplicate rate: **0.0%** (latest cumulative snapshot: price_candidate_evaluation_20270101.csv)
- Reference only, all 126 cumulative snapshots concatenated: 3567475 rows, 97.66% repeats (each snapshot repeats earlier candidates by design; not data corruption)
- Exact same-day duplicate rows: **0**
- Same stock_code + signal_date repeated keys: **83294**
- Same candidate re-evaluated across multiple files: **83295**
- Cumulative evaluated cases may be inflated: **False**

Recommended safe deduplication key: `candidate_id` when available; otherwise `stock_code + signal_date + prediction_date + score_version`.

### Duplicate Examples

| stock_code | signal_date | prediction_date | evaluation_date | score_version | candidate_id | source_file | prediction_result |
|---|---|---|---|---|---|---|---|
| 018260 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 101970 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 013720 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 018260 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 101970 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 013720 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 101970 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 013720 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 018260 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 018260 |  |  | 2026-07-20 |  | 476b1756c9ec8f64 | data/predictions/price_candidate_evaluation_20260720.csv | pending |
| 101970 |  |  | 2026-07-20 |  | dd1b5a251ebc1581 | data/predictions/price_candidate_evaluation_20260720.csv | pending |
| 069460 |  |  | 2026-07-20 |  | 6ddc663d233d1452 | data/predictions/price_candidate_evaluation_20260720.csv | pending |

## v1 vs v2 Performance

| score_version | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| v1/unknown | 259 | 131 | 128 | 50.58 | -0.0136 | -0.0151 | -0.0326 |
| v2_conservative_ranker | 35398 | 17118 | 18280 | 48.36 | 0.0005 | -0.0004 | 0.0001 |

## v2 Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits v2 performance above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| buy | 6131 | 2764 | 3367 | 45.08 | -0.0008 | -0.0017 | -0.0022 |
| avoid | 29267 | 14354 | 14913 | 49.04 | 0.0007 | -0.0001 | 0.0005 |

## v2 Rank Bucket Performance

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| Top 10 | 659 | 293 | 366 | 44.46 | -0.0007 | -0.0048 | -0.0035 |
| Top 20 | 1258 | 590 | 668 | 46.9 | 0.0004 | -0.0027 | -0.0013 |
| Top 50 | 2648 | 1222 | 1426 | 46.15 | -0.0003 | -0.0018 | -0.0022 |
| Top 100 | 3925 | 1777 | 2148 | 45.27 | -0.0006 | -0.0029 | -0.0042 |

Ranking status: **Ranking weak**
Score decile diagnosis: **Ranking flat/random**

## v2 Score Deciles

| decile | evaluated_count | success_count | failure_count | success_rate | avg_final_price_signal_score_v2 | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|---|
| D1 | 3540 | 1644 | 1896 | 46.44 | 21.87 | 0.0035 | 0.0066 | 0.0138 |
| D2 | 3540 | 1753 | 1787 | 49.52 | 26.93 | -0.0003 | -0.0001 | 0.0045 |
| D3 | 3540 | 1706 | 1834 | 48.19 | 29.36 | 0.0002 | 0.0011 | 0.0022 |
| D4 | 3539 | 1712 | 1827 | 48.38 | 31.52 | 0.0013 | -0.001 | 0.0003 |
| D5 | 3540 | 1720 | 1820 | 48.59 | 33.52 | 0.001 | -0.001 | -0.0019 |
| D6 | 3540 | 1791 | 1749 | 50.59 | 35.42 | 0.0001 | -0.0009 | -0.0017 |
| D7 | 3539 | 1807 | 1732 | 51.06 | 37.24 | 0.0001 | -0.002 | -0.0047 |
| D8 | 3540 | 1763 | 1777 | 49.8 | 38.92 | -0.0002 | -0.0032 | -0.0061 |
| D9 | 3540 | 1674 | 1866 | 47.29 | 56.26 | 0.0004 | -0.0026 | -0.0057 |
| D10 | 3540 | 1548 | 1992 | 43.73 | 69.87 | -0.0015 | -0.001 | -0.001 |

## v2 Component Failure Associations

| component | success_avg | failure_avg | failure_minus_success |
|---|---|---|---|
| base_momentum_score | 43.0763 | 43.5842 | 0.5079 |
| volume_confirmation_score | -0.8848 | -0.7787 | 0.1061 |
| liquidity_score | 2.2267 | 2.1571 | -0.0696 |
| overextension_penalty | 0.8925 | 0.8003 | -0.0922 |
| reversal_risk_penalty | 0.6569 | 0.6404 | -0.0164 |
| news_risk_penalty | 0.0831 | 0.0858 | 0.0027 |
| attention_noise_penalty | 0.1959 | 0.2045 | 0.0087 |
| market_regime_penalty | 0.044 | 0.0392 | -0.0049 |

## Benchmark-Adjusted Evaluation Audit

- Benchmark-adjusted evaluated cases: **22007**
- Benchmark-adjusted coverage: **26.42%**
- Benchmark-adjusted success rate: **52.02%**
- Benchmark rows available: **84**
- Benchmark status: **Partial**
- Latest market index file: `data/raw/market_index_20270101.csv`
- Latest market index date: **2026-12-30**
- Latest price signal date: **2026-12-30**
- Latest candidate signal date: **2026-12-30**
- Finding: Benchmark-adjusted evaluation is partially available.

## Learning Loop Audit

- Active learned rules: **6**
- Eligible groups: **12**
- Groups close to activation: **3**
- Criteria: DART/error-note event_type groups, minimum 5 evaluated rows, neutral 45%-55% success gives zero adjustment.
- Finding: Some learned event rules are active.

## Dashboard Status Flags

- Duplicate status: **Evaluation clean**
- Benchmark status: **Partial**
- Ranking status: **Ranking weak**

## Next Diagnostic Recommendations

- Deduplicate cumulative dashboard learning metrics by the recommended candidate-level key before interpreting reliability.
- Refresh or extend market index data past the latest candidate dates before expecting benchmark-adjusted coverage.
- Add price-signal component groups as a separate learning loop rather than relying on DART event_type learned rules.
- Do not change v2 score weights until duplicate inflation and benchmark coverage are handled.