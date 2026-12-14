# Daily Stock Candidate Report - 2026-12-14

Generated at: 2026-12-14 10:37:48

ML dataset: `data/processed/ml_dataset_20261214.csv`

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Method

Candidates are ranked using a rule-based score that combines event score, news sentiment, news attention, prediction direction, simple risk filters, historical confidence adjustments, event-type performance adjustments, and stock-specific historical pattern adjustments.

## Stock-Specific Pattern Adjustment

The recommender now applies a stock-specific historical adjustment. Stocks with relatively positive historical reactions can receive a small positive adjustment, while stocks with weak historical reactions can receive a conservative penalty.

| Stock | Company | Total | Evaluated | Success Rate | Avg Next Close | Pattern Label | Stock Adj |
|---|---|---:|---:|---:|---:|---|---:|
| 475460 | 미트박스 | 13 | 13 | 100.00% | 5.44% | relatively_positive_history | 9.00 |
| 290740 | 액트로 | 13 | 13 | 100.00% | 3.13% | relatively_positive_history | 9.00 |
| 424870 | 이뮨온시아 | 10 | 10 | 100.00% | 16.52% | relatively_positive_history | 9.00 |
| 200130 | 콜마비앤에이치 | 15 | 15 | 100.00% | 3.14% | relatively_positive_history | 9.00 |
| 037350 | 성도이엔지 | 3 | 3 | 100.00% | 3.87% | relatively_positive_history | 9.00 |
| 012030 | DB | 3 | 3 | 100.00% | 7.97% | relatively_positive_history | 9.00 |
| 010170 | 대한광통신 | 46 | 46 | 100.00% | 3.06% | relatively_positive_history | 9.00 |
| 052460 | 아이크래프트 | 12 | 12 | 100.00% | 3.50% | relatively_positive_history | 9.00 |
| 122830 | 원포유 | 9 | 9 | 100.00% | 6.26% | relatively_positive_history | 9.00 |
| 365330 | 에스와이스틸텍 | 3 | 3 | 100.00% | 4.62% | relatively_positive_history | 9.00 |
| 950260 | 인제니아테라퓨틱스 | 9 | 9 | 100.00% | 3.04% | relatively_positive_history | 9.00 |
| 006280 | 녹십자 | 14 | 14 | 92.86% | 3.72% | relatively_positive_history | 8.88 |

## Event-Type Success Rate Adjustment

The recommender also applies event-type performance adjustments based on historical success rates and average next-day returns.

| Event Type | Total | Evaluated | Success Rate | Avg Next Close | Total Adj |
|---|---:|---:|---:|---:|---:|
| merger | 1248 | 1087 | 47.75% | 3.95% | 4.00 |
| convertible_bond | 2152 | 1779 | 57.28% | 0.37% | 3.00 |
| investment_decision | 828 | 701 | 49.07% | -0.02% | 0.00 |
| bonus_issue | 168 | 161 | 54.66% | 0.82% | 0.00 |
| paid_in_capital_increase | 3859 | 3277 | 54.38% | -0.06% | 0.00 |
| lawsuit | 871 | 728 | 52.75% | -0.22% | 0.00 |
| disclosure_violation | 266 | 192 | 42.19% | -0.89% | -3.00 |
| bond_with_warrant | 188 | 176 | 38.64% | 0.09% | -3.00 |
| spin_off | 196 | 160 | 36.25% | 0.97% | -3.00 |
| major_shareholder_change | 4140 | 3447 | 41.75% | -0.18% | -3.00 |
| supply_contract | 2574 | 2179 | 40.48% | -0.47% | -3.00 |
| earnings_guidance | 113 | 102 | 27.45% | -1.52% | -8.00 |

## Error-Note Learning Adjustment

The recommender also reads past error notes and applies event-type level confidence adjustments from `confidence_adjustment` values.

