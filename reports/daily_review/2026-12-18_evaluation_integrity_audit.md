# Evaluation Integrity Audit - 2026-12-18

This report audits duplicate inflation, score-version drift, benchmark coverage, and learned-rule activation. It is not investment advice.

## Duplicate and Leakage Audit

- Total evaluation rows: **2856015**
- Unique evaluation keys: **73662**
- Duplicate rows by candidate key: **2782353**
- Duplicate rate: **97.42%**
- Exact same-day duplicate rows: **1233736**
- Same stock_code + signal_date repeated keys: **72332**
- Same candidate re-evaluated across multiple files: **72333**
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
| v2_conservative_ranker | 33206 | 16244 | 16962 | 48.92 | -0.0003 | -0.0006 | -0.0001 |

## v2 Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits v2 performance above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| buy | 4811 | 2107 | 2704 | 43.8 | -0.0019 | -0.0038 | -0.0072 |
| avoid | 28395 | 14137 | 14258 | 49.79 | 0.0 | -0.0001 | 0.001 |

## v2 Rank Bucket Performance

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| Top 10 | 685 | 305 | 380 | 44.53 | -0.0002 | -0.0041 | -0.0044 |
| Top 20 | 1302 | 595 | 707 | 45.7 | -0.0002 | -0.0032 | -0.003 |
| Top 50 | 2527 | 1143 | 1384 | 45.23 | -0.0009 | -0.0032 | -0.0045 |
| Top 100 | 3489 | 1552 | 1937 | 44.48 | -0.0013 | -0.0044 | -0.0081 |

Ranking status: **Ranking inverted**
Score decile diagnosis: **Ranking flat/random**

## v2 Score Deciles

| decile | evaluated_count | success_count | failure_count | success_rate | avg_final_price_signal_score_v2 | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|---|
| D1 | 3321 | 1559 | 1762 | 46.94 | 21.71 | 0.0039 | 0.0092 | 0.0191 |
| D2 | 3321 | 1650 | 1671 | 49.68 | 26.72 | -0.0006 | 0.0014 | 0.0072 |
| D3 | 3320 | 1632 | 1688 | 49.16 | 29.05 | -0.0003 | 0.0023 | 0.0047 |
| D4 | 3321 | 1615 | 1706 | 48.63 | 31.14 | 0.0008 | -0.0009 | 0.0011 |
| D5 | 3320 | 1677 | 1643 | 50.51 | 33.1 | -0.0012 | -0.0028 | -0.0049 |
| D6 | 3321 | 1681 | 1640 | 50.62 | 34.95 | -0.0002 | -0.0009 | -0.0001 |
| D7 | 3320 | 1731 | 1589 | 52.14 | 36.75 | -0.0011 | -0.0035 | -0.0069 |
| D8 | 3321 | 1692 | 1629 | 50.95 | 38.45 | -0.0012 | -0.0029 | -0.0062 |
| D9 | 3320 | 1586 | 1734 | 47.77 | 49.75 | -0.0006 | -0.0059 | -0.0111 |
| D10 | 3321 | 1421 | 1900 | 42.79 | 68.49 | -0.0022 | -0.0024 | -0.0049 |

## v2 Component Failure Associations

| component | success_avg | failure_avg | failure_minus_success |
|---|---|---|---|
| base_momentum_score | 42.0673 | 42.6688 | 0.6015 |
| volume_confirmation_score | -0.9614 | -0.8236 | 0.1378 |
| liquidity_score | 2.2114 | 2.1472 | -0.0642 |
| overextension_penalty | 0.8518 | 0.7545 | -0.0973 |
| reversal_risk_penalty | 0.6727 | 0.6294 | -0.0433 |
| news_risk_penalty | 0.0853 | 0.0923 | 0.007 |
| attention_noise_penalty | 0.2027 | 0.2161 | 0.0134 |
| market_regime_penalty | 0.0472 | 0.0391 | -0.008 |

## Benchmark-Adjusted Evaluation Audit

- Benchmark-adjusted evaluated cases: **23062**
- Benchmark-adjusted coverage: **31.31%**
- Benchmark-adjusted success rate: **54.08%**
- Benchmark rows available: **90**
- Benchmark status: **Partial**
- Latest market index file: `data/raw/market_index_20261218.csv`
- Latest market index date: **2026-12-18**
- Latest price signal date: **2026-12-17**
- Latest candidate signal date: **2026-12-17**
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