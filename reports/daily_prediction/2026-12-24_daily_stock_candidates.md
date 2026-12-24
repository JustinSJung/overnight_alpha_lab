# Daily Stock Candidate Report - 2026-12-24

Generated at: 2026-12-24 05:14:36

ML dataset: `data/processed/ml_dataset_20261224.csv`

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
| 122830 | 원포유 | 9 | 9 | 100.00% | 6.26% | relatively_positive_history | 9.00 |
| 052460 | 아이크래프트 | 12 | 12 | 100.00% | 3.50% | relatively_positive_history | 9.00 |
| 290740 | 액트로 | 13 | 13 | 100.00% | 3.13% | relatively_positive_history | 9.00 |
| 012030 | DB | 3 | 3 | 100.00% | 7.97% | relatively_positive_history | 9.00 |
| 010170 | 대한광통신 | 46 | 46 | 100.00% | 3.06% | relatively_positive_history | 9.00 |
| 200130 | 콜마비앤에이치 | 15 | 15 | 100.00% | 3.14% | relatively_positive_history | 9.00 |
| 037350 | 성도이엔지 | 3 | 3 | 100.00% | 3.87% | relatively_positive_history | 9.00 |
| 475460 | 미트박스 | 13 | 13 | 100.00% | 5.44% | relatively_positive_history | 9.00 |
| 006280 | 녹십자 | 14 | 14 | 92.86% | 3.72% | relatively_positive_history | 8.88 |

## Event-Type Success Rate Adjustment

The recommender also applies event-type performance adjustments based on historical success rates and average next-day returns.

| Event Type | Total | Evaluated | Success Rate | Avg Next Close | Total Adj |
|---|---:|---:|---:|---:|---:|
| merger | 1371 | 1186 | 45.03% | 3.63% | 4.00 |
| convertible_bond | 2362 | 1973 | 59.20% | 0.10% | 3.00 |
| bonus_issue | 200 | 193 | 45.60% | 0.33% | 0.00 |
| bond_with_warrant | 214 | 201 | 45.77% | -0.55% | 0.00 |
| paid_in_capital_increase | 4204 | 3598 | 54.45% | -0.18% | 0.00 |
| investment_decision | 898 | 767 | 48.11% | -0.02% | 0.00 |
| lawsuit | 895 | 751 | 52.60% | -0.20% | 0.00 |
| disclosure_violation | 277 | 203 | 41.87% | -0.77% | -3.00 |
| spin_off | 210 | 173 | 37.57% | 0.77% | -3.00 |
| major_shareholder_change | 4754 | 4014 | 42.43% | -0.50% | -3.00 |
| supply_contract | 3077 | 2623 | 38.62% | -0.48% | -3.00 |
| earnings_guidance | 114 | 103 | 27.18% | -1.51% | -8.00 |

## Error-Note Learning Adjustment

The recommender also reads past error notes and applies event-type level confidence adjustments from `confidence_adjustment` values.

| Event Type | Notes | Success | Failure | Pending | Adjustment |
|---|---:|---:|---:|---:|---:|
| convertible_bond | 2362 | 1168 | 805 | 389 | 1.45 |
| paid_in_capital_increase | 4204 | 1959 | 1639 | 606 | 1.16 |
| lawsuit | 895 | 395 | 356 | 144 | 1.01 |
| bond_with_warrant | 214 | 92 | 109 | 13 | 0.62 |
| disclosure_violation | 277 | 85 | 118 | 74 | 0.26 |
| bonus_issue | 200 | 88 | 105 | 7 | -0.38 |
| supply_contract | 3077 | 1013 | 1610 | 454 | -0.75 |
| investment_decision | 898 | 369 | 398 | 131 | -1.05 |
| earnings_guidance | 114 | 28 | 75 | 11 | -1.31 |
| merger | 1371 | 534 | 652 | 185 | -1.38 |

## Positive Candidates

