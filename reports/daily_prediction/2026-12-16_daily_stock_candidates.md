# Daily Stock Candidate Report - 2026-12-16

Generated at: 2026-12-16 10:33:44

ML dataset: `data/processed/ml_dataset_20261216.csv`

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Method

Candidates are ranked using a rule-based score that combines event score, news sentiment, news attention, prediction direction, simple risk filters, historical confidence adjustments, event-type performance adjustments, and stock-specific historical pattern adjustments.

## Stock-Specific Pattern Adjustment

The recommender now applies a stock-specific historical adjustment. Stocks with relatively positive historical reactions can receive a small positive adjustment, while stocks with weak historical reactions can receive a conservative penalty.

| Stock | Company | Total | Evaluated | Success Rate | Avg Next Close | Pattern Label | Stock Adj |
|---|---|---:|---:|---:|---:|---|---:|
| 950260 | 인제니아테라퓨틱스 | 9 | 9 | 100.00% | 3.04% | relatively_positive_history | 9.00 |
| 424870 | 이뮨온시아 | 10 | 10 | 100.00% | 16.52% | relatively_positive_history | 9.00 |
| 365330 | 에스와이스틸텍 | 3 | 3 | 100.00% | 4.62% | relatively_positive_history | 9.00 |
| 200130 | 콜마비앤에이치 | 15 | 15 | 100.00% | 3.14% | relatively_positive_history | 9.00 |
| 052460 | 아이크래프트 | 12 | 12 | 100.00% | 3.50% | relatively_positive_history | 9.00 |
| 122830 | 원포유 | 9 | 9 | 100.00% | 6.26% | relatively_positive_history | 9.00 |
| 290740 | 액트로 | 13 | 13 | 100.00% | 3.13% | relatively_positive_history | 9.00 |
| 475460 | 미트박스 | 13 | 13 | 100.00% | 5.44% | relatively_positive_history | 9.00 |
| 010170 | 대한광통신 | 46 | 46 | 100.00% | 3.06% | relatively_positive_history | 9.00 |
| 037350 | 성도이엔지 | 3 | 3 | 100.00% | 3.87% | relatively_positive_history | 9.00 |
| 012030 | DB | 3 | 3 | 100.00% | 7.97% | relatively_positive_history | 9.00 |
| 006280 | 녹십자 | 14 | 14 | 92.86% | 3.72% | relatively_positive_history | 8.88 |

## Event-Type Success Rate Adjustment

The recommender also applies event-type performance adjustments based on historical success rates and average next-day returns.

| Event Type | Total | Evaluated | Success Rate | Avg Next Close | Total Adj |
|---|---:|---:|---:|---:|---:|
| merger | 1294 | 1110 | 47.03% | 3.84% | 4.00 |
| convertible_bond | 2184 | 1795 | 57.44% | 0.32% | 3.00 |
| investment_decision | 836 | 705 | 49.22% | -0.02% | 0.00 |
| bonus_issue | 168 | 161 | 54.66% | 0.82% | 0.00 |
| paid_in_capital_increase | 3907 | 3301 | 54.20% | -0.06% | 0.00 |
| lawsuit | 873 | 729 | 52.67% | -0.21% | 0.00 |
| disclosure_violation | 266 | 192 | 42.19% | -0.89% | -3.00 |
| bond_with_warrant | 190 | 177 | 38.42% | 0.09% | -3.00 |
| spin_off | 196 | 160 | 36.25% | 0.97% | -3.00 |
| major_shareholder_change | 4234 | 3494 | 41.81% | -0.20% | -3.00 |
| supply_contract | 2692 | 2238 | 40.35% | -0.47% | -3.00 |
| earnings_guidance | 113 | 102 | 27.45% | -1.52% | -8.00 |

## Error-Note Learning Adjustment

The recommender also reads past error notes and applies event-type level confidence adjustments from `confidence_adjustment` values.

| Event Type | Notes | Success | Failure | Pending | Adjustment |
|---|---:|---:|---:|---:|---:|
| convertible_bond | 2184 | 1031 | 764 | 389 | 1.31 |
| paid_in_capital_increase | 3907 | 1789 | 1512 | 606 | 1.13 |
| lawsuit | 873 | 384 | 345 | 144 | 1.01 |
| bonus_issue | 168 | 88 | 73 | 7 | 0.41 |
| disclosure_violation | 266 | 81 | 111 | 74 | 0.27 |
| bond_with_warrant | 190 | 68 | 109 | 13 | 0.07 |
| supply_contract | 2692 | 903 | 1335 | 454 | -0.64 |
| investment_decision | 836 | 347 | 358 | 131 | -0.92 |
| merger | 1294 | 522 | 588 | 184 | -1.16 |
| earnings_guidance | 113 | 28 | 74 | 11 | -1.29 |

