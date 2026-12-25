# Daily Stock Candidate Report - 2026-12-25

Generated at: 2026-12-25 03:23:31

ML dataset: `data/processed/ml_dataset_20261225.csv`

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Method

Candidates are ranked using a rule-based score that combines event score, news sentiment, news attention, prediction direction, simple risk filters, historical confidence adjustments, event-type performance adjustments, and stock-specific historical pattern adjustments.

## Stock-Specific Pattern Adjustment

The recommender now applies a stock-specific historical adjustment. Stocks with relatively positive historical reactions can receive a small positive adjustment, while stocks with weak historical reactions can receive a conservative penalty.

| Stock | Company | Total | Evaluated | Success Rate | Avg Next Close | Pattern Label | Stock Adj |
|---|---|---:|---:|---:|---:|---|---:|
| 037350 | 성도이엔지 | 3 | 3 | 100.00% | 3.87% | relatively_positive_history | 9.00 |
| 122830 | 원포유 | 9 | 9 | 100.00% | 6.26% | relatively_positive_history | 9.00 |
| 290740 | 액트로 | 13 | 13 | 100.00% | 3.13% | relatively_positive_history | 9.00 |
| 424870 | 이뮨온시아 | 10 | 10 | 100.00% | 16.52% | relatively_positive_history | 9.00 |
| 010170 | 대한광통신 | 46 | 46 | 100.00% | 3.06% | relatively_positive_history | 9.00 |
| 365330 | 에스와이스틸텍 | 3 | 3 | 100.00% | 4.62% | relatively_positive_history | 9.00 |
| 012030 | DB | 3 | 3 | 100.00% | 7.97% | relatively_positive_history | 9.00 |
| 950260 | 인제니아테라퓨틱스 | 9 | 9 | 100.00% | 3.04% | relatively_positive_history | 9.00 |
| 475460 | 미트박스 | 13 | 13 | 100.00% | 5.44% | relatively_positive_history | 9.00 |
| 200130 | 콜마비앤에이치 | 15 | 15 | 100.00% | 3.14% | relatively_positive_history | 9.00 |
| 006280 | 녹십자 | 14 | 14 | 92.86% | 3.72% | relatively_positive_history | 8.88 |
| 288180 | 케이피항공산업 | 13 | 13 | 92.31% | 5.06% | relatively_positive_history | 8.87 |

## Event-Type Success Rate Adjustment

The recommender also applies event-type performance adjustments based on historical success rates and average next-day returns.

| Event Type | Total | Evaluated | Success Rate | Avg Next Close | Total Adj |
|---|---:|---:|---:|---:|---:|
| merger | 1380 | 1186 | 45.03% | 3.63% | 4.00 |
| convertible_bond | 2394 | 1973 | 59.20% | 0.10% | 3.00 |
| bonus_issue | 200 | 193 | 45.60% | 0.33% | 0.00 |
| bond_with_warrant | 220 | 201 | 45.77% | -0.55% | 0.00 |
| paid_in_capital_increase | 4218 | 3598 | 54.45% | -0.18% | 0.00 |
| investment_decision | 935 | 767 | 48.11% | -0.02% | 0.00 |
| lawsuit | 910 | 751 | 52.60% | -0.20% | 0.00 |
| disclosure_violation | 277 | 203 | 41.87% | -0.77% | -3.00 |
| spin_off | 216 | 173 | 37.57% | 0.77% | -3.00 |
| major_shareholder_change | 4811 | 4014 | 42.43% | -0.50% | -3.00 |
| supply_contract | 3210 | 2623 | 38.62% | -0.48% | -3.00 |
| earnings_guidance | 116 | 103 | 27.18% | -1.51% | -8.00 |

## Error-Note Learning Adjustment

The recommender also reads past error notes and applies event-type level confidence adjustments from `confidence_adjustment` values.

| Event Type | Notes | Success | Failure | Pending | Adjustment |
|---|---:|---:|---:|---:|---:|
| convertible_bond | 2394 | 1168 | 805 | 421 | 1.43 |
| paid_in_capital_increase | 4218 | 1959 | 1639 | 620 | 1.16 |
| lawsuit | 910 | 395 | 356 | 159 | 1.00 |
| bond_with_warrant | 220 | 92 | 109 | 19 | 0.60 |
| disclosure_violation | 277 | 85 | 118 | 74 | 0.26 |
| bonus_issue | 200 | 88 | 105 | 7 | -0.38 |
| supply_contract | 3210 | 1013 | 1610 | 587 | -0.72 |
| investment_decision | 935 | 369 | 398 | 168 | -1.01 |
| earnings_guidance | 116 | 28 | 75 | 13 | -1.28 |
| merger | 1380 | 534 | 652 | 194 | -1.37 |

