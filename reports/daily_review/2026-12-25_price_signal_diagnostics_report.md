# Price Signal Diagnostics Report - 2026-12-25

This diagnostic report evaluates ranking quality for the broad KIS price-candidate pool. It is not investment advice.
이 진단 리포트는 KIS 가격 후보 풀의 랭킹 품질을 점검하기 위한 것이며 투자 조언이 아닙니다.

## Overall Performance

Evaluation snapshots are deduplicated by the shared stable prediction identity before counting outcomes or assigning daily ranks.
평가 수와 일별 순위는 공통 예측 식별자로 반복 스냅샷을 제거한 뒤 집계합니다.

- Cumulative evaluated cases: **33915**
- Success count: **16559**
- Failure count: **17356**
- Pending count: **45178**
- Raw success rate: **48.83%**
- Wilson reliability score: **48.3 / 100**
- Rolling 7-day success rate: **45.89%**
- Rolling 30-day success rate: **42.93%**
- Score version: **v2_conservative_ranker**
- V2 evaluated cases: **33656**
- Current ranking diagnosis: **Ranking inverted / 랭킹 역방향 가능성**

## Rank Bucket Performance

Ranks are recalculated within each signal/prediction day using final_price_signal_score_v2 first, then final_price_signal_score, prediction_score, and price_candidate_score as fallbacks. Each Top N row below is cumulative per day before being aggregated across all evaluated days.
랭킹은 각 signal/prediction 일자 안에서 점수 기준으로 다시 계산하며, 각 Top N은 일별 누적 구간을 전체 평가일에 걸쳐 집계한 값입니다.

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| Top 10 | 703 | 309 | 394 | 43.95% | -0.25% | 0.04% |
| Top 20 | 1317 | 597 | 720 | 45.33% | -0.11% | 0.20% |
| Top 50 | 2678 | 1233 | 1445 | 46.04% | -0.15% | 0.03% |
| Top 100 | 3936 | 1791 | 2145 | 45.50% | -0.14% | 0.04% |
| Rest | 29979 | 14768 | 15211 | 49.26% | 0.02% | -0.12% |

## V2 Penalty Diagnostics by Rank Bucket

Average v2 score and penalties are shown when evaluated rows contain v2 component columns.
평가 데이터에 v2 구성 컬럼이 있을 때 평균 v2 점수와 페널티를 표시합니다.

| bucket | Evaluated | Avg V2 Score | Avg Total V2 Penalty |
|---|---:|---:|---:|
| Top 10 | 703 | 73.52 | 4.40 |
| Top 20 | 1317 | 71.32 | 4.64 |
| Top 50 | 2678 | 68.90 | 4.80 |
| Top 100 | 3936 | 67.71 | 4.79 |
| Rest | 29979 | 33.89 | 7.05 |

V2 scoring impact should be judged after several new daily runs.
V2 점수 산식 효과는 며칠 이상 신규 데이터가 쌓인 뒤 판단해야 합니다.

## Score Bucket Performance

### final_price_signal_score_v2

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 126 | 54 | 72 | 42.86% | 0.04% | 0.96% |
| high | 2512 | 1090 | 1422 | 43.39% | -0.21% | 0.27% |
| medium | 2765 | 1277 | 1488 | 46.18% | -0.07% | 0.26% |
| low | 28253 | 14007 | 14246 | 49.58% | 0.04% | -0.19% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### price_signal_score_v1

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 4240 | 1900 | 2340 | 44.81% | -0.19% | 0.19% |
| high | 2049 | 996 | 1053 | 48.61% | -0.03% | 0.08% |
| medium | 946 | 515 | 431 | 54.44% | -0.20% | -0.20% |
| low | 26421 | 13017 | 13404 | 49.27% | 0.05% | -0.17% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### prediction_score

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 126 | 54 | 72 | 42.86% | 0.04% | 0.96% |
| high | 2512 | 1090 | 1422 | 43.39% | -0.21% | 0.27% |
| medium | 2765 | 1277 | 1488 | 46.18% | -0.07% | 0.26% |
| low | 28253 | 14007 | 14246 | 49.58% | 0.04% | -0.19% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### final_price_signal_score

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 126 | 54 | 72 | 42.86% | 0.04% | 0.96% |
| high | 2512 | 1090 | 1422 | 43.39% | -0.21% | 0.27% |
| medium | 2765 | 1277 | 1488 | 46.18% | -0.07% | 0.26% |
| low | 28253 | 14007 | 14246 | 49.58% | 0.04% | -0.19% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### price_candidate_score

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 158 | 62 | 96 | 39.24% | -0.71% | 0.96% |
| high | 2538 | 1098 | 1440 | 43.26% | -0.21% | 0.27% |
| medium | 2777 | 1280 | 1497 | 46.09% | -0.08% | 0.26% |
| low | 28442 | 14119 | 14323 | 49.64% | 0.03% | -0.19% |
| unknown | 0 | 0 | 0 | Insufficient data / 데이터 부족 | N/A | N/A |

## Volume and Supplementary Signal Diagnostics

### risk_noise_bucket

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| high_risk_noise | 50 | 20 | 30 | 40.00% | 1.48% | 1.13% |
| nan | 31586 | 15438 | 16148 | 48.88% | -0.00% | -0.10% |
| no_risk_noise | 1087 | 535 | 552 | 49.22% | -0.00% | -0.04% |
| risk_noise_detected | 1192 | 566 | 626 | 47.48% | -0.01% | -0.19% |

### social_attention_bucket

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| high_attention | 110 | 60 | 50 | 54.55% | -0.70% | 0.06% |
| low_attention | 1111 | 541 | 570 | 48.69% | -0.10% | -0.14% |
| medium_attention | 1108 | 520 | 588 | 46.93% | 0.22% | -0.06% |
| nan | 31586 | 15438 | 16148 | 48.88% | -0.00% | -0.10% |

### volume_ratio_bucket

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| high | 2655 | 1237 | 1418 | 46.59% | 0.12% | 0.25% |
| normal | 29397 | 14679 | 14718 | 49.93% | 0.01% | -0.12% |
| unknown | 723 | 46 | 677 | 6.36% | -0.16% | -0.67% |
| very_high | 1140 | 597 | 543 | 52.37% | -0.50% | -0.43% |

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
| 134790 |  |  | 2026-08-27 | 2026-08-27 | 10.0 | 66.49 | 66.49 | v2_conservative_ranker | 66.49 | 66.49 | 0.0 | 0.0 | 0.0 | 1.5455 | 0.0 |  | failure |
| 131100 |  |  | 2026-08-27 | 2026-08-27 | 8.0 | 67.94 | 67.94 | v2_conservative_ranker | 67.94 | 67.94 | 0.0 | 0.0 | 0.0 | 2.4851 | -0.0022 |  | failure |
| 121440 |  |  | 2026-08-28 | 2026-08-29 | 20.0 | 66.06 | 66.06 | v2_conservative_ranker | 66.06 | 66.06 | 2.66 | 0.0 | 0.0 | 0.6077 | -0.0267 |  | failure |
| 064800 |  |  | 2026-08-31 | 2026-08-31 | 3.0 | 68.11 | 68.11 | v2_conservative_ranker | 68.11 | 68.11 | 8.37 | 0.0 | 0.0 | 2.3256 | -0.0941 |  | failure |
| 267320 | 나인테크 | 나인테크 | 2026-08-31 | 2026-08-31 | 2.0 | 72.69 | 72.69 | v2_conservative_ranker | 72.69 | 72.69 | 0.0 | 0.0 | 0.0 | 1.7913 | 0.0 |  | failure |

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