| Event Type | Notes | Success | Failure | Pending | Adjustment |
|---|---:|---:|---:|---:|---:|
| convertible_bond | 2152 | 1019 | 760 | 373 | 1.31 |
| paid_in_capital_increase | 3859 | 1782 | 1495 | 582 | 1.15 |
| lawsuit | 871 | 384 | 344 | 143 | 1.02 |
| bonus_issue | 168 | 88 | 73 | 7 | 0.41 |
| disclosure_violation | 266 | 81 | 111 | 74 | 0.27 |
| bond_with_warrant | 188 | 68 | 108 | 12 | 0.09 |
| supply_contract | 2574 | 882 | 1297 | 395 | -0.63 |
| investment_decision | 828 | 344 | 357 | 127 | -0.94 |
| merger | 1248 | 519 | 568 | 161 | -1.11 |
| earnings_guidance | 113 | 28 | 74 | 11 | -1.29 |

## Positive Candidates

### 1. 남화토건 (091590)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **124.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **8.44**
- Adjusted recommendation score: **128.81**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 6, success rate: 83.33%, avg next close: 4.48%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -0.93%
- Next close return data: 1.51%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 2. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history added 8.44 points. Stock pattern label is relatively_positive_history.
- Related news examples: 12월 11일 주식시장 주요공시 | 남화토건 정수시설 공사 종료일 2027년 2월 1일로 변경 | 건설업종 거래대금 513억원 돌파… DL이앤씨·IPARK현대산업개발 상승랠...

### 2. HJ중공업 (097230)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **115.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.34**
- Adjusted recommendation score: **116.71**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 65, success rate: 67.69%, avg next close: 0.21%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.53%
- Next close return data: 2.58%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 5. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.34 points. Stock pattern label is relatively_positive_history.
- Related news examples: HJ중공업, 부산대와 AI 기반 조선소 전환 추진 | 부산대·HJ중공업, 캠퍼스에 공동연구소 설립…차세대 선박 기술 개발 | 부산대-HJ중공업, 공동연구소 설립…선박·해양 기술 개발

### 3. HJ중공업 (097230)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **115.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.34**
- Adjusted recommendation score: **116.71**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 65, success rate: 67.69%, avg next close: 0.21%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.53%
- Next close return data: 2.58%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 5. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.34 points. Stock pattern label is relatively_positive_history.
- Related news examples: HJ중공업, 부산대와 AI 기반 조선소 전환 추진 | 부산대·HJ중공업, 캠퍼스에 공동연구소 설립…차세대 선박 기술 개발 | 부산대-HJ중공업, 공동연구소 설립…선박·해양 기술 개발

### 4. HJ중공업 (097230)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **115.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.34**
- Adjusted recommendation score: **116.71**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 65, success rate: 67.69%, avg next close: 0.21%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.53%
- Next close return data: 2.58%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 5. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.34 points. Stock pattern label is relatively_positive_history.
- Related news examples: HJ중공업, 부산대와 AI 기반 조선소 전환 추진 | 부산대·HJ중공업, 캠퍼스에 공동연구소 설립…차세대 선박 기술 개발 | 부산대-HJ중공업, 공동연구소 설립…선박·해양 기술 개발

### 5. HJ중공업 (097230)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **115.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.34**
- Adjusted recommendation score: **116.71**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 65, success rate: 67.69%, avg next close: 0.21%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.53%
- Next close return data: 2.58%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 5. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.34 points. Stock pattern label is relatively_positive_history.
- Related news examples: HJ중공업, 부산대와 AI 기반 조선소 전환 추진 | 부산대·HJ중공업, 캠퍼스에 공동연구소 설립…차세대 선박 기술 개발 | 부산대-HJ중공업, 공동연구소 설립…선박·해양 기술 개발

### 6. 디바이스 (187870)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **110.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.61**
- Adjusted recommendation score: **111.98**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 6, success rate: 83.33%, avg next close: 0.47%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -0.32%
- Next close return data: 1.28%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 4. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.61 points. Stock pattern label is relatively_positive_history.
- Related news examples: 中 로봇 핵심기술 수출통제··세계 휴머노이드 97% 점유 | 경과원, 중소기업 기술에 디자인 입혀 시장 경쟁력 높인다 | AI 안경에 뚫릴라… 삼성 반도체부문 "한시적 반입 제한"

