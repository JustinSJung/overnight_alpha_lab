# Price Signal Diagnostics Report - 2026-12-28

This diagnostic report evaluates ranking quality for the broad KIS price-candidate pool. It is not investment advice.
이 진단 리포트는 KIS 가격 후보 풀의 랭킹 품질을 점검하기 위한 것이며 투자 조언이 아닙니다.

## Overall Performance

Evaluation snapshots are deduplicated by the shared stable prediction identity before counting outcomes or assigning daily ranks.
평가 수와 일별 순위는 공통 예측 식별자로 반복 스냅샷을 제거한 뒤 집계합니다.

- Cumulative evaluated cases: **36027**
- Success count: **17636**
- Failure count: **18391**
- Pending count: **43066**
- Raw success rate: **48.95%**
- Wilson reliability score: **48.4 / 100**
- Rolling 7-day success rate: **45.86%**
- Rolling 30-day success rate: **43.13%**
- Score version: **v2_conservative_ranker**
- V2 evaluated cases: **35768**
- Current ranking diagnosis: **Ranking inverted / 랭킹 역방향 가능성**

## Rank Bucket Performance

Ranks are recalculated within each signal/prediction day using final_price_signal_score_v2 first, then final_price_signal_score, prediction_score, and price_candidate_score as fallbacks. Each Top N row below is cumulative per day before being aggregated across all evaluated days.
랭킹은 각 signal/prediction 일자 안에서 점수 기준으로 다시 계산하며, 각 Top N은 일별 누적 구간을 전체 평가일에 걸쳐 집계한 값입니다.

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| Top 10 | 739 | 317 | 422 | 42.90% | -0.24% | 0.23% |
| Top 20 | 1387 | 620 | 767 | 44.70% | -0.12% | 0.30% |
| Top 50 | 2796 | 1269 | 1527 | 45.39% | -0.18% | 0.07% |
| Top 100 | 4087 | 1841 | 2246 | 45.05% | -0.16% | 0.07% |
| Rest | 31940 | 15795 | 16145 | 49.45% | -0.02% | 0.10% |

## V2 Penalty Diagnostics by Rank Bucket

Average v2 score and penalties are shown when evaluated rows contain v2 component columns.
평가 데이터에 v2 구성 컬럼이 있을 때 평균 v2 점수와 페널티를 표시합니다.

| bucket | Evaluated | Avg V2 Score | Avg Total V2 Penalty |
|---|---:|---:|---:|
| Top 10 | 739 | 73.35 | 4.43 |
| Top 20 | 1387 | 71.16 | 4.64 |
| Top 50 | 2796 | 68.79 | 4.78 |
| Top 100 | 4087 | 67.62 | 4.79 |
| Rest | 31940 | 33.77 | 7.00 |

V2 scoring impact should be judged after several new daily runs.
V2 점수 산식 효과는 며칠 이상 신규 데이터가 쌓인 뒤 판단해야 합니다.

## Score Bucket Performance

### final_price_signal_score_v2

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 129 | 53 | 76 | 41.09% | -0.08% | 0.86% |
| high | 2567 | 1113 | 1454 | 43.36% | -0.21% | 0.27% |
| medium | 2870 | 1310 | 1560 | 45.64% | -0.10% | 0.28% |
| low | 30202 | 15029 | 15173 | 49.76% | -0.00% | 0.05% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### price_signal_score_v1

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 4347 | 1933 | 2414 | 44.47% | -0.21% | 0.23% |
| high | 2150 | 1036 | 1114 | 48.19% | -0.06% | 0.14% |
| medium | 963 | 518 | 445 | 53.79% | -0.20% | -0.10% |
| low | 28308 | 14018 | 14290 | 49.52% | 0.01% | 0.08% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### prediction_score

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 129 | 53 | 76 | 41.09% | -0.08% | 0.86% |
| high | 2567 | 1113 | 1454 | 43.36% | -0.21% | 0.27% |
| medium | 2870 | 1310 | 1560 | 45.64% | -0.10% | 0.28% |
| low | 30202 | 15029 | 15173 | 49.76% | -0.00% | 0.05% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### final_price_signal_score

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 129 | 53 | 76 | 41.09% | -0.08% | 0.86% |
| high | 2567 | 1113 | 1454 | 43.36% | -0.21% | 0.27% |
| medium | 2870 | 1310 | 1560 | 45.64% | -0.10% | 0.28% |
| low | 30202 | 15029 | 15173 | 49.76% | -0.00% | 0.05% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### price_candidate_score

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 161 | 61 | 100 | 37.89% | -0.79% | 0.86% |
| high | 2593 | 1121 | 1472 | 43.23% | -0.21% | 0.27% |
| medium | 2882 | 1313 | 1569 | 45.56% | -0.11% | 0.28% |
| low | 30391 | 15141 | 15250 | 49.82% | -0.01% | 0.05% |
| unknown | 0 | 0 | 0 | Insufficient data / 데이터 부족 | N/A | N/A |

## Volume and Supplementary Signal Diagnostics

### risk_noise_bucket

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| high_risk_noise | 54 | 21 | 33 | 38.89% | 1.37% | 1.19% |
| nan | 33470 | 16393 | 17077 | 48.98% | -0.03% | 0.10% |
| no_risk_noise | 1221 | 609 | 612 | 49.88% | -0.10% | 0.13% |
| risk_noise_detected | 1282 | 613 | 669 | 47.82% | -0.08% | -0.05% |

### social_attention_bucket

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| high_attention | 118 | 64 | 54 | 54.24% | -0.60% | 0.29% |
| low_attention | 1187 | 578 | 609 | 48.69% | -0.15% | 0.06% |
| medium_attention | 1252 | 601 | 651 | 48.00% | 0.09% | 0.05% |
| nan | 33470 | 16393 | 17077 | 48.98% | -0.03% | 0.10% |

### volume_ratio_bucket

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| high | 2773 | 1288 | 1485 | 46.45% | 0.10% | 0.28% |
| normal | 31316 | 15692 | 15624 | 50.11% | -0.02% | 0.11% |
| unknown | 773 | 49 | 724 | 6.34% | -0.24% | -0.39% |
| very_high | 1165 | 607 | 558 | 52.10% | -0.59% | -0.34% |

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
| 064800 |  |  | 2026-08-31 | 2026-08-31 | 3.0 | 68.11 | 68.11 | v2_conservative_ranker | 68.11 | 68.11 | 8.37 | 0.0 | 0.0 | 2.3256 | -0.0941 |  | failure |
| 267320 | 나인테크 | 나인테크 | 2026-08-31 | 2026-08-31 | 2.0 | 72.69 | 72.69 | v2_conservative_ranker | 72.69 | 72.69 | 0.0 | 0.0 | 0.0 | 1.7913 | 0.0 |  | failure |
| 006220 |  |  | 2026-08-31 | 2026-08-31 | 1.0 | 73.27 | 73.27 | v2_conservative_ranker | 73.27 | 73.27 | 0.0 | 0.0 | 6.0 | 1.8653 | -0.002 |  | failure |
| 023760 |  |  | 2026-09-01 | 2026-09-01 | 3.0 | 72.9 | 72.9 | v2_conservative_ranker | 72.9 | 72.9 | 0.0 | 0.0 | 0.0 | 1.1506 | -0.007 |  | failure |
| 023760 |  |  | 2026-09-02 | 2026-09-02 | 3.0 | 65.41 | 65.41 | v2_conservative_ranker | 65.41 | 65.41 | 0.0 | 0.0 | 3.0 | 0.0439 | -0.0014 |  | failure |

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