### 1. RF시스템즈 (474610)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **129.00**
- Error-note adjustment score: **-0.75**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **7.50**
- Adjusted recommendation score: **132.75**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 3, success rate: 100.00%, avg next close: 2.88%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 1.16%
- Next close return data: 7.33%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 9. Negative keyword count is 2. Historical error notes subtracted 0.75 points. Event-type performance subtracted 3.00 points. Stock-specific history added 7.50 points. Stock pattern label is relatively_positive_history.
- Related news examples: 코스닥 부진에…VC 투자 피난처 스팩도 '흔들' | 미국 위성통신 시장 커진다…쎄트렉아이·루미르 수혜 가능성 | 12월 23일 주식시장 주요공시

### 2. HJ중공업 (097230)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **130.00**
- Error-note adjustment score: **-0.75**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.14**
- Adjusted recommendation score: **126.39**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 95, success rate: 54.74%, avg next close: 0.17%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -0.86%
- Next close return data: -1.18%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Historical error notes subtracted 0.75 points. Event-type performance subtracted 3.00 points. Stock-specific history added 0.14 points. Stock pattern label is relatively_positive_history.
- Related news examples: ‘제6회 대한민국 건강문화 대상’ 성황리 개최… “건강문화를 사회적... | HJ중공업, 협력사 40곳과 ‘상생의 항해’…동반성장 강화 | 나는솔로 35기 출연진 고스펙 공개

### 3. HJ중공업 (097230)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **130.00**
- Error-note adjustment score: **-0.75**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.14**
- Adjusted recommendation score: **126.39**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 95, success rate: 54.74%, avg next close: 0.17%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -0.86%
- Next close return data: -1.18%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Historical error notes subtracted 0.75 points. Event-type performance subtracted 3.00 points. Stock-specific history added 0.14 points. Stock pattern label is relatively_positive_history.
- Related news examples: ‘제6회 대한민국 건강문화 대상’ 성황리 개최… “건강문화를 사회적... | HJ중공업, 협력사 40곳과 ‘상생의 항해’…동반성장 강화 | 나는솔로 35기 출연진 고스펙 공개

### 4. HJ중공업 (097230)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **130.00**
- Error-note adjustment score: **-0.75**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.14**
- Adjusted recommendation score: **126.39**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 95, success rate: 54.74%, avg next close: 0.17%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -0.86%
- Next close return data: -1.18%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Historical error notes subtracted 0.75 points. Event-type performance subtracted 3.00 points. Stock-specific history added 0.14 points. Stock pattern label is relatively_positive_history.
- Related news examples: ‘제6회 대한민국 건강문화 대상’ 성황리 개최… “건강문화를 사회적... | HJ중공업, 협력사 40곳과 ‘상생의 항해’…동반성장 강화 | 나는솔로 35기 출연진 고스펙 공개

### 5. HJ중공업 (097230)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **130.00**
- Error-note adjustment score: **-0.75**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.14**
- Adjusted recommendation score: **126.39**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 95, success rate: 54.74%, avg next close: 0.17%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -0.86%
- Next close return data: -1.18%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Historical error notes subtracted 0.75 points. Event-type performance subtracted 3.00 points. Stock-specific history added 0.14 points. Stock pattern label is relatively_positive_history.
- Related news examples: ‘제6회 대한민국 건강문화 대상’ 성황리 개최… “건강문화를 사회적... | HJ중공업, 협력사 40곳과 ‘상생의 항해’…동반성장 강화 | 나는솔로 35기 출연진 고스펙 공개

### 6. HJ중공업 (097230)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **130.00**
- Error-note adjustment score: **-0.75**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.14**
- Adjusted recommendation score: **126.39**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 95, success rate: 54.74%, avg next close: 0.17%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -0.86%
- Next close return data: -1.18%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Historical error notes subtracted 0.75 points. Event-type performance subtracted 3.00 points. Stock-specific history added 0.14 points. Stock pattern label is relatively_positive_history.
- Related news examples: ‘제6회 대한민국 건강문화 대상’ 성황리 개최… “건강문화를 사회적... | HJ중공업, 협력사 40곳과 ‘상생의 항해’…동반성장 강화 | 나는솔로 35기 출연진 고스펙 공개

