# Daily Stock Candidate Report - 2026-11-30

Generated at: 2026-11-30 05:06:38

ML dataset: `data/processed/ml_dataset_20261130.csv`

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Method

Candidates are ranked using a rule-based score that combines event score, news sentiment, news attention, prediction direction, simple risk filters, historical confidence adjustments, event-type performance adjustments, and stock-specific historical pattern adjustments.

## Stock-Specific Pattern Adjustment

The recommender now applies a stock-specific historical adjustment. Stocks with relatively positive historical reactions can receive a small positive adjustment, while stocks with weak historical reactions can receive a conservative penalty.

| Stock | Company | Total | Evaluated | Success Rate | Avg Next Close | Pattern Label | Stock Adj |
|---|---|---:|---:|---:|---:|---|---:|
| 950260 | 인제니아테라퓨틱스 | 9 | 9 | 100.00% | 3.04% | relatively_positive_history | 9.00 |
| 122830 | 원포유 | 9 | 9 | 100.00% | 6.26% | relatively_positive_history | 9.00 |
| 052460 | 아이크래프트 | 12 | 12 | 100.00% | 3.50% | relatively_positive_history | 9.00 |
| 475460 | 미트박스 | 13 | 13 | 100.00% | 5.44% | relatively_positive_history | 9.00 |
| 010170 | 대한광통신 | 46 | 46 | 100.00% | 3.06% | relatively_positive_history | 9.00 |
| 012030 | DB | 3 | 3 | 100.00% | 7.97% | relatively_positive_history | 9.00 |
| 424870 | 이뮨온시아 | 10 | 10 | 100.00% | 16.52% | relatively_positive_history | 9.00 |
| 200130 | 콜마비앤에이치 | 15 | 15 | 100.00% | 3.14% | relatively_positive_history | 9.00 |
| 365330 | 에스와이스틸텍 | 3 | 3 | 100.00% | 4.62% | relatively_positive_history | 9.00 |
| 037350 | 성도이엔지 | 3 | 3 | 100.00% | 3.87% | relatively_positive_history | 9.00 |
| 036830 | 솔브레인홀딩스 | 5 | 5 | 100.00% | 4.60% | relatively_positive_history | 9.00 |
| 006280 | 녹십자 | 13 | 13 | 100.00% | 4.07% | relatively_positive_history | 9.00 |

## Event-Type Success Rate Adjustment

The recommender also applies event-type performance adjustments based on historical success rates and average next-day returns.

| Event Type | Total | Evaluated | Success Rate | Avg Next Close | Total Adj |
|---|---:|---:|---:|---:|---:|
| merger | 1017 | 921 | 51.57% | 4.74% | 4.00 |
| convertible_bond | 1796 | 1463 | 57.48% | 0.40% | 3.00 |
| paid_in_capital_increase | 3262 | 2741 | 55.20% | -0.14% | 3.00 |
| bonus_issue | 132 | 129 | 52.71% | 0.58% | 0.00 |
| investment_decision | 680 | 565 | 50.44% | 0.21% | 0.00 |
| lawsuit | 727 | 606 | 50.99% | -0.15% | 0.00 |
| disclosure_violation | 234 | 164 | 42.68% | -0.79% | -3.00 |
| bond_with_warrant | 172 | 160 | 39.38% | 0.14% | -3.00 |
| spin_off | 159 | 123 | 39.02% | 0.81% | -3.00 |
| major_shareholder_change | 3570 | 2936 | 40.05% | -0.64% | -3.00 |
| supply_contract | 2137 | 1811 | 38.16% | -0.53% | -3.00 |
| earnings_guidance | 100 | 96 | 29.17% | -1.54% | -8.00 |

## Error-Note Learning Adjustment

The recommender also reads past error notes and applies event-type level confidence adjustments from `confidence_adjustment` values.

