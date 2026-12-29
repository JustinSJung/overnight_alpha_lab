# Daily Stock Candidate Report - 2026-12-29

Generated at: 2026-12-29 06:54:02

ML dataset: `data/processed/ml_dataset_20261229.csv`

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Method

Candidates are ranked using a rule-based score that combines event score, news sentiment, news attention, prediction direction, simple risk filters, historical confidence adjustments, event-type performance adjustments, and stock-specific historical pattern adjustments.

## Stock-Specific Pattern Adjustment

The recommender now applies a stock-specific historical adjustment. Stocks with relatively positive historical reactions can receive a small positive adjustment, while stocks with weak historical reactions can receive a conservative penalty.

| Stock | Company | Total | Evaluated | Success Rate | Avg Next Close | Pattern Label | Stock Adj |
|---|---|---:|---:|---:|---:|---|---:|
| 950260 | 인제니아테라퓨틱스 | 9 | 9 | 100.00% | 3.04% | relatively_positive_history | 9.00 |
| 475460 | 미트박스 | 13 | 13 | 100.00% | 5.44% | relatively_positive_history | 9.00 |
| 200130 | 콜마비앤에이치 | 15 | 15 | 100.00% | 3.14% | relatively_positive_history | 9.00 |
| 037350 | 성도이엔지 | 3 | 3 | 100.00% | 3.87% | relatively_positive_history | 9.00 |
| 365330 | 에스와이스틸텍 | 3 | 3 | 100.00% | 4.62% | relatively_positive_history | 9.00 |
| 012030 | DB | 3 | 3 | 100.00% | 7.97% | relatively_positive_history | 9.00 |
| 010170 | 대한광통신 | 46 | 46 | 100.00% | 3.06% | relatively_positive_history | 9.00 |
| 290740 | 액트로 | 13 | 13 | 100.00% | 3.13% | relatively_positive_history | 9.00 |
| 424870 | 이뮨온시아 | 10 | 10 | 100.00% | 16.52% | relatively_positive_history | 9.00 |
| 122830 | 원포유 | 9 | 9 | 100.00% | 6.26% | relatively_positive_history | 9.00 |
| 006280 | 녹십자 | 14 | 14 | 92.86% | 3.72% | relatively_positive_history | 8.88 |
| 288180 | 케이피항공산업 | 13 | 13 | 92.31% | 5.06% | relatively_positive_history | 8.87 |

## Event-Type Success Rate Adjustment

The recommender also applies event-type performance adjustments based on historical success rates and average next-day returns.

| Event Type | Total | Evaluated | Success Rate | Avg Next Close | Total Adj |
|---|---:|---:|---:|---:|---:|
| merger | 1417 | 1223 | 46.20% | 3.67% | 4.00 |
| convertible_bond | 2481 | 2060 | 57.62% | 0.05% | 3.00 |
| bonus_issue | 208 | 201 | 47.76% | 0.36% | 0.00 |
| bond_with_warrant | 220 | 201 | 45.77% | -0.55% | 0.00 |
| paid_in_capital_increase | 4249 | 3629 | 54.75% | -0.22% | 0.00 |
| investment_decision | 943 | 775 | 48.39% | 0.02% | 0.00 |
| lawsuit | 925 | 766 | 53.26% | -0.37% | 0.00 |
| disclosure_violation | 277 | 203 | 41.87% | -0.77% | -3.00 |
| spin_off | 216 | 173 | 37.57% | 0.77% | -3.00 |
| major_shareholder_change | 4860 | 4063 | 42.01% | -0.49% | -3.00 |
| supply_contract | 3278 | 2691 | 39.28% | -0.43% | -3.00 |
| earnings_guidance | 120 | 107 | 28.04% | -1.29% | -8.00 |

## Error-Note Learning Adjustment

The recommender also reads past error notes and applies event-type level confidence adjustments from `confidence_adjustment` values.