### 7. HJ중공업 (097230)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **130.00**
- Error-note adjustment score: **-0.75**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.14**
- Adjusted recommendation score: **126.39**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 95, success rate: 54.74%, avg next close: 0.17%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -0.86%
- Next close return data: -1.18%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Historical error notes subtracted 0.75 points. Event-type performance subtracted 3.00 points. Stock-specific history added 0.14 points. Stock pattern label is relatively_positive_history.
- Related news examples: ‘제6회 대한민국 건강문화 대상’ 성황리 개최… “건강문화를 사회적... | HJ중공업, 협력사 40곳과 ‘상생의 항해’…동반성장 강화 | 나는솔로 35기 출연진 고스펙 공개

### 8. HJ중공업 (097230)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **130.00**
- Error-note adjustment score: **-0.75**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.14**
- Adjusted recommendation score: **126.39**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 95, success rate: 54.74%, avg next close: 0.17%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -0.86%
- Next close return data: -1.18%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Historical error notes subtracted 0.75 points. Event-type performance subtracted 3.00 points. Stock-specific history added 0.14 points. Stock pattern label is relatively_positive_history.
- Related news examples: ‘제6회 대한민국 건강문화 대상’ 성황리 개최… “건강문화를 사회적... | HJ중공업, 협력사 40곳과 ‘상생의 항해’…동반성장 강화 | 나는솔로 35기 출연진 고스펙 공개

### 9. HJ중공업 (097230)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **130.00**
- Error-note adjustment score: **-0.75**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.14**
- Adjusted recommendation score: **126.39**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 95, success rate: 54.74%, avg next close: 0.17%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -0.86%
- Next close return data: -1.18%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Historical error notes subtracted 0.75 points. Event-type performance subtracted 3.00 points. Stock-specific history added 0.14 points. Stock pattern label is relatively_positive_history.
- Related news examples: ‘제6회 대한민국 건강문화 대상’ 성황리 개최… “건강문화를 사회적... | HJ중공업, 협력사 40곳과 ‘상생의 항해’…동반성장 강화 | 나는솔로 35기 출연진 고스펙 공개

### 10. HJ중공업 (097230)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **130.00**
- Error-note adjustment score: **-0.75**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.14**
- Adjusted recommendation score: **126.39**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 95, success rate: 54.74%, avg next close: 0.17%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -0.86%
- Next close return data: -1.18%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Historical error notes subtracted 0.75 points. Event-type performance subtracted 3.00 points. Stock-specific history added 0.14 points. Stock pattern label is relatively_positive_history.
- Related news examples: ‘제6회 대한민국 건강문화 대상’ 성황리 개최… “건강문화를 사회적... | HJ중공업, 협력사 40곳과 ‘상생의 항해’…동반성장 강화 | 나는솔로 35기 출연진 고스펙 공개

## Volatile Watchlist

No candidates in this section.

## General Watchlist

No candidates in this section.

## Risk / Avoid Review List

### 1. 에코심플렉스 (038870)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **137.00**
- Error-note adjustment score: **-0.75**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.64**
- Adjusted recommendation score: **130.61**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 9, success rate: 44.44%, avg next close: -0.26%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 1.24%
- Next close return data: -1.66%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Negative keyword count is 1. Historical error notes subtracted 0.75 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.64 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 탄소중립에 수소株 다시 주목…현대차·비나텍·코오롱인더 '부르릉' | [특징주] 한텍, AI 전력 수요 확대·체코 원전 금융 지원 승인에 17%대 급... | 한텍·에코심플렉스 두 자릿수 상승…에너지株에 무슨 일?

