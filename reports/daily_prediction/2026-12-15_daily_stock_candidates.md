# Daily Stock Candidate Report - 2026-12-15

Generated at: 2026-12-15 16:40:24

ML dataset: `data/processed/ml_dataset_20261215.csv`

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Method

Candidates are ranked using a rule-based score that combines event score, news sentiment, news attention, prediction direction, simple risk filters, historical confidence adjustments, event-type performance adjustments, and stock-specific historical pattern adjustments.

## Stock-Specific Pattern Adjustment

The recommender now applies a stock-specific historical adjustment. Stocks with relatively positive historical reactions can receive a small positive adjustment, while stocks with weak historical reactions can receive a conservative penalty.

| Stock | Company | Total | Evaluated | Success Rate | Avg Next Close | Pattern Label | Stock Adj |
|---|---|---:|---:|---:|---:|---|---:|
| 950260 | 인제니아테라퓨틱스 | 9 | 9 | 100.00% | 3.04% | relatively_positive_history | 9.00 |
| 200130 | 콜마비앤에이치 | 15 | 15 | 100.00% | 3.14% | relatively_positive_history | 9.00 |
| 122830 | 원포유 | 9 | 9 | 100.00% | 6.26% | relatively_positive_history | 9.00 |
| 052460 | 아이크래프트 | 12 | 12 | 100.00% | 3.50% | relatively_positive_history | 9.00 |
| 424870 | 이뮨온시아 | 10 | 10 | 100.00% | 16.52% | relatively_positive_history | 9.00 |
| 290740 | 액트로 | 13 | 13 | 100.00% | 3.13% | relatively_positive_history | 9.00 |
| 037350 | 성도이엔지 | 3 | 3 | 100.00% | 3.87% | relatively_positive_history | 9.00 |
| 010170 | 대한광통신 | 46 | 46 | 100.00% | 3.06% | relatively_positive_history | 9.00 |
| 475460 | 미트박스 | 13 | 13 | 100.00% | 5.44% | relatively_positive_history | 9.00 |
| 012030 | DB | 3 | 3 | 100.00% | 7.97% | relatively_positive_history | 9.00 |
| 365330 | 에스와이스틸텍 | 3 | 3 | 100.00% | 4.62% | relatively_positive_history | 9.00 |
| 006280 | 녹십자 | 14 | 14 | 92.86% | 3.72% | relatively_positive_history | 8.88 |

## Event-Type Success Rate Adjustment

The recommender also applies event-type performance adjustments based on historical success rates and average next-day returns.

| Event Type | Total | Evaluated | Success Rate | Avg Next Close | Total Adj |
|---|---:|---:|---:|---:|---:|
| merger | 1271 | 1087 | 47.75% | 3.95% | 4.00 |
| convertible_bond | 2168 | 1779 | 57.28% | 0.37% | 3.00 |
| investment_decision | 832 | 701 | 49.07% | -0.02% | 0.00 |
| bonus_issue | 168 | 161 | 54.66% | 0.82% | 0.00 |
| paid_in_capital_increase | 3883 | 3277 | 54.38% | -0.06% | 0.00 |
| lawsuit | 872 | 728 | 52.75% | -0.22% | 0.00 |
| disclosure_violation | 266 | 192 | 42.19% | -0.89% | -3.00 |
| bond_with_warrant | 189 | 176 | 38.64% | 0.09% | -3.00 |
| spin_off | 196 | 160 | 36.25% | 0.97% | -3.00 |
| major_shareholder_change | 4187 | 3447 | 41.75% | -0.18% | -3.00 |
| supply_contract | 2633 | 2179 | 40.48% | -0.47% | -3.00 |
| earnings_guidance | 113 | 102 | 27.45% | -1.52% | -8.00 |

## Error-Note Learning Adjustment

The recommender also reads past error notes and applies event-type level confidence adjustments from `confidence_adjustment` values.

| Event Type | Notes | Success | Failure | Pending | Adjustment |
|---|---:|---:|---:|---:|---:|
| convertible_bond | 2168 | 1019 | 760 | 389 | 1.30 |
| paid_in_capital_increase | 3883 | 1782 | 1495 | 606 | 1.14 |
| lawsuit | 872 | 384 | 344 | 144 | 1.02 |
| bonus_issue | 168 | 88 | 73 | 7 | 0.41 |
| disclosure_violation | 266 | 81 | 111 | 74 | 0.27 |
| bond_with_warrant | 189 | 68 | 108 | 13 | 0.08 |
| supply_contract | 2633 | 882 | 1297 | 454 | -0.62 |
| investment_decision | 832 | 344 | 357 | 131 | -0.94 |
| merger | 1271 | 519 | 568 | 184 | -1.09 |
| earnings_guidance | 113 | 28 | 74 | 11 | -1.29 |

