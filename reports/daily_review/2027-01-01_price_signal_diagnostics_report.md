# Price Signal Diagnostics Report - 2027-01-01

This diagnostic report evaluates ranking quality for the broad KIS price-candidate pool. It is not investment advice.
이 진단 리포트는 KIS 가격 후보 풀의 랭킹 품질을 점검하기 위한 것이며 투자 조언이 아닙니다.

## Overall Performance

Evaluation snapshots are deduplicated by the shared stable prediction identity before counting outcomes or assigning daily ranks.
평가 수와 일별 순위는 공통 예측 식별자로 반복 스냅샷을 제거한 뒤 집계합니다.

- Cumulative evaluated cases: **35657**
- Success count: **17249**
- Failure count: **18408**
- Pending count: **47646**
- Raw success rate: **48.37%**
- Date-block reliability score (signal dates as units, 5-date blocks): **46.2 / 100**
- Wilson reliability score (reference; treats cases as independent): 47.9 / 100
- Rolling 7-day success rate: **39.42%**
- Rolling 30-day success rate: **45.06%**
- Score version: **v2_conservative_ranker**
- V2 evaluated cases: **35398**
- Current ranking diagnosis: **Ranking weak / 랭킹 약함**

## Rank Bucket Performance

Ranks are recalculated within each signal/prediction day using final_price_signal_score_v2 first, then final_price_signal_score, prediction_score, and price_candidate_score as fallbacks. Each Top N row below is cumulative per day before being aggregated across all evaluated days.
랭킹은 각 signal/prediction 일자 안에서 점수 기준으로 다시 계산하며, 각 Top N은 일별 누적 구간을 전체 평가일에 걸쳐 집계한 값입니다.

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| Top 10 | 709 | 306 | 403 | 43.16% | -0.27% | 0.03% |
| Top 20 | 1328 | 609 | 719 | 45.86% | -0.08% | 0.23% |
| Top 50 | 2770 | 1276 | 1494 | 46.06% | -0.13% | 0.01% |
| Top 100 | 4173 | 1899 | 2274 | 45.51% | -0.13% | 0.00% |
| Rest | 31484 | 15350 | 16134 | 48.75% | 0.06% | 0.14% |

## V2 Penalty Diagnostics by Rank Bucket

Average v2 score and penalties are shown when evaluated rows contain v2 component columns.
평가 데이터에 v2 구성 컬럼이 있을 때 평균 v2 점수와 페널티를 표시합니다.

| bucket | Evaluated | Avg V2 Score | Avg Total V2 Penalty |
|---|---:|---:|---:|
| Top 10 | 709 | 74.04 | 4.34 |
| Top 20 | 1328 | 71.93 | 4.53 |
| Top 50 | 2770 | 69.43 | 4.68 |
| Top 100 | 4173 | 68.20 | 4.69 |
| Rest | 31484 | 34.34 | 7.02 |

V2 scoring impact should be judged after several new daily runs.
V2 점수 산식 효과는 며칠 이상 신규 데이터가 쌓인 뒤 판단해야 합니다.

## Score Bucket Performance

### final_price_signal_score_v2

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 157 | 67 | 90 | 42.68% | -0.09% | 0.73% |
| high | 2935 | 1278 | 1657 | 43.54% | -0.15% | 0.15% |
| medium | 3067 | 1432 | 1635 | 46.69% | -0.01% | 0.17% |
| low | 29239 | 14341 | 14898 | 49.05% | 0.07% | 0.10% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### price_signal_score_v1

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 4792 | 2134 | 2658 | 44.53% | -0.11% | 0.16% |
| high | 2279 | 1123 | 1156 | 49.28% | 0.04% | 0.13% |
| medium | 967 | 506 | 461 | 52.33% | -0.07% | -0.05% |
| low | 27360 | 13355 | 14005 | 48.81% | 0.08% | 0.12% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### prediction_score

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 157 | 67 | 90 | 42.68% | -0.09% | 0.73% |
| high | 2935 | 1278 | 1657 | 43.54% | -0.15% | 0.15% |
| medium | 3067 | 1432 | 1635 | 46.69% | -0.01% | 0.17% |
| low | 29239 | 14341 | 14898 | 49.05% | 0.07% | 0.10% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### final_price_signal_score

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 157 | 67 | 90 | 42.68% | -0.09% | 0.73% |
| high | 2935 | 1278 | 1657 | 43.54% | -0.15% | 0.15% |
| medium | 3067 | 1432 | 1635 | 46.69% | -0.01% | 0.17% |
| low | 29239 | 14341 | 14898 | 49.05% | 0.07% | 0.10% |
| unknown | 259 | 131 | 128 | 50.58% | -1.36% | N/A |

