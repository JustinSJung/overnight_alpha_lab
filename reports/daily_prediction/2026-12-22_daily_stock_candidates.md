# Daily Stock Candidate Report - 2026-12-22

Generated at: 2026-12-22 06:05:34

ML dataset: `data/processed/ml_dataset_20261222.csv`

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Method

Candidates are ranked using a rule-based score that combines event score, news sentiment, news attention, prediction direction, simple risk filters, historical confidence adjustments, event-type performance adjustments, and stock-specific historical pattern adjustments.

## Stock-Specific Pattern Adjustment

The recommender now applies a stock-specific historical adjustment. Stocks with relatively positive historical reactions can receive a small positive adjustment, while stocks with weak historical reactions can receive a conservative penalty.

| Stock | Company | Total | Evaluated | Success Rate | Avg Next Close | Pattern Label | Stock Adj |
|---|---|---:|---:|---:|---:|---|---:|
| 475460 | 미트박스 | 13 | 13 | 100.00% | 5.44% | relatively_positive_history | 9.00 |
| 200130 | 콜마비앤에이치 | 15 | 15 | 100.00% | 3.14% | relatively_positive_history | 9.00 |
| 052460 | 아이크래프트 | 12 | 12 | 100.00% | 3.50% | relatively_positive_history | 9.00 |
| 122830 | 원포유 | 9 | 9 | 100.00% | 6.26% | relatively_positive_history | 9.00 |
| 012030 | DB | 3 | 3 | 100.00% | 7.97% | relatively_positive_history | 9.00 |
| 010170 | 대한광통신 | 46 | 46 | 100.00% | 3.06% | relatively_positive_history | 9.00 |
| 950260 | 인제니아테라퓨틱스 | 9 | 9 | 100.00% | 3.04% | relatively_positive_history | 9.00 |
| 365330 | 에스와이스틸텍 | 3 | 3 | 100.00% | 4.62% | relatively_positive_history | 9.00 |
| 424870 | 이뮨온시아 | 10 | 10 | 100.00% | 16.52% | relatively_positive_history | 9.00 |
| 290740 | 액트로 | 13 | 13 | 100.00% | 3.13% | relatively_positive_history | 9.00 |
| 037350 | 성도이엔지 | 3 | 3 | 100.00% | 3.87% | relatively_positive_history | 9.00 |
| 006280 | 녹십자 | 14 | 14 | 92.86% | 3.72% | relatively_positive_history | 8.88 |

## Event-Type Success Rate Adjustment

The recommender also applies event-type performance adjustments based on historical success rates and average next-day returns.

| Event Type | Total | Evaluated | Success Rate | Avg Next Close | Total Adj |
|---|---:|---:|---:|---:|---:|
| convertible_bond | 2299 | 1910 | 58.90% | 0.10% | 3.00 |
| merger | 1359 | 1174 | 44.89% | 3.61% | 1.00 |
| bonus_issue | 200 | 193 | 45.60% | 0.33% | 0.00 |
| bond_with_warrant | 214 | 201 | 45.77% | -0.55% | 0.00 |
| paid_in_capital_increase | 4148 | 3542 | 54.46% | -0.17% | 0.00 |
| investment_decision | 887 | 756 | 47.75% | 0.01% | 0.00 |
| lawsuit | 894 | 750 | 52.67% | -0.21% | 0.00 |
| disclosure_violation | 276 | 202 | 41.58% | -0.74% | -3.00 |
| spin_off | 207 | 171 | 37.43% | 0.83% | -3.00 |
| major_shareholder_change | 4645 | 3905 | 43.15% | -0.52% | -3.00 |
| supply_contract | 2981 | 2527 | 39.61% | -0.46% | -3.00 |
| earnings_guidance | 114 | 103 | 27.18% | -1.51% | -8.00 |

## Error-Note Learning Adjustment

The recommender also reads past error notes and applies event-type level confidence adjustments from `confidence_adjustment` values.

| Event Type | Notes | Success | Failure | Pending | Adjustment |
|---|---:|---:|---:|---:|---:|
| convertible_bond | 2299 | 1125 | 785 | 389 | 1.42 |
| paid_in_capital_increase | 4148 | 1929 | 1613 | 606 | 1.16 |
| lawsuit | 894 | 395 | 355 | 144 | 1.02 |
| bond_with_warrant | 214 | 92 | 109 | 13 | 0.62 |
| disclosure_violation | 276 | 84 | 118 | 74 | 0.24 |
| bonus_issue | 200 | 88 | 105 | 7 | -0.38 |
| supply_contract | 2981 | 1001 | 1526 | 454 | -0.68 |
| investment_decision | 887 | 361 | 395 | 131 | -1.08 |
| earnings_guidance | 114 | 28 | 75 | 11 | -1.31 |
| merger | 1359 | 527 | 647 | 185 | -1.39 |

## Positive Candidates