## Positive Candidates

### 1. 스페코 (013810)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **160.00**
- Error-note adjustment score: **-0.62**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.00**
- Adjusted recommendation score: **156.38**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 0, success rate: 0.00%, avg next close: 0.00%, pattern: mostly_pending
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 14. Historical error notes subtracted 0.62 points. Event-type performance subtracted 3.00 points. Stock-specific history did not change the score. Stock pattern label is mostly_pending.
- Related news examples: 기업 공시 [12월 15일] | 스페코, 한화오션에 60억 규모 해군함정용 조타기 공급 | 스페코, 한화오션에 60억 규모 해군함정용 조타기·타 공급[공시]

### 2. 엠아이큐브솔루션 (373170)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.62**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **8.50**
- Adjusted recommendation score: **144.88**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 10, success rate: 80.00%, avg next close: 23.51%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.62 points. Event-type performance subtracted 3.00 points. Stock-specific history added 8.50 points. Stock pattern label is relatively_positive_history.
- Related news examples: 엠아이큐브솔루션, 매출 13.50% 규모 식품 제조 공장 MES PI 구축 계약 | IT서비스 차익 매물 출회와 핀테크 매수 교차…더즌·쿠콘 수급 집중 | 스마트팩토리 넘어 AI 공장으로…삼성SDS·LG씨엔에스 '실적 훈풍'

### 3. 엠아이큐브솔루션 (373170)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.62**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **8.50**
- Adjusted recommendation score: **144.88**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 10, success rate: 80.00%, avg next close: 23.51%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.62 points. Event-type performance subtracted 3.00 points. Stock-specific history added 8.50 points. Stock pattern label is relatively_positive_history.
- Related news examples: 엠아이큐브솔루션, 매출 13.50% 규모 식품 제조 공장 MES PI 구축 계약 | IT서비스 차익 매물 출회와 핀테크 매수 교차…더즌·쿠콘 수급 집중 | 스마트팩토리 넘어 AI 공장으로…삼성SDS·LG씨엔에스 '실적 훈풍'

### 4. 엠아이큐브솔루션 (373170)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.62**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **8.50**
- Adjusted recommendation score: **144.88**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 10, success rate: 80.00%, avg next close: 23.51%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.62 points. Event-type performance subtracted 3.00 points. Stock-specific history added 8.50 points. Stock pattern label is relatively_positive_history.
- Related news examples: 엠아이큐브솔루션, 매출 13.50% 규모 식품 제조 공장 MES PI 구축 계약 | IT서비스 차익 매물 출회와 핀테크 매수 교차…더즌·쿠콘 수급 집중 | 스마트팩토리 넘어 AI 공장으로…삼성SDS·LG씨엔에스 '실적 훈풍'

### 5. 에이치브이엠 (295310)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **127.00**
- Error-note adjustment score: **-0.62**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.19**
- Adjusted recommendation score: **128.57**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 16, success rate: 68.75%, avg next close: -0.66%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 1. Historical error notes subtracted 0.62 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.19 points. Stock pattern label is relatively_positive_history.
- Related news examples: AI·HBM 훈풍 이제 여기로 분다… 케이씨텍 등 반도체 소재주 '불기둥' | AI 데이터센터가 우주로…K우주항공 ETF, 한 달 새 42%대 수익률 | 재사용 발사체·위성통신 기대 여전…스페이스X 관련주 조정 뚜렷

### 6. 에이치브이엠 (295310)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **127.00**
- Error-note adjustment score: **-0.62**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.19**
- Adjusted recommendation score: **128.57**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 16, success rate: 68.75%, avg next close: -0.66%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 1. Historical error notes subtracted 0.62 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.19 points. Stock pattern label is relatively_positive_history.
- Related news examples: AI·HBM 훈풍 이제 여기로 분다… 케이씨텍 등 반도체 소재주 '불기둥' | AI 데이터센터가 우주로…K우주항공 ETF, 한 달 새 42%대 수익률 | 재사용 발사체·위성통신 기대 여전…스페이스X 관련주 조정 뚜렷

