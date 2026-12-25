# Evaluation Integrity Audit - 2026-12-25

This report audits duplicate inflation, score-version drift, benchmark coverage, and learned-rule activation. It is not investment advice.

## Duplicate and Leakage Audit

- Total evaluation rows: **3162069**
- Unique evaluation keys: **79093**
- Duplicate rows by candidate key: **3082976**
- Duplicate rate: **97.5%**
- Exact same-day duplicate rows: **1358945**
- Same stock_code + signal_date repeated keys: **77718**
- Same candidate re-evaluated across multiple files: **77719**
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
| v2_conservative_ranker | 33656 | 16428 | 17228 | 48.81 | 0.0001 | -0.0004 | -0.0002 |

## v2 Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits v2 performance above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| buy | 5373 | 2407 | 2966 | 44.8 | -0.0013 | -0.0023 | -0.004 |
| avoid | 28283 | 14021 | 14262 | 49.57 | 0.0004 | -0.0 | 0.0005 |

## v2 Rank Bucket Performance

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| Top 10 | 653 | 296 | 357 | 45.33 | -0.0004 | -0.0043 | -0.0033 |
| Top 20 | 1247 | 578 | 669 | 46.35 | 0.0001 | -0.0029 | -0.0022 |
| Top 50 | 2556 | 1179 | 1377 | 46.13 | -0.0004 | -0.0021 | -0.0032 |
| Top 100 | 3688 | 1669 | 2019 | 45.25 | -0.0007 | -0.0028 | -0.0057 |

Ranking status: **Ranking weak**
Score decile diagnosis: **Ranking flat/random**

## v2 Score Deciles

| decile | evaluated_count | success_count | failure_count | success_rate | avg_final_price_signal_score_v2 | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|---|
| D1 | 3366 | 1571 | 1795 | 46.67 | 21.79 | 0.0041 | 0.0071 | 0.0139 |
| D2 | 3366 | 1657 | 1709 | 49.23 | 26.86 | -0.0002 | 0.0011 | 0.0055 |
| D3 | 3365 | 1647 | 1718 | 48.95 | 29.28 | -0.0002 | 0.0011 | 0.0035 |
| D4 | 3366 | 1622 | 1744 | 48.19 | 31.4 | 0.0012 | 0.0005 | 0.0017 |
| D5 | 3365 | 1651 | 1714 | 49.06 | 33.37 | 0.0009 | -0.0014 | -0.0032 |
| D6 | 3366 | 1747 | 1619 | 51.9 | 35.24 | -0.0012 | -0.0015 | -0.0016 |
| D7 | 3365 | 1758 | 1607 | 52.24 | 37.03 | -0.0005 | -0.0021 | -0.0055 |
| D8 | 3366 | 1713 | 1653 | 50.89 | 38.71 | -0.0011 | -0.003 | -0.0059 |
| D9 | 3365 | 1585 | 1780 | 47.1 | 53.11 | -0.0005 | -0.0047 | -0.0086 |
| D10 | 3366 | 1477 | 1889 | 43.88 | 69.14 | -0.0014 | -0.0013 | -0.0027 |

## v2 Component Failure Associations

| component | success_avg | failure_avg | failure_minus_success |
|---|---|---|---|
| base_momentum_score | 42.689 | 43.1649 | 0.4759 |
| volume_confirmation_score | -0.9186 | -0.8013 | 0.1173 |
| liquidity_score | 2.221 | 2.1541 | -0.0669 |
| overextension_penalty | 0.9066 | 0.7951 | -0.1114 |
| reversal_risk_penalty | 0.6734 | 0.6448 | -0.0286 |
| news_risk_penalty | 0.0853 | 0.085 | -0.0002 |
| attention_noise_penalty | 0.2041 | 0.218 | 0.0138 |
| market_regime_penalty | 0.0471 | 0.0402 | -0.0069 |

## Benchmark-Adjusted Evaluation Audit

- Benchmark-adjusted evaluated cases: **22125**
- Benchmark-adjusted coverage: **27.97%**
- Benchmark-adjusted success rate: **54.48%**
- Benchmark rows available: **88**
- Benchmark status: **Partial**
- Latest market index file: `data/raw/market_index_20261225.csv`
- Latest market index date: **2026-12-24**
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
- Ranking status: **Ranking weak**

## Next Diagnostic Recommendations

- Deduplicate cumulative dashboard learning metrics by the recommended candidate-level key before interpreting reliability.
- Refresh or extend market index data past the latest candidate dates before expecting benchmark-adjusted coverage.
- Add price-signal component groups as a separate learning loop rather than relying on DART event_type learned rules.
- Do not change v2 score weights until duplicate inflation and benchmark coverage are handled.