### 1. 오가닉티코스메틱 (900300)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **152.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.25**
- Adjusted recommendation score: **150.57**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 6, success rate: 66.67%, avg next close: -6.44%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: 0.31%
- Next close return data: -2.88%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 13. Negative keyword count is 1. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.25 points. Stock pattern label is relatively_positive_history.
- Related news examples: 오가닉티코스메틱, 인도네시아서 70억 규모 신발 추가 수주…생활용품... | 오가닉티코스메틱, 인니 신발 공급계약 확대 | 오가닉티코스메틱, 70억 규모 신발 추가 공급계약

### 2. 오가닉티코스메틱 (900300)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **152.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.25**
- Adjusted recommendation score: **150.57**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 6, success rate: 66.67%, avg next close: -6.44%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: 0.31%
- Next close return data: -2.88%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 13. Negative keyword count is 1. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.25 points. Stock pattern label is relatively_positive_history.
- Related news examples: 오가닉티코스메틱, 인도네시아서 70억 규모 신발 추가 수주…생활용품... | 오가닉티코스메틱, 인니 신발 공급계약 확대 | 오가닉티코스메틱, 70억 규모 신발 추가 공급계약

### 3. 오가닉티코스메틱 (900300)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **152.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.25**
- Adjusted recommendation score: **150.57**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 6, success rate: 66.67%, avg next close: -6.44%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: 0.31%
- Next close return data: -2.88%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 13. Negative keyword count is 1. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.25 points. Stock pattern label is relatively_positive_history.
- Related news examples: 오가닉티코스메틱, 인도네시아서 70억 규모 신발 추가 수주…생활용품... | 오가닉티코스메틱, 인니 신발 공급계약 확대 | 오가닉티코스메틱, 70억 규모 신발 추가 공급계약

### 4. 오가닉티코스메틱 (900300)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **152.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.25**
- Adjusted recommendation score: **150.57**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 6, success rate: 66.67%, avg next close: -6.44%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: 0.31%
- Next close return data: -2.88%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 13. Negative keyword count is 1. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.25 points. Stock pattern label is relatively_positive_history.
- Related news examples: 오가닉티코스메틱, 인도네시아서 70억 규모 신발 추가 수주…생활용품... | 오가닉티코스메틱, 인니 신발 공급계약 확대 | 오가닉티코스메틱, 70억 규모 신발 추가 공급계약

### 5. 계룡건설산업 (013580)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **4.10**
- Adjusted recommendation score: **140.42**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 40, success rate: 57.50%, avg next close: 1.39%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: 0.19%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history added 4.10 points. Stock pattern label is relatively_positive_history.
- Related news examples: 자연과환경, HBS 공법 대형 현장 적용…건축 PC 시장 공략 | 자연과환경, 특허 PC슬래브 ‘HBS 공법’ 대형 현장 적용 | 이승찬 '선별 수주' 통했다…계룡건설, 10대 건설사 정조준

### 6. 계룡건설산업 (013580)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **4.10**
- Adjusted recommendation score: **140.42**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 40, success rate: 57.50%, avg next close: 1.39%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: 0.19%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history added 4.10 points. Stock pattern label is relatively_positive_history.
- Related news examples: 자연과환경, HBS 공법 대형 현장 적용…건축 PC 시장 공략 | 자연과환경, 특허 PC슬래브 ‘HBS 공법’ 대형 현장 적용 | 이승찬 '선별 수주' 통했다…계룡건설, 10대 건설사 정조준

### 7. 계룡건설산업 (013580)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **4.10**
- Adjusted recommendation score: **140.42**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 40, success rate: 57.50%, avg next close: 1.39%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: 0.19%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history added 4.10 points. Stock pattern label is relatively_positive_history.
- Related news examples: 자연과환경, HBS 공법 대형 현장 적용…건축 PC 시장 공략 | 자연과환경, 특허 PC슬래브 ‘HBS 공법’ 대형 현장 적용 | 이승찬 '선별 수주' 통했다…계룡건설, 10대 건설사 정조준

### 8. 계룡건설산업 (013580)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **4.10**
- Adjusted recommendation score: **140.42**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 40, success rate: 57.50%, avg next close: 1.39%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: 0.19%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history added 4.10 points. Stock pattern label is relatively_positive_history.
- Related news examples: 자연과환경, HBS 공법 대형 현장 적용…건축 PC 시장 공략 | 자연과환경, 특허 PC슬래브 ‘HBS 공법’ 대형 현장 적용 | 이승찬 '선별 수주' 통했다…계룡건설, 10대 건설사 정조준

### 9. 다스코 (058730)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.56**
- Adjusted recommendation score: **138.88**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 20, success rate: 60.00%, avg next close: -0.81%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.34%
- Next close return data: 0.00%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.56 points. Stock pattern label is relatively_positive_history.
- Related news examples: 두산퓨얼셀, 다스코·자회사와 600억 규모 연료전지 공급·유지보수 계약 | 두산퓨얼셀 부산 명지 연료전지 발전사업 609억 수주, 유지보수 20년 포... | 두산퓨얼셀, 다스코에 310억 규모 연료전지 시스템 공급

## Volatile Watchlist

No candidates in this section.

## General Watchlist

