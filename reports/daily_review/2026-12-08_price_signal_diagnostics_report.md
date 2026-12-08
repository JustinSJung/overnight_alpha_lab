# Price Signal Diagnostics Report - 2026-12-08

This diagnostic report evaluates ranking quality for the broad KIS price-candidate pool. It is not investment advice.
이 진단 리포트는 KIS 가격 후보 풀의 랭킹 품질을 점검하기 위한 것이며 투자 조언이 아닙니다.

## Overall Performance

Evaluation snapshots are deduplicated by the shared stable prediction identity before counting outcomes or assigning daily ranks.
평가 수와 일별 순위는 공통 예측 식별자로 반복 스냅샷을 제거한 뒤 집계합니다.

- Cumulative evaluated cases: **31372**
- Success count: **15307**
- Failure count: **16065**
- Pending count: **34355**
- Raw success rate: **48.79%**
- Wilson reliability score: **48.2 / 100**
- Rolling 7-day success rate: **46.84%**
- Rolling 30-day success rate: **45.25%**
- Score version: **v2_conservative_ranker**
- V2 evaluated cases: **31113**
- Current ranking diagnosis: **Ranking inverted / 랭킹 역방향 가능성**

## Rank Bucket Performance

Ranks are recalculated within each signal/prediction day using final_price_signal_score_v2 first, then final_price_signal_score, prediction_score, and price_candidate_score as fallbacks. Each Top N row below is cumulative per day before being aggregated across all evaluated days.
랭킹은 각 signal/prediction 일자 안에서 점수 기준으로 다시 계산하며, 각 Top N은 일별 누적 구간을 전체 평가일에 걸쳐 집계한 값입니다.

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| Top 10 | 725 | 301 | 424 | 41.52% | -0.30% | 0.10% |
| Top 20 | 1364 | 597 | 767 | 43.77% | -0.19% | 0.37% |
| Top 50 | 2617 | 1181 | 1436 | 45.13% | -0.21% | 0.14% |
| Top 100 | 3467 | 1561 | 1906 | 45.02% | -0.21% | 0.06% |
| Rest | 27905 | 13746 | 14159 | 49.26% | 0.02% | -0.01% |

## V2 Penalty Diagnostics by Rank Bucket

Average v2 score and penalties are shown when evaluated rows contain v2 component columns.
평가 데이터에 v2 구성 컬럼이 있을 때 평균 v2 점수와 페널티를 표시합니다.

| bucket | Evaluated | Avg V2 Score | Avg Total V2 Penalty |
|---|---:|---:|---:|
| Top 10 | 725 | 72.19 | 4.85 |
| Top 20 | 1364 | 69.83 | 5.02 |
| Top 50 | 2617 | 67.54 | 5.05 |
| Top 100 | 3467 | 66.73 | 4.91 |
| Rest | 27905 | 32.80 | 7.07 |

V2 scoring impact should be judged after several new daily runs.
V2 점수 산식 효과는 며칠 이상 신규 데이터가 쌓인 뒤 판단해야 합니다.

## Score Bucket Performance