| Event Type | Notes | Success | Failure | Pending | Adjustment |
|---|---:|---:|---:|---:|---:|
| convertible_bond | 1796 | 841 | 622 | 333 | 1.30 |
| paid_in_capital_increase | 3262 | 1513 | 1228 | 521 | 1.19 |
| lawsuit | 727 | 309 | 297 | 121 | 0.90 |
| disclosure_violation | 234 | 70 | 94 | 70 | 0.29 |
| bond_with_warrant | 172 | 63 | 97 | 12 | 0.14 |
| bonus_issue | 132 | 68 | 61 | 3 | 0.04 |
| merger | 1017 | 475 | 446 | 96 | -0.73 |
| investment_decision | 680 | 285 | 280 | 115 | -0.79 |
| supply_contract | 2137 | 691 | 1120 | 326 | -0.82 |
| earnings_guidance | 100 | 28 | 68 | 4 | -1.28 |

## Positive Candidates

### 1. 한신공영 (004960)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.82**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.78**
- Adjusted recommendation score: **138.96**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 13, success rate: 61.54%, avg next close: -0.66%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: 0.51%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.82 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.78 points. Stock pattern label is relatively_positive_history.
- Related news examples: 한신공영, 시흥1동1·2구역 모아타운 계약 체결 | 한신공영, 1571억 규모 공사 수주 | 한신공영, 매출 13.7% 규모 수성구30-11구역 재개발 공사 수주

### 2. 한신공영 (004960)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.82**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.78**
- Adjusted recommendation score: **138.96**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 13, success rate: 61.54%, avg next close: -0.66%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: 0.51%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.82 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.78 points. Stock pattern label is relatively_positive_history.
- Related news examples: 한신공영, 시흥1동1·2구역 모아타운 계약 체결 | 한신공영, 1571억 규모 공사 수주 | 한신공영, 매출 13.7% 규모 수성구30-11구역 재개발 공사 수주

### 3. 한신공영 (004960)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.82**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.78**
- Adjusted recommendation score: **138.96**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 13, success rate: 61.54%, avg next close: -0.66%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: 0.51%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.82 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.78 points. Stock pattern label is relatively_positive_history.
- Related news examples: 한신공영, 시흥1동1·2구역 모아타운 계약 체결 | 한신공영, 1571억 규모 공사 수주 | 한신공영, 매출 13.7% 규모 수성구30-11구역 재개발 공사 수주

### 4. 한신공영 (004960)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.82**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.78**
- Adjusted recommendation score: **138.96**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 13, success rate: 61.54%, avg next close: -0.66%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: 0.51%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.82 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.78 points. Stock pattern label is relatively_positive_history.
- Related news examples: 한신공영, 시흥1동1·2구역 모아타운 계약 체결 | 한신공영, 1571억 규모 공사 수주 | 한신공영, 매출 13.7% 규모 수성구30-11구역 재개발 공사 수주

### 5. 한신공영 (004960)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.82**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.78**
- Adjusted recommendation score: **138.96**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 13, success rate: 61.54%, avg next close: -0.66%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: 0.51%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.82 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.78 points. Stock pattern label is relatively_positive_history.
- Related news examples: 한신공영, 시흥1동1·2구역 모아타운 계약 체결 | 한신공영, 1571억 규모 공사 수주 | 한신공영, 매출 13.7% 규모 수성구30-11구역 재개발 공사 수주

### 6. 한신공영 (004960)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.82**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.78**
- Adjusted recommendation score: **138.96**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 13, success rate: 61.54%, avg next close: -0.66%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: 0.51%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.82 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.78 points. Stock pattern label is relatively_positive_history.
- Related news examples: 한신공영, 시흥1동1·2구역 모아타운 계약 체결 | 한신공영, 1571억 규모 공사 수주 | 한신공영, 매출 13.7% 규모 수성구30-11구역 재개발 공사 수주

### 7. 한신공영 (004960)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.82**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.78**
- Adjusted recommendation score: **138.96**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 13, success rate: 61.54%, avg next close: -0.66%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: 0.51%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.82 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.78 points. Stock pattern label is relatively_positive_history.
- Related news examples: 한신공영, 시흥1동1·2구역 모아타운 계약 체결 | 한신공영, 1571억 규모 공사 수주 | 한신공영, 매출 13.7% 규모 수성구30-11구역 재개발 공사 수주