### 7. 한신공영 (004960)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **-0.62**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.72**
- Adjusted recommendation score: **119.10**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 20, success rate: 60.00%, avg next close: -0.26%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Historical error notes subtracted 0.62 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.72 points. Stock pattern label is relatively_positive_history.
- Related news examples: [공시] 12월 16일, 코스피 상장사 51개 종목 자사주 매수 신청 | "정족수 미달 무효" vs "적법절차 거쳤다"…청주 최대 재개발지구 사모... | 한신공영, LH 아파트 1051억원 수주…철도공사 계약액도 301억원으로 변...

### 8. 한신공영 (004960)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **-0.62**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.72**
- Adjusted recommendation score: **119.10**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 20, success rate: 60.00%, avg next close: -0.26%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Historical error notes subtracted 0.62 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.72 points. Stock pattern label is relatively_positive_history.
- Related news examples: [공시] 12월 16일, 코스피 상장사 51개 종목 자사주 매수 신청 | "정족수 미달 무효" vs "적법절차 거쳤다"…청주 최대 재개발지구 사모... | 한신공영, LH 아파트 1051억원 수주…철도공사 계약액도 301억원으로 변...

### 9. 한신공영 (004960)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **-0.62**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.72**
- Adjusted recommendation score: **119.10**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 20, success rate: 60.00%, avg next close: -0.26%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Historical error notes subtracted 0.62 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.72 points. Stock pattern label is relatively_positive_history.
- Related news examples: [공시] 12월 16일, 코스피 상장사 51개 종목 자사주 매수 신청 | "정족수 미달 무효" vs "적법절차 거쳤다"…청주 최대 재개발지구 사모... | 한신공영, LH 아파트 1051억원 수주…철도공사 계약액도 301억원으로 변...

### 10. 한신공영 (004960)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **-0.62**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.72**
- Adjusted recommendation score: **119.10**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 20, success rate: 60.00%, avg next close: -0.26%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Historical error notes subtracted 0.62 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.72 points. Stock pattern label is relatively_positive_history.
- Related news examples: [공시] 12월 16일, 코스피 상장사 51개 종목 자사주 매수 신청 | "정족수 미달 무효" vs "적법절차 거쳤다"…청주 최대 재개발지구 사모... | 한신공영, LH 아파트 1051억원 수주…철도공사 계약액도 301억원으로 변...

## Volatile Watchlist

No candidates in this section.

## General Watchlist

No candidates in this section.

## Risk / Avoid Review List

### 1. 인텍플러스 (064290)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **-0.62**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.25**
- Adjusted recommendation score: **111.13**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 6, success rate: 33.33%, avg next close: 0.56%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Historical error notes subtracted 0.62 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.25 points. Stock pattern label is weak_historical_reaction.
- Related news examples: HBM4·차세대 라인 투자 속 케이씨텍 12% 상승…장비 섹터 수급 이동 | 고금리·AI 투자 신중론에 반도체 매도 우위… 원익홀딩스·케이씨텍은... | 12월 14일 주식시장 주요공시

### 2. 인텍플러스 (064290)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **-0.62**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.25**
- Adjusted recommendation score: **111.13**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 6, success rate: 33.33%, avg next close: 0.56%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Historical error notes subtracted 0.62 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.25 points. Stock pattern label is weak_historical_reaction.
- Related news examples: HBM4·차세대 라인 투자 속 케이씨텍 12% 상승…장비 섹터 수급 이동 | 고금리·AI 투자 신중론에 반도체 매도 우위… 원익홀딩스·케이씨텍은... | 12월 14일 주식시장 주요공시

### 3. 인텍플러스 (064290)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **-0.62**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.25**
- Adjusted recommendation score: **111.13**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 6, success rate: 33.33%, avg next close: 0.56%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Historical error notes subtracted 0.62 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.25 points. Stock pattern label is weak_historical_reaction.
- Related news examples: HBM4·차세대 라인 투자 속 케이씨텍 12% 상승…장비 섹터 수급 이동 | 고금리·AI 투자 신중론에 반도체 매도 우위… 원익홀딩스·케이씨텍은... | 12월 14일 주식시장 주요공시

### 4. 인텍플러스 (064290)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **-0.62**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.25**
- Adjusted recommendation score: **111.13**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 6, success rate: 33.33%, avg next close: 0.56%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Historical error notes subtracted 0.62 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.25 points. Stock pattern label is weak_historical_reaction.
- Related news examples: HBM4·차세대 라인 투자 속 케이씨텍 12% 상승…장비 섹터 수급 이동 | 고금리·AI 투자 신중론에 반도체 매도 우위… 원익홀딩스·케이씨텍은... | 12월 14일 주식시장 주요공시