## Positive Candidates

### 1. 엠아이큐브솔루션 (373170)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **125.00**
- Error-note adjustment score: **-0.64**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **8.59**
- Adjusted recommendation score: **129.95**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 13, success rate: 84.62%, avg next close: 18.79%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 2.42%
- Next close return data: 3.06%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Historical error notes subtracted 0.64 points. Event-type performance subtracted 3.00 points. Stock-specific history added 8.59 points. Stock pattern label is relatively_positive_history.
- Related news examples: 엠아이큐브솔루션 컨소시엄, LLM·디지털 트윈 융합 실증 완료…철강 공... | 엠아이큐브솔루션, 블루어드 계약 34억5826만원으로 변경 | 엠아이큐브솔루션, 매출 13.50% 규모 식품 제조 공장 MES PI 구축 계약

### 2. 엠아이큐브솔루션 (373170)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **125.00**
- Error-note adjustment score: **-0.64**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **8.59**
- Adjusted recommendation score: **129.95**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 13, success rate: 84.62%, avg next close: 18.79%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 2.42%
- Next close return data: 3.06%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Historical error notes subtracted 0.64 points. Event-type performance subtracted 3.00 points. Stock-specific history added 8.59 points. Stock pattern label is relatively_positive_history.
- Related news examples: 엠아이큐브솔루션 컨소시엄, LLM·디지털 트윈 융합 실증 완료…철강 공... | 엠아이큐브솔루션, 블루어드 계약 34억5826만원으로 변경 | 엠아이큐브솔루션, 매출 13.50% 규모 식품 제조 공장 MES PI 구축 계약

### 3. 엠아이큐브솔루션 (373170)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **125.00**
- Error-note adjustment score: **-0.64**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **8.59**
- Adjusted recommendation score: **129.95**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 13, success rate: 84.62%, avg next close: 18.79%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 2.42%
- Next close return data: 3.06%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Historical error notes subtracted 0.64 points. Event-type performance subtracted 3.00 points. Stock-specific history added 8.59 points. Stock pattern label is relatively_positive_history.
- Related news examples: 엠아이큐브솔루션 컨소시엄, LLM·디지털 트윈 융합 실증 완료…철강 공... | 엠아이큐브솔루션, 블루어드 계약 34억5826만원으로 변경 | 엠아이큐브솔루션, 매출 13.50% 규모 식품 제조 공장 MES PI 구축 계약

### 4. 인텍플러스 (064290)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **127.00**
- Error-note adjustment score: **-0.64**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.61**
- Adjusted recommendation score: **128.97**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 10, success rate: 60.00%, avg next close: 3.01%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -3.53%
- Next close return data: 6.68%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 1. Historical error notes subtracted 0.64 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.61 points. Stock pattern label is relatively_positive_history.
- Related news examples: 고성능 패키징 확산에 들썩이는 기판주…기가비스 탄력 이어질까 | AI·HBM 투자 확대에 반도체 장비주 요동… SFA반도체 매수 유입 봇물 | ESS 훈풍에도 2차전지주 엇갈린 희비…지에프아이·대한유화 수혜 폭은...

### 5. 인텍플러스 (064290)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **127.00**
- Error-note adjustment score: **-0.64**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.61**
- Adjusted recommendation score: **128.97**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 10, success rate: 60.00%, avg next close: 3.01%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -3.53%
- Next close return data: 6.68%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 1. Historical error notes subtracted 0.64 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.61 points. Stock pattern label is relatively_positive_history.
- Related news examples: 고성능 패키징 확산에 들썩이는 기판주…기가비스 탄력 이어질까 | AI·HBM 투자 확대에 반도체 장비주 요동… SFA반도체 매수 유입 봇물 | ESS 훈풍에도 2차전지주 엇갈린 희비…지에프아이·대한유화 수혜 폭은...

### 6. 인텍플러스 (064290)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **127.00**
- Error-note adjustment score: **-0.64**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.61**
- Adjusted recommendation score: **128.97**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 10, success rate: 60.00%, avg next close: 3.01%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -3.53%
- Next close return data: 6.68%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 1. Historical error notes subtracted 0.64 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.61 points. Stock pattern label is relatively_positive_history.
- Related news examples: 고성능 패키징 확산에 들썩이는 기판주…기가비스 탄력 이어질까 | AI·HBM 투자 확대에 반도체 장비주 요동… SFA반도체 매수 유입 봇물 | ESS 훈풍에도 2차전지주 엇갈린 희비…지에프아이·대한유화 수혜 폭은...

