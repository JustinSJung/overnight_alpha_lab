# Price Signal Diagnostics Report - 2026-12-29

This diagnostic report evaluates ranking quality for the broad KIS price-candidate pool. It is not investment advice.
이 진단 리포트는 KIS 가격 후보 풀의 랭킹 품질을 점검하기 위한 것이며 투자 조언이 아닙니다.

## Overall Performance

Evaluation snapshots are deduplicated by the shared stable prediction identity before counting outcomes or assigning daily ranks.
평가 수와 일별 순위는 공통 예측 식별자로 반복 스냅샷을 제거한 뒤 집계합니다.

- Cumulative evaluated cases: **34411**
- Success count: **16793**
- Failure count: **17618**
- Pending count: **46069**
- Raw success rate: **48.80%**
- Wilson reliability score: **48.3 / 100**
- Rolling 7-day success rate: **47.28%**
- Rolling 30-day success rate: **40.97%**
- Score version: **v2_conservative_ranker**
- V2 evaluated cases: **34152**
- Current ranking diagnosis: **Ranking inverted / 랭킹 역방향 가능성**

## Rank Bucket Performance

Ranks are recalculated within each signal/prediction day using final_price_signal_score_v2 first, then final_price_signal_score, prediction_score, and price_candidate_score as fallbacks. Each Top N row below is cumulative per day before being aggregated across all evaluated days.
랭킹은 각 signal/prediction 일자 안에서 점수 기준으로 다시 계산하며, 각 Top N은 일별 누적 구간을 전체 평가일에 걸쳐 집계한 값입니다.

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| Top 10 | 713 | 301 | 412 | 42.22% | -0.27% | 0.16% |
| Top 20 | 1339 | 595 | 744 | 44.44% | -0.11% | 0.32% |
| Top 50 | 2735 | 1241 | 1494 | 45.37% | -0.15% | 0.11% |
| Top 100 | 4052 | 1820 | 2232 | 44.92% | -0.14% | 0.11% |
| Rest | 30359 | 14973 | 15386 | 49.32% | -0.01% | 0.12% |

## V2 Penalty Diagnostics by Rank Bucket

Average v2 score and penalties are shown when evaluated rows contain v2 component columns.
평가 데이터에 v2 구성 컬럼이 있을 때 평균 v2 점수와 페널티를 표시합니다.

| bucket | Evaluated | Avg V2 Score | Avg Total V2 Penalty |
|---|---:|---:|---:|
| Top 10 | 713 | 73.72 | 4.42 |
| Top 20 | 1339 | 71.52 | 4.59 |
| Top 50 | 2735 | 69.11 | 4.73 |
| Top 100 | 4052 | 67.93 | 4.74 |
| Rest | 30359 | 34.16 | 7.00 |

V2 scoring impact should be judged after several new daily runs.
V2 점수 산식 효과는 며칠 이상 신규 데이터가 쌓인 뒤 판단해야 합니다.

## Score Bucket Performance

### final_price_signal_score_v2

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 147 | 60 | 87 | 40.82% | -0.15% | 0.86% |
| high | 2707 | 1146 | 1561 | 42.33% | -0.21% | 0.30% |
| medium | 2894 | 1311 | 1583 | 45.30% | -0.07% | 0.33% |
| low | 28404 | 14145 | 14259 | 49.80% | 0.01% | 0.06% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### price_signal_score_v1

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 4488 | 1958 | 2530 | 43.63% | -0.18% | 0.30% |
| high | 2153 | 1037 | 1116 | 48.17% | -0.05% | 0.19% |
| medium | 932 | 501 | 431 | 53.76% | -0.19% | -0.00% |
| low | 26579 | 13166 | 13413 | 49.54% | 0.02% | 0.07% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### prediction_score

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 147 | 60 | 87 | 40.82% | -0.15% | 0.86% |
| high | 2707 | 1146 | 1561 | 42.33% | -0.21% | 0.30% |
| medium | 2894 | 1311 | 1583 | 45.30% | -0.07% | 0.33% |
| low | 28404 | 14145 | 14259 | 49.80% | 0.01% | 0.06% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### final_price_signal_score

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 147 | 60 | 87 | 40.82% | -0.15% | 0.86% |
| high | 2707 | 1146 | 1561 | 42.33% | -0.21% | 0.30% |
| medium | 2894 | 1311 | 1583 | 45.30% | -0.07% | 0.33% |
| low | 28404 | 14145 | 14259 | 49.80% | 0.01% | 0.06% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### price_candidate_score

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 179 | 68 | 111 | 37.99% | -0.78% | 0.86% |
| high | 2733 | 1154 | 1579 | 42.22% | -0.21% | 0.30% |
| medium | 2906 | 1314 | 1592 | 45.22% | -0.08% | 0.33% |
| low | 28593 | 14257 | 14336 | 49.86% | 0.00% | 0.06% |
| unknown | 0 | 0 | 0 | Insufficient data / 데이터 부족 | N/A | N/A |

## Volume and Supplementary Signal Diagnostics

### risk_noise_bucket

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| high_risk_noise | 47 | 18 | 29 | 38.30% | 1.27% | 0.99% |
| nan | 32067 | 15648 | 16419 | 48.80% | -0.02% | 0.12% |
| no_risk_noise | 1122 | 559 | 563 | 49.82% | -0.12% | -0.02% |
| risk_noise_detected | 1175 | 568 | 607 | 48.34% | -0.12% | 0.06% |

### social_attention_bucket

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| high_attention | 113 | 59 | 54 | 52.21% | -0.66% | 0.26% |
| low_attention | 1076 | 524 | 552 | 48.70% | -0.17% | 0.10% |
| medium_attention | 1155 | 562 | 593 | 48.66% | 0.03% | -0.05% |
| nan | 32067 | 15648 | 16419 | 48.80% | -0.02% | 0.12% |

### volume_ratio_bucket

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| high | 2771 | 1267 | 1504 | 45.72% | 0.12% | 0.29% |
| normal | 29776 | 14891 | 14885 | 50.01% | -0.02% | 0.12% |
| unknown | 723 | 49 | 674 | 6.78% | -0.26% | -0.39% |
| very_high | 1141 | 586 | 555 | 51.36% | -0.46% | -0.24% |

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