## Positive Candidates

### 1. 세보엠이씨 (011560)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **145.00**
- Error-note adjustment score: **-0.72**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **7.07**
- Adjusted recommendation score: **148.35**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 14, success rate: 85.71%, avg next close: 1.05%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Historical error notes subtracted 0.72 points. Event-type performance subtracted 3.00 points. Stock-specific history added 7.07 points. Stock pattern label is relatively_positive_history.
- Related news examples: [공시]세보엠이씨·SK에코플랜트, 1683억원 규모 공사 수주 | 기업공시 [12월 24일] | 세보엠이씨, 808억 규모 구축공사 수주

### 2. 세보엠이씨 (011560)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **145.00**
- Error-note adjustment score: **-0.72**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **7.07**
- Adjusted recommendation score: **148.35**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 14, success rate: 85.71%, avg next close: 1.05%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Historical error notes subtracted 0.72 points. Event-type performance subtracted 3.00 points. Stock-specific history added 7.07 points. Stock pattern label is relatively_positive_history.
- Related news examples: [공시]세보엠이씨·SK에코플랜트, 1683억원 규모 공사 수주 | 기업공시 [12월 24일] | 세보엠이씨, 808억 규모 구축공사 수주

### 3. 세보엠이씨 (011560)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **145.00**
- Error-note adjustment score: **-0.72**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **7.07**
- Adjusted recommendation score: **148.35**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 14, success rate: 85.71%, avg next close: 1.05%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Historical error notes subtracted 0.72 points. Event-type performance subtracted 3.00 points. Stock-specific history added 7.07 points. Stock pattern label is relatively_positive_history.
- Related news examples: [공시]세보엠이씨·SK에코플랜트, 1683억원 규모 공사 수주 | 기업공시 [12월 24일] | 세보엠이씨, 808억 규모 구축공사 수주

### 4. 세보엠이씨 (011560)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **145.00**
- Error-note adjustment score: **-0.72**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **7.07**
- Adjusted recommendation score: **148.35**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 14, success rate: 85.71%, avg next close: 1.05%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Historical error notes subtracted 0.72 points. Event-type performance subtracted 3.00 points. Stock-specific history added 7.07 points. Stock pattern label is relatively_positive_history.
- Related news examples: [공시]세보엠이씨·SK에코플랜트, 1683억원 규모 공사 수주 | 기업공시 [12월 24일] | 세보엠이씨, 808억 규모 구축공사 수주

### 5. 넥사다이내믹스 (351320)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **142.00**
- Error-note adjustment score: **-0.72**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-0.26**
- Adjusted recommendation score: **138.02**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 118, success rate: 64.41%, avg next close: -5.00%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Negative keyword count is 1. Historical error notes subtracted 0.72 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 0.26 points. Stock pattern label is relatively_positive_history.
- Related news examples: [공시]넥사다이내믹스, 中 CSOT에 58억원 규모 디스플레이 장비 공급 | 기업공시 [12월 24일] | 넥사다이내믹스, 58억 규모 디스플레이 제조 장비 수주

### 6. HL D&I (014790)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **130.00**
- Error-note adjustment score: **-0.72**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.59**
- Adjusted recommendation score: **128.87**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 7, success rate: 57.14%, avg next close: -0.12%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Historical error notes subtracted 0.72 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.59 points. Stock pattern label is relatively_positive_history.
- Related news examples: [특징주] HL D&I, 1062억 규모 서울 창동 가로주택정비사업 수주 | HL D&I, 매출 6.10% 규모 창동 신건영빌리지 가로주택정비사업 공사 수주 | 포스코DX, 제철소서 검증한 AI 판다… 내년 대외 사업화 본격화

## Volatile Watchlist

No candidates in this section.

## General Watchlist

No candidates in this section.

## Risk / Avoid Review List

### 1. 일성건설 (013360)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.72**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-8.24**
- Adjusted recommendation score: **128.04**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 19, success rate: 31.58%, avg next close: -3.06%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.72 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 8.24 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 안산 주상복합 건설 현장 사망 사고..두 달 새 건설사 5곳서 6명 숨져 | 일성건설, 매출 5.37% 규모 영등포신길 빗물펌프장 공사 수주 | 일성건설, 의정부 현장서 추락 사망사고…중대재해 발생 공시