### 7. 디바이스 (187870)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **110.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.61**
- Adjusted recommendation score: **111.98**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 6, success rate: 83.33%, avg next close: 0.47%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -0.32%
- Next close return data: 1.28%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 4. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.61 points. Stock pattern label is relatively_positive_history.
- Related news examples: 中 로봇 핵심기술 수출통제··세계 휴머노이드 97% 점유 | 경과원, 중소기업 기술에 디자인 입혀 시장 경쟁력 높인다 | AI 안경에 뚫릴라… 삼성 반도체부문 "한시적 반입 제한"

### 8. 디바이스 (187870)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **110.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.61**
- Adjusted recommendation score: **111.98**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 6, success rate: 83.33%, avg next close: 0.47%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -0.32%
- Next close return data: 1.28%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 4. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.61 points. Stock pattern label is relatively_positive_history.
- Related news examples: 中 로봇 핵심기술 수출통제··세계 휴머노이드 97% 점유 | 경과원, 중소기업 기술에 디자인 입혀 시장 경쟁력 높인다 | AI 안경에 뚫릴라… 삼성 반도체부문 "한시적 반입 제한"

### 9. 디바이스 (187870)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **110.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.61**
- Adjusted recommendation score: **111.98**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 6, success rate: 83.33%, avg next close: 0.47%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -0.32%
- Next close return data: 1.28%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 4. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.61 points. Stock pattern label is relatively_positive_history.
- Related news examples: 中 로봇 핵심기술 수출통제··세계 휴머노이드 97% 점유 | 경과원, 중소기업 기술에 디자인 입혀 시장 경쟁력 높인다 | AI 안경에 뚫릴라… 삼성 반도체부문 "한시적 반입 제한"