### 8. 한신공영 (004960)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.82**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.78**
- Adjusted recommendation score: **138.96**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 13, success rate: 61.54%, avg next close: -0.66%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: 0.51%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.82 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.78 points. Stock pattern label is relatively_positive_history.
- Related news examples: 한신공영, 시흥1동1·2구역 모아타운 계약 체결 | 한신공영, 1571억 규모 공사 수주 | 한신공영, 매출 13.7% 규모 수성구30-11구역 재개발 공사 수주

### 9. 한신공영 (004960)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.82**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.78**
- Adjusted recommendation score: **138.96**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 13, success rate: 61.54%, avg next close: -0.66%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: 0.51%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.82 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.78 points. Stock pattern label is relatively_positive_history.
- Related news examples: 한신공영, 시흥1동1·2구역 모아타운 계약 체결 | 한신공영, 1571억 규모 공사 수주 | 한신공영, 매출 13.7% 규모 수성구30-11구역 재개발 공사 수주

## Volatile Watchlist

No candidates in this section.

## General Watchlist

No candidates in this section.

## Risk / Avoid Review List

### 1. 프로티나 (468530)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **142.00**
- Error-note adjustment score: **-0.82**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.50**
- Adjusted recommendation score: **138.68**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 28, success rate: 42.86%, avg next close: 7.44%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 2.59%
- Next close return data: 1.01%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Negative keyword count is 1. Historical error notes subtracted 0.82 points. Event-type performance subtracted 3.00 points. Stock-specific history added 0.50 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 프로티나, AI 항체 검증 확대…대신증권 "2027년 본격 성장" | 프로티나, AI 항체 검증 사업 확대 추진 | [삼성그룹 인사] ⑦삼성바이오에피스, AX/PI팀서 '임원 승진' 눈길

### 2. 프로티나 (468530)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **142.00**
- Error-note adjustment score: **-0.82**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.50**
- Adjusted recommendation score: **138.68**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 28, success rate: 42.86%, avg next close: 7.44%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 2.59%
- Next close return data: 1.01%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Negative keyword count is 1. Historical error notes subtracted 0.82 points. Event-type performance subtracted 3.00 points. Stock-specific history added 0.50 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 프로티나, AI 항체 검증 확대…대신증권 "2027년 본격 성장" | 프로티나, AI 항체 검증 사업 확대 추진 | [삼성그룹 인사] ⑦삼성바이오에피스, AX/PI팀서 '임원 승진' 눈길

### 3. 프로티나 (468530)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **142.00**
- Error-note adjustment score: **-0.82**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.50**
- Adjusted recommendation score: **138.68**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 28, success rate: 42.86%, avg next close: 7.44%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 2.59%
- Next close return data: 1.01%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Negative keyword count is 1. Historical error notes subtracted 0.82 points. Event-type performance subtracted 3.00 points. Stock-specific history added 0.50 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 프로티나, AI 항체 검증 확대…대신증권 "2027년 본격 성장" | 프로티나, AI 항체 검증 사업 확대 추진 | [삼성그룹 인사] ⑦삼성바이오에피스, AX/PI팀서 '임원 승진' 눈길

### 4. 프로티나 (468530)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **142.00**
- Error-note adjustment score: **-0.82**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.50**
- Adjusted recommendation score: **138.68**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 28, success rate: 42.86%, avg next close: 7.44%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 2.59%
- Next close return data: 1.01%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Negative keyword count is 1. Historical error notes subtracted 0.82 points. Event-type performance subtracted 3.00 points. Stock-specific history added 0.50 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 프로티나, AI 항체 검증 확대…대신증권 "2027년 본격 성장" | 프로티나, AI 항체 검증 사업 확대 추진 | [삼성그룹 인사] ⑦삼성바이오에피스, AX/PI팀서 '임원 승진' 눈길

