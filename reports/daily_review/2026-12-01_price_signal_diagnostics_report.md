# Price Signal Diagnostics Report - 2026-12-01

This diagnostic report evaluates ranking quality for the broad KIS price-candidate pool. It is not investment advice.
이 진단 리포트는 KIS 가격 후보 풀의 랭킹 품질을 점검하기 위한 것이며 투자 조언이 아닙니다.

## Overall Performance

Evaluation snapshots are deduplicated by the shared stable prediction identity before counting outcomes or assigning daily ranks.
평가 수와 일별 순위는 공통 예측 식별자로 반복 스냅샷을 제거한 뒤 집계합니다.

- Cumulative evaluated cases: **29766**
- Success count: **14536**
- Failure count: **15230**
- Pending count: **30854**
- Raw success rate: **48.83%**
- Wilson reliability score: **48.3 / 100**
- Rolling 7-day success rate: **35.61%**
- Rolling 30-day success rate: **48.36%**
- Score version: **v2_conservative_ranker**
- V2 evaluated cases: **29507**
- Current ranking diagnosis: **Ranking inverted / 랭킹 역방향 가능성**

## Rank Bucket Performance

Ranks are recalculated within each signal/prediction day using final_price_signal_score_v2 first, then final_price_signal_score, prediction_score, and price_candidate_score as fallbacks. Each Top N row below is cumulative per day before being aggregated across all evaluated days.
랭킹은 각 signal/prediction 일자 안에서 점수 기준으로 다시 계산하며, 각 Top N은 일별 누적 구간을 전체 평가일에 걸쳐 집계한 값입니다.

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| Top 10 | 708 | 293 | 415 | 41.38% | -0.24% | 0.27% |
| Top 20 | 1327 | 575 | 752 | 43.33% | -0.15% | 0.47% |
| Top 50 | 2466 | 1092 | 1374 | 44.28% | -0.21% | 0.27% |
| Top 100 | 3127 | 1375 | 1752 | 43.97% | -0.18% | 0.29% |
| Rest | 26639 | 13161 | 13478 | 49.41% | 0.03% | 0.06% |

## V2 Penalty Diagnostics by Rank Bucket

Average v2 score and penalties are shown when evaluated rows contain v2 component columns.
평가 데이터에 v2 구성 컬럼이 있을 때 평균 v2 점수와 페널티를 표시합니다.

| bucket | Evaluated | Avg V2 Score | Avg Total V2 Penalty |
|---|---:|---:|---:|
| Top 10 | 708 | 71.66 | 5.00 |
| Top 20 | 1327 | 69.27 | 5.20 |
| Top 50 | 2466 | 66.99 | 5.18 |
| Top 100 | 3127 | 66.00 | 5.00 |
| Rest | 26639 | 32.04 | 7.02 |

V2 scoring impact should be judged after several new daily runs.
V2 점수 산식 효과는 며칠 이상 신규 데이터가 쌓인 뒤 판단해야 합니다.

## Score Bucket Performance

### final_price_signal_score_v2

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 53 | 17 | 36 | 32.08% | -0.80% | 0.29% |
| high | 1347 | 593 | 754 | 44.02% | -0.08% | 0.21% |
| medium | 1638 | 723 | 915 | 44.14% | -0.16% | 0.42% |
| low | 26469 | 13072 | 13397 | 49.39% | 0.04% | 0.06% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### price_signal_score_v1

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 2455 | 1117 | 1338 | 45.50% | -0.12% | 0.25% |
| high | 1341 | 617 | 724 | 46.01% | -0.19% | 0.28% |
| medium | 816 | 437 | 379 | 53.55% | -0.17% | 0.07% |
| low | 24895 | 12234 | 12661 | 49.14% | 0.05% | 0.06% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### prediction_score

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 53 | 17 | 36 | 32.08% | -0.80% | 0.29% |
| high | 1347 | 593 | 754 | 44.02% | -0.08% | 0.21% |
| medium | 1638 | 723 | 915 | 44.14% | -0.16% | 0.42% |
| low | 26469 | 13072 | 13397 | 49.39% | 0.04% | 0.06% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### final_price_signal_score

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 53 | 17 | 36 | 32.08% | -0.80% | 0.29% |
| high | 1347 | 593 | 754 | 44.02% | -0.08% | 0.21% |
| medium | 1638 | 723 | 915 | 44.14% | -0.16% | 0.42% |
| low | 26469 | 13072 | 13397 | 49.39% | 0.04% | 0.06% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### price_candidate_score

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 85 | 25 | 60 | 29.41% | -1.88% | 0.29% |
| high | 1373 | 601 | 772 | 43.77% | -0.09% | 0.21% |
| medium | 1650 | 726 | 924 | 44.00% | -0.17% | 0.42% |
| low | 26658 | 13184 | 13474 | 49.46% | 0.03% | 0.06% |
| unknown | 0 | 0 | 0 | Insufficient data / 데이터 부족 | N/A | N/A |

## Volume and Supplementary Signal Diagnostics

### risk_noise_bucket

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| high_risk_noise | 46 | 20 | 26 | 43.48% | 1.03% | 0.99% |
| nan | 27770 | 13578 | 14192 | 48.89% | 0.02% | 0.08% |
| no_risk_noise | 917 | 452 | 465 | 49.29% | -0.15% | 0.07% |
| risk_noise_detected | 1033 | 486 | 547 | 47.05% | -0.09% | 0.04% |

### social_attention_bucket

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| high_attention | 96 | 52 | 44 | 54.17% | -0.92% | -0.09% |
| low_attention | 952 | 466 | 486 | 48.95% | -0.22% | 0.17% |
| medium_attention | 948 | 440 | 508 | 46.41% | 0.12% | 0.01% |
| nan | 27770 | 13578 | 14192 | 48.89% | 0.02% | 0.08% |

### volume_ratio_bucket

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| high | 1867 | 844 | 1023 | 45.21% | 0.20% | 0.23% |
| normal | 26355 | 13169 | 13186 | 49.97% | 0.03% | 0.08% |
| unknown | 694 | 49 | 645 | 7.06% | -0.47% | -0.11% |
| very_high | 850 | 474 | 376 | 55.76% | -0.80% | -0.20% |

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
| 005710 |  |  | 2026-08-04 | 2026-08-04 | 1.0 | 75.46 | 75.46 | v2_conservative_ranker | 75.46 | 75.46 | 0.0 | 0.0 | 1.0 | 1.4661 | -0.0009 |  | failure |
| 008470 |  |  | 2026-08-04 | 2026-08-04 | 7.0 | 67.01 | 67.01 | v2_conservative_ranker | 67.01 | 67.01 | 3.32 | 0.0 | 1.0 | 1.5753 | -0.0119 |  | failure |
| 340570 |  |  | 2026-08-05 | 2026-08-05 | 2.0 | 76.59 | 76.59 | v2_conservative_ranker | 76.59 | 76.59 | 3.85 | 0.0 | 0.0 | 1.8303 | -0.0301 |  | failure |
| 330730 |  |  | 2026-08-05 | 2026-08-05 | 4.0 | 72.06 | 72.06 | v2_conservative_ranker | 72.06 | 72.06 | 0.0 | 0.0 | 0.0 | 1.4483 | -0.001 |  | failure |
| 005710 |  |  | 2026-08-05 | 2026-08-05 | 8.0 | 67.99 | 67.99 | v2_conservative_ranker | 67.99 | 67.99 | 0.0 | 0.0 | 1.0 | 0.4993 | -0.0026 |  | failure |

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