No candidates in this section.

## Risk / Avoid Review List

### 1. 퀄리타스반도체 (432720)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-6.97**
- Adjusted recommendation score: **129.35**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 16, success rate: 18.75%, avg next close: -2.87%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.42%
- Next close return data: -4.65%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 6.97 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 12월 21일 주식시장 주요공시 | [N2 모닝 경제 브리핑-12월 22일] 美 증시, 3대 지수 나흘째 상승…나스... | [공시]퀄리타스반도체·에이디테크놀로지, 6억6374만원 규모 IP 계약

### 2. 퀄리타스반도체 (432720)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-6.97**
- Adjusted recommendation score: **129.35**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 16, success rate: 18.75%, avg next close: -2.87%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.42%
- Next close return data: -4.65%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 6.97 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 12월 21일 주식시장 주요공시 | [N2 모닝 경제 브리핑-12월 22일] 美 증시, 3대 지수 나흘째 상승…나스... | [공시]퀄리타스반도체·에이디테크놀로지, 6억6374만원 규모 IP 계약

### 3. 퀄리타스반도체 (432720)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-6.97**
- Adjusted recommendation score: **129.35**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 16, success rate: 18.75%, avg next close: -2.87%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.42%
- Next close return data: -4.65%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 6.97 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 12월 21일 주식시장 주요공시 | [N2 모닝 경제 브리핑-12월 22일] 美 증시, 3대 지수 나흘째 상승…나스... | [공시]퀄리타스반도체·에이디테크놀로지, 6억6374만원 규모 IP 계약

### 4. 퀄리타스반도체 (432720)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-6.97**
- Adjusted recommendation score: **129.35**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 16, success rate: 18.75%, avg next close: -2.87%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.42%
- Next close return data: -4.65%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 6.97 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 12월 21일 주식시장 주요공시 | [N2 모닝 경제 브리핑-12월 22일] 美 증시, 3대 지수 나흘째 상승…나스... | [공시]퀄리타스반도체·에이디테크놀로지, 6억6374만원 규모 IP 계약

### 5. 퀄리타스반도체 (432720)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-6.97**
- Adjusted recommendation score: **129.35**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 16, success rate: 18.75%, avg next close: -2.87%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.42%
- Next close return data: -4.65%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 6.97 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 12월 21일 주식시장 주요공시 | [N2 모닝 경제 브리핑-12월 22일] 美 증시, 3대 지수 나흘째 상승…나스... | [공시]퀄리타스반도체·에이디테크놀로지, 6억6374만원 규모 IP 계약

### 6. 퀄리타스반도체 (432720)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-6.97**
- Adjusted recommendation score: **129.35**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 16, success rate: 18.75%, avg next close: -2.87%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.42%
- Next close return data: -4.65%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 6.97 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 12월 21일 주식시장 주요공시 | [N2 모닝 경제 브리핑-12월 22일] 美 증시, 3대 지수 나흘째 상승…나스... | [공시]퀄리타스반도체·에이디테크놀로지, 6억6374만원 규모 IP 계약

### 7. 퀄리타스반도체 (432720)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-6.97**
- Adjusted recommendation score: **129.35**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 16, success rate: 18.75%, avg next close: -2.87%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.42%
- Next close return data: -4.65%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 6.97 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 12월 21일 주식시장 주요공시 | [N2 모닝 경제 브리핑-12월 22일] 美 증시, 3대 지수 나흘째 상승…나스... | [공시]퀄리타스반도체·에이디테크놀로지, 6억6374만원 규모 IP 계약

### 8. 퀄리타스반도체 (432720)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-6.97**
- Adjusted recommendation score: **129.35**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 16, success rate: 18.75%, avg next close: -2.87%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.42%
- Next close return data: -4.65%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 6.97 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 12월 21일 주식시장 주요공시 | [N2 모닝 경제 브리핑-12월 22일] 美 증시, 3대 지수 나흘째 상승…나스... | [공시]퀄리타스반도체·에이디테크놀로지, 6억6374만원 규모 IP 계약

### 9. 퀄리타스반도체 (432720)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-6.97**
- Adjusted recommendation score: **129.35**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 16, success rate: 18.75%, avg next close: -2.87%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.42%
- Next close return data: -4.65%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 6.97 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 12월 21일 주식시장 주요공시 | [N2 모닝 경제 브리핑-12월 22일] 美 증시, 3대 지수 나흘째 상승…나스... | [공시]퀄리타스반도체·에이디테크놀로지, 6억6374만원 규모 IP 계약

### 10. 퀄리타스반도체 (432720)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.68**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-6.97**
- Adjusted recommendation score: **129.35**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 16, success rate: 18.75%, avg next close: -2.87%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.42%
- Next close return data: -4.65%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.68 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 6.97 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 12월 21일 주식시장 주요공시 | [N2 모닝 경제 브리핑-12월 22일] 美 증시, 3대 지수 나흘째 상승…나스... | [공시]퀄리타스반도체·에이디테크놀로지, 6억6374만원 규모 IP 계약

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
