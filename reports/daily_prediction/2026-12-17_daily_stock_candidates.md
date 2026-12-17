# Daily Stock Candidate Report - 2026-12-17

Generated at: 2026-12-17 04:17:52

ML dataset: `data/processed/ml_dataset_20261217.csv`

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
| 052460 | 아이크래프트 | 12 | 12 | 100.00% | 3.50% | relatively_positive_history | 9.00 |
| 365330 | 에스와이스틸텍 | 3 | 3 | 100.00% | 4.62% | relatively_positive_history | 9.00 |
| 012030 | DB | 3 | 3 | 100.00% | 7.97% | relatively_positive_history | 9.00 |
| 122830 | 원포유 | 9 | 9 | 100.00% | 6.26% | relatively_positive_history | 9.00 |
| 424870 | 이뮨온시아 | 10 | 10 | 100.00% | 16.52% | relatively_positive_history | 9.00 |
| 037350 | 성도이엔지 | 3 | 3 | 100.00% | 3.87% | relatively_positive_history | 9.00 |
| 010170 | 대한광통신 | 46 | 46 | 100.00% | 3.06% | relatively_positive_history | 9.00 |
| 290740 | 액트로 | 13 | 13 | 100.00% | 3.13% | relatively_positive_history | 9.00 |
| 200130 | 콜마비앤에이치 | 15 | 15 | 100.00% | 3.14% | relatively_positive_history | 9.00 |
| 006280 | 녹십자 | 14 | 14 | 92.86% | 3.72% | relatively_positive_history | 8.88 |

## Event-Type Success Rate Adjustment

The recommender also applies event-type performance adjustments based on historical success rates and average next-day returns.

| Event Type | Total | Evaluated | Success Rate | Avg Next Close | Total Adj |
|---|---:|---:|---:|---:|---:|
| merger | 1302 | 1118 | 46.96% | 3.80% | 4.00 |
| convertible_bond | 2196 | 1807 | 57.33% | 0.33% | 3.00 |
| investment_decision | 838 | 707 | 49.08% | -0.02% | 0.00 |
| bonus_issue | 200 | 193 | 45.60% | 0.33% | 0.00 |
| paid_in_capital_increase | 3995 | 3389 | 54.59% | -0.08% | 0.00 |
| lawsuit | 879 | 735 | 52.79% | -0.19% | 0.00 |
| disclosure_violation | 269 | 195 | 42.05% | -0.77% | -3.00 |
| bond_with_warrant | 190 | 177 | 38.42% | 0.09% | -3.00 |
| spin_off | 196 | 160 | 36.25% | 0.97% | -3.00 |
| major_shareholder_change | 4325 | 3585 | 42.12% | -0.23% | -3.00 |
| supply_contract | 2754 | 2300 | 39.87% | -0.49% | -3.00 |
| earnings_guidance | 113 | 102 | 27.45% | -1.52% | -8.00 |

## Error-Note Learning Adjustment

The recommender also reads past error notes and applies event-type level confidence adjustments from `confidence_adjustment` values.

| Event Type | Notes | Success | Failure | Pending | Adjustment |
|---|---:|---:|---:|---:|---:|
| convertible_bond | 2196 | 1036 | 771 | 389 | 1.31 |
| paid_in_capital_increase | 3995 | 1850 | 1539 | 606 | 1.16 |
| lawsuit | 879 | 388 | 347 | 144 | 1.02 |
| disclosure_violation | 269 | 82 | 113 | 74 | 0.26 |
| bond_with_warrant | 190 | 68 | 109 | 13 | 0.07 |
| bonus_issue | 200 | 88 | 105 | 7 | -0.38 |
| supply_contract | 2754 | 917 | 1383 | 454 | -0.68 |
| investment_decision | 838 | 347 | 360 | 131 | -0.94 |
| merger | 1302 | 525 | 593 | 184 | -1.17 |
| earnings_guidance | 113 | 28 | 74 | 11 | -1.29 |

## Positive Candidates

### 1. LIG디펜스앤에어로스페이스 (079550)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **145.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-0.30**
- Adjusted recommendation score: **141.02**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 9, success rate: 55.56%, avg next close: -3.12%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.62%
- Next close return data: -2.12%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 0.30 points. Stock pattern label is relatively_positive_history.
- Related news examples: [공시]LIG D&A, 2337억원 규모 다목적실용위성 탑재체 개발 수주 | LIGD&A, 2337억 규모 아리랑위성 8호 탑재체 개발사업 수주 | 軍 '로봇개' 수주 3파전…한화 빠져도 라이온로보틱스 참전

### 2. 빅텍 (065450)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **119.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.39**
- Adjusted recommendation score: **120.71**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 28, success rate: 71.43%, avg next close: 0.05%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.18%
- Next close return data: -1.94%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Negative keyword count is 2. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.39 points. Stock pattern label is relatively_positive_history.
- Related news examples: 빅텍, 검독수리-B 전자전 장비 110억 수주…3차 연속 공급 | 기업 공시 [12월 16일] | 빅텍, 방사청과 111억 규모 자전장비 공급계약 체결

### 3. 빅텍 (065450)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **119.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.39**
- Adjusted recommendation score: **120.71**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 28, success rate: 71.43%, avg next close: 0.05%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.18%
- Next close return data: -1.94%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Negative keyword count is 2. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.39 points. Stock pattern label is relatively_positive_history.
- Related news examples: 빅텍, 검독수리-B 전자전 장비 110억 수주…3차 연속 공급 | 기업 공시 [12월 16일] | 빅텍, 방사청과 111억 규모 자전장비 공급계약 체결

