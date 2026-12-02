# Daily Stock Candidate Report - 2026-12-02

Generated at: 2026-12-02 18:10:49

ML dataset: `data/processed/ml_dataset_20261202.csv`

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Method

Candidates are ranked using a rule-based score that combines event score, news sentiment, news attention, prediction direction, simple risk filters, historical confidence adjustments, event-type performance adjustments, and stock-specific historical pattern adjustments.

## Stock-Specific Pattern Adjustment

The recommender now applies a stock-specific historical adjustment. Stocks with relatively positive historical reactions can receive a small positive adjustment, while stocks with weak historical reactions can receive a conservative penalty.

| Stock | Company | Total | Evaluated | Success Rate | Avg Next Close | Pattern Label | Stock Adj |
|---|---|---:|---:|---:|---:|---|---:|
| 052460 | 아이크래프트 | 12 | 12 | 100.00% | 3.50% | relatively_positive_history | 9.00 |
| 424870 | 이뮨온시아 | 10 | 10 | 100.00% | 16.52% | relatively_positive_history | 9.00 |
| 122830 | 원포유 | 9 | 9 | 100.00% | 6.26% | relatively_positive_history | 9.00 |
| 037350 | 성도이엔지 | 3 | 3 | 100.00% | 3.87% | relatively_positive_history | 9.00 |
| 365330 | 에스와이스틸텍 | 3 | 3 | 100.00% | 4.62% | relatively_positive_history | 9.00 |
| 012030 | DB | 3 | 3 | 100.00% | 7.97% | relatively_positive_history | 9.00 |
| 010170 | 대한광통신 | 46 | 46 | 100.00% | 3.06% | relatively_positive_history | 9.00 |
| 950260 | 인제니아테라퓨틱스 | 9 | 9 | 100.00% | 3.04% | relatively_positive_history | 9.00 |
| 475460 | 미트박스 | 13 | 13 | 100.00% | 5.44% | relatively_positive_history | 9.00 |
| 006280 | 녹십자 | 13 | 13 | 100.00% | 4.07% | relatively_positive_history | 9.00 |
| 200130 | 콜마비앤에이치 | 15 | 15 | 100.00% | 3.14% | relatively_positive_history | 9.00 |
| 036830 | 솔브레인홀딩스 | 5 | 5 | 100.00% | 4.60% | relatively_positive_history | 9.00 |

## Event-Type Success Rate Adjustment

The recommender also applies event-type performance adjustments based on historical success rates and average next-day returns.

| Event Type | Total | Evaluated | Success Rate | Avg Next Close | Total Adj |
|---|---:|---:|---:|---:|---:|
| merger | 1037 | 924 | 51.41% | 4.73% | 4.00 |
| convertible_bond | 1868 | 1515 | 56.17% | 0.43% | 3.00 |
| investment_decision | 728 | 604 | 49.50% | 0.18% | 0.00 |
| bonus_issue | 144 | 141 | 48.23% | 0.24% | 0.00 |
| paid_in_capital_increase | 3369 | 2836 | 54.27% | -0.20% | 0.00 |
| lawsuit | 765 | 629 | 49.28% | -0.15% | 0.00 |
| disclosure_violation | 234 | 164 | 42.68% | -0.79% | -3.00 |
| bond_with_warrant | 183 | 171 | 36.84% | 0.21% | -3.00 |
| spin_off | 159 | 123 | 39.02% | 0.81% | -3.00 |
| major_shareholder_change | 3713 | 3056 | 39.10% | -0.59% | -3.00 |
| supply_contract | 2284 | 1928 | 40.04% | -0.45% | -3.00 |
| earnings_guidance | 101 | 96 | 29.17% | -1.54% | -8.00 |

## Error-Note Learning Adjustment

The recommender also reads past error notes and applies event-type level confidence adjustments from `confidence_adjustment` values.

| Event Type | Notes | Success | Failure | Pending | Adjustment |
|---|---:|---:|---:|---:|---:|
| convertible_bond | 1868 | 851 | 664 | 353 | 1.21 |
| paid_in_capital_increase | 3369 | 1539 | 1297 | 533 | 1.13 |
| lawsuit | 765 | 310 | 319 | 136 | 0.78 |
| disclosure_violation | 234 | 70 | 94 | 70 | 0.29 |
| bond_with_warrant | 183 | 63 | 108 | 12 | -0.05 |
| bonus_issue | 144 | 68 | 73 | 3 | -0.22 |
| supply_contract | 2284 | 772 | 1156 | 356 | -0.66 |
| merger | 1037 | 475 | 449 | 113 | -0.74 |
| investment_decision | 728 | 299 | 305 | 124 | -0.88 |
| earnings_guidance | 101 | 28 | 68 | 5 | -1.27 |

## Positive Candidates