### price_candidate_score

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| very_high | 189 | 75 | 114 | 39.68% | -0.70% | 0.73% |
| high | 2961 | 1286 | 1675 | 43.43% | -0.16% | 0.15% |
| medium | 3079 | 1435 | 1644 | 46.61% | -0.02% | 0.17% |
| low | 29428 | 14453 | 14975 | 49.11% | 0.07% | 0.10% |
| unknown | 0 | 0 | 0 | Insufficient data / 데이터 부족 | N/A | N/A |

## Volume and Supplementary Signal Diagnostics

### risk_noise_bucket

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| high_risk_noise | 50 | 20 | 30 | 40.00% | 0.83% | 0.92% |
| nan | 33264 | 16103 | 17161 | 48.41% | 0.04% | 0.13% |
| no_risk_noise | 1158 | 563 | 595 | 48.62% | -0.04% | 0.03% |
| risk_noise_detected | 1185 | 563 | 622 | 47.51% | -0.08% | -0.11% |

### social_attention_bucket

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| high_attention | 115 | 58 | 57 | 50.43% | -0.50% | -0.01% |
| low_attention | 1100 | 532 | 568 | 48.36% | -0.12% | -0.02% |
| medium_attention | 1178 | 556 | 622 | 47.20% | 0.07% | -0.02% |
| nan | 33264 | 16103 | 17161 | 48.41% | 0.04% | 0.13% |

### volume_ratio_bucket

| bucket | Evaluated | Success | Failure | Success Rate | Avg Close T1 | Avg Excess T1 |
|---|---:|---:|---:|---:|---:|---:|
| high | 2895 | 1361 | 1534 | 47.01% | 0.12% | 0.23% |
| normal | 30813 | 15240 | 15573 | 49.46% | 0.05% | 0.13% |
| unknown | 765 | 45 | 720 | 5.88% | -0.22% | -0.35% |
| very_high | 1184 | 603 | 581 | 50.93% | -0.37% | -0.11% |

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
| 023760 |  |  | 2026-09-02 | 2026-09-02 | 3.0 | 65.41 | 65.41 | v2_conservative_ranker | 65.41 | 65.41 | 0.0 | 0.0 | 3.0 | 0.0439 | -0.0014 |  | failure |
| 368970 |  |  | 2026-09-02 | 2026-09-02 | 2.0 | 67.45 | 67.45 | v2_conservative_ranker | 67.45 | 67.45 | 0.0 | 0.0 | 0.0 | 0.3044 | -0.0019 |  | failure |
| 368970 |  |  | 2026-09-04 | 2026-09-07 | 8.0 | 68.27 | 68.27 | v2_conservative_ranker | 68.27 | 68.27 | 0.0 | 0.0 | 3.0 | 0.4175 | -0.023 |  | failure |
| 036630 |  |  | 2026-09-09 | 2026-09-09 | 5.0 | 65.25 | 65.25 | v2_conservative_ranker | 65.25 | 65.25 | 0.05 | 0.0 | 6.0 | 0.0044 | -0.0734 |  | failure |
| 029460 |  |  | 2026-09-10 | 2026-09-10 | 2.0 | 70.56 | 70.56 | v2_conservative_ranker | 70.56 | 70.56 | 0.0 | 0.0 | 0.0 | 0.7777 | -0.0304 |  | failure |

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
- Current ranking diagnosis: Ranking weak / 랭킹 약함
- V2 scoring impact should be judged after several new daily runs.
- V2 점수 산식 효과는 며칠 이상 신규 데이터가 쌓인 뒤 판단해야 합니다.

Large candidate pools improve statistical reliability. Selected picks are a smaller top-ranked subset for focused monitoring.
큰 후보 풀은 통계적 신뢰도 측정에 도움이 되며, 선별 후보는 집중 모니터링용 상위 후보입니다.