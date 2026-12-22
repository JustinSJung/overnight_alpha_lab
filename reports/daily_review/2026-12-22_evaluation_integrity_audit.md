# Evaluation Integrity Audit - 2026-12-22

This report audits duplicate inflation, score-version drift, benchmark coverage, and learned-rule activation. It is not investment advice.

## Duplicate and Leakage Audit

- Total evaluation rows: **3006315**
- Unique evaluation keys: **76355**
- Duplicate rows by candidate key: **2929960**
- Duplicate rate: **97.46%**
- Exact same-day duplicate rows: **1295084**
- Same stock_code + signal_date repeated keys: **75002**
- Same candidate re-evaluated across multiple files: **75003**
- Cumulative evaluated cases may be inflated: **True**

Recommended safe deduplication key: `candidate_id` when available; otherwise `stock_code + signal_date + prediction_date + score_version`.

### Duplicate Examples

| stock_code | signal_date | prediction_date | evaluation_date | score_version | candidate_id | source_file | prediction_result |
|---|---|---|---|---|---|---|---|
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 142760 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 0126Z0 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 004380 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 142760 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 0126Z0 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 004380 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 004380 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 142760 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 0126Z0 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 069460 |  |  | 2026-07-20 |  | 6ddc663d233d1452 | data/predictions/price_candidate_evaluation_20260720.csv | pending |
| 142760 |  |  | 2026-07-20 |  | c16f76d404f3524f | data/predictions/price_candidate_evaluation_20260720.csv | pending |
| 0126Z0 |  |  | 2026-07-20 |  | 2ab2d2b2d8fba094 | data/predictions/price_candidate_evaluation_20260720.csv | success |

## v1 vs v2 Performance

| score_version | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| v1/unknown | 259 | 131 | 128 | 50.58 | -0.0136 | -0.0151 | -0.0326 |
| v2_conservative_ranker | 33373 | 16176 | 17197 | 48.47 | 0.0001 | -0.0004 | 0.0003 |

## v2 Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits v2 performance above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| buy | 5008 | 2215 | 2793 | 44.23 | -0.0015 | -0.0031 | -0.0049 |
| avoid | 28365 | 13961 | 14404 | 49.22 | 0.0003 | 0.0001 | 0.0012 |

## v2 Rank Bucket Performance

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| Top 10 | 674 | 301 | 373 | 44.66 | -0.0006 | -0.0044 | -0.006 |
| Top 20 | 1278 | 585 | 693 | 45.77 | 0.0 | -0.0032 | -0.0035 |
| Top 50 | 2542 | 1164 | 1378 | 45.79 | -0.0005 | -0.0024 | -0.0038 |
| Top 100 | 3583 | 1613 | 1970 | 45.02 | -0.001 | -0.0037 | -0.0066 |

Ranking status: **Ranking weak**
Score decile diagnosis: **Ranking flat/random**

## v2 Score Deciles

| decile | evaluated_count | success_count | failure_count | success_rate | avg_final_price_signal_score_v2 | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|---|
| D1 | 3338 | 1535 | 1803 | 45.99 | 21.76 | 0.0044 | 0.01 | 0.0188 |
| D2 | 3337 | 1644 | 1693 | 49.27 | 26.77 | 0.0001 | 0.0011 | 0.0064 |
| D3 | 3337 | 1634 | 1703 | 48.97 | 29.12 | -0.0007 | 0.0018 | 0.0043 |
| D4 | 3337 | 1604 | 1733 | 48.07 | 31.24 | 0.0009 | -0.0002 | 0.0018 |
| D5 | 3338 | 1650 | 1688 | 49.43 | 33.21 | -0.0004 | -0.003 | -0.0037 |
| D6 | 3337 | 1672 | 1665 | 50.1 | 35.06 | 0.0002 | -0.0 | 0.0004 |
| D7 | 3337 | 1740 | 1597 | 52.14 | 36.86 | -0.0008 | -0.0036 | -0.0069 |
| D8 | 3337 | 1665 | 1672 | 49.9 | 38.55 | -0.0009 | -0.0029 | -0.0061 |
| D9 | 3337 | 1583 | 1754 | 47.44 | 50.89 | -0.0004 | -0.006 | -0.0097 |
| D10 | 3338 | 1449 | 1889 | 43.41 | 68.7 | -0.0017 | -0.0015 | -0.003 |

## v2 Component Failure Associations

| component | success_avg | failure_avg | failure_minus_success |
|---|---|---|---|
| base_momentum_score | 42.3086 | 42.854 | 0.5454 |
| volume_confirmation_score | -0.9389 | -0.814 | 0.1249 |
| liquidity_score | 2.2156 | 2.1434 | -0.0722 |
| overextension_penalty | 0.8801 | 0.7972 | -0.0829 |
| reversal_risk_penalty | 0.6628 | 0.6475 | -0.0153 |
| news_risk_penalty | 0.0856 | 0.0922 | 0.0066 |
| attention_noise_penalty | 0.2079 | 0.2156 | 0.0076 |
| market_regime_penalty | 0.0459 | 0.0398 | -0.0061 |

## Benchmark-Adjusted Evaluation Audit

- Benchmark-adjusted evaluated cases: **22048**
- Benchmark-adjusted coverage: **28.88%**
- Benchmark-adjusted success rate: **54.58%**
- Benchmark rows available: **86**
- Benchmark status: **Partial**
- Latest market index file: `data/raw/market_index_20261222.csv`
- Latest market index date: **2026-12-22**
- Latest price signal date: **2026-12-21**
- Latest candidate signal date: **2026-12-21**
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
- Ranking status: **Ranking weak**

## Next Diagnostic Recommendations

- Deduplicate cumulative dashboard learning metrics by the recommended candidate-level key before interpreting reliability.
- Refresh or extend market index data past the latest candidate dates before expecting benchmark-adjusted coverage.
- Add price-signal component groups as a separate learning loop rather than relying on DART event_type learned rules.
- Do not change v2 score weights until duplicate inflation and benchmark coverage are handled.