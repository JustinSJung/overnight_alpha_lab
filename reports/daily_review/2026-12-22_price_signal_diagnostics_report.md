# Price Signal Diagnostics Report - 2026-12-22

This diagnostic report evaluates ranking quality for the broad KIS price-candidate pool. It is not investment advice.
이 진단 리포트는 KIS 가격 후보 풀의 랭킹 품질을 점검하기 위한 것이며 투자 조언이 아닙니다.

## Overall Performance

Evaluation snapshots are deduplicated by the shared stable prediction identity before counting outcomes or assigning daily ranks.
평가 수와 일별 순위는 공통 예측 식별자로 반복 스냅샷을 제거한 뒤 집계합니다.

- Cumulative evaluated cases: **33632**
- Success count: **16307**
- Failure count: **17325**
- Pending count: **42723**
- Raw success rate: **48.49%**
- Wilson reliability score: **48.0 / 100**
- Rolling 7-day success rate: **44.38%**
- Rolling 30-day success rate: **42.70%**
- Score version: **v2_conservative_ranker**
- V2 evaluated cases: **33373**
- Current ranking diagnosis: **Ranking inverted / 랭킹 역방향 가능성**

## Rank Bucket Performance

Ranks are recalculated within each signal/prediction day using final_price_signal_score_v2 first, then final_price_signal_score, prediction_score, and price_candidate_score as fallbacks. Each Top N row below is cumulative per day before being aggregated across all evaluated days.
랭킹은 각 signal/prediction 일자 안에서 점수 기준으로 다시 계산하며, 각 Top N은 일별 누적 구간을 전체 평가일에 걸쳐 집계한 값입니다.

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| Top 10 | 724 | 314 | 410 | 43.37% | -0.25% | -0.09% |
| Top 20 | 1348 | 604 | 744 | 44.81% | -0.11% | 0.08% |
| Top 50 | 2664 | 1218 | 1446 | 45.72% | -0.16% | -0.08% |
| Top 100 | 3831 | 1735 | 2096 | 45.29% | -0.16% | -0.11% |
| Rest | 29801 | 14572 | 15229 | 48.90% | 0.02% | -0.19% |

## V2 Penalty Diagnostics by Rank Bucket

Average v2 score and penalties are shown when evaluated rows contain v2 component columns.
평가 데이터에 v2 구성 컬럼이 있을 때 평균 v2 점수와 페널티를 표시합니다.

| bucket | Evaluated | Avg V2 Score | Avg Total V2 Penalty |
|---|---:|---:|---:|
| Top 10 | 724 | 73.05 | 4.57 |
| Top 20 | 1348 | 70.89 | 4.79 |
| Top 50 | 2664 | 68.56 | 4.88 |
| Top 100 | 3831 | 67.43 | 4.84 |
| Rest | 29801 | 33.58 | 7.04 |

V2 scoring impact should be judged after several new daily runs.
V2 점수 산식 효과는 며칠 이상 신규 데이터가 쌓인 뒤 판단해야 합니다.

## Score Bucket Performance

### final_price_signal_score_v2

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 114 | 46 | 68 | 40.35% | -0.12% | 0.57% |
| high | 2331 | 1005 | 1326 | 43.11% | -0.24% | 0.13% |
| medium | 2593 | 1180 | 1413 | 45.51% | -0.08% | 0.11% |
| low | 28335 | 13945 | 14390 | 49.21% | 0.04% | -0.24% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### price_signal_score_v1

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 3952 | 1747 | 2205 | 44.21% | -0.22% | 0.04% |
| high | 1955 | 940 | 1015 | 48.08% | -0.06% | -0.11% |
| medium | 924 | 492 | 432 | 53.25% | -0.12% | -0.28% |
| low | 26542 | 12997 | 13545 | 48.97% | 0.05% | -0.22% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### prediction_score

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 114 | 46 | 68 | 40.35% | -0.12% | 0.57% |
| high | 2331 | 1005 | 1326 | 43.11% | -0.24% | 0.13% |
| medium | 2593 | 1180 | 1413 | 45.51% | -0.08% | 0.11% |
| low | 28335 | 13945 | 14390 | 49.21% | 0.04% | -0.24% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### final_price_signal_score

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 114 | 46 | 68 | 40.35% | -0.12% | 0.57% |
| high | 2331 | 1005 | 1326 | 43.11% | -0.24% | 0.13% |
| medium | 2593 | 1180 | 1413 | 45.51% | -0.08% | 0.11% |
| low | 28335 | 13945 | 14390 | 49.21% | 0.04% | -0.24% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### price_candidate_score

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 146 | 54 | 92 | 36.99% | -0.90% | 0.57% |
| high | 2357 | 1013 | 1344 | 42.98% | -0.24% | 0.13% |
| medium | 2605 | 1183 | 1422 | 45.41% | -0.09% | 0.11% |
| low | 28524 | 14057 | 14467 | 49.28% | 0.03% | -0.24% |
| unknown | 0 | 0 | 0 | Insufficient data / 데이터 부족 | N/A | N/A |

## Volume and Supplementary Signal Diagnostics

### risk_noise_bucket

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| high_risk_noise | 56 | 22 | 34 | 39.29% | 1.50% | 1.17% |
| nan | 31343 | 15201 | 16142 | 48.50% | -0.00% | -0.17% |
| no_risk_noise | 1059 | 520 | 539 | 49.10% | -0.06% | -0.18% |
| risk_noise_detected | 1174 | 564 | 610 | 48.04% | -0.11% | -0.45% |

### social_attention_bucket

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| high_attention | 109 | 57 | 52 | 52.29% | -0.38% | 0.18% |
| low_attention | 1090 | 526 | 564 | 48.26% | -0.14% | -0.25% |
| medium_attention | 1090 | 523 | 567 | 47.98% | 0.07% | -0.36% |
| nan | 31343 | 15201 | 16142 | 48.50% | -0.00% | -0.17% |

### volume_ratio_bucket

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| high | 2564 | 1185 | 1379 | 46.22% | 0.14% | 0.16% |
| normal | 29185 | 14491 | 14694 | 49.65% | 0.01% | -0.19% |
| unknown | 785 | 51 | 734 | 6.50% | -0.32% | -0.72% |
| very_high | 1098 | 580 | 518 | 52.82% | -0.54% | -0.56% |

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
| 368970 |  |  | 2026-08-24 | 2026-08-24 | 5.0 | 66.46 | 66.46 | v2_conservative_ranker | 66.46 | 66.46 | 0.0 | 0.0 | 6.0 | 1.2858 | -0.0167 |  | failure |
| 000760 |  |  | 2026-08-24 | 2026-08-24 | 2.0 | 73.25 | 73.25 | v2_conservative_ranker | 73.25 | 73.25 | 0.0 | 0.0 | 3.0 | 5.0213 | -0.0181 |  | failure |
| 290270 |  |  | 2026-08-25 | 2026-08-25 | 3.0 | 69.8 | 69.8 | v2_conservative_ranker | 69.8 | 69.8 | 0.0 | 0.0 | 0.0 | 1.1576 | -0.007 |  | failure |
| 134790 |  |  | 2026-08-27 | 2026-08-27 | 10.0 | 66.49 | 66.49 | v2_conservative_ranker | 66.49 | 66.49 | 0.0 | 0.0 | 0.0 | 1.5455 | 0.0 |  | failure |
| 131100 |  |  | 2026-08-27 | 2026-08-27 | 8.0 | 67.94 | 67.94 | v2_conservative_ranker | 67.94 | 67.94 | 0.0 | 0.0 | 0.0 | 2.4851 | -0.0022 |  | failure |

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