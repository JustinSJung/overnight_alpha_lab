# Evaluation Integrity Audit - 2026-12-17

This report audits duplicate inflation, score-version drift, benchmark coverage, and learned-rule activation. It is not investment advice.

## Duplicate and Leakage Audit

- Total evaluation rows: **2782882**
- Unique evaluation keys: **72333**
- Duplicate rows by candidate key: **2710549**
- Duplicate rate: **97.4%**
- Exact same-day duplicate rows: **1201737**
- Same stock_code + signal_date repeated keys: **72322**
- Same candidate re-evaluated across multiple files: **72323**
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
| v2_conservative_ranker | 33524 | 16410 | 17114 | 48.95 | -0.0002 | -0.0007 | 0.0 |

## v2 Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits v2 performance above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| buy | 4854 | 2136 | 2718 | 44.0 | -0.0018 | -0.0038 | -0.0059 |
| avoid | 28670 | 14274 | 14396 | 49.79 | 0.0 | -0.0002 | 0.0009 |

## v2 Rank Bucket Performance

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| Top 10 | 696 | 312 | 384 | 44.83 | 0.0003 | -0.0034 | -0.0029 |
| Top 20 | 1328 | 610 | 718 | 45.93 | 0.0001 | -0.0038 | -0.0026 |
| Top 50 | 2569 | 1172 | 1397 | 45.62 | -0.0007 | -0.0031 | -0.0037 |
| Top 100 | 3534 | 1577 | 1957 | 44.62 | -0.0012 | -0.0047 | -0.0076 |

Ranking status: **Ranking inverted**
Score decile diagnosis: **Ranking flat/random**

## v2 Score Deciles

| decile | evaluated_count | success_count | failure_count | success_rate | avg_final_price_signal_score_v2 | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|---|
| D1 | 3353 | 1571 | 1782 | 46.85 | 21.65 | 0.0043 | 0.0102 | 0.0206 |
| D2 | 3352 | 1662 | 1690 | 49.58 | 26.68 | -0.0005 | 0.0014 | 0.0074 |
| D3 | 3352 | 1643 | 1709 | 49.02 | 29.04 | -0.0003 | 0.0025 | 0.0048 |
| D4 | 3353 | 1636 | 1717 | 48.79 | 31.13 | 0.0005 | -0.0011 | 0.0007 |
| D5 | 3352 | 1700 | 1652 | 50.72 | 33.09 | -0.0014 | -0.004 | -0.0066 |
| D6 | 3352 | 1696 | 1656 | 50.6 | 34.95 | 0.0 | -0.0008 | -0.0002 |
| D7 | 3353 | 1749 | 1604 | 52.16 | 36.74 | -0.0013 | -0.0033 | -0.0067 |
| D8 | 3352 | 1703 | 1649 | 50.81 | 38.46 | -0.001 | -0.0032 | -0.0066 |
| D9 | 3352 | 1598 | 1754 | 47.67 | 49.73 | -0.0007 | -0.0064 | -0.0114 |
| D10 | 3353 | 1452 | 1901 | 43.3 | 68.46 | -0.0019 | -0.0023 | -0.0033 |

## v2 Component Failure Associations

| component | success_avg | failure_avg | failure_minus_success |
|---|---|---|---|
| base_momentum_score | 42.1332 | 42.6918 | 0.5586 |
| volume_confirmation_score | -0.96 | -0.8194 | 0.1407 |
| liquidity_score | 2.2117 | 2.1456 | -0.0661 |
| overextension_penalty | 0.8814 | 0.7768 | -0.1047 |
| reversal_risk_penalty | 0.6793 | 0.6473 | -0.032 |
| news_risk_penalty | 0.086 | 0.0923 | 0.0063 |
| attention_noise_penalty | 0.2062 | 0.2179 | 0.0117 |
| market_regime_penalty | 0.0472 | 0.04 | -0.0072 |

## Benchmark-Adjusted Evaluation Audit

- Benchmark-adjusted evaluated cases: **23152**
- Benchmark-adjusted coverage: **32.01%**
- Benchmark-adjusted success rate: **54.13%**
- Benchmark rows available: **88**
- Benchmark status: **Partial**
- Latest market index file: `data/raw/market_index_20261217.csv`
- Latest market index date: **2026-12-17**
- Latest price signal date: **2026-12-16**
- Latest candidate signal date: **2026-12-16**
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