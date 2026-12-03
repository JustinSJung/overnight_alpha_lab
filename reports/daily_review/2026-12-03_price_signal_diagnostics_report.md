# Price Signal Diagnostics Report - 2026-12-03

This diagnostic report evaluates ranking quality for the broad KIS price-candidate pool. It is not investment advice.
이 진단 리포트는 KIS 가격 후보 풀의 랭킹 품질을 점검하기 위한 것이며 투자 조언이 아닙니다.

## Overall Performance

Evaluation snapshots are deduplicated by the shared stable prediction identity before counting outcomes or assigning daily ranks.
평가 수와 일별 순위는 공통 예측 식별자로 반복 스냅샷을 제거한 뒤 집계합니다.

- Cumulative evaluated cases: **31235**
- Success count: **15316**
- Failure count: **15919**
- Pending count: **31927**
- Raw success rate: **49.03%**
- Wilson reliability score: **48.5 / 100**
- Rolling 7-day success rate: **35.14%**
- Rolling 30-day success rate: **48.54%**
- Score version: **v2_conservative_ranker**
- V2 evaluated cases: **30976**
- Current ranking diagnosis: **Ranking inverted / 랭킹 역방향 가능성**

## Rank Bucket Performance

Ranks are recalculated within each signal/prediction day using final_price_signal_score_v2 first, then final_price_signal_score, prediction_score, and price_candidate_score as fallbacks. Each Top N row below is cumulative per day before being aggregated across all evaluated days.
랭킹은 각 signal/prediction 일자 안에서 점수 기준으로 다시 계산하며, 각 Top N은 일별 누적 구간을 전체 평가일에 걸쳐 집계한 값입니다.

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| Top 10 | 744 | 309 | 435 | 41.53% | -0.24% | 0.20% |
| Top 20 | 1393 | 608 | 785 | 43.65% | -0.13% | 0.42% |
| Top 50 | 2620 | 1173 | 1447 | 44.77% | -0.20% | 0.19% |
| Top 100 | 3391 | 1514 | 1877 | 44.65% | -0.19% | 0.14% |
| Rest | 27844 | 13802 | 14042 | 49.57% | 0.01% | 0.03% |

## V2 Penalty Diagnostics by Rank Bucket

Average v2 score and penalties are shown when evaluated rows contain v2 component columns.
평가 데이터에 v2 구성 컬럼이 있을 때 평균 v2 점수와 페널티를 표시합니다.

| bucket | Evaluated | Avg V2 Score | Avg Total V2 Penalty |
|---|---:|---:|---:|
| Top 10 | 744 | 71.98 | 5.04 |
| Top 20 | 1393 | 69.57 | 5.19 |
| Top 50 | 2620 | 67.24 | 5.16 |
| Top 100 | 3391 | 66.37 | 4.99 |
| Rest | 27844 | 32.31 | 7.08 |

V2 scoring impact should be judged after several new daily runs.
V2 점수 산식 효과는 며칠 이상 신규 데이터가 쌓인 뒤 판단해야 합니다.

## Score Bucket Performance

### final_price_signal_score_v2

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 69 | 25 | 44 | 36.23% | -0.27% | 0.37% |
| high | 1559 | 706 | 853 | 45.29% | -0.03% | -0.01% |
| medium | 1881 | 845 | 1036 | 44.92% | -0.16% | 0.15% |
| low | 27467 | 13609 | 13858 | 49.55% | 0.01% | 0.04% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### price_signal_score_v1

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 2816 | 1301 | 1515 | 46.20% | -0.07% | 0.04% |
| high | 1539 | 724 | 815 | 47.04% | -0.14% | 0.00% |
| medium | 874 | 462 | 412 | 52.86% | -0.06% | 0.07% |
| low | 25747 | 12698 | 13049 | 49.32% | 0.02% | 0.04% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### prediction_score

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 69 | 25 | 44 | 36.23% | -0.27% | 0.37% |
| high | 1559 | 706 | 853 | 45.29% | -0.03% | -0.01% |
| medium | 1881 | 845 | 1036 | 44.92% | -0.16% | 0.15% |
| low | 27467 | 13609 | 13858 | 49.55% | 0.01% | 0.04% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### final_price_signal_score

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 69 | 25 | 44 | 36.23% | -0.27% | 0.37% |
| high | 1559 | 706 | 853 | 45.29% | -0.03% | -0.01% |
| medium | 1881 | 845 | 1036 | 44.92% | -0.16% | 0.15% |
| low | 27467 | 13609 | 13858 | 49.55% | 0.01% | 0.04% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### price_candidate_score

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 101 | 33 | 68 | 32.67% | -1.35% | 0.37% |
| high | 1585 | 714 | 871 | 45.05% | -0.04% | -0.01% |
| medium | 1893 | 848 | 1045 | 44.80% | -0.17% | 0.15% |
| low | 27656 | 13721 | 13935 | 49.61% | 0.01% | 0.04% |
| unknown | 0 | 0 | 0 | Insufficient data / 데이터 부족 | N/A | N/A |

## Volume and Supplementary Signal Diagnostics

