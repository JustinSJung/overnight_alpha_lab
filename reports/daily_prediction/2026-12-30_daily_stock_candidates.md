# Daily Stock Candidate Report - 2026-12-30

Generated at: 2026-12-30 06:01:18

ML dataset: `data/processed/ml_dataset_20261230.csv`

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
| 037350 | 성도이엔지 | 3 | 3 | 100.00% | 3.87% | relatively_positive_history | 9.00 |
| 010170 | 대한광통신 | 46 | 46 | 100.00% | 3.06% | relatively_positive_history | 9.00 |
| 012030 | DB | 3 | 3 | 100.00% | 7.97% | relatively_positive_history | 9.00 |
| 475460 | 미트박스 | 13 | 13 | 100.00% | 5.44% | relatively_positive_history | 9.00 |
| 122830 | 원포유 | 9 | 9 | 100.00% | 6.26% | relatively_positive_history | 9.00 |
| 290740 | 액트로 | 13 | 13 | 100.00% | 3.13% | relatively_positive_history | 9.00 |
| 006280 | 녹십자 | 14 | 14 | 92.86% | 3.72% | relatively_positive_history | 8.88 |
| 288180 | 케이피항공산업 | 13 | 13 | 92.31% | 5.06% | relatively_positive_history | 8.87 |
| 161000 | 애경케미칼 | 25 | 25 | 92.00% | 3.49% | relatively_positive_history | 8.86 |

## Event-Type Success Rate Adjustment

The recommender also applies event-type performance adjustments based on historical success rates and average next-day returns.

| Event Type | Total | Evaluated | Success Rate | Avg Next Close | Total Adj |
|---|---:|---:|---:|---:|---:|
| merger | 1464 | 1270 | 47.17% | 3.60% | 4.00 |
| convertible_bond | 2518 | 2097 | 56.89% | 0.06% | 3.00 |
| bonus_issue | 210 | 203 | 47.78% | 0.38% | 0.00 |
| bond_with_warrant | 220 | 201 | 45.77% | -0.55% | 0.00 |
| paid_in_capital_increase | 4288 | 3668 | 54.77% | -0.24% | 0.00 |
| investment_decision | 976 | 808 | 48.39% | 0.07% | 0.00 |
| lawsuit | 928 | 768 | 53.26% | -0.37% | 0.00 |
| disclosure_violation | 279 | 205 | 41.95% | -0.78% | -3.00 |
| spin_off | 216 | 173 | 37.57% | 0.77% | -3.00 |
| major_shareholder_change | 4944 | 4147 | 42.42% | -0.52% | -3.00 |
| supply_contract | 3359 | 2772 | 39.47% | -0.40% | -3.00 |
| earnings_guidance | 122 | 109 | 27.52% | -1.39% | -8.00 |

## Error-Note Learning Adjustment

The recommender also reads past error notes and applies event-type level confidence adjustments from `confidence_adjustment` values.

| Event Type | Notes | Success | Failure | Pending | Adjustment |
|---|---:|---:|---:|---:|---:|
| convertible_bond | 2518 | 1193 | 904 | 421 | 1.29 |
| paid_in_capital_increase | 4288 | 2009 | 1659 | 620 | 1.18 |
| lawsuit | 928 | 409 | 359 | 160 | 1.04 |
| bond_with_warrant | 220 | 92 | 109 | 19 | 0.60 |
| disclosure_violation | 279 | 86 | 119 | 74 | 0.26 |
| bonus_issue | 210 | 97 | 106 | 7 | -0.18 |
| supply_contract | 3359 | 1094 | 1678 | 587 | -0.66 |
| investment_decision | 976 | 391 | 417 | 168 | -0.99 |
| merger | 1464 | 599 | 671 | 194 | -1.16 |
| earnings_guidance | 122 | 30 | 79 | 13 | -1.24 |

## Positive Candidates