### 10. 디아이티 (110990)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **114.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-0.25**
- Adjusted recommendation score: **110.12**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 2, success rate: 50.00%, avg next close: -0.10%, pattern: not_enough_data
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.81%
- Next close return data: -0.66%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Negative keyword count is 2. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 0.25 points. Stock pattern label is not_enough_data.
- Related news examples: 12월 11일 주식시장 주요공시 | [코스피·코스닥, 대우건설 S-Oil 한화솔루션 조원태 태광산업 계룡건설... | 디아이티, SK하이닉스에 478억8000만원 장비 공급

## Volatile Watchlist

No candidates in this section.

## General Watchlist

No candidates in this section.

## Risk / Avoid Review List

### 1. 원일티엔아이 (136150)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **96.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-6.96**
- Adjusted recommendation score: **85.41**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 6, success rate: 33.33%, avg next close: -2.15%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 1.48%
- Next close return data: 1.63%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 3. Negative keyword count is 3. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 6.96 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 에이전트AI 상한가 불씨에 전력·에너지주까지…수급 어디로 번지나 | 두산에너빌리티 주가 상승, 우리기술은 하락…원전주 주초장 엇갈린 흐... | 12월 11일 주식시장 주요공시

### 2. 원일티엔아이 (136150)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **96.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-6.96**
- Adjusted recommendation score: **85.41**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 6, success rate: 33.33%, avg next close: -2.15%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 1.48%
- Next close return data: 1.63%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 3. Negative keyword count is 3. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 6.96 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 에이전트AI 상한가 불씨에 전력·에너지주까지…수급 어디로 번지나 | 두산에너빌리티 주가 상승, 우리기술은 하락…원전주 주초장 엇갈린 흐... | 12월 11일 주식시장 주요공시

### 3. 슈피겐코리아 (192440)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **95.00**
- Error-note adjustment score: **0.41**
- Event-type performance adjustment score: **0.00**
- Stock-specific pattern adjustment score: **-8.62**
- Adjusted recommendation score: **86.79**
- Risk level: **HIGH**
- Event type: `bonus_issue`
- Stock-specific evaluated cases: 13, success rate: 7.69%, avg next close: -3.06%, pattern: weak_historical_reaction
- Disclosure title: 권리락              (무상증자)
- Next open return data: 2.95%
- Next close return data: 1.92%
- Reason: Event type is bonus_issue. Initial direction is positive. Event score is 60. News attention score is 5. News sentiment score is 3. Historical error notes added 0.41 points. Event-type performance did not change the score. Stock-specific history subtracted 8.62 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 오늘의 메모[12월 15일] | [52주] 최고가 11개, 최저가 7개... 상승 출발 | 기준가 1만1710원…슈피겐코리아 무상증자 권리락 14일

### 4. 경농 (002100)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **101.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-3.00**
- Adjusted recommendation score: **94.37**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 5, success rate: 40.00%, avg next close: 0.82%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.11%
- Next close return data: 0.80%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 4. Negative keyword count is 3. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 3.00 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 소재·화학주 온도 달라졌다…포스코퓨처엠·LG화학에 쏠린 시선 | 12월 11일 주식시장 주요공시 | 경농, 농협경제지주 농약 계약액 1049억원으로 정정

### 5. 경농 (002100)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **101.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-3.00**
- Adjusted recommendation score: **94.37**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 5, success rate: 40.00%, avg next close: 0.82%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.11%
- Next close return data: 0.80%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 4. Negative keyword count is 3. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 3.00 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 소재·화학주 온도 달라졌다…포스코퓨처엠·LG화학에 쏠린 시선 | 12월 11일 주식시장 주요공시 | 경농, 농협경제지주 농약 계약액 1049억원으로 정정

### 6. 계룡건설산업 (013580)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **105.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **1.39**
- Adjusted recommendation score: **102.76**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 19, success rate: 47.37%, avg next close: 1.45%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -0.35%
- Next close return data: -3.28%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 3. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history added 1.39 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 대전시체육회장 선거 16일 투표…이승찬·최성운·오주영 3파전 | 대전·세종·충남 체육회장 수장 누가될까?... 16일 선거 | 계룡건설산업, 고척동 한성아파트 소규모재건축 공급계약 체결

### 7. 동아지질 (028100)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **107.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-0.18**
- Adjusted recommendation score: **103.19**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 17, success rate: 47.06%, avg next close: -0.47%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: 0.98%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 4. Negative keyword count is 1. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 0.18 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 12월 11일 주식시장 주요공시 | [공시] 12월 14일, 코스피 상장사 53개 종목 자사주 매수 신청 | [더벨]동아지질 매각, 노앤파트너스와 협상 정체…연초 재가속 모색

### 8. 삼호개발 (010960)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **111.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.94**
- Adjusted recommendation score: **104.43**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 29, success rate: 37.93%, avg next close: 0.02%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -1.47%
- Next close return data: 0.00%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Negative keyword count is 3. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.94 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 제주 5성 호텔 메종글래드…코람코운용, 2200억에 인수 | 삼호개발 이영열 대표, '2026 글로벌경영대상' 수상 | 12월 11일 주식시장 주요공시

### 9. 삼호개발 (010960)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **111.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.94**
- Adjusted recommendation score: **104.43**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 29, success rate: 37.93%, avg next close: 0.02%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -1.47%
- Next close return data: 0.00%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Negative keyword count is 3. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.94 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 제주 5성 호텔 메종글래드…코람코운용, 2200억에 인수 | 삼호개발 이영열 대표, '2026 글로벌경영대상' 수상 | 12월 11일 주식시장 주요공시

### 10. 삼호개발 (010960)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **111.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.94**
- Adjusted recommendation score: **104.43**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 29, success rate: 37.93%, avg next close: 0.02%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -1.47%
- Next close return data: 0.00%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Negative keyword count is 3. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.94 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 제주 5성 호텔 메종글래드…코람코운용, 2200억에 인수 | 삼호개발 이영열 대표, '2026 글로벌경영대상' 수상 | 12월 11일 주식시장 주요공시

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
