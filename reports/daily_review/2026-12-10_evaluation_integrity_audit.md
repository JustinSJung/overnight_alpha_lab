# Evaluation Integrity Audit - 2026-12-10

This report audits duplicate inflation, score-version drift, benchmark coverage, and learned-rule activation. It is not investment advice.

## Duplicate and Leakage Audit

- Total evaluation rows: **2431777**
- Unique evaluation keys: **67088**
- Duplicate rows by candidate key: **2364689**
- Duplicate rate: **97.24%**
- Exact same-day duplicate rows: **1044547**
- Same stock_code + signal_date repeated keys: **65790**
- Same candidate re-evaluated across multiple files: **65791**
- Cumulative evaluated cases may be inflated: **True**

Recommended safe deduplication key: `candidate_id` when available; otherwise `stock_code + signal_date + prediction_date + score_version`.

### Duplicate Examples

| stock_code | signal_date | prediction_date | evaluation_date | score_version | candidate_id | source_file | prediction_result |
|---|---|---|---|---|---|---|---|
| 263800 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 013720 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 187870 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 263800 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 013720 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 187870 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 263800 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 013720 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 187870 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 263800 |  |  | 2026-07-20 |  | dac5f7822d6fdaf1 | data/predictions/price_candidate_evaluation_20260720.csv | pending |
| 069460 |  |  | 2026-07-20 |  | 6ddc663d233d1452 | data/predictions/price_candidate_evaluation_20260720.csv | pending |
| 013720 |  |  | 2026-07-20 |  | 9fea8ac7ec222eec | data/predictions/price_candidate_evaluation_20260720.csv | success |

## v1 vs v2 Performance

| score_version | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| v1/unknown | 259 | 131 | 128 | 50.58 | -0.0136 | -0.0151 | -0.0326 |
| v2_conservative_ranker | 32054 | 15625 | 16429 | 48.75 | 0.0 | -0.0007 | -0.0004 |

## v2 Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits v2 performance above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| buy | 4178 | 1869 | 2309 | 44.73 | -0.0014 | -0.0031 | -0.0081 |
| avoid | 27876 | 13756 | 14120 | 49.35 | 0.0002 | -0.0004 | 0.0006 |

## v2 Rank Bucket Performance

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| Top 10 | 708 | 306 | 402 | 43.22 | -0.0004 | -0.006 | -0.0061 |
| Top 20 | 1327 | 593 | 734 | 44.69 | -0.0003 | -0.0052 | -0.0044 |
| Top 50 | 2528 | 1146 | 1382 | 45.33 | -0.0009 | -0.0036 | -0.0054 |
| Top 100 | 3312 | 1482 | 1830 | 44.75 | -0.0013 | -0.0048 | -0.0092 |

Ranking status: **Ranking inverted**
Score decile diagnosis: **Ranking flat/random**

## v2 Score Deciles

| decile | evaluated_count | success_count | failure_count | success_rate | avg_final_price_signal_score_v2 | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|---|
| D1 | 3206 | 1505 | 1701 | 46.94 | 21.53 | 0.0043 | 0.0088 | 0.0187 |
| D2 | 3205 | 1560 | 1645 | 48.67 | 26.59 | 0.0004 | 0.0021 | 0.0085 |
| D3 | 3205 | 1560 | 1645 | 48.67 | 28.9 | -0.0005 | 0.0014 | 0.0024 |
| D4 | 3206 | 1561 | 1645 | 48.69 | 30.95 | 0.0004 | -0.0001 | 0.0023 |
| D5 | 3205 | 1590 | 1615 | 49.61 | 32.89 | -0.0003 | -0.0028 | -0.0034 |
| D6 | 3205 | 1615 | 1590 | 50.39 | 34.74 | 0.0001 | -0.0012 | -0.0016 |
| D7 | 3206 | 1637 | 1569 | 51.06 | 36.53 | -0.0013 | -0.0038 | -0.0075 |
| D8 | 3205 | 1619 | 1586 | 50.51 | 38.24 | -0.0011 | -0.0046 | -0.0074 |
| D9 | 3205 | 1547 | 1658 | 48.27 | 46.43 | -0.0003 | -0.0055 | -0.0113 |
| D10 | 3206 | 1431 | 1775 | 44.64 | 67.82 | -0.0013 | -0.0018 | -0.0057 |

## v2 Component Failure Associations

| component | success_avg | failure_avg | failure_minus_success |
|---|---|---|---|
| base_momentum_score | 41.7478 | 42.1478 | 0.4 |
| volume_confirmation_score | -0.9786 | -0.8688 | 0.1098 |
| liquidity_score | 2.2063 | 2.1345 | -0.0718 |
| overextension_penalty | 0.8822 | 0.7916 | -0.0906 |
| reversal_risk_penalty | 0.6816 | 0.6527 | -0.0289 |
| news_risk_penalty | 0.0872 | 0.1016 | 0.0144 |
| attention_noise_penalty | 0.2068 | 0.2217 | 0.0149 |
| market_regime_penalty | 0.0488 | 0.0393 | -0.0094 |

## Benchmark-Adjusted Evaluation Audit

- Benchmark-adjusted evaluated cases: **23991**
- Benchmark-adjusted coverage: **35.76%**
- Benchmark-adjusted success rate: **52.77%**
- Benchmark rows available: **88**
- Benchmark status: **Partial**
- Latest market index file: `data/raw/market_index_20261210.csv`
- Latest market index date: **2026-12-10**
- Latest price signal date: **2026-12-10**
- Latest candidate signal date: **2026-12-10**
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