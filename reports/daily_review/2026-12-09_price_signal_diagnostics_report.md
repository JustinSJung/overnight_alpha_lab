# Price Signal Diagnostics Report - 2026-12-09

This diagnostic report evaluates ranking quality for the broad KIS price-candidate pool. It is not investment advice.
이 진단 리포트는 KIS 가격 후보 풀의 랭킹 품질을 점검하기 위한 것이며 투자 조언이 아닙니다.

## Overall Performance

Evaluation snapshots are deduplicated by the shared stable prediction identity before counting outcomes or assigning daily ranks.
평가 수와 일별 순위는 공통 예측 식별자로 반복 스냅샷을 제거한 뒤 집계합니다.

- Cumulative evaluated cases: **31988**
- Success count: **15645**
- Failure count: **16343**
- Pending count: **33803**
- Raw success rate: **48.91%**
- Wilson reliability score: **48.4 / 100**
- Rolling 7-day success rate: **46.02%**
- Rolling 30-day success rate: **46.47%**
- Score version: **v2_conservative_ranker**
- V2 evaluated cases: **31729**
- Current ranking diagnosis: **Ranking inverted / 랭킹 역방향 가능성**

## Rank Bucket Performance

Ranks are recalculated within each signal/prediction day using final_price_signal_score_v2 first, then final_price_signal_score, prediction_score, and price_candidate_score as fallbacks. Each Top N row below is cumulative per day before being aggregated across all evaluated days.
랭킹은 각 signal/prediction 일자 안에서 점수 기준으로 다시 계산하며, 각 Top N은 일별 누적 구간을 전체 평가일에 걸쳐 집계한 값입니다.

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| Top 10 | 749 | 314 | 435 | 41.92% | -0.24% | 0.17% |
| Top 20 | 1409 | 616 | 793 | 43.72% | -0.14% | 0.42% |
| Top 50 | 2689 | 1208 | 1481 | 44.92% | -0.18% | 0.17% |
| Top 100 | 3563 | 1587 | 1976 | 44.54% | -0.20% | 0.09% |
| Rest | 28425 | 14058 | 14367 | 49.46% | 0.00% | 0.00% |

## V2 Penalty Diagnostics by Rank Bucket

Average v2 score and penalties are shown when evaluated rows contain v2 component columns.
평가 데이터에 v2 구성 컬럼이 있을 때 평균 v2 점수와 페널티를 표시합니다.

| bucket | Evaluated | Avg V2 Score | Avg Total V2 Penalty |
|---|---:|---:|---:|
| Top 10 | 749 | 72.15 | 4.89 |
| Top 20 | 1409 | 69.78 | 5.07 |
| Top 50 | 2689 | 67.52 | 5.09 |
| Top 100 | 3563 | 66.71 | 4.95 |
| Rest | 28425 | 32.81 | 7.01 |

V2 scoring impact should be judged after several new daily runs.
V2 점수 산식 효과는 며칠 이상 신규 데이터가 쌓인 뒤 판단해야 합니다.

## Score Bucket Performance

### final_price_signal_score_v2

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 78 | 31 | 47 | 39.74% | -0.20% | 1.12% |
| high | 1841 | 807 | 1034 | 43.83% | -0.17% | 0.23% |
| medium | 2162 | 980 | 1182 | 45.33% | -0.14% | 0.28% |
| low | 27648 | 13696 | 13952 | 49.54% | 0.01% | -0.02% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### price_signal_score_v1

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 3216 | 1434 | 1782 | 44.59% | -0.25% | 0.25% |
| high | 1706 | 832 | 874 | 48.77% | -0.04% | 0.08% |
| medium | 872 | 468 | 404 | 53.67% | -0.25% | -0.22% |
| low | 25935 | 12780 | 13155 | 49.28% | 0.03% | -0.01% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### prediction_score

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 78 | 31 | 47 | 39.74% | -0.20% | 1.12% |
| high | 1841 | 807 | 1034 | 43.83% | -0.17% | 0.23% |
| medium | 2162 | 980 | 1182 | 45.33% | -0.14% | 0.28% |
| low | 27648 | 13696 | 13952 | 49.54% | 0.01% | -0.02% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### final_price_signal_score

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 78 | 31 | 47 | 39.74% | -0.20% | 1.12% |
| high | 1841 | 807 | 1034 | 43.83% | -0.17% | 0.23% |
| medium | 2162 | 980 | 1182 | 45.33% | -0.14% | 0.28% |
| low | 27648 | 13696 | 13952 | 49.54% | 0.01% | -0.02% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### price_candidate_score

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 110 | 39 | 71 | 35.45% | -1.21% | 1.12% |
| high | 1867 | 815 | 1052 | 43.65% | -0.18% | 0.23% |
| medium | 2174 | 983 | 1191 | 45.22% | -0.15% | 0.28% |
| low | 27837 | 13808 | 14029 | 49.60% | 0.01% | -0.02% |
| unknown | 0 | 0 | 0 | Insufficient data / 데이터 부족 | N/A | N/A |

## Volume and Supplementary Signal Diagnostics

### risk_noise_bucket

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| high_risk_noise | 50 | 20 | 30 | 40.00% | 1.09% | 1.20% |
| nan | 29775 | 14574 | 15201 | 48.95% | -0.01% | 0.01% |
| no_risk_noise | 1068 | 534 | 534 | 50.00% | -0.21% | -0.04% |
| risk_noise_detected | 1095 | 517 | 578 | 47.21% | 0.01% | -0.12% |

### social_attention_bucket

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| high_attention | 98 | 52 | 46 | 53.06% | -0.68% | -0.19% |
| low_attention | 1018 | 497 | 521 | 48.82% | -0.17% | 0.02% |
| medium_attention | 1097 | 522 | 575 | 47.58% | 0.07% | -0.09% |
| nan | 29775 | 14574 | 15201 | 48.95% | -0.01% | 0.01% |

### volume_ratio_bucket

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| high | 2231 | 1033 | 1198 | 46.30% | 0.24% | 0.31% |
| normal | 28078 | 14035 | 14043 | 49.99% | -0.01% | -0.00% |
| unknown | 706 | 48 | 658 | 6.80% | -0.47% | -0.28% |
| very_high | 973 | 529 | 444 | 54.37% | -0.64% | -0.26% |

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