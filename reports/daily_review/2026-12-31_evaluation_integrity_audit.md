# Evaluation Integrity Audit - 2026-12-31

This report audits duplicate inflation, score-version drift, benchmark coverage, and learned-rule activation. It is not investment advice.

## Duplicate and Leakage Audit

- Total evaluation rows: **3484701**
- Unique evaluation keys: **83295**
- Duplicate rows by candidate key: **3401406**
- Duplicate rate: **97.61%**
- Exact same-day duplicate rows: **1489365**
- Same stock_code + signal_date repeated keys: **81879**
- Same candidate re-evaluated across multiple files: **81880**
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
| v2_conservative_ranker | 34418 | 16588 | 17830 | 48.2 | 0.0004 | -0.0005 | -0.0001 |

## v2 Directional Breakdown (Buy vs Avoid)

Diagnostic only. Splits v2 performance above by expects_positive() direction; does not change scoring or candidate selection.

| direction | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| buy | 6095 | 2728 | 3367 | 44.76 | -0.001 | -0.0018 | -0.0021 |
| avoid | 28323 | 13860 | 14463 | 48.94 | 0.0007 | -0.0003 | 0.0003 |

## v2 Rank Bucket Performance

| bucket | evaluated_count | success_count | failure_count | success_rate | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|
| Top 10 | 657 | 282 | 375 | 42.92 | -0.0008 | -0.0041 | -0.0031 |
| Top 20 | 1262 | 577 | 685 | 45.72 | -0.0001 | -0.002 | -0.0008 |
| Top 50 | 2632 | 1191 | 1441 | 45.25 | -0.0008 | -0.0021 | -0.0023 |
| Top 100 | 3895 | 1746 | 2149 | 44.83 | -0.0008 | -0.0028 | -0.0041 |

Ranking status: **Ranking weak**
Score decile diagnosis: **Ranking flat/random**

## v2 Score Deciles

| decile | evaluated_count | success_count | failure_count | success_rate | avg_final_price_signal_score_v2 | avg_close_t1_return | avg_close_t3_return | avg_close_t5_return |
|---|---|---|---|---|---|---|---|---|
| D1 | 3442 | 1595 | 1847 | 46.34 | 22.04 | 0.0038 | 0.0067 | 0.0127 |
| D2 | 3442 | 1686 | 1756 | 48.98 | 27.01 | 0.0002 | -0.0001 | 0.004 |
| D3 | 3442 | 1669 | 1773 | 48.49 | 29.46 | -0.0004 | 0.0009 | 0.0017 |
| D4 | 3441 | 1682 | 1759 | 48.88 | 31.6 | 0.0007 | -0.0015 | -0.0009 |
| D5 | 3442 | 1659 | 1783 | 48.2 | 33.59 | 0.0008 | -0.0012 | -0.0011 |
| D6 | 3442 | 1744 | 1698 | 50.67 | 35.48 | 0.0001 | -0.0008 | -0.0013 |
| D7 | 3441 | 1757 | 1684 | 51.06 | 37.31 | 0.0 | -0.002 | -0.0041 |
| D8 | 3442 | 1701 | 1741 | 49.42 | 38.98 | -0.0004 | -0.0038 | -0.0063 |
| D9 | 3442 | 1600 | 1842 | 46.48 | 57.18 | 0.0004 | -0.0029 | -0.0055 |
| D10 | 3442 | 1495 | 1947 | 43.43 | 70.01 | -0.0014 | -0.0005 | -0.0005 |

## v2 Component Failure Associations

| component | success_avg | failure_avg | failure_minus_success |
|---|---|---|---|
| base_momentum_score | 43.1495 | 43.7531 | 0.6036 |
| volume_confirmation_score | -0.8756 | -0.7643 | 0.1113 |
| liquidity_score | 2.2281 | 2.1541 | -0.074 |
| overextension_penalty | 0.8786 | 0.8042 | -0.0744 |
| reversal_risk_penalty | 0.6343 | 0.6305 | -0.0038 |
| news_risk_penalty | 0.0857 | 0.0879 | 0.0022 |
| attention_noise_penalty | 0.1945 | 0.1989 | 0.0044 |
| market_regime_penalty | 0.043 | 0.0389 | -0.0041 |

## Benchmark-Adjusted Evaluation Audit

- Benchmark-adjusted evaluated cases: **21509**
- Benchmark-adjusted coverage: **25.82%**
- Benchmark-adjusted success rate: **52.02%**
- Benchmark rows available: **84**
- Benchmark status: **Partial**
- Latest market index file: `data/raw/market_index_20261231.csv`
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

- Duplicate status: **Possible duplicates**
- Benchmark status: **Partial**
- Ranking status: **Ranking weak**

## Next Diagnostic Recommendations

- Deduplicate cumulative dashboard learning metrics by the recommended candidate-level key before interpreting reliability.
- Refresh or extend market index data past the latest candidate dates before expecting benchmark-adjusted coverage.
- Add price-signal component groups as a separate learning loop rather than relying on DART event_type learned rules.
- Do not change v2 score weights until duplicate inflation and benchmark coverage are handled.