### 1. 기가비스 (420770)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **142.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.12**
- Adjusted recommendation score: **138.46**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 11, success rate: 54.55%, avg next close: 0.23%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Negative keyword count is 1. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 0.12 points. Stock pattern label is relatively_positive_history.
- Related news examples: 기가비스, 대만 기판업체 장비 계약 종료일 1년 연장 | AI·HBM 투자 확대 기대에 반도체 장비주 매수 봇물… 더코디·이노테크... | AI 패키징 대형화가 부른 공급난…이수페타시스·기가비스도 '함박웃음...

### 2. 삼양컴텍 (484590)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.00**
- Adjusted recommendation score: **136.34**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 0, success rate: 0.00%, avg next close: 0.00%, pattern: mostly_pending
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history did not change the score. Stock pattern label is mostly_pending.
- Related news examples: [공시 Pick] 삼양컴텍, 수출형 K2전차 물품 공급계약 체결에 2%대 강세 마... | 지정학적 긴장에 방산주 들썩…비츠로테크 무슨 호재 있나 | [공시]삼양컴텍, 현대로템과 폴란드 수출형 K2전차 물품공급 계약

### 3. 한신공영 (004960)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **137.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.81**
- Adjusted recommendation score: **136.15**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 14, success rate: 64.29%, avg next close: -0.39%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Negative keyword count is 1. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.81 points. Stock pattern label is relatively_positive_history.
- Related news examples: 한신공영 '고양 한신더휴 퍼스트원', 1순위 청약 마감...평균 14.12 대 1 | 신원종합개발 매출 25% 수주…단일판매ㆍ공급계약 | 한신공영, 우이신설 연장선 도시철도 건설공사 수주

### 4. 알톤 (123750)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **134.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **3.25**
- Adjusted recommendation score: **133.59**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 1, success rate: 100.00%, avg next close: 1.02%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Negative keyword count is 2. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 3.25 points. Stock pattern label is relatively_positive_history.
- Related news examples: 알톤, 71억원 규모 전기자전거 공급계약…제품 내구성과 납기 대응력 입... | [마켓 24시] 포스타입, IPO 주관사 선정…2028년 코스닥 상장 추진 外 | 기업공시 [12월 2일]

### 5. 파인디앤씨 (049120)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **135.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.02**
- Adjusted recommendation score: **131.36**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 2, success rate: 50.00%, avg next close: -0.12%, pattern: not_enough_data
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 9. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 0.02 points. Stock pattern label is not_enough_data.
- Related news examples: 파인디앤씨, 베트남에 식각 설비 121억원 공급 | 비츠로테크·서남 주가 20%대 급등…전력주 강세 | [상한가 종목] 대원전선-모비스 이어 서남 등 마감

### 6. 파인디앤씨 (049120)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **135.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.02**
- Adjusted recommendation score: **131.36**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 2, success rate: 50.00%, avg next close: -0.12%, pattern: not_enough_data
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 9. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 0.02 points. Stock pattern label is not_enough_data.
- Related news examples: 파인디앤씨, 베트남에 식각 설비 121억원 공급 | 비츠로테크·서남 주가 20%대 급등…전력주 강세 | [상한가 종목] 대원전선-모비스 이어 서남 등 마감

### 7. 파인디앤씨 (049120)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **135.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.02**
- Adjusted recommendation score: **131.36**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 2, success rate: 50.00%, avg next close: -0.12%, pattern: not_enough_data
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 9. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 0.02 points. Stock pattern label is not_enough_data.
- Related news examples: 파인디앤씨, 베트남에 식각 설비 121억원 공급 | 비츠로테크·서남 주가 20%대 급등…전력주 강세 | [상한가 종목] 대원전선-모비스 이어 서남 등 마감

### 8. 파인디앤씨 (049120)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **135.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.02**
- Adjusted recommendation score: **131.36**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 2, success rate: 50.00%, avg next close: -0.12%, pattern: not_enough_data
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 9. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 0.02 points. Stock pattern label is not_enough_data.
- Related news examples: 파인디앤씨, 베트남에 식각 설비 121억원 공급 | 비츠로테크·서남 주가 20%대 급등…전력주 강세 | [상한가 종목] 대원전선-모비스 이어 서남 등 마감

### 9. 아이엘로보틱스 (403810)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **135.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.00**
- Adjusted recommendation score: **131.34**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 0, success rate: 0.00%, avg next close: 0.00%, pattern: mostly_pending
- Disclosure title: 단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 9. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history did not change the score. Stock pattern label is mostly_pending.
- Related news examples: 한샘·에코프로비엠 공매도 비중 급등…엘앤에프 366억원 | 아이엘로보틱스, 빅웨이브로보틱스와 휴머노이드 로봇 공급계약 체결 | 아이엘로보틱스, 빅웨이브로보틱스와 로봇 공급계약 체결

### 10. 서진시스템 (178320)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **112.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **1.17**
- Adjusted recommendation score: **109.51**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 112, success rate: 58.04%, avg next close: -1.64%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 5. Negative keyword count is 1. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 1.17 points. Stock pattern label is relatively_positive_history.
- Related news examples: 포천시, 4분기 우수기업 정탑농산-크로바식품-무유-모노화학-서진시스템... | 서진시스템, SK온에 ESS 1303억원 공급 | SK온 국내 ESS 납품 시동…서진시스템과 부품 계약

