# Daily Stock Candidate Report - 2026-12-11

Generated at: 2026-12-11 12:19:28

ML dataset: `data/processed/ml_dataset_20261211.csv`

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
| 475460 | 미트박스 | 13 | 13 | 100.00% | 5.44% | relatively_positive_history | 9.00 |
| 012030 | DB | 3 | 3 | 100.00% | 7.97% | relatively_positive_history | 9.00 |
| 200130 | 콜마비앤에이치 | 15 | 15 | 100.00% | 3.14% | relatively_positive_history | 9.00 |
| 365330 | 에스와이스틸텍 | 3 | 3 | 100.00% | 4.62% | relatively_positive_history | 9.00 |
| 052460 | 아이크래프트 | 12 | 12 | 100.00% | 3.50% | relatively_positive_history | 9.00 |
| 122830 | 원포유 | 9 | 9 | 100.00% | 6.26% | relatively_positive_history | 9.00 |
| 010170 | 대한광통신 | 46 | 46 | 100.00% | 3.06% | relatively_positive_history | 9.00 |
| 037350 | 성도이엔지 | 3 | 3 | 100.00% | 3.87% | relatively_positive_history | 9.00 |
| 290740 | 액트로 | 13 | 13 | 100.00% | 3.13% | relatively_positive_history | 9.00 |
| 006280 | 녹십자 | 14 | 14 | 92.86% | 3.72% | relatively_positive_history | 8.88 |

## Event-Type Success Rate Adjustment

The recommender also applies event-type performance adjustments based on historical success rates and average next-day returns.

| Event Type | Total | Evaluated | Success Rate | Avg Next Close | Total Adj |
|---|---:|---:|---:|---:|---:|
| merger | 1241 | 1080 | 47.96% | 3.97% | 4.00 |
| convertible_bond | 2022 | 1649 | 57.13% | 0.36% | 3.00 |
| paid_in_capital_increase | 3752 | 3170 | 55.21% | -0.22% | 3.00 |
| bonus_issue | 167 | 160 | 54.37% | 0.81% | 0.00 |
| investment_decision | 803 | 676 | 48.08% | 0.01% | 0.00 |
| lawsuit | 860 | 717 | 53.00% | -0.24% | 0.00 |
| disclosure_violation | 264 | 190 | 42.63% | -0.90% | -3.00 |
| bond_with_warrant | 188 | 176 | 38.64% | 0.09% | -3.00 |
| spin_off | 189 | 153 | 35.29% | 0.69% | -3.00 |
| major_shareholder_change | 3988 | 3295 | 39.94% | -0.42% | -3.00 |
| supply_contract | 2539 | 2144 | 39.97% | -0.52% | -3.00 |
| earnings_guidance | 113 | 102 | 27.45% | -1.52% | -8.00 |

## Error-Note Learning Adjustment

The recommender also reads past error notes and applies event-type level confidence adjustments from `confidence_adjustment` values.

| Event Type | Notes | Success | Failure | Pending | Adjustment |
|---|---:|---:|---:|---:|---:|
| convertible_bond | 2022 | 942 | 707 | 373 | 1.28 |
| paid_in_capital_increase | 3752 | 1750 | 1420 | 582 | 1.20 |
| lawsuit | 860 | 380 | 337 | 143 | 1.03 |
| bonus_issue | 167 | 87 | 73 | 7 | 0.38 |
| disclosure_violation | 264 | 81 | 109 | 74 | 0.30 |
| bond_with_warrant | 188 | 68 | 108 | 12 | 0.09 |
| supply_contract | 2539 | 857 | 1287 | 395 | -0.66 |
| investment_decision | 803 | 325 | 351 | 127 | -1.04 |
| merger | 1241 | 518 | 562 | 161 | -1.08 |
| earnings_guidance | 113 | 28 | 74 | 11 | -1.29 |

## Positive Candidates

### 1. 멕아이씨에스 (058110)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **132.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **4.50**
- Adjusted recommendation score: **132.84**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 5, success rate: 100.00%, avg next close: -1.20%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 3.61%
- Next close return data: 0.66%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 9. Negative keyword count is 1. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 4.50 points. Stock pattern label is relatively_positive_history.
- Related news examples: 루트락 급등·HLB·파마리서치 약세… 의료기기주 체크할 변수는? | 12월 10일 주식시장 주요공시 | 멕아이씨에스 미국 공급계약 16억8287만원

### 2. 계룡건설산업 (013580)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **127.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **1.42**
- Adjusted recommendation score: **124.76**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 18, success rate: 50.00%, avg next close: 1.71%, pattern: not_enough_data
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -1.51%
- Next close return data: -2.85%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 1. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 1.42 points. Stock pattern label is not_enough_data.
- Related news examples: 계룡건설, 서울 구로구 소규모재건축 755억 수주 | 계룡건설산업, 고척동 한성아파트 재건축 755억 수주 | 계룡건설산업, 매출 2.61% 규모 한성아파트 소규모재건축 공사 수주