### 7. 인텍플러스 (064290)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **127.00**
- Error-note adjustment score: **-0.64**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.61**
- Adjusted recommendation score: **128.97**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 10, success rate: 60.00%, avg next close: 3.01%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -3.53%
- Next close return data: 6.68%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 1. Historical error notes subtracted 0.64 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.61 points. Stock pattern label is relatively_positive_history.
- Related news examples: 고성능 패키징 확산에 들썩이는 기판주…기가비스 탄력 이어질까 | AI·HBM 투자 확대에 반도체 장비주 요동… SFA반도체 매수 유입 봇물 | ESS 훈풍에도 2차전지주 엇갈린 희비…지에프아이·대한유화 수혜 폭은...

### 8. 인텍플러스 (064290)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **127.00**
- Error-note adjustment score: **-0.64**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.61**
- Adjusted recommendation score: **128.97**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 10, success rate: 60.00%, avg next close: 3.01%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -3.53%
- Next close return data: 6.68%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 1. Historical error notes subtracted 0.64 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.61 points. Stock pattern label is relatively_positive_history.
- Related news examples: 고성능 패키징 확산에 들썩이는 기판주…기가비스 탄력 이어질까 | AI·HBM 투자 확대에 반도체 장비주 요동… SFA반도체 매수 유입 봇물 | ESS 훈풍에도 2차전지주 엇갈린 희비…지에프아이·대한유화 수혜 폭은...

### 9. 인텍플러스 (064290)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **127.00**
- Error-note adjustment score: **-0.64**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.61**
- Adjusted recommendation score: **128.97**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 10, success rate: 60.00%, avg next close: 3.01%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -3.53%
- Next close return data: 6.68%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 1. Historical error notes subtracted 0.64 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.61 points. Stock pattern label is relatively_positive_history.
- Related news examples: 고성능 패키징 확산에 들썩이는 기판주…기가비스 탄력 이어질까 | AI·HBM 투자 확대에 반도체 장비주 요동… SFA반도체 매수 유입 봇물 | ESS 훈풍에도 2차전지주 엇갈린 희비…지에프아이·대한유화 수혜 폭은...

### 10. 인텍플러스 (064290)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **127.00**
- Error-note adjustment score: **-0.64**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.61**
- Adjusted recommendation score: **128.97**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 10, success rate: 60.00%, avg next close: 3.01%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -3.53%
- Next close return data: 6.68%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 1. Historical error notes subtracted 0.64 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.61 points. Stock pattern label is relatively_positive_history.
- Related news examples: 고성능 패키징 확산에 들썩이는 기판주…기가비스 탄력 이어질까 | AI·HBM 투자 확대에 반도체 장비주 요동… SFA반도체 매수 유입 봇물 | ESS 훈풍에도 2차전지주 엇갈린 희비…지에프아이·대한유화 수혜 폭은...

## Volatile Watchlist

No candidates in this section.

## General Watchlist

No candidates in this section.

## Risk / Avoid Review List

### 1. 에이치브이엠 (295310)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **111.00**
- Error-note adjustment score: **-0.64**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **1.02**
- Adjusted recommendation score: **108.38**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 18, success rate: 61.11%, avg next close: -1.06%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -0.67%
- Next close return data: -4.27%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Negative keyword count is 3. Historical error notes subtracted 0.64 points. Event-type performance subtracted 3.00 points. Stock-specific history added 1.02 points. Stock pattern label is relatively_positive_history.
- Related news examples: OLED, 노트북·차량용으로 영역 확대…신도기연·이에스티 '신바람' | 반도체 재료 부품주 강세…공정 미세화·가동률 회복 기대 확산 | 스페이스X 관련주 희비…미래에셋벤처투자·한미반도체 '웃음꽃'

### 2. 에이치브이엠 (295310)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **111.00**
- Error-note adjustment score: **-0.64**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **1.02**
- Adjusted recommendation score: **108.38**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 18, success rate: 61.11%, avg next close: -1.06%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -0.67%
- Next close return data: -4.27%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Negative keyword count is 3. Historical error notes subtracted 0.64 points. Event-type performance subtracted 3.00 points. Stock-specific history added 1.02 points. Stock pattern label is relatively_positive_history.
- Related news examples: OLED, 노트북·차량용으로 영역 확대…신도기연·이에스티 '신바람' | 반도체 재료 부품주 강세…공정 미세화·가동률 회복 기대 확산 | 스페이스X 관련주 희비…미래에셋벤처투자·한미반도체 '웃음꽃'