### 2. 일성건설 (013360)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.72**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-8.24**
- Adjusted recommendation score: **128.04**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 19, success rate: 31.58%, avg next close: -3.06%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.72 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 8.24 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 안산 주상복합 건설 현장 사망 사고..두 달 새 건설사 5곳서 6명 숨져 | 일성건설, 매출 5.37% 규모 영등포신길 빗물펌프장 공사 수주 | 일성건설, 의정부 현장서 추락 사망사고…중대재해 발생 공시

### 3. 일성건설 (013360)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.72**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-8.24**
- Adjusted recommendation score: **128.04**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 19, success rate: 31.58%, avg next close: -3.06%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.72 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 8.24 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 안산 주상복합 건설 현장 사망 사고..두 달 새 건설사 5곳서 6명 숨져 | 일성건설, 매출 5.37% 규모 영등포신길 빗물펌프장 공사 수주 | 일성건설, 의정부 현장서 추락 사망사고…중대재해 발생 공시

### 4. 일성건설 (013360)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.72**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-8.24**
- Adjusted recommendation score: **128.04**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 19, success rate: 31.58%, avg next close: -3.06%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.72 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 8.24 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 안산 주상복합 건설 현장 사망 사고..두 달 새 건설사 5곳서 6명 숨져 | 일성건설, 매출 5.37% 규모 영등포신길 빗물펌프장 공사 수주 | 일성건설, 의정부 현장서 추락 사망사고…중대재해 발생 공시

### 5. 일성건설 (013360)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.72**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-8.24**
- Adjusted recommendation score: **128.04**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 19, success rate: 31.58%, avg next close: -3.06%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.72 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 8.24 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 안산 주상복합 건설 현장 사망 사고..두 달 새 건설사 5곳서 6명 숨져 | 일성건설, 매출 5.37% 규모 영등포신길 빗물펌프장 공사 수주 | 일성건설, 의정부 현장서 추락 사망사고…중대재해 발생 공시

### 6. 일성건설 (013360)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.72**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-8.24**
- Adjusted recommendation score: **128.04**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 19, success rate: 31.58%, avg next close: -3.06%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.72 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 8.24 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 안산 주상복합 건설 현장 사망 사고..두 달 새 건설사 5곳서 6명 숨져 | 일성건설, 매출 5.37% 규모 영등포신길 빗물펌프장 공사 수주 | 일성건설, 의정부 현장서 추락 사망사고…중대재해 발생 공시

### 7. 일성건설 (013360)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.72**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-8.24**
- Adjusted recommendation score: **128.04**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 19, success rate: 31.58%, avg next close: -3.06%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.72 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 8.24 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 안산 주상복합 건설 현장 사망 사고..두 달 새 건설사 5곳서 6명 숨져 | 일성건설, 매출 5.37% 규모 영등포신길 빗물펌프장 공사 수주 | 일성건설, 의정부 현장서 추락 사망사고…중대재해 발생 공시

### 8. 일성건설 (013360)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.72**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-8.24**
- Adjusted recommendation score: **128.04**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 19, success rate: 31.58%, avg next close: -3.06%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.72 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 8.24 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 안산 주상복합 건설 현장 사망 사고..두 달 새 건설사 5곳서 6명 숨져 | 일성건설, 매출 5.37% 규모 영등포신길 빗물펌프장 공사 수주 | 일성건설, 의정부 현장서 추락 사망사고…중대재해 발생 공시

### 9. 일성건설 (013360)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.72**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-8.24**
- Adjusted recommendation score: **128.04**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 19, success rate: 31.58%, avg next close: -3.06%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.72 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 8.24 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 안산 주상복합 건설 현장 사망 사고..두 달 새 건설사 5곳서 6명 숨져 | 일성건설, 매출 5.37% 규모 영등포신길 빗물펌프장 공사 수주 | 일성건설, 의정부 현장서 추락 사망사고…중대재해 발생 공시

### 10. 일성건설 (013360)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.72**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-8.24**
- Adjusted recommendation score: **128.04**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 19, success rate: 31.58%, avg next close: -3.06%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.72 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 8.24 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 안산 주상복합 건설 현장 사망 사고..두 달 새 건설사 5곳서 6명 숨져 | 일성건설, 매출 5.37% 규모 영등포신길 빗물펌프장 공사 수주 | 일성건설, 의정부 현장서 추락 사망사고…중대재해 발생 공시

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