## Volatile Watchlist

No candidates in this section.

## General Watchlist

No candidates in this section.

## Risk / Avoid Review List

### 1. 아이엘 (307180)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **91.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.43**
- Adjusted recommendation score: **92.77**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 10, success rate: 70.00%, avg next close: -0.97%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 2. Negative keyword count is 3. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.43 points. Stock pattern label is relatively_positive_history.
- Related news examples: 한샘·에코프로비엠 공매도 비중 급등…엘앤에프 366억원 | 기업공시 [12월 2일] | [로봇주 옥석가리기] 아이엘, CB 재매각 '알토란'…휴머노이드 캐파업 ...

### 2. HL D&I (014790)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **107.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-6.79**
- Adjusted recommendation score: **96.55**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 4, success rate: 25.00%, avg next close: -2.58%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 4. Negative keyword count is 1. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 6.79 points. Stock pattern label is weak_historical_reaction.
- Related news examples: HL D&I 우이신설연장선 계약액 2141억원으로 늘어 | [현대해상 인사추적] 한정근 다시 영업으로… 임지훈 보상·김경종 감사... | 기업공시 [12월 2일]

### 3. HL D&I (014790)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **107.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-6.79**
- Adjusted recommendation score: **96.55**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 4, success rate: 25.00%, avg next close: -2.58%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 4. Negative keyword count is 1. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 6.79 points. Stock pattern label is weak_historical_reaction.
- Related news examples: HL D&I 우이신설연장선 계약액 2141억원으로 늘어 | [현대해상 인사추적] 한정근 다시 영업으로… 임지훈 보상·김경종 감사... | 기업공시 [12월 2일]

### 4. 앱튼 (270520)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **109.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.21**
- Adjusted recommendation score: **100.13**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 3, success rate: 33.33%, avg next close: -0.35%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 5. Negative keyword count is 2. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.21 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 앱튼 홍성군 신청사 지열공사 계약 22억9240만원으로 변경 | 노랑풍선 주식 회전율 121%…대원전선 거래 활발 | 전력 수요 확대에 에너지주 들썩…한화솔루션·오르비텍 '방긋'

### 5. 삼호개발 (010960)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **113.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.88**
- Adjusted recommendation score: **106.46**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 25, success rate: 40.00%, avg next close: -0.03%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Negative keyword count is 4. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.88 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [종목 브리핑] 삼호개발 용인 1기 공사 계약액 53억3100만원 증액 | 12월 1일 주식시장 주요공시 | 삼호개발 세종 들목교 공사 계약 종료일 4개월 연장

### 6. 삼호개발 (010960)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **113.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.88**
- Adjusted recommendation score: **106.46**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 25, success rate: 40.00%, avg next close: -0.03%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Negative keyword count is 4. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.88 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [종목 브리핑] 삼호개발 용인 1기 공사 계약액 53억3100만원 증액 | 12월 1일 주식시장 주요공시 | 삼호개발 세종 들목교 공사 계약 종료일 4개월 연장

### 7. 삼호개발 (010960)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **113.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.88**
- Adjusted recommendation score: **106.46**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 25, success rate: 40.00%, avg next close: -0.03%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Negative keyword count is 4. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.88 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [종목 브리핑] 삼호개발 용인 1기 공사 계약액 53억3100만원 증액 | 12월 1일 주식시장 주요공시 | 삼호개발 세종 들목교 공사 계약 종료일 4개월 연장

### 8. 삼호개발 (010960)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **113.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.88**
- Adjusted recommendation score: **106.46**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 25, success rate: 40.00%, avg next close: -0.03%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Negative keyword count is 4. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.88 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [종목 브리핑] 삼호개발 용인 1기 공사 계약액 53억3100만원 증액 | 12월 1일 주식시장 주요공시 | 삼호개발 세종 들목교 공사 계약 종료일 4개월 연장

### 9. 금호건설 (002990)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **117.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-4.24**
- Adjusted recommendation score: **109.10**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 65, success rate: 44.62%, avg next close: -1.63%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Negative keyword count is 1. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 4.24 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 금호건설, 함안발전소 야드공사 계약 1253억원으로 증액 | [주식마감] '美 전력 인프라 법안 통과' 기대감에 선도전기 상한가... 대... | 신원종합개발 매출 25% 수주…단일판매ㆍ공급계약

### 10. OCI홀딩스 (010060)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **135.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-1.65**
- Adjusted recommendation score: **129.69**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 1, success rate: 0.00%, avg next close: -0.06%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 9. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 1.65 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 부광약품, 국내외 바이오 투자 확대…신약개발 외연 넓힌다 | 한경ESG 12월호 발간…AX와 GX의 동행 | 현장에 답 있고, 성과 뒤 언제나 사람 있었죠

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