## Volatile Watchlist

No candidates in this section.

## General Watchlist

No candidates in this section.

## Risk / Avoid Review List

### 1. 한신공영 (004960)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **127.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.12**
- Adjusted recommendation score: **118.20**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 35, success rate: 34.29%, avg next close: -0.94%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: -1.64%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 1. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.12 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 조 단위 수주전 빈틈...중견 건설사, 서울·수도권 정비시장 틈새 공략... | 성남 원도심, 8호선 따라 1만6500가구 입주…금광동서 후속 개발 잇따라 | 건설주, 대형 건설사 상승 기류…IPARK현대산업개발 2.82%↑·금호건설 ...

### 2. 한신공영 (004960)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **127.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.12**
- Adjusted recommendation score: **118.20**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 35, success rate: 34.29%, avg next close: -0.94%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: -1.64%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 1. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.12 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 조 단위 수주전 빈틈...중견 건설사, 서울·수도권 정비시장 틈새 공략... | 성남 원도심, 8호선 따라 1만6500가구 입주…금광동서 후속 개발 잇따라 | 건설주, 대형 건설사 상승 기류…IPARK현대산업개발 2.82%↑·금호건설 ...

### 3. 한신공영 (004960)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **127.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.12**
- Adjusted recommendation score: **118.20**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 35, success rate: 34.29%, avg next close: -0.94%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: -1.64%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 1. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.12 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 조 단위 수주전 빈틈...중견 건설사, 서울·수도권 정비시장 틈새 공략... | 성남 원도심, 8호선 따라 1만6500가구 입주…금광동서 후속 개발 잇따라 | 건설주, 대형 건설사 상승 기류…IPARK현대산업개발 2.82%↑·금호건설 ...

### 4. 한신공영 (004960)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **127.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.12**
- Adjusted recommendation score: **118.20**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 35, success rate: 34.29%, avg next close: -0.94%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: -1.64%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 1. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.12 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 조 단위 수주전 빈틈...중견 건설사, 서울·수도권 정비시장 틈새 공략... | 성남 원도심, 8호선 따라 1만6500가구 입주…금광동서 후속 개발 잇따라 | 건설주, 대형 건설사 상승 기류…IPARK현대산업개발 2.82%↑·금호건설 ...

### 5. 한신공영 (004960)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **127.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.12**
- Adjusted recommendation score: **118.20**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 35, success rate: 34.29%, avg next close: -0.94%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: -1.64%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 1. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.12 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 조 단위 수주전 빈틈...중견 건설사, 서울·수도권 정비시장 틈새 공략... | 성남 원도심, 8호선 따라 1만6500가구 입주…금광동서 후속 개발 잇따라 | 건설주, 대형 건설사 상승 기류…IPARK현대산업개발 2.82%↑·금호건설 ...

### 6. 한신공영 (004960)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **127.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.12**
- Adjusted recommendation score: **118.20**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 35, success rate: 34.29%, avg next close: -0.94%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: -1.64%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 1. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.12 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 조 단위 수주전 빈틈...중견 건설사, 서울·수도권 정비시장 틈새 공략... | 성남 원도심, 8호선 따라 1만6500가구 입주…금광동서 후속 개발 잇따라 | 건설주, 대형 건설사 상승 기류…IPARK현대산업개발 2.82%↑·금호건설 ...

### 7. 한신공영 (004960)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **127.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.12**
- Adjusted recommendation score: **118.20**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 35, success rate: 34.29%, avg next close: -0.94%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: -1.64%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 1. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.12 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 조 단위 수주전 빈틈...중견 건설사, 서울·수도권 정비시장 틈새 공략... | 성남 원도심, 8호선 따라 1만6500가구 입주…금광동서 후속 개발 잇따라 | 건설주, 대형 건설사 상승 기류…IPARK현대산업개발 2.82%↑·금호건설 ...

### 8. 한신공영 (004960)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **127.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.12**
- Adjusted recommendation score: **118.20**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 35, success rate: 34.29%, avg next close: -0.94%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: -1.64%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 1. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.12 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 조 단위 수주전 빈틈...중견 건설사, 서울·수도권 정비시장 틈새 공략... | 성남 원도심, 8호선 따라 1만6500가구 입주…금광동서 후속 개발 잇따라 | 건설주, 대형 건설사 상승 기류…IPARK현대산업개발 2.82%↑·금호건설 ...

### 9. 한신공영 (004960)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **127.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.12**
- Adjusted recommendation score: **118.20**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 35, success rate: 34.29%, avg next close: -0.94%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: -1.64%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 1. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.12 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 조 단위 수주전 빈틈...중견 건설사, 서울·수도권 정비시장 틈새 공략... | 성남 원도심, 8호선 따라 1만6500가구 입주…금광동서 후속 개발 잇따라 | 건설주, 대형 건설사 상승 기류…IPARK현대산업개발 2.82%↑·금호건설 ...

### 10. 한신공영 (004960)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **127.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.12**
- Adjusted recommendation score: **118.20**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 35, success rate: 34.29%, avg next close: -0.94%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: -1.64%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 1. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.12 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 조 단위 수주전 빈틈...중견 건설사, 서울·수도권 정비시장 틈새 공략... | 성남 원도심, 8호선 따라 1만6500가구 입주…금광동서 후속 개발 잇따라 | 건설주, 대형 건설사 상승 기류…IPARK현대산업개발 2.82%↑·금호건설 ...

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