### 1. HL D&I (014790)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **165.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.04**
- Adjusted recommendation score: **161.38**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 10, success rate: 50.00%, avg next close: 0.02%, pattern: not_enough_data
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 1.36%
- Next close return data: 0.00%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 15. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 0.04 points. Stock pattern label is not_enough_data.
- Related news examples: 12월 29일 주식시장 주요공시 | [코스피·코스닥, 삼성바이오로직스 HJ중공업 CJ씨푸드 피에스케이 한진... | [전일 주요공시] 엘앤에프ㆍ강원랜드ㆍ삼성SDS 등

### 2. HL D&I (014790)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **165.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.04**
- Adjusted recommendation score: **161.38**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 10, success rate: 50.00%, avg next close: 0.02%, pattern: not_enough_data
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 1.36%
- Next close return data: 0.00%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 15. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 0.04 points. Stock pattern label is not_enough_data.
- Related news examples: 12월 29일 주식시장 주요공시 | [코스피·코스닥, 삼성바이오로직스 HJ중공업 CJ씨푸드 피에스케이 한진... | [전일 주요공시] 엘앤에프ㆍ강원랜드ㆍ삼성SDS 등

### 3. 나라스페이스테크놀로지 (478340)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **135.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **1.50**
- Adjusted recommendation score: **132.84**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 6, success rate: 50.00%, avg next close: 2.34%, pattern: not_enough_data
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 2.22%
- Next close return data: -0.68%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 9. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 1.50 points. Stock pattern label is not_enough_data.
- Related news examples: 나라스페이스, 한화시스템과 100억원 규모 우주감시위성 개발 계약 | 나라스페이스테크놀로지, 우주감시 분야 일감 확보..한화시스템서 100억... | 12월 29일 주식시장 주요공시

### 4. IPARK현대산업개발 (294870)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **132.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **4.04**
- Adjusted recommendation score: **132.38**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 39, success rate: 56.41%, avg next close: 2.25%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -0.55%
- Next close return data: 0.37%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 9. Negative keyword count is 1. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 4.04 points. Stock pattern label is relatively_positive_history.
- Related news examples: IPARK현대산업개발, 분당 목련마을 재건축 '설계 차별화' 승부수 | IPARK현대산업개발, 강민석 대표 분당 목련마을 재건축 현장 점검 | 역세권이라는 공통점에도… 브랜드 따라 달라지는 아파트 몸값

### 5. 한진중공업홀딩스 (003480)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **130.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **6.00**
- Adjusted recommendation score: **132.34**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 3, success rate: 100.00%, avg next close: 0.82%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: 0.21%
- Next close return data: 0.41%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 6.00 points. Stock pattern label is relatively_positive_history.
- Related news examples: 12월 29일 주식시장 주요공시 | [코스피·코스닥, 삼성바이오로직스 HJ중공업 CJ씨푸드 피에스케이 한진... | 기업공시 [12월 29일]

### 6. 에스오에스랩 (464080)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **130.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-1.38**
- Adjusted recommendation score: **124.96**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 4, success rate: 50.00%, avg next close: -1.80%, pattern: not_enough_data
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -0.45%
- Next close return data: 0.27%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 1.38 points. Stock pattern label is not_enough_data.
- Related news examples: [더벨][i-point] 에스오에스랩, 3분기 만에 로봇용 라이다 공급량 지난해... | 에스오에스랩, 3분기 로봇용 라이다 공급량 195% 증가…지난해 연간 물... | 에스오에스랩, 로봇용 라이다 공급량 3분기 만에 전년 연간 공급량 돌파

### 7. 다스코 (058730)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **124.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.60**
- Adjusted recommendation score: **122.94**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 21, success rate: 61.90%, avg next close: -0.76%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -1.67%
- Next close return data: 0.33%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 2. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.60 points. Stock pattern label is relatively_positive_history.
- Related news examples: 12월 29일 주식시장 주요공시 | 두산퓨얼셀 3만300원…다스코와 310억 원 공급 계약 | 한솔테크닉스·OCI 나란히 강세…신재생에너지주, 대명에너지 1%대 후반...

### 8. 삼성에스디에스 (018260)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **114.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **4.36**
- Adjusted recommendation score: **114.70**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 6, success rate: 100.00%, avg next close: -1.80%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 1.52%
- Next close return data: 1.02%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Negative keyword count is 2. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 4.36 points. Stock pattern label is relatively_positive_history.
- Related news examples: [특징주] 삼성SDS, 로봇·사이버보안 기대감 속 '상승' | 삼성SDS, 양자내성암호 기술에 로봇 제어 플랫폼 공개 예정에 주도주 가... | [특징주] 삼성SDS, 로봇·사이버보안 기대에 '상승'

### 9. 코오롱 (002020)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **110.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **6.97**
- Adjusted recommendation score: **113.31**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 76, success rate: 75.00%, avg next close: 2.33%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: -0.39%
- Next close return data: 8.17%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 4. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 6.97 points. Stock pattern label is relatively_positive_history.
- Related news examples: “내년 M&A, 선제적 구조조정·특수상황 딜 본격화” | IPARK현산 강민석 대표, 분당 목련마을에 글로벌 설계 역량 결집 | 강민석 IPARK현산 대표, 분당 목련마을 현장 점검…수주 힘 싣는다

### 10. 계룡건설산업 (013580)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **110.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **4.15**
- Adjusted recommendation score: **110.49**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 45, success rate: 60.00%, avg next close: 1.25%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: 0.34%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 4. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 4.15 points. Stock pattern label is relatively_positive_history.
- Related news examples: [2026년을 빛낸 건축사사무소] 시아플랜건축사사무소 | 턴키 ‘춘천시 소각시설 증설사업’ 수의계약 전망 | '붕괴 위험' 좌원상가·영진시장…장기 표류 끝 재개발 본궤도

## Volatile Watchlist

No candidates in this section.

## General Watchlist

No candidates in this section.

## Risk / Avoid Review List

### 1. 동부건설 (005960)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.34**
- Adjusted recommendation score: **111.00**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 36, success rate: 27.78%, avg next close: -0.90%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -0.15%
- Next close return data: 2.64%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.34 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 동부건설, SK하이닉스 용인서 3213억원 수주 | 동부건설, 3천213억 규모 SK하이닉스 용인반도체클러스터 수주 | LH 올해 직접시행 6808가구…목표 5100가구 웃돌아

### 2. 삼호개발 (010960)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **122.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.46**
- Adjusted recommendation score: **112.88**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 35, success rate: 34.29%, avg next close: -0.05%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.16%
- Next close return data: -0.48%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Negative keyword count is 1. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.46 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 12월 29일 주식시장 주요공시 | KCC건설, 세종~안성 고속도로 공사 계약금 7년 새 808억원 늘었다 | [부고] 심재범 씨(삼호개발 대표) 부친상

### 3. 삼호개발 (010960)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **122.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.46**
- Adjusted recommendation score: **112.88**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 35, success rate: 34.29%, avg next close: -0.05%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.16%
- Next close return data: -0.48%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Negative keyword count is 1. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.46 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 12월 29일 주식시장 주요공시 | KCC건설, 세종~안성 고속도로 공사 계약금 7년 새 808억원 늘었다 | [부고] 심재범 씨(삼호개발 대표) 부친상

### 4. 삼호개발 (010960)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **122.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.46**
- Adjusted recommendation score: **112.88**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 35, success rate: 34.29%, avg next close: -0.05%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.16%
- Next close return data: -0.48%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Negative keyword count is 1. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.46 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 12월 29일 주식시장 주요공시 | KCC건설, 세종~안성 고속도로 공사 계약금 7년 새 808억원 늘었다 | [부고] 심재범 씨(삼호개발 대표) 부친상

### 5. 신원종합개발 (017000)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **124.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-7.16**
- Adjusted recommendation score: **113.18**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 8, success rate: 12.50%, avg next close: -1.76%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: -0.97%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 2. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 7.16 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 12월 29일 주식시장 주요공시 | 계룡건설 앞세운 건설주 반등…PF 부담 완화 기대 | 12월 재개발·재건축 시공자 선정 동향(2026.12.7.~2027.1.3.)

### 6. 미래산업 (025560)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.60**
- Adjusted recommendation score: **113.74**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 17, success rate: 35.29%, avg next close: -0.98%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -0.16%
- Next close return data: -4.15%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.60 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 금융을 예능처럼 풀었더니…미래에셋증권 '스마트머니' 300만 구독 | 미래에셋운용, 새해 ETF 투자 키워드 'SEVEN' 선정 | 로아앤코그룹, '전략혁신실' 신설… 26년 삼성맨 오흥선 사장 영입

### 7. 미래산업 (025560)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.60**
- Adjusted recommendation score: **113.74**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 17, success rate: 35.29%, avg next close: -0.98%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -0.16%
- Next close return data: -4.15%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.60 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 금융을 예능처럼 풀었더니…미래에셋증권 '스마트머니' 300만 구독 | 미래에셋운용, 새해 ETF 투자 키워드 'SEVEN' 선정 | 로아앤코그룹, '전략혁신실' 신설… 26년 삼성맨 오흥선 사장 영입

### 8. 미래산업 (025560)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.60**
- Adjusted recommendation score: **113.74**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 17, success rate: 35.29%, avg next close: -0.98%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -0.16%
- Next close return data: -4.15%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.60 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 금융을 예능처럼 풀었더니…미래에셋증권 '스마트머니' 300만 구독 | 미래에셋운용, 새해 ETF 투자 키워드 'SEVEN' 선정 | 로아앤코그룹, '전략혁신실' 신설… 26년 삼성맨 오흥선 사장 영입

### 9. 피에스케이 (319660)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **124.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-6.00**
- Adjusted recommendation score: **114.34**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 1, success rate: 0.00%, avg next close: -3.82%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -2.03%
- Next close return data: -3.82%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 2. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 6.00 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 올해 마지막 거래일…코스피 장 초반 1% 하락 | AI 열풍에 역대급이었던 코스피, 랠리 후 결국 과열 경고등 | [개장 전 주요 공시] 삼성물산·프레스티지바이오파마·삼성SDS·삼성바...

### 10. 범한퓨얼셀 (382900)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **124.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.50**
- Adjusted recommendation score: **114.84**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 4, success rate: 25.00%, avg next close: -0.29%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: -1.35%
- Next close return data: -1.80%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 2. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.50 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 주도주 빠지니 이쪽으로 우르르…에코프로비엠·LG엔솔에 번진 순환매 ... | 12월 29일 주식시장 주요공시 | 177억에 사들인 제주 유령호텔···범한그룹, 30년 묵은 개발 난제 풀까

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