### risk_noise_bucket

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| high_risk_noise | 52 | 22 | 30 | 42.31% | 0.91% | 0.95% |
| nan | 29051 | 14251 | 14800 | 49.06% | -0.00% | 0.04% |
| no_risk_noise | 1013 | 513 | 500 | 50.64% | -0.20% | 0.01% |
| risk_noise_detected | 1119 | 530 | 589 | 47.36% | -0.05% | -0.00% |

### social_attention_bucket

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| high_attention | 104 | 57 | 47 | 54.81% | -0.91% | -0.13% |
| low_attention | 1025 | 505 | 520 | 49.27% | -0.18% | 0.16% |
| medium_attention | 1055 | 503 | 552 | 47.68% | 0.06% | -0.08% |
| nan | 29051 | 14251 | 14800 | 49.06% | -0.00% | 0.04% |

### volume_ratio_bucket

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| high | 2035 | 936 | 1099 | 46.00% | 0.22% | 0.17% |
| normal | 27528 | 13822 | 13706 | 50.21% | 0.00% | 0.04% |
| unknown | 750 | 50 | 700 | 6.67% | -0.40% | -0.14% |
| very_high | 922 | 508 | 414 | 55.10% | -0.67% | -0.26% |

## Failure Clusters

### High score but failed

| stock_code | stock_name | corp_name | signal_date | prediction_date | candidate_rank | final_price_signal_score | final_price_signal_score_v2 | score_version | prediction_score | price_candidate_score | overextension_penalty | reversal_risk_penalty | news_risk_penalty | volume_ratio_20d | close_t1_return | excess_return_t1 | prediction_result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 024720 |  | 콜마홀딩스 | 2026-07-07 | 2026-07-07 | 1.0 |  |  |  |  | 109.59 |  |  |  | 1.8376 | -0.0316 |  | failure |
| 368970 |  |  | 2026-07-07 | 2026-07-07 | 4.0 |  |  |  |  | 91.23 |  |  |  | 0.371 | 0.0 |  | failure |
| 065770 |  | CS | 2026-07-07 | 2026-07-07 | 5.0 |  |  |  |  | 91.11 |  |  |  | 13.4174 | -0.0352 |  | failure |
| 002780 |  |  | 2026-07-07 | 2026-07-07 | 6.0 |  |  |  |  | 88.59 |  |  |  | 1.9443 | -0.0561 |  | failure |
| 038530 |  |  | 2026-07-07 | 2026-07-07 | 7.0 |  |  |  |  | 85.24 |  |  |  | 4.9367 | -0.1234 |  | failure |

### High-score failures under v2

| stock_code | stock_name | corp_name | signal_date | prediction_date | candidate_rank | final_price_signal_score | final_price_signal_score_v2 | score_version | prediction_score | price_candidate_score | overextension_penalty | reversal_risk_penalty | news_risk_penalty | volume_ratio_20d | close_t1_return | excess_return_t1 | prediction_result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 340570 |  |  | 2026-08-05 | 2026-08-05 | 2.0 | 76.59 | 76.59 | v2_conservative_ranker | 76.59 | 76.59 | 3.85 | 0.0 | 0.0 | 1.8303 | -0.0301 |  | failure |
| 330730 |  |  | 2026-08-05 | 2026-08-05 | 4.0 | 72.06 | 72.06 | v2_conservative_ranker | 72.06 | 72.06 | 0.0 | 0.0 | 0.0 | 1.4483 | -0.001 |  | failure |
| 005710 |  |  | 2026-08-05 | 2026-08-05 | 8.0 | 67.99 | 67.99 | v2_conservative_ranker | 67.99 | 67.99 | 0.0 | 0.0 | 1.0 | 0.4993 | -0.0026 |  | failure |
| 038530 |  |  | 2026-08-05 | 2026-08-05 | 11.0 | 67.62 | 67.62 | v2_conservative_ranker | 67.62 | 67.62 | 7.36 | 0.0 | 2.0 | 2.0159 | 0.0 |  | failure |
| 403550 |  |  | 2026-08-05 | 2026-08-05 | 15.0 | 65.4 | 65.4 | v2_conservative_ranker | 65.4 | 65.4 | 0.0 | 0.0 | 2.0 | 0.8548 | -0.0142 |  | failure |

### High volume but failed

| stock_code | stock_name | corp_name | signal_date | prediction_date | candidate_rank | final_price_signal_score | final_price_signal_score_v2 | score_version | prediction_score | price_candidate_score | overextension_penalty | reversal_risk_penalty | news_risk_penalty | volume_ratio_20d | close_t1_return | excess_return_t1 | prediction_result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 065770 |  | CS | 2026-07-07 | 2026-07-07 | 5.0 |  |  |  |  | 91.11 |  |  |  | 13.4174 | -0.0352 |  | failure |
| 038530 |  |  | 2026-07-07 | 2026-07-07 | 7.0 |  |  |  |  | 85.24 |  |  |  | 4.9367 | -0.1234 |  | failure |
| 263800 |  |  | 2026-07-09 | 2026-07-09 | 1.0 |  |  |  |  | 119.0 |  |  |  | 14.6426 | -0.0544 |  | failure |
| 189330 |  |  | 2026-07-09 | 2026-07-09 | 3.0 |  |  |  |  | 103.0 |  |  |  | 12.8721 | -0.0685 |  | failure |
| 036630 |  |  | 2026-07-09 | 2026-07-09 | 7.0 |  |  |  |  | 83.0 |  |  |  | 9.3765 | -0.0129 |  | failure |