### 2. 동원개발 (013120)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **142.00**
- Error-note adjustment score: **-0.75**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-7.44**
- Adjusted recommendation score: **130.81**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 4, success rate: 0.00%, avg next close: -1.99%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -0.23%
- Next close return data: -0.70%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Negative keyword count is 1. Historical error notes subtracted 0.75 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 7.44 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 공공기관 이전 효과…건설 기대감 | 12월 23일 주식시장 주요공시 | [코스피·코스닥, 두산에너빌리티 한화시스템 코오롱글로벌 HJ중공업 계...

### 3. 제룡전기 (033100)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.75**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-3.75**
- Adjusted recommendation score: **132.50**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 1, success rate: 0.00%, avg next close: -1.28%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.26%
- Next close return data: -1.28%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.75 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 3.75 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 12월 23일 주식시장 주요공시 | [공시]제룡전기, 美 전력회사서 614억원 규모 배전변압기 수주 | [속보] 제룡전기, 미국 PSE&G와 614억원 규모 배전 변압기 공급계약 체결...

### 4. 씨에스윈드 (112610)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **150.00**
- Error-note adjustment score: **-0.75**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.38**
- Adjusted recommendation score: **140.87**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 15, success rate: 26.67%, avg next close: -0.94%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: 0.23%
- Next close return data: -1.15%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 12. Historical error notes subtracted 0.75 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.38 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 한텍·에코심플렉스 두 자릿수 상승…에너지株에 무슨 일? | 12월 23일 주식시장 주요공시 | [전일 주요공시] 카카오엔터테인먼트ㆍ한화시스템ㆍ두산에너빌리티 등

### 5. 씨에스윈드 (112610)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **150.00**
- Error-note adjustment score: **-0.75**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.38**
- Adjusted recommendation score: **140.87**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 15, success rate: 26.67%, avg next close: -0.94%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.23%
- Next close return data: -1.15%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 12. Historical error notes subtracted 0.75 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.38 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 한텍·에코심플렉스 두 자릿수 상승…에너지株에 무슨 일? | 12월 23일 주식시장 주요공시 | [전일 주요공시] 카카오엔터테인먼트ㆍ한화시스템ㆍ두산에너빌리티 등

### 6. 씨에스윈드 (112610)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **150.00**
- Error-note adjustment score: **-0.75**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.38**
- Adjusted recommendation score: **140.87**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 15, success rate: 26.67%, avg next close: -0.94%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: 0.23%
- Next close return data: -1.15%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 12. Historical error notes subtracted 0.75 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.38 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 한텍·에코심플렉스 두 자릿수 상승…에너지株에 무슨 일? | 12월 23일 주식시장 주요공시 | [전일 주요공시] 카카오엔터테인먼트ㆍ한화시스템ㆍ두산에너빌리티 등

### 7. 씨에스윈드 (112610)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **150.00**
- Error-note adjustment score: **-0.75**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.38**
- Adjusted recommendation score: **140.87**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 15, success rate: 26.67%, avg next close: -0.94%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: 0.23%
- Next close return data: -1.15%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 12. Historical error notes subtracted 0.75 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.38 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 한텍·에코심플렉스 두 자릿수 상승…에너지株에 무슨 일? | 12월 23일 주식시장 주요공시 | [전일 주요공시] 카카오엔터테인먼트ㆍ한화시스템ㆍ두산에너빌리티 등

### 8. 씨에스윈드 (112610)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **150.00**
- Error-note adjustment score: **-0.75**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.38**
- Adjusted recommendation score: **140.87**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 15, success rate: 26.67%, avg next close: -0.94%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.23%
- Next close return data: -1.15%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 12. Historical error notes subtracted 0.75 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.38 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 한텍·에코심플렉스 두 자릿수 상승…에너지株에 무슨 일? | 12월 23일 주식시장 주요공시 | [전일 주요공시] 카카오엔터테인먼트ㆍ한화시스템ㆍ두산에너빌리티 등

### 9. 씨에스윈드 (112610)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **150.00**
- Error-note adjustment score: **-0.75**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.38**
- Adjusted recommendation score: **140.87**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 15, success rate: 26.67%, avg next close: -0.94%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.23%
- Next close return data: -1.15%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 12. Historical error notes subtracted 0.75 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.38 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 한텍·에코심플렉스 두 자릿수 상승…에너지株에 무슨 일? | 12월 23일 주식시장 주요공시 | [전일 주요공시] 카카오엔터테인먼트ㆍ한화시스템ㆍ두산에너빌리티 등

### 10. 씨에스윈드 (112610)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **150.00**
- Error-note adjustment score: **-0.75**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.38**
- Adjusted recommendation score: **140.87**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 15, success rate: 26.67%, avg next close: -0.94%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.23%
- Next close return data: -1.15%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 12. Historical error notes subtracted 0.75 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.38 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 한텍·에코심플렉스 두 자릿수 상승…에너지株에 무슨 일? | 12월 23일 주식시장 주요공시 | [전일 주요공시] 카카오엔터테인먼트ㆍ한화시스템ㆍ두산에너빌리티 등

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
