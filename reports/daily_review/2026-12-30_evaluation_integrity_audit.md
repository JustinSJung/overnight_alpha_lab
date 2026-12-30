# Evaluation Integrity Audit - 2026-12-30

This report audits duplicate inflation, score-version drift, benchmark coverage, and learned-rule activation. It is not investment advice.

## Duplicate and Leakage Audit

- Total evaluation rows: **3401935**
- Unique evaluation keys: **81880**
- Duplicate rows by candidate key: **3320055**
- Duplicate rate: **97.59%**
- Exact same-day duplicate rows: **1457597**
- Same stock_code + signal_date repeated keys: **80479**
- Same candidate re-evaluated across multiple files: **80480**
- Cumulative evaluated cases may be inflated: **True**

Recommended safe deduplication key: `candidate_id` when available; otherwise `stock_code + signal_date + prediction_date + score_version`.

### Duplicate Examples

| stock_code | signal_date | prediction_date | evaluation_date | score_version | candidate_id | source_file | prediction_result |
|---|---|---|---|---|---|---|---|
| 002780 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 013520 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 025980 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260707.csv |  |
| 002780 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 013520 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 025980 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 013520 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 069460 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 002780 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 025980 |  |  |  |  |  | data/predictions/price_candidate_evaluation_20260709.csv |  |
| 002780 |  |  | 2026-07-20 |  | 1f9e79d6223e57c6 | data/predictions/price_candidate_evaluation_20260720.csv | failure |
| 013520 |  |  | 2026-07-20 |  | bf35eff02e0d2746 | data/predictions/price_candidate_evaluation_20260720.csv | failure |
| 069460 |  |  | 2026-07-20 |  | 6ddc663d233d1452 | data/predictions/price_candidate_evaluation_20260720.csv | pending |

## v1 vs v2 Performance

| score_version | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| v1/unknown | 259 | 131 | 128 | 50.58 | -0.0136 | -0.0151 | -0.0326 |
| v2_conservative_ranker | 34344 | 16704 | 17640 | 48.64 | -0.0 | -0.0012 | -0.0009 |

## v2 Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits v2 performance above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| buy | 5916 | 2612 | 3304 | 44.15 | -0.0013 | -0.0024 | -0.0027 |
| avoid | 28428 | 14092 | 14336 | 49.57 | 0.0003 | -0.001 | -0.0006 |

## v2 Rank Bucket Performance

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| Top 10 | 671 | 289 | 382 | 43.07 | -0.001 | -0.0042 | -0.0022 |
| Top 20 | 1273 | 581 | 692 | 45.64 | -0.0001 | -0.0024 | -0.0009 |
| Top 50 | 2609 | 1183 | 1426 | 45.34 | -0.0009 | -0.0022 | -0.002 |
| Top 100 | 3832 | 1707 | 2125 | 44.55 | -0.0011 | -0.003 | -0.0041 |

Ranking status: **Ranking weak**
Score decile diagnosis: **Ranking flat/random**

## v2 Score Deciles

| decile | evaluated_count | success_count | failure_count | success_rate | avg_final_price_signal_score_v2 | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|---|
| D1 | 3435 | 1623 | 1812 | 47.25 | 21.94 | 0.0029 | 0.006 | 0.011 |
| D2 | 3434 | 1698 | 1736 | 49.45 | 26.97 | -0.0004 | -0.0015 | 0.0028 |
| D3 | 3434 | 1684 | 1750 | 49.04 | 29.38 | -0.0006 | 0.0007 | 0.0019 |
| D4 | 3435 | 1666 | 1769 | 48.5 | 31.54 | 0.001 | -0.0014 | -0.0007 |
| D5 | 3434 | 1687 | 1747 | 49.13 | 33.53 | 0.0005 | -0.0021 | -0.0028 |
| D6 | 3434 | 1770 | 1664 | 51.54 | 35.42 | -0.0004 | -0.0021 | -0.0023 |
| D7 | 3435 | 1773 | 1662 | 51.62 | 37.24 | -0.0006 | -0.0026 | -0.0053 |
| D8 | 3434 | 1730 | 1704 | 50.38 | 38.9 | -0.0004 | -0.0043 | -0.0066 |
| D9 | 3434 | 1604 | 1830 | 46.71 | 56.05 | -0.0002 | -0.0038 | -0.0069 |
| D10 | 3435 | 1469 | 1966 | 42.77 | 69.84 | -0.002 | -0.0014 | -0.001 |

## v2 Component Failure Associations

| component | success_avg | failure_avg | failure_minus_success |
|---|---|---|---|
| base_momentum_score | 42.9957 | 43.6894 | 0.6937 |
| volume_confirmation_score | -0.8985 | -0.764 | 0.1346 |
| liquidity_score | 2.2243 | 2.1566 | -0.0677 |
| overextension_penalty | 0.9132 | 0.7994 | -0.1139 |
| reversal_risk_penalty | 0.6584 | 0.6315 | -0.0269 |
| news_risk_penalty | 0.0875 | 0.0885 | 0.0011 |
| attention_noise_penalty | 0.2047 | 0.2168 | 0.0121 |
| market_regime_penalty | 0.046 | 0.0413 | -0.0047 |

## Benchmark-Adjusted Evaluation Audit

- Benchmark-adjusted evaluated cases: **21089**
- Benchmark-adjusted coverage: **25.76%**
- Benchmark-adjusted success rate: **51.84%**
- Benchmark rows available: **84**
- Benchmark status: **Partial**
- Latest market index file: `data/raw/market_index_20261230.csv`
- Latest market index date: **2026-12-30**
- Latest price signal date: **2026-12-29**
- Latest candidate signal date: **2026-12-29**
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