### 5. 프로티나 (468530)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **142.00**
- Error-note adjustment score: **-0.82**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.50**
- Adjusted recommendation score: **138.68**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 28, success rate: 42.86%, avg next close: 7.44%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 2.59%
- Next close return data: 1.01%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Negative keyword count is 1. Historical error notes subtracted 0.82 points. Event-type performance subtracted 3.00 points. Stock-specific history added 0.50 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 프로티나, AI 항체 검증 확대…대신증권 "2027년 본격 성장" | 프로티나, AI 항체 검증 사업 확대 추진 | [삼성그룹 인사] ⑦삼성바이오에피스, AX/PI팀서 '임원 승진' 눈길

### 6. 프로티나 (468530)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **142.00**
- Error-note adjustment score: **-0.82**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.50**
- Adjusted recommendation score: **138.68**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 28, success rate: 42.86%, avg next close: 7.44%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 2.59%
- Next close return data: 1.01%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Negative keyword count is 1. Historical error notes subtracted 0.82 points. Event-type performance subtracted 3.00 points. Stock-specific history added 0.50 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 프로티나, AI 항체 검증 확대…대신증권 "2027년 본격 성장" | 프로티나, AI 항체 검증 사업 확대 추진 | [삼성그룹 인사] ⑦삼성바이오에피스, AX/PI팀서 '임원 승진' 눈길

### 7. 프로티나 (468530)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **142.00**
- Error-note adjustment score: **-0.82**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.50**
- Adjusted recommendation score: **138.68**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 28, success rate: 42.86%, avg next close: 7.44%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 2.59%
- Next close return data: 1.01%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Negative keyword count is 1. Historical error notes subtracted 0.82 points. Event-type performance subtracted 3.00 points. Stock-specific history added 0.50 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 프로티나, AI 항체 검증 확대…대신증권 "2027년 본격 성장" | 프로티나, AI 항체 검증 사업 확대 추진 | [삼성그룹 인사] ⑦삼성바이오에피스, AX/PI팀서 '임원 승진' 눈길

### 8. 프로티나 (468530)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **142.00**
- Error-note adjustment score: **-0.82**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.50**
- Adjusted recommendation score: **138.68**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 28, success rate: 42.86%, avg next close: 7.44%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 2.59%
- Next close return data: 1.01%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Negative keyword count is 1. Historical error notes subtracted 0.82 points. Event-type performance subtracted 3.00 points. Stock-specific history added 0.50 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 프로티나, AI 항체 검증 확대…대신증권 "2027년 본격 성장" | 프로티나, AI 항체 검증 사업 확대 추진 | [삼성그룹 인사] ⑦삼성바이오에피스, AX/PI팀서 '임원 승진' 눈길

### 9. 프로티나 (468530)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **142.00**
- Error-note adjustment score: **-0.82**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.50**
- Adjusted recommendation score: **138.68**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 28, success rate: 42.86%, avg next close: 7.44%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 2.59%
- Next close return data: 1.01%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Negative keyword count is 1. Historical error notes subtracted 0.82 points. Event-type performance subtracted 3.00 points. Stock-specific history added 0.50 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 프로티나, AI 항체 검증 확대…대신증권 "2027년 본격 성장" | 프로티나, AI 항체 검증 사업 확대 추진 | [삼성그룹 인사] ⑦삼성바이오에피스, AX/PI팀서 '임원 승진' 눈길

### 10. 프로티나 (468530)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **142.00**
- Error-note adjustment score: **-0.82**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.50**
- Adjusted recommendation score: **138.68**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 28, success rate: 42.86%, avg next close: 7.44%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 2.59%
- Next close return data: 1.01%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Negative keyword count is 1. Historical error notes subtracted 0.82 points. Event-type performance subtracted 3.00 points. Stock-specific history added 0.50 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 프로티나, AI 항체 검증 확대…대신증권 "2027년 본격 성장" | 프로티나, AI 항체 검증 사업 확대 추진 | [삼성그룹 인사] ⑦삼성바이오에피스, AX/PI팀서 '임원 승진' 눈길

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