### 3. SK디스커버리 (006120)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **117.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.53**
- Adjusted recommendation score: **115.87**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 21, success rate: 57.14%, avg next close: -0.03%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: -2.55%
- Next close return data: -1.53%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Negative keyword count is 1. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.53 points. Stock pattern label is relatively_positive_history.
- Related news examples: ‘주가 누르기 방지법, 여기에 투자해야!’ 더 오를 종목이 있다…어디... | [SK 역할추적]② 최윤정 그룹 R&D 지원·황용민 AI 사업… 조동연 독자 ... | [SK 역할추적]① 최태원 글로벌 AI 협력·추형욱 동남아 사업… 장용호...

### 4. SK디스커버리 (006120)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **117.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.53**
- Adjusted recommendation score: **115.87**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 21, success rate: 57.14%, avg next close: -0.03%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: -2.55%
- Next close return data: -1.53%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Negative keyword count is 1. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.53 points. Stock pattern label is relatively_positive_history.
- Related news examples: ‘주가 누르기 방지법, 여기에 투자해야!’ 더 오를 종목이 있다…어디... | [SK 역할추적]② 최윤정 그룹 R&D 지원·황용민 AI 사업… 조동연 독자 ... | [SK 역할추적]① 최태원 글로벌 AI 협력·추형욱 동남아 사업… 장용호...

### 5. SK디스커버리 (006120)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **117.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.53**
- Adjusted recommendation score: **115.87**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 21, success rate: 57.14%, avg next close: -0.03%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: -2.55%
- Next close return data: -1.53%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Negative keyword count is 1. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.53 points. Stock pattern label is relatively_positive_history.
- Related news examples: ‘주가 누르기 방지법, 여기에 투자해야!’ 더 오를 종목이 있다…어디... | [SK 역할추적]② 최윤정 그룹 R&D 지원·황용민 AI 사업… 조동연 독자 ... | [SK 역할추적]① 최태원 글로벌 AI 협력·추형욱 동남아 사업… 장용호...

### 6. 티에스아이 (277880)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **119.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-0.21**
- Adjusted recommendation score: **115.13**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 12, success rate: 50.00%, avg next close: -0.03%, pattern: not_enough_data
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -1.06%
- Next close return data: -2.83%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Negative keyword count is 2. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 0.21 points. Stock pattern label is not_enough_data.
- Related news examples: 전자장비주 숨 고르기 속 와이제이링크 역주행…급등 이끈 요인은? | 12월 10일 주식시장 주요공시 | 티에스아이 275억원 계약 종료일 2027년 1월로 변경

### 7. 티에스아이 (277880)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **119.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-0.21**
- Adjusted recommendation score: **115.13**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 12, success rate: 50.00%, avg next close: -0.03%, pattern: not_enough_data
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -1.06%
- Next close return data: -2.83%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Negative keyword count is 2. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 0.21 points. Stock pattern label is not_enough_data.
- Related news examples: 전자장비주 숨 고르기 속 와이제이링크 역주행…급등 이끈 요인은? | 12월 10일 주식시장 주요공시 | 티에스아이 275억원 계약 종료일 2027년 1월로 변경

### 8. 티에스아이 (277880)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **119.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-0.21**
- Adjusted recommendation score: **115.13**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 12, success rate: 50.00%, avg next close: -0.03%, pattern: not_enough_data
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -1.06%
- Next close return data: -2.83%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Negative keyword count is 2. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 0.21 points. Stock pattern label is not_enough_data.
- Related news examples: 전자장비주 숨 고르기 속 와이제이링크 역주행…급등 이끈 요인은? | 12월 10일 주식시장 주요공시 | 티에스아이 275억원 계약 종료일 2027년 1월로 변경

### 9. 티에스아이 (277880)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **119.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-0.21**
- Adjusted recommendation score: **115.13**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 12, success rate: 50.00%, avg next close: -0.03%, pattern: not_enough_data
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -1.06%
- Next close return data: -2.83%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Negative keyword count is 2. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 0.21 points. Stock pattern label is not_enough_data.
- Related news examples: 전자장비주 숨 고르기 속 와이제이링크 역주행…급등 이끈 요인은? | 12월 10일 주식시장 주요공시 | 티에스아이 275억원 계약 종료일 2027년 1월로 변경

### 10. 한전KPS (051600)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **115.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.80**
- Adjusted recommendation score: **114.14**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 5, success rate: 60.00%, avg next close: 0.40%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -1.51%
- Next close return data: -1.65%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 5. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.80 points. Stock pattern label is relatively_positive_history.
- Related news examples: 한전KPS, 신기술인증제품 구매 확대 공로로 대통령 표창 수상 | 나주시, 석고마을에 주민 무료 세탁·건조 공간 마련 | 한전KPS, 신기술 인증제품 구매 규모 3년 새 2배… 중소기업 판로지원 대...

