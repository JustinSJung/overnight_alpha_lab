# Evaluation Integrity Audit - 2026-12-24

This report audits duplicate inflation, score-version drift, benchmark coverage, and learned-rule activation. It is not investment advice.

## Duplicate and Leakage Audit

- Total evaluation rows: **3083505**
- Unique evaluation keys: **77719**
- Duplicate rows by candidate key: **3005786**
- Duplicate rate: **97.48%**
- Exact same-day duplicate rows: **1326771**
- Same stock_code + signal_date repeated keys: **76354**
- Same candidate re-evaluated across multiple files: **76355**
- Cumulative evaluated cases may be inflated: **True**

Recommended safe deduplication key: `candidate_id` when available; otherwise `stock_code + signal_date + prediction_date + score_version`.

### Duplicate Examples

| stock_code | signal_date | prediction_date | evaluation_date | score_version | candidate_id | source_file | prediction_result |
|---|---|---|---|---|---|---|---|
| 003490 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 023440 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 187870 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 003490 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 023440 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 187870 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 003490 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 023440 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 187870 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 003490 |  |  | 2026-07-20 |  | 3234aec8921157e1 | data/predictions/price_candidate_evaluation_20260720.csv | failure |
| 023440 |  |  | 2026-07-20 |  | b0166524146063a5 | data/predictions/price_candidate_evaluation_20260720.csv | pending |
| 069460 |  |  | 2026-07-20 |  | 6ddc663d233d1452 | data/predictions/price_candidate_evaluation_20260720.csv | pending |

## v1 vs v2 Performance

| score_version | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| v1/unknown | 259 | 131 | 128 | 50.58 | -0.0136 | -0.0151 | -0.0326 |
| v2_conservative_ranker | 34493 | 16803 | 17690 | 48.71 | 0.0 | -0.0002 | 0.0004 |

## v2 Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits v2 performance above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| buy | 5475 | 2447 | 3028 | 44.69 | -0.0013 | -0.0027 | -0.0048 |
| avoid | 29018 | 14356 | 14662 | 49.47 | 0.0003 | 0.0003 | 0.0013 |

## v2 Rank Bucket Performance

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| Top 10 | 683 | 312 | 371 | 45.68 | -0.0 | -0.0048 | -0.0045 |
| Top 20 | 1296 | 597 | 699 | 46.06 | 0.0002 | -0.0033 | -0.0033 |
| Top 50 | 2636 | 1208 | 1428 | 45.83 | -0.0004 | -0.0025 | -0.0039 |
| Top 100 | 3786 | 1707 | 2079 | 45.09 | -0.0008 | -0.0034 | -0.0067 |

Ranking status: **Ranking weak**
Score decile diagnosis: **Ranking flat/random**

## v2 Score Deciles

| decile | evaluated_count | success_count | failure_count | success_rate | avg_final_price_signal_score_v2 | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|---|
| D1 | 3450 | 1597 | 1853 | 46.29 | 21.89 | 0.0045 | 0.0094 | 0.0186 |
| D2 | 3449 | 1705 | 1744 | 49.43 | 26.86 | -0.0002 | 0.0012 | 0.0062 |
| D3 | 3449 | 1678 | 1771 | 48.65 | 29.28 | 0.0002 | 0.0026 | 0.005 |
| D4 | 3449 | 1665 | 1784 | 48.27 | 31.4 | 0.0006 | -0.0005 | 0.0013 |
| D5 | 3450 | 1707 | 1743 | 49.48 | 33.36 | -0.0 | -0.0022 | -0.0041 |
| D6 | 3449 | 1772 | 1677 | 51.38 | 35.22 | -0.0011 | -0.001 | -0.0003 |
| D7 | 3449 | 1795 | 1654 | 52.04 | 37.02 | -0.0006 | -0.0021 | -0.0057 |
| D8 | 3449 | 1752 | 1697 | 50.8 | 38.69 | -0.0011 | -0.0025 | -0.0058 |
| D9 | 3449 | 1616 | 1833 | 46.85 | 52.88 | -0.0006 | -0.0048 | -0.0094 |
| D10 | 3450 | 1516 | 1934 | 43.94 | 69.08 | -0.0014 | -0.0018 | -0.0035 |

## v2 Component Failure Associations

| component | success_avg | failure_avg | failure_minus_success |
|---|---|---|---|
| base_momentum_score | 42.6869 | 43.1466 | 0.4597 |
| volume_confirmation_score | -0.9188 | -0.7985 | 0.1204 |
| liquidity_score | 2.2204 | 2.1531 | -0.0673 |
| overextension_penalty | 0.9165 | 0.8022 | -0.1143 |
| reversal_risk_penalty | 0.6686 | 0.6404 | -0.0282 |
| news_risk_penalty | 0.0848 | 0.0884 | 0.0036 |
| attention_noise_penalty | 0.1989 | 0.2127 | 0.0138 |
| market_regime_penalty | 0.0453 | 0.0399 | -0.0054 |

## Benchmark-Adjusted Evaluation Audit

- Benchmark-adjusted evaluated cases: **22445**
- Benchmark-adjusted coverage: **28.88%**
- Benchmark-adjusted success rate: **54.35%**
- Benchmark rows available: **88**
- Benchmark status: **Partial**
- Latest market index file: `data/raw/market_index_20261224.csv`
- Latest market index date: **2026-12-24**
- Latest price signal date: **2026-12-23**
- Latest candidate signal date: **2026-12-23**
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
- Ranking status: **Ranking weak**

## Next Diagnostic Recommendations

- Deduplicate cumulative dashboard learning metrics by the recommended candidate-level key before interpreting reliability.
- Refresh or extend market index data past the latest candidate dates before expecting benchmark-adjusted coverage.
- Add price-signal component groups as a separate learning loop rather than relying on DART event_type learned rules.
- Do not change v2 score weights until duplicate inflation and benchmark coverage are handled.