| Event Type | Notes | Success | Failure | Pending | Adjustment |
|---|---:|---:|---:|---:|---:|
| convertible_bond | 2481 | 1187 | 873 | 421 | 1.34 |
| paid_in_capital_increase | 4249 | 1987 | 1642 | 620 | 1.18 |
| lawsuit | 925 | 408 | 358 | 159 | 1.04 |
| bond_with_warrant | 220 | 92 | 109 | 19 | 0.60 |
| disclosure_violation | 277 | 85 | 118 | 74 | 0.26 |
| bonus_issue | 208 | 96 | 105 | 7 | -0.17 |
| supply_contract | 3278 | 1057 | 1634 | 587 | -0.68 |
| investment_decision | 943 | 375 | 400 | 168 | -0.98 |
| earnings_guidance | 120 | 30 | 77 | 13 | -1.21 |
| merger | 1417 | 565 | 658 | 194 | -1.26 |

## Positive Candidates

### 1. 금양그린파워 (282720)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **152.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-0.16**
- Adjusted recommendation score: **148.16**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 12, success rate: 50.00%, avg next close: 0.76%, pattern: not_enough_data
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -0.12%
- Next close return data: 9.06%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 13. Negative keyword count is 1. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 0.16 points. Stock pattern label is not_enough_data.
- Related news examples: 고체산화물 연료전지(SOFC) 관련주 일제히 강세…서진시스템·데스틴파... | 서진시스템 22% 점프에 변압기·배터리까지 들썩… ESS 릴레이 시작 | 두산퓨얼셀 강세 이어진다…연료전지, AI 전력 대안 부상