## Volatile Watchlist

No candidates in this section.

## General Watchlist

No candidates in this section.

## Risk / Avoid Review List

### 1. 한화오션 (042660)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **110.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.27**
- Adjusted recommendation score: **101.07**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 24, success rate: 33.33%, avg next close: -0.45%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -2.49%
- Next close return data: -2.30%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 4. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.27 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 한화오션 원청노조, 금속노조 남기로…탈퇴안 찬반 투표 4년 만에 또 부... | 한화오션·록히드마틴 ‘그리스 잠수함 사업’ 협력 | [부산소식] 고용노동청, 부울경 조선사 6곳과 중대재해 예방 간담회 등

### 2. 아이씨디 (040910)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **108.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.25**
- Adjusted recommendation score: **102.09**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 2, success rate: 0.00%, avg next close: -0.90%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -1.38%
- Next close return data: -1.79%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Negative keyword count is 4. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.25 points. Stock pattern label is weak_historical_reaction.
- Related news examples: "업종 약세 뚫고 개별 수급 유입"... 럭스피아·비아트론 상승 무슨 호재... | 12월 10일 주식시장 주요공시 | 루켄테크놀러지스·미래컴퍼니 기지개…차세대 패널 증설 기대감 자극

### 3. 가온칩스 (399720)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **114.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-4.00**
- Adjusted recommendation score: **106.34**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 2, success rate: 0.00%, avg next close: -2.33%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -4.88%
- Next close return data: -4.46%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Negative keyword count is 2. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 4.00 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 코스피200·코스닥150 정기변경 … 효성·대덕전자 등 신규 편입주 '차익... | KAI, 첨단 방산기술 해외 진출 확대 | 12월 10일 주식시장 주요공시

### 4. 인바이오 (352940)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **113.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.00**
- Adjusted recommendation score: **111.34**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 2, success rate: 100.00%, avg next close: 0.32%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 1.67%
- Next close return data: 0.32%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Negative keyword count is 4. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.00 points. Stock pattern label is relatively_positive_history.
- Related news examples: LG화학 약세 속 아셈스 상승…화학주 내 온도 차 확대 | 12월 10일 주식시장 주요공시 | 인바이오, 농협 공급계약 61억원으로 정정

### 5. 인바이오 (352940)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **113.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.00**
- Adjusted recommendation score: **111.34**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 2, success rate: 100.00%, avg next close: 0.32%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 1.67%
- Next close return data: 0.32%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Negative keyword count is 4. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.00 points. Stock pattern label is relatively_positive_history.
- Related news examples: LG화학 약세 속 아셈스 상승…화학주 내 온도 차 확대 | 12월 10일 주식시장 주요공시 | 인바이오, 농협 공급계약 61억원으로 정정

### 6. 앱클론 (174900)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **119.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.92**
- Adjusted recommendation score: **112.42**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 10, success rate: 40.00%, avg next close: -0.63%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -4.50%
- Next close return data: -7.21%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Negative keyword count is 2. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.92 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [바이오 마감 브리핑]제약주 동반 하락…코오롱티슈진 14.6%↓·쓰리빌리... | 흔들리는 생물공학주속 선전…와이바이오로직스·인제니아 체크할 변수... | 12월 10일 주식시장 주요공시

### 7. 동원개발 (013120)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **127.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.62**
- Adjusted recommendation score: **117.72**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 2, success rate: 0.00%, avg next close: -3.27%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: -1.42%
- Next close return data: -4.72%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 1. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.62 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 12월 10일 주식시장 주요공시 | [데이터&뉴스] 자본 반토막 난 아시아나항공 부채비율 2427%, 한국앤컴퍼... | 벼랑 끝 부산건설업계 “가덕신공항 등 공공사업 참여폭 확대를”

### 8. 파미셀 (005690)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **134.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-7.00**
- Adjusted recommendation score: **123.34**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 3, success rate: 33.33%, avg next close: -2.50%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -3.14%
- Next close return data: -2.16%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Negative keyword count is 2. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 7.00 points. Stock pattern label is weak_historical_reaction.
- Related news examples: LG화학 약세 속 아셈스 상승…화학주 내 온도 차 확대 | 바이오 투심 냉각에도 삼성바이오로직스 상승…모더나 조정 여파 어디까... | 12월 10일 주식시장 주요공시

### 9. 에이직랜드 (445090)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **147.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-8.75**
- Adjusted recommendation score: **134.59**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 4, success rate: 0.00%, avg next close: -4.35%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -4.51%
- Next close return data: -3.56%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 12. Negative keyword count is 1. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 8.75 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 이종민 에이직랜드 대표 "내년 매출 50% 성장 목표"…SSD 칩 양산 승부 ... | 12월 10일 주식시장 주요공시 | [전일 주요공시] SK하이닉스ㆍDL케미칼ㆍ한전KPS 등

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
