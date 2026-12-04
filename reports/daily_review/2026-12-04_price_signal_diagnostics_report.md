# Price Signal Diagnostics Report - 2026-12-04

This diagnostic report evaluates ranking quality for the broad KIS price-candidate pool. It is not investment advice.
이 진단 리포트는 KIS 가격 후보 풀의 랭킹 품질을 점검하기 위한 것이며 투자 조언이 아닙니다.

## Overall Performance

Evaluation snapshots are deduplicated by the shared stable prediction identity before counting outcomes or assigning daily ranks.
평가 수와 일별 순위는 공통 예측 식별자로 반복 스냅샷을 제거한 뒤 집계합니다.

- Cumulative evaluated cases: **31618**
- Success count: **15403**
- Failure count: **16215**
- Pending count: **32819**
- Raw success rate: **48.72%**
- Wilson reliability score: **48.2 / 100**
- Rolling 7-day success rate: **42.72%**
- Rolling 30-day success rate: **46.63%**
- Score version: **v2_conservative_ranker**
- V2 evaluated cases: **31359**
- Current ranking diagnosis: **Ranking inverted / 랭킹 역방향 가능성**

## Rank Bucket Performance

Ranks are recalculated within each signal/prediction day using final_price_signal_score_v2 first, then final_price_signal_score, prediction_score, and price_candidate_score as fallbacks. Each Top N row below is cumulative per day before being aggregated across all evaluated days.
랭킹은 각 signal/prediction 일자 안에서 점수 기준으로 다시 계산하며, 각 Top N은 일별 누적 구간을 전체 평가일에 걸쳐 집계한 값입니다.

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| Top 10 | 744 | 309 | 435 | 41.53% | -0.27% | 0.31% |
| Top 20 | 1394 | 605 | 789 | 43.40% | -0.16% | 0.53% |
| Top 50 | 2647 | 1174 | 1473 | 44.35% | -0.24% | 0.32% |
| Top 100 | 3468 | 1514 | 1954 | 43.66% | -0.27% | 0.30% |
| Rest | 28150 | 13889 | 14261 | 49.34% | -0.02% | 0.11% |

## V2 Penalty Diagnostics by Rank Bucket

Average v2 score and penalties are shown when evaluated rows contain v2 component columns.
평가 데이터에 v2 구성 컬럼이 있을 때 평균 v2 점수와 페널티를 표시합니다.

| bucket | Evaluated | Avg V2 Score | Avg Total V2 Penalty |
|---|---:|---:|---:|
| Top 10 | 744 | 72.12 | 5.01 |
| Top 20 | 1394 | 69.74 | 5.16 |
| Top 50 | 2647 | 67.43 | 5.14 |
| Top 100 | 3468 | 66.60 | 4.97 |
| Rest | 28150 | 32.58 | 7.11 |

V2 scoring impact should be judged after several new daily runs.
V2 점수 산식 효과는 며칠 이상 신규 데이터가 쌓인 뒤 판단해야 합니다.

## Score Bucket Performance

### final_price_signal_score_v2

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 77 | 30 | 47 | 38.96% | -0.29% | 1.01% |
| high | 1728 | 728 | 1000 | 42.13% | -0.28% | 0.55% |
| medium | 2011 | 853 | 1158 | 42.42% | -0.35% | 0.48% |
| low | 27543 | 13661 | 13882 | 49.60% | 0.01% | 0.07% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### price_signal_score_v1

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 3085 | 1348 | 1737 | 43.70% | -0.32% | 0.54% |
| high | 1603 | 731 | 872 | 45.60% | -0.21% | 0.29% |
| medium | 877 | 469 | 408 | 53.48% | -0.20% | 0.14% |
| low | 25794 | 12724 | 13070 | 49.33% | 0.02% | 0.07% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### prediction_score

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 77 | 30 | 47 | 38.96% | -0.29% | 1.01% |
| high | 1728 | 728 | 1000 | 42.13% | -0.28% | 0.55% |
| medium | 2011 | 853 | 1158 | 42.42% | -0.35% | 0.48% |
| low | 27543 | 13661 | 13882 | 49.60% | 0.01% | 0.07% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### final_price_signal_score

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 77 | 30 | 47 | 38.96% | -0.29% | 1.01% |
| high | 1728 | 728 | 1000 | 42.13% | -0.28% | 0.55% |
| medium | 2011 | 853 | 1158 | 42.42% | -0.35% | 0.48% |
| low | 27543 | 13661 | 13882 | 49.60% | 0.01% | 0.07% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### price_candidate_score

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 109 | 38 | 71 | 34.86% | -1.28% | 1.01% |
| high | 1754 | 736 | 1018 | 41.96% | -0.28% | 0.55% |
| medium | 2023 | 856 | 1167 | 42.31% | -0.36% | 0.48% |
| low | 27732 | 13773 | 13959 | 49.66% | -0.00% | 0.07% |
| unknown | 0 | 0 | 0 | Insufficient data / 데이터 부족 | N/A | N/A |

## Volume and Supplementary Signal Diagnostics

### risk_noise_bucket

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| high_risk_noise | 52 | 23 | 29 | 44.23% | 0.88% | 0.90% |
| nan | 29418 | 14341 | 15077 | 48.75% | -0.04% | 0.12% |
| no_risk_noise | 1025 | 509 | 516 | 49.66% | -0.25% | 0.07% |
| risk_noise_detected | 1123 | 530 | 593 | 47.20% | 0.02% | 0.16% |

### social_attention_bucket

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| high_attention | 104 | 57 | 47 | 54.81% | -0.90% | -0.11% |
| low_attention | 1032 | 507 | 525 | 49.13% | -0.10% | 0.34% |
| medium_attention | 1064 | 498 | 566 | 46.80% | 0.01% | -0.03% |
| nan | 29418 | 14341 | 15077 | 48.75% | -0.04% | 0.12% |

### volume_ratio_bucket

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| high | 2132 | 961 | 1171 | 45.08% | 0.14% | 0.45% |
| normal | 27773 | 13869 | 13904 | 49.94% | -0.03% | 0.10% |
| unknown | 759 | 50 | 709 | 6.59% | -0.29% | 0.24% |
| very_high | 954 | 523 | 431 | 54.82% | -0.73% | -0.06% |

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
| 005710 |  |  | 2026-08-07 | 2026-08-09 | 6.0 | 70.69 | 70.69 | v2_conservative_ranker | 70.69 | 70.69 | 0.0 | 0.0 | 3.0 | 1.1718 | -0.0034 |  | failure |
| 215480 | 토박스코리아 | 토박스코리아 | 2026-08-10 | 2026-08-10 | 1.0 | 75.47 | 75.47 | v2_conservative_ranker | 75.47 | 75.47 | 0.0 | 0.0 | 0.0 | 2.0442 | -0.0254 |  | failure |
| 144510 |  |  | 2026-08-10 | 2026-08-10 | 24.0 | 66.08 | 66.08 | v2_conservative_ranker | 66.08 | 66.08 | 0.0 | 0.0 | 6.0 | 1.1388 | -0.0156 |  | failure |
| 263750 | 펄어비스 | 펄어비스 | 2026-08-11 | 2026-08-11 | 1.0 | 78.49 | 78.49 | v2_conservative_ranker | 78.49 | 78.49 | 0.0 | 0.0 | 0.0 | 1.9915 | -0.145 |  | failure |
| 053580 |  |  | 2026-08-11 | 2026-08-11 | 12.0 | 70.37 | 70.37 | v2_conservative_ranker | 70.37 | 70.37 | 0.0 | 0.0 | 0.0 | 0.6442 | -0.0056 |  | failure |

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