### 3. 삼성E&A (028050)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **119.00**
- Error-note adjustment score: **-0.64**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.66**
- Adjusted recommendation score: **112.70**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 23, success rate: 43.48%, avg next close: 0.87%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -0.15%
- Next close return data: -0.31%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Negative keyword count is 2. Historical error notes subtracted 0.64 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.66 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 최대 1600만 원...삼성 직원들이 받는 '크리스마스' 선물 | 반도체가 살린 코스피 5000선…코스닥은 1%대 하락 | 삼성전기 상승률 선두… MLCC·AI 부품주에 다시 돈 몰리나

### 4. 삼성E&A (028050)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **119.00**
- Error-note adjustment score: **-0.64**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.66**
- Adjusted recommendation score: **112.70**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 23, success rate: 43.48%, avg next close: 0.87%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -0.15%
- Next close return data: -0.31%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Negative keyword count is 2. Historical error notes subtracted 0.64 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.66 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 최대 1600만 원...삼성 직원들이 받는 '크리스마스' 선물 | 반도체가 살린 코스피 5000선…코스닥은 1%대 하락 | 삼성전기 상승률 선두… MLCC·AI 부품주에 다시 돈 몰리나

### 5. 오픈엣지테크놀로지 (394280)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **-0.64**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-3.25**
- Adjusted recommendation score: **113.11**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 1, success rate: 0.00%, avg next close: -2.16%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -1.32%
- Next close return data: -2.16%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Historical error notes subtracted 0.64 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 3.25 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 조명현 세미파이브 대표 "K반도체 생태계 하나로 묶어 경쟁력 키울 것" | 세미파이브 "ASIC 설계 플랫폼으로 K-반도체 밸류체인 연결" | 세미파이브, AI 반도체 개발 문턱 낮춘다…삼성·두산·대덕과 협력

### 6. 일진파워 (094820)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **122.00**
- Error-note adjustment score: **-0.64**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.12**
- Adjusted recommendation score: **113.24**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 3, success rate: 33.33%, avg next close: 0.68%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: -2.48%
- Next close return data: 0.62%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Negative keyword count is 1. Historical error notes subtracted 0.64 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.12 points. Stock pattern label is weak_historical_reaction.
- Related news examples: AI 전력 특수에 앞다퉈 공장 짓는 K-전력기기…증설 경쟁↑ | 해외 원전·SMR 기대감에도 희비…디케이락·태웅은 매수 봇물 | 데이터센터 전력 해법으로 부상… SOFC 직격 수혜주 엘티씨·미코

### 7. 삼성중공업 (010140)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **125.00**
- Error-note adjustment score: **-0.64**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.77**
- Adjusted recommendation score: **115.59**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 23, success rate: 4.35%, avg next close: -0.42%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -1.87%
- Next close return data: -1.16%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Historical error notes subtracted 0.64 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.77 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 국가인공지능전략위원회, 경남 조선업 AX 현장 방문 | 버릴 땐 골칫거리, 모으면 연료···에너지연, 암모니아 재활용 기술 개... | 조선업 AI 전환 속도…경남 협력사 확산·피지컬 AI 기반이 관건

### 8. 나래나노텍 (137080)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **132.00**
- Error-note adjustment score: **-0.64**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.56**
- Adjusted recommendation score: **122.80**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 3, success rate: 0.00%, avg next close: -0.37%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -1.57%
- Next close return data: 0.00%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 9. Negative keyword count is 1. Historical error notes subtracted 0.64 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.56 points. Stock pattern label is weak_historical_reaction.
- Related news examples: OLED, 노트북·차량용으로 영역 확대…신도기연·이에스티 '신바람' | 나래나노텍, 대만 AUO에 장비 71억 공급 | 나래나노텍, AUO에 디스플레이 제조 장비 공급 계약

### 9. 미래산업 (025560)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **130.00**
- Error-note adjustment score: **-0.64**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.50**
- Adjusted recommendation score: **123.86**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 14, success rate: 42.86%, avg next close: -0.30%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -2.45%
- Next close return data: 15.82%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Historical error notes subtracted 0.64 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.50 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [핀테크 NOW] 네이버페이·카카오페이·더존비즈온 | '주민주권도시' 북구, 민선 9기 공약사업 확정 | 한국기술교육대, 기업협력·첨단연구 성과 동시 결실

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