### 5. 인텍플러스 (064290)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **-0.62**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.25**
- Adjusted recommendation score: **111.13**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 6, success rate: 33.33%, avg next close: 0.56%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Historical error notes subtracted 0.62 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.25 points. Stock pattern label is weak_historical_reaction.
- Related news examples: HBM4·차세대 라인 투자 속 케이씨텍 12% 상승…장비 섹터 수급 이동 | 고금리·AI 투자 신중론에 반도체 매도 우위… 원익홀딩스·케이씨텍은... | 12월 14일 주식시장 주요공시

### 6. 인텍플러스 (064290)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **-0.62**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.25**
- Adjusted recommendation score: **111.13**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 6, success rate: 33.33%, avg next close: 0.56%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Historical error notes subtracted 0.62 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.25 points. Stock pattern label is weak_historical_reaction.
- Related news examples: HBM4·차세대 라인 투자 속 케이씨텍 12% 상승…장비 섹터 수급 이동 | 고금리·AI 투자 신중론에 반도체 매도 우위… 원익홀딩스·케이씨텍은... | 12월 14일 주식시장 주요공시

### 7. 인텍플러스 (064290)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **-0.62**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.25**
- Adjusted recommendation score: **111.13**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 6, success rate: 33.33%, avg next close: 0.56%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Historical error notes subtracted 0.62 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.25 points. Stock pattern label is weak_historical_reaction.
- Related news examples: HBM4·차세대 라인 투자 속 케이씨텍 12% 상승…장비 섹터 수급 이동 | 고금리·AI 투자 신중론에 반도체 매도 우위… 원익홀딩스·케이씨텍은... | 12월 14일 주식시장 주요공시

### 8. 신원종합개발 (017000)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **127.00**
- Error-note adjustment score: **-0.62**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-7.25**
- Adjusted recommendation score: **116.13**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 5, success rate: 0.00%, avg next close: -2.43%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 1. Historical error notes subtracted 0.62 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 7.25 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 공정위 조사 소식에 매물 출회 대형 건설사…주택·토목 수급 위축 | 하정우♥차정원, 신혼집 어디? 결혼 4년 전 분양받은 ‘120억’ 남산 최... | 신원종합개발, 소하동4구역 가로주택 공급계약 체결

### 9. 레이저쎌 (412350)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **125.00**
- Error-note adjustment score: **-0.62**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-3.94**
- Adjusted recommendation score: **117.44**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 5, success rate: 20.00%, avg next close: 1.53%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Historical error notes subtracted 0.62 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 3.94 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [더벨][thebell desk] 시장 생존자들 | 빅테크 맞춤형 칩 확대와 물량 완판 소식…HBM 밸류체인 매수 봇물 | 부품 사오던 일본에 장비 팔러 간다…K소부장이 다시 보는 일본 [세미콘...

### 10. 레이저쎌 (412350)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **125.00**
- Error-note adjustment score: **-0.62**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-3.94**
- Adjusted recommendation score: **117.44**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 5, success rate: 20.00%, avg next close: 1.53%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Historical error notes subtracted 0.62 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 3.94 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [더벨][thebell desk] 시장 생존자들 | 빅테크 맞춤형 칩 확대와 물량 완판 소식…HBM 밸류체인 매수 봇물 | 부품 사오던 일본에 장비 팔러 간다…K소부장이 다시 보는 일본 [세미콘...

## Data Readiness

At this stage, candidates are still generated using rule-based scoring. The system now also uses historical error-note patterns, event-type performance statistics, and stock-specific historical reaction patterns. These adjustments will become more meaningful after enough evaluated event-reaction samples are accumulated.

## How to Read This Report

- Positive Candidates: relatively favorable event and news conditions.
- Volatile Watchlist: potentially important events with uncertain direction.
- General Watchlist: events worth monitoring but not strong enough for positive classification.
- Risk / Avoid Review List: negative or high-risk events such as capital increases, CB/BW, lawsuits, or disclosure violations.
- Error-note adjustment score: learning signal from previous advanced error notes.
- Event-type performance adjustment score: success-rate and average-return based adjustment by event type.
- Stock-specific pattern adjustment score: success-rate, average-return, and confidence-bias adjustment by stock code.

## Next Step

The next step is to add market index and sector movement features, so the system can distinguish stock-specific signals from broader market movement.
