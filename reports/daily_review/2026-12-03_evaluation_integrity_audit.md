# Evaluation Integrity Audit - 2026-12-03

This report audits duplicate inflation, score-version drift, benchmark coverage, and learned-rule activation. It is not investment advice.

## Duplicate and Leakage Audit

- Total evaluation rows: **2106936**
- Unique evaluation keys: **63162**
- Duplicate rows by candidate key: **2043774**
- Duplicate rate: **97.0%**
- Exact same-day duplicate rows: **894079**
- Same stock_code + signal_date repeated keys: **61886**
- Same candidate re-evaluated across multiple files: **61887**
- Cumulative evaluated cases may be inflated: **True**

Recommended safe deduplication key: `candidate_id` when available; otherwise `stock_code + signal_date + prediction_date + score_version`.

### Duplicate Examples

| stock_code | signal_date | prediction_date | evaluation_date | score_version | candidate_id | source_file | prediction_result |
|---|---|---|---|---|---|---|---|
| 368970 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 065770 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 006730 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 368970 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 065770 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 006730 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 368970 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 006730 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 065770 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 368970 |  |  | 2026-07-20 |  | cd91621fccff8931 | data/predictions/price_candidate_evaluation_20260720.csv | failure |
| 065770 |  |  | 2026-07-20 |  | 63709cb8ab5628d0 | data/predictions/price_candidate_evaluation_20260720.csv | failure |
| 006730 |  |  | 2026-07-20 |  | dde001888090afdc | data/predictions/price_candidate_evaluation_20260720.csv | failure |

## v1 vs v2 Performance

| score_version | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| v1/unknown | 259 | 131 | 128 | 50.58 | -0.0136 | -0.0151 | -0.0326 |
| v2_conservative_ranker | 30976 | 15185 | 15791 | 49.02 | 0.0 | -0.001 | -0.0023 |

## v2 Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits v2 performance above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| buy | 3470 | 1556 | 1914 | 44.84 | -0.001 | -0.0072 | -0.0162 |
| avoid | 27506 | 13629 | 13877 | 49.55 | 0.0001 | -0.0003 | -0.0008 |

## v2 Rank Bucket Performance

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| Top 10 | 694 | 296 | 398 | 42.65 | -0.0005 | -0.0066 | -0.0084 |
| Top 20 | 1323 | 589 | 734 | 44.52 | -0.0001 | -0.0063 | -0.0077 |
| Top 50 | 2498 | 1119 | 1379 | 44.8 | -0.0009 | -0.0052 | -0.0088 |
| Top 100 | 3143 | 1392 | 1751 | 44.29 | -0.0011 | -0.0065 | -0.0139 |

Ranking status: **Ranking inverted**
Score decile diagnosis: **Ranking flat/random**

## v2 Score Deciles

| decile | evaluated_count | success_count | failure_count | success_rate | avg_final_price_signal_score_v2 | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|---|
| D1 | 3098 | 1453 | 1645 | 46.9 | 21.39 | 0.0039 | 0.009 | 0.0157 |
| D2 | 3098 | 1509 | 1589 | 48.71 | 26.46 | 0.0001 | 0.0014 | 0.0056 |
| D3 | 3097 | 1532 | 1565 | 49.47 | 28.72 | -0.0007 | 0.0013 | 0.0013 |
| D4 | 3098 | 1507 | 1591 | 48.64 | 30.73 | 0.0003 | 0.0013 | 0.0018 |
| D5 | 3097 | 1533 | 1564 | 49.5 | 32.63 | 0.0 | -0.0025 | -0.0043 |
| D6 | 3098 | 1580 | 1518 | 51.0 | 34.46 | -0.0005 | -0.0025 | -0.0026 |
| D7 | 3097 | 1595 | 1502 | 51.5 | 36.23 | -0.0016 | -0.0032 | -0.0086 |
| D8 | 3098 | 1565 | 1533 | 50.52 | 37.95 | -0.0003 | -0.003 | -0.0061 |
| D9 | 3097 | 1510 | 1587 | 48.76 | 42.43 | -0.0004 | -0.006 | -0.0128 |
| D10 | 3098 | 1401 | 1697 | 45.22 | 66.65 | -0.0008 | -0.0063 | -0.0151 |

## v2 Component Failure Associations

| component | success_avg | failure_avg | failure_minus_success |
|---|---|---|---|
| base_momentum_score | 41.2151 | 41.5287 | 0.3136 |
| volume_confirmation_score | -1.0409 | -0.9157 | 0.1251 |
| liquidity_score | 2.1943 | 2.1175 | -0.0767 |
| overextension_penalty | 0.8838 | 0.7904 | -0.0934 |
| reversal_risk_penalty | 0.6904 | 0.6685 | -0.0219 |
| news_risk_penalty | 0.0888 | 0.104 | 0.0151 |
| attention_noise_penalty | 0.2089 | 0.2249 | 0.016 |
| market_regime_penalty | 0.0486 | 0.0423 | -0.0063 |

## Benchmark-Adjusted Evaluation Audit

- Benchmark-adjusted evaluated cases: **23564**
- Benchmark-adjusted coverage: **37.31%**
- Benchmark-adjusted success rate: **52.1%**
- Benchmark rows available: **84**
- Benchmark status: **Partial**
- Latest market index file: `data/raw/market_index_20261203.csv`
- Latest market index date: **2026-12-03**
- Latest price signal date: **2026-12-03**
- Latest candidate signal date: **2026-12-03**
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