### 2. 아센디오 (012170)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **142.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.29**
- Adjusted recommendation score: **140.61**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 18, success rate: 66.67%, avg next close: -3.76%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 3.06%
- Next close return data: 0.00%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Negative keyword count is 1. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.29 points. Stock pattern label is relatively_positive_history.
- Related news examples: 서남·신성델타테크 '기세등등'… 초전도 기술 상용화 기대 살아나나 | 12월 28일 주식시장 주요공시 | [코스피·코스닥,현대로템 한화오션 브이엠 SNT에너지 IPARK현대산업개발...

### 3. SNT에너지 (100840)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **135.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **8.61**
- Adjusted recommendation score: **139.93**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 9, success rate: 77.78%, avg next close: 6.58%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 1.44%
- Next close return data: 3.60%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 9. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history added 8.61 points. Stock pattern label is relatively_positive_history.
- Related news examples: 원전·플랜트 훈풍에 몸값 뛰는 설비주… 한텍·디티에스 급부상 | 12월 28일 주식시장 주요공시 | [코스피·코스닥,현대로템 한화오션 브이엠 SNT에너지 IPARK현대산업개발...

### 4. HL D&I (014790)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **137.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.67**
- Adjusted recommendation score: **135.99**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 8, success rate: 62.50%, avg next close: 0.02%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 1.60%
- Next close return data: 1.00%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Negative keyword count is 1. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.67 points. Stock pattern label is relatively_positive_history.
- Related news examples: HL D&I, 매출 대비 13.72% 규모 고양은평선 광역철도 공사수주 | 12월 28일 주식시장 주요공시 | 포스코DX, 피지컬·에이전틱 AI 양축으로 대외 사업 속도 낸다

### 5. 기가비스 (420770)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **135.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.69**
- Adjusted recommendation score: **134.01**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 12, success rate: 58.33%, avg next close: 0.44%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 3.49%
- Next close return data: 2.76%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 9. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.69 points. Stock pattern label is relatively_positive_history.
- Related news examples: 반도체 기판주 일제히 강세…티엘비·심텍홀딩스·대덕전자 등 상승 | 대형주보다 더 뜨겁다… 멜콘·한양디지텍 등 반도체 소부장 주목을 | 12월 28일 주식시장 주요공시

### 6. 다원넥스뷰 (323350)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **130.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **4.00**
- Adjusted recommendation score: **130.32**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 2, success rate: 100.00%, avg next close: 2.98%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 3.03%
- Next close return data: 5.55%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history added 4.00 points. Stock pattern label is relatively_positive_history.
- Related news examples: 반도체 기판주 일제히 강세…티엘비·심텍홀딩스·대덕전자 등 상승 | 대형주보다 더 뜨겁다… 멜콘·한양디지텍 등 반도체 소부장 주목을 | 12월 28일 주식시장 주요공시

### 7. 디아이 (003160)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **127.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **4.00**
- Adjusted recommendation score: **127.32**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 2, success rate: 100.00%, avg next close: 1.95%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: 2.47%
- Next close return data: 2.03%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 1. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history added 4.00 points. Stock pattern label is relatively_positive_history.
- Related news examples: 인도 대리점, 크레타 2대 차대번호 맞바꿔 등록…45일 내 서류 정정 명령 | 美 매치법보다 '中시설 반입 심사'가 더 무서운 삼성전자·SK하이닉스 | 삼성전자, 중국 시안공장 장비 발주 이어가… 낸드 고도화 추진

### 8. 세보엠이씨 (011560)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **122.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.71**
- Adjusted recommendation score: **124.03**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 22, success rate: 90.91%, avg next close: 0.91%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: -1.31%
- Next close return data: 0.66%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Negative keyword count is 1. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.71 points. Stock pattern label is relatively_positive_history.
- Related news examples: 12월 28일 주식시장 주요공시 | [리스트] MVP 상위 20선...티앤엘, 원바이오젠 등 - 29일 | 세보엠이씨, 포항 수소배관망 구축 공사 수주

### 9. 세보엠이씨 (011560)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **122.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.71**
- Adjusted recommendation score: **124.03**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 22, success rate: 90.91%, avg next close: 0.91%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: -1.31%
- Next close return data: 0.66%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Negative keyword count is 1. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.71 points. Stock pattern label is relatively_positive_history.
- Related news examples: 12월 28일 주식시장 주요공시 | [리스트] MVP 상위 20선...티앤엘, 원바이오젠 등 - 29일 | 세보엠이씨, 포항 수소배관망 구축 공사 수주

### 10. 세보엠이씨 (011560)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **122.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.71**
- Adjusted recommendation score: **124.03**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 22, success rate: 90.91%, avg next close: 0.91%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: -1.31%
- Next close return data: 0.66%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Negative keyword count is 1. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.71 points. Stock pattern label is relatively_positive_history.
- Related news examples: 12월 28일 주식시장 주요공시 | [리스트] MVP 상위 20선...티앤엘, 원바이오젠 등 - 29일 | 세보엠이씨, 포항 수소배관망 구축 공사 수주

## Volatile Watchlist

No candidates in this section.

## General Watchlist

No candidates in this section.

## Risk / Avoid Review List

### 1. 삼성바이오로직스 (207940)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **129.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-0.08**
- Adjusted recommendation score: **125.24**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 78, success rate: 47.44%, avg next close: -0.34%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: 0.41%
- Next close return data: -0.27%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 9. Negative keyword count is 2. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 0.08 points. Stock pattern label is weak_historical_reaction.
- Related news examples: K바이오 5사, 해외투자자에 '성장 증명' 나선다 | 임단협 잠정합의한 삼성바이오…수주잔고 반등·대형 M&A '청신호' | 올해 주식·일반회사채 자금조달 29% 급감

### 2. 현대로템 (064350)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **135.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.18**
- Adjusted recommendation score: **126.14**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 7, success rate: 28.57%, avg next close: -0.39%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -1.39%
- Next close return data: 4.71%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 9. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.18 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 현대로템, 해병대용 K2 전차 2030년까지 공급 | 끝난 줄 알았는데 걸려온 전화 한 통… 95조 베트남 고속철, 中 제치고 ... | 육군 넘어 해병대로···현대로템 K2 전차 3729억 수주

### 3. 일성건설 (013360)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **145.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-6.70**
- Adjusted recommendation score: **134.62**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 20, success rate: 35.00%, avg next close: -2.90%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -0.16%
- Next close return data: 0.16%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 6.70 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 12월 28일 주식시장 주요공시 | [코스피·코스닥,현대로템 한화오션 브이엠 SNT에너지 IPARK현대산업개발... | [N2 모닝 경제 브리핑-12월 29일] 美 증시, 쿠바 공습·반도체 수출규제...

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