### High risk noise and failed

| stock_code | stock_name | corp_name | signal_date | prediction_date | candidate_rank | final_price_signal_score | final_price_signal_score_v2 | score_version | prediction_score | price_candidate_score | overextension_penalty | reversal_risk_penalty | news_risk_penalty | volume_ratio_20d | close_t1_return | excess_return_t1 | prediction_result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 024720 |  | 콜마홀딩스 | 2026-07-07 | 2026-07-07 | 1.0 |  |  |  |  | 109.59 |  |  |  | 1.8376 | -0.0316 |  | failure |
| 368970 |  |  | 2026-07-07 | 2026-07-07 | 4.0 |  |  |  |  | 91.23 |  |  |  | 0.371 | 0.0 |  | failure |
| 065770 |  | CS | 2026-07-07 | 2026-07-07 | 5.0 |  |  |  |  | 91.11 |  |  |  | 13.4174 | -0.0352 |  | failure |
| 002780 |  |  | 2026-07-07 | 2026-07-07 | 6.0 |  |  |  |  | 88.59 |  |  |  | 1.9443 | -0.0561 |  | failure |
| 038530 |  |  | 2026-07-07 | 2026-07-07 | 7.0 |  |  |  |  | 85.24 |  |  |  | 4.9367 | -0.1234 |  | failure |

### Low score but succeeded

| stock_code | stock_name | corp_name | signal_date | prediction_date | candidate_rank | final_price_signal_score | final_price_signal_score_v2 | score_version | prediction_score | price_candidate_score | overextension_penalty | reversal_risk_penalty | news_risk_penalty | volume_ratio_20d | close_t1_return | excess_return_t1 | prediction_result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0126Z0 |  |  | 2026-07-07 | 2026-07-07 | 34.0 |  |  |  |  | 39.08 |  |  |  | 1.0887 | -0.0685 |  | success |
| 025980 |  |  | 2026-07-07 | 2026-07-07 | 35.0 |  |  |  |  | 36.9 |  |  |  | 0.6787 | -0.0401 |  | success |
| 049950 |  |  | 2026-07-07 | 2026-07-07 | 36.0 |  |  |  |  | 36.37 |  |  |  | 0.7108 | -0.051 |  | success |
| 004380 |  |  | 2026-07-07 | 2026-07-07 | 37.0 |  |  |  |  | 35.0 |  |  |  | 0.3365 | -0.0319 |  | success |
| 019570 |  |  | 2026-07-07 | 2026-07-07 | 38.0 |  |  |  |  | 32.09 |  |  |  | 0.0 | -0.1806 |  | success |

### Low-score successes under v2

| stock_code | stock_name | corp_name | signal_date | prediction_date | candidate_rank | final_price_signal_score | final_price_signal_score_v2 | score_version | prediction_score | price_candidate_score | overextension_penalty | reversal_risk_penalty | news_risk_penalty | volume_ratio_20d | close_t1_return | excess_return_t1 | prediction_result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 010960 |  | 삼호개발 | 2026-07-07 | 2026-07-07 | 2.0 |  |  |  |  | 103.0 |  |  |  | 3.6331 | 0.0644 |  | success |
| 091590 |  | 남화토건 | 2026-07-07 | 2026-07-07 | 3.0 |  |  |  |  | 97.84 |  |  |  | 1.6403 | 0.0797 |  | success |
| 189330 |  | 씨이랩 | 2026-07-07 | 2026-07-07 | 10.0 |  |  |  |  | 78.0 |  |  |  | 0.7827 | 0.2997 |  | success |
| 419540 |  |  | 2026-07-07 | 2026-07-07 | 14.0 |  |  |  |  | 69.23 |  |  |  | 0.4112 | 0.0231 |  | success |
| 008930 |  | 한미사이언스 | 2026-07-07 | 2026-07-07 | 15.0 |  |  |  |  | 68.76 |  |  |  | 0.7538 | 0.0632 |  | success |

## Summary Judgment

- Overall performance remains close to random; ranking quality is not yet clearly proven.
- 전체 성과가 아직 무작위에 가까우며, 랭킹 품질은 명확히 입증되지 않았습니다.
- Current ranking diagnosis: Ranking inverted / 랭킹 역방향 가능성
- V2 scoring impact should be judged after several new daily runs.
- V2 점수 산식 효과는 며칠 이상 신규 데이터가 쌓인 뒤 판단해야 합니다.

Large candidate pools improve statistical reliability. Selected picks are a smaller top-ranked subset for focused monitoring.
큰 후보 풀은 통계적 신뢰도 측정에 도움이 되며, 선별 후보는 집중 모니터링용 상위 후보입니다.