### final_price_signal_score_v2

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 75 | 28 | 47 | 37.33% | -0.35% | 0.94% |
| high | 1801 | 800 | 1001 | 44.42% | -0.17% | 0.25% |
| medium | 2093 | 959 | 1134 | 45.82% | -0.12% | 0.25% |
| low | 27144 | 13389 | 13755 | 49.33% | 0.02% | -0.04% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### price_signal_score_v1

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 3161 | 1434 | 1727 | 45.37% | -0.26% | 0.21% |
| high | 1662 | 812 | 850 | 48.86% | -0.04% | 0.02% |
| medium | 871 | 470 | 401 | 53.96% | -0.22% | -0.17% |
| low | 25419 | 12460 | 12959 | 49.02% | 0.05% | -0.03% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### prediction_score

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 75 | 28 | 47 | 37.33% | -0.35% | 0.94% |
| high | 1801 | 800 | 1001 | 44.42% | -0.17% | 0.25% |
| medium | 2093 | 959 | 1134 | 45.82% | -0.12% | 0.25% |
| low | 27144 | 13389 | 13755 | 49.33% | 0.02% | -0.04% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### final_price_signal_score

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 75 | 28 | 47 | 37.33% | -0.35% | 0.94% |
| high | 1801 | 800 | 1001 | 44.42% | -0.17% | 0.25% |
| medium | 2093 | 959 | 1134 | 45.82% | -0.12% | 0.25% |
| low | 27144 | 13389 | 13755 | 49.33% | 0.02% | -0.04% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### price_candidate_score

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 107 | 36 | 71 | 33.64% | -1.34% | 0.94% |
| high | 1827 | 808 | 1019 | 44.23% | -0.18% | 0.25% |
| medium | 2105 | 962 | 1143 | 45.70% | -0.13% | 0.25% |
| low | 27333 | 13501 | 13832 | 49.39% | 0.02% | -0.04% |
| unknown | 0 | 0 | 0 | Insufficient data / 데이터 부족 | N/A | N/A |

## Volume and Supplementary Signal Diagnostics

### risk_noise_bucket

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| high_risk_noise | 52 | 19 | 33 | 36.54% | 1.88% | 1.19% |
| nan | 29224 | 14276 | 14948 | 48.85% | -0.00% | 0.00% |
| no_risk_noise | 1014 | 510 | 504 | 50.30% | -0.24% | -0.09% |
| risk_noise_detected | 1082 | 502 | 580 | 46.40% | -0.02% | -0.20% |

### social_attention_bucket

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| high_attention | 97 | 53 | 44 | 54.64% | -0.99% | -0.43% |
| low_attention | 999 | 486 | 513 | 48.65% | -0.21% | -0.11% |
| medium_attention | 1052 | 492 | 560 | 46.77% | 0.12% | -0.08% |
| nan | 29224 | 14276 | 14948 | 48.85% | -0.00% | 0.00% |

### volume_ratio_bucket

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| high | 2194 | 1023 | 1171 | 46.63% | 0.20% | 0.25% |
| normal | 27461 | 13701 | 13760 | 49.89% | 0.01% | -0.01% |
| unknown | 742 | 50 | 692 | 6.74% | -0.40% | -0.20% |
| very_high | 975 | 533 | 442 | 54.67% | -0.63% | -0.31% |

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
| 215480 | 토박스코리아 | 토박스코리아 | 2026-08-10 | 2026-08-10 | 1.0 | 75.47 | 75.47 | v2_conservative_ranker | 75.47 | 75.47 | 0.0 | 0.0 | 0.0 | 2.0442 | -0.0254 |  | failure |
| 144510 |  |  | 2026-08-10 | 2026-08-10 | 24.0 | 66.08 | 66.08 | v2_conservative_ranker | 66.08 | 66.08 | 0.0 | 0.0 | 6.0 | 1.1388 | -0.0156 |  | failure |
| 263750 | 펄어비스 | 펄어비스 | 2026-08-11 | 2026-08-11 | 1.0 | 78.49 | 78.49 | v2_conservative_ranker | 78.49 | 78.49 | 0.0 | 0.0 | 0.0 | 1.9915 | -0.145 |  | failure |
| 053580 |  |  | 2026-08-11 | 2026-08-11 | 12.0 | 70.37 | 70.37 | v2_conservative_ranker | 70.37 | 70.37 | 0.0 | 0.0 | 0.0 | 0.6442 | -0.0056 |  | failure |
| 403550 |  |  | 2026-08-11 | 2026-08-11 | 14.0 | 69.13 | 69.13 | v2_conservative_ranker | 69.13 | 69.13 | 0.0 | 0.0 | 0.0 | 0.5787 | -0.0358 |  | failure |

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