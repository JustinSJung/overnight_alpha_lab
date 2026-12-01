# Daily Stock Candidate Report - 2026-12-01

Generated at: 2026-12-01 11:35:08

ML dataset: `data/processed/ml_dataset_20261201.csv`

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Method

Candidates are ranked using a rule-based score that combines event score, news sentiment, news attention, prediction direction, simple risk filters, historical confidence adjustments, event-type performance adjustments, and stock-specific historical pattern adjustments.

## Stock-Specific Pattern Adjustment

The recommender now applies a stock-specific historical adjustment. Stocks with relatively positive historical reactions can receive a small positive adjustment, while stocks with weak historical reactions can receive a conservative penalty.

| Stock | Company | Total | Evaluated | Success Rate | Avg Next Close | Pattern Label | Stock Adj |
|---|---|---:|---:|---:|---:|---|---:|
| 475460 | 미트박스 | 13 | 13 | 100.00% | 5.44% | relatively_positive_history | 9.00 |
| 950260 | 인제니아테라퓨틱스 | 9 | 9 | 100.00% | 3.04% | relatively_positive_history | 9.00 |
| 424870 | 이뮨온시아 | 10 | 10 | 100.00% | 16.52% | relatively_positive_history | 9.00 |
| 052460 | 아이크래프트 | 12 | 12 | 100.00% | 3.50% | relatively_positive_history | 9.00 |
| 006280 | 녹십자 | 13 | 13 | 100.00% | 4.07% | relatively_positive_history | 9.00 |
| 012030 | DB | 3 | 3 | 100.00% | 7.97% | relatively_positive_history | 9.00 |
| 010170 | 대한광통신 | 46 | 46 | 100.00% | 3.06% | relatively_positive_history | 9.00 |
| 365330 | 에스와이스틸텍 | 3 | 3 | 100.00% | 4.62% | relatively_positive_history | 9.00 |
| 200130 | 콜마비앤에이치 | 15 | 15 | 100.00% | 3.14% | relatively_positive_history | 9.00 |
| 036830 | 솔브레인홀딩스 | 5 | 5 | 100.00% | 4.60% | relatively_positive_history | 9.00 |
| 037350 | 성도이엔지 | 3 | 3 | 100.00% | 3.87% | relatively_positive_history | 9.00 |
| 122830 | 원포유 | 9 | 9 | 100.00% | 6.26% | relatively_positive_history | 9.00 |

## Event-Type Success Rate Adjustment

The recommender also applies event-type performance adjustments based on historical success rates and average next-day returns.

| Event Type | Total | Evaluated | Success Rate | Avg Next Close | Total Adj |
|---|---:|---:|---:|---:|---:|
| merger | 1020 | 924 | 51.41% | 4.73% | 4.00 |
| convertible_bond | 1848 | 1515 | 56.17% | 0.43% | 3.00 |
| investment_decision | 719 | 604 | 49.50% | 0.18% | 0.00 |
| bonus_issue | 144 | 141 | 48.23% | 0.24% | 0.00 |
| paid_in_capital_increase | 3357 | 2836 | 54.27% | -0.20% | 0.00 |
| lawsuit | 750 | 629 | 49.28% | -0.15% | 0.00 |
| disclosure_violation | 234 | 164 | 42.68% | -0.79% | -3.00 |
| bond_with_warrant | 183 | 171 | 36.84% | 0.21% | -3.00 |
| spin_off | 159 | 123 | 39.02% | 0.81% | -3.00 |
| major_shareholder_change | 3690 | 3056 | 39.10% | -0.59% | -3.00 |
| supply_contract | 2254 | 1928 | 40.04% | -0.45% | -3.00 |
| earnings_guidance | 100 | 96 | 29.17% | -1.54% | -8.00 |

## Error-Note Learning Adjustment

The recommender also reads past error notes and applies event-type level confidence adjustments from `confidence_adjustment` values.

| Event Type | Notes | Success | Failure | Pending | Adjustment |
|---|---:|---:|---:|---:|---:|
| convertible_bond | 1848 | 851 | 664 | 333 | 1.22 |
| paid_in_capital_increase | 3357 | 1539 | 1297 | 521 | 1.13 |
| lawsuit | 750 | 310 | 319 | 121 | 0.79 |
| disclosure_violation | 234 | 70 | 94 | 70 | 0.29 |
| bond_with_warrant | 183 | 63 | 108 | 12 | -0.05 |
| bonus_issue | 144 | 68 | 73 | 3 | -0.22 |
| supply_contract | 2254 | 772 | 1156 | 326 | -0.67 |
| merger | 1020 | 475 | 449 | 96 | -0.75 |
| investment_decision | 719 | 299 | 305 | 115 | -0.89 |
| earnings_guidance | 100 | 28 | 68 | 4 | -1.28 |

## Positive Candidates

### 1. HEM파마 (376270)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **144.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **6.75**
- Adjusted recommendation score: **147.08**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 3, success rate: 66.67%, avg next close: 1.13%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.90%
- Next close return data: 4.68%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 12. Negative keyword count is 2. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history added 6.75 points. Stock pattern label is relatively_positive_history.
- Related news examples: 11월 30일 주식시장 주요공시 | 차바이오텍·압타바이오 폭등랠리…글로벌 바이오 시장 확대 기대 | 휴럼 17% 폭등에 건기식·바이오주 '불기둥'…SCL사이언스·케어젠 실적...

### 2. 라이콤 (388790)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **145.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.50**
- Adjusted recommendation score: **143.83**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 1, success rate: 100.00%, avg next close: 0.56%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.98%
- Next close return data: 0.56%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.50 points. Stock pattern label is relatively_positive_history.
- Related news examples: [특징주] 빛과전자, 美 광통신주 강세·KF-21 및 6G 광부품 성과 부각에... | AI 데이터센터가 키우는 5G 수요…아이크래프트·대덕전자 성장 부각 | 11월 30일 주식시장 주요공시

### 3. 일진하이솔루스 (271940)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **142.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **4.00**
- Adjusted recommendation score: **142.33**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 1, success rate: 100.00%, avg next close: 2.73%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 4.66%
- Next close return data: 2.73%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Negative keyword count is 1. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history added 4.00 points. Stock pattern label is relatively_positive_history.
- Related news examples: 11월 30일 주식시장 주요공시 | [개장 전 주요 공시] SK·젬백스·HJ중공업·IPARK현대산업개발·두산에... | 12월 1일 개장 전 주요 공시

### 4. 텔코웨어 (078000)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **135.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **4.00**
- Adjusted recommendation score: **135.33**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 1, success rate: 100.00%, avg next close: 1.12%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.07%
- Next close return data: 1.12%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 9. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history added 4.00 points. Stock pattern label is relatively_positive_history.
- Related news examples: AI 데이터센터가 키우는 5G 수요…아이크래프트·대덕전자 성장 부각 | 11월 30일 주식시장 주요공시 | [개장 전 주요 공시] SK·젬백스·HJ중공업·IPARK현대산업개발·두산에...

### 5. SK디스커버리 (006120)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **130.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.61**
- Adjusted recommendation score: **128.94**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 17, success rate: 64.71%, avg next close: 0.16%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: 1.79%
- Next close return data: 0.75%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.61 points. Stock pattern label is relatively_positive_history.
- Related news examples: '삼성·SK·현대차·LG 4대그룹' 인사 코드..."기술인재 앞으로, 미래사... | GS·SK 강세에 정유주 온기 확산…덕양에너젠도 폭풍매수 | 자회사 실적 좋아지자 지주사 주목…GS OCI홀딩스 주가 '두둥실'

### 6. SK디스커버리 (006120)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **130.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.61**
- Adjusted recommendation score: **128.94**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 17, success rate: 64.71%, avg next close: 0.16%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: 1.79%
- Next close return data: 0.75%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.61 points. Stock pattern label is relatively_positive_history.
- Related news examples: '삼성·SK·현대차·LG 4대그룹' 인사 코드..."기술인재 앞으로, 미래사... | GS·SK 강세에 정유주 온기 확산…덕양에너젠도 폭풍매수 | 자회사 실적 좋아지자 지주사 주목…GS OCI홀딩스 주가 '두둥실'

### 7. SK디스커버리 (006120)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **130.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.61**
- Adjusted recommendation score: **128.94**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 17, success rate: 64.71%, avg next close: 0.16%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: 1.79%
- Next close return data: 0.75%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.61 points. Stock pattern label is relatively_positive_history.
- Related news examples: '삼성·SK·현대차·LG 4대그룹' 인사 코드..."기술인재 앞으로, 미래사... | GS·SK 강세에 정유주 온기 확산…덕양에너젠도 폭풍매수 | 자회사 실적 좋아지자 지주사 주목…GS OCI홀딩스 주가 '두둥실'

### 8. SK디스커버리 (006120)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **130.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.61**
- Adjusted recommendation score: **128.94**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 17, success rate: 64.71%, avg next close: 0.16%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: 1.79%
- Next close return data: 0.75%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.61 points. Stock pattern label is relatively_positive_history.
- Related news examples: '삼성·SK·현대차·LG 4대그룹' 인사 코드..."기술인재 앞으로, 미래사... | GS·SK 강세에 정유주 온기 확산…덕양에너젠도 폭풍매수 | 자회사 실적 좋아지자 지주사 주목…GS OCI홀딩스 주가 '두둥실'

### 9. HJ중공업 (097230)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **125.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.41**
- Adjusted recommendation score: **126.74**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 55, success rate: 72.73%, avg next close: -0.07%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.96%
- Next close return data: 2.26%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.41 points. Stock pattern label is relatively_positive_history.
- Related news examples: HJ중공업, 익산 '영등 해모로 에클라임' 12월 분양...607가구에 전용 창... | 코오롱·신동아 등 중견사, 외형 성장보다 내실…재무·사업 전문가 전... | HJ중공업, 부산 재개발 2곳 시공자 선정… 지분 낙찰액 6431억원

### 10. HJ중공업 (097230)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **125.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.41**
- Adjusted recommendation score: **126.74**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 55, success rate: 72.73%, avg next close: -0.07%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.96%
- Next close return data: 2.26%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.41 points. Stock pattern label is relatively_positive_history.
- Related news examples: HJ중공업, 익산 '영등 해모로 에클라임' 12월 분양...607가구에 전용 창... | 코오롱·신동아 등 중견사, 외형 성장보다 내실…재무·사업 전문가 전... | HJ중공업, 부산 재개발 2곳 시공자 선정… 지분 낙찰액 6431억원

## Volatile Watchlist

No candidates in this section.

## General Watchlist

No candidates in this section.

## Risk / Avoid Review List

### 1. 한전기술 (052690)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **131.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-0.06**
- Adjusted recommendation score: **127.27**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 4, success rate: 50.00%, avg next close: 0.12%, pattern: not_enough_data
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.72%
- Next close return data: 2.60%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Negative keyword count is 3. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 0.06 points. Stock pattern label is not_enough_data.
- Related news examples: 당국 'PRS 그림자대출로 악용 우려'…20조 시장 자금조달 비상 | KB금융·하나금융지주 주목…배당·자사주 소각에 밸류업 부각 | SMR에 해외 원전 수주 기대까지… 한전KPS·우진엔텍 상승 동력 부각

### 2. 유니슨 (018000)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **142.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.40**
- Adjusted recommendation score: **132.93**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 5, success rate: 20.00%, avg next close: -0.90%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 5.68%
- Next close return data: -2.50%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Negative keyword count is 1. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.40 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 친환경 발전부터 원전 정비까지…우진엔텍·비에이치아이 등 에너지주 ... | 11월 30일 주식시장 주요공시 | 유니슨 30일 4430원 마감…전 거래일보다 320원 상승

### 3. 프레스티지바이오파마 (950210)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **147.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-6.31**
- Adjusted recommendation score: **137.02**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 4, success rate: 0.00%, avg next close: -0.52%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -0.61%
- Next close return data: -2.55%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 12. Negative keyword count is 1. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 6.31 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 제약ㆍ바이오주 선전, 한올바이오파마 11월 주가 상승률 4위 | 11월 30일 주식시장 주요공시 | ADC부터 면역항암까지 매수세 확산… 리가켐바이오·보로노이 노려라

### 4. AP위성 (211270)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **150.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.10**
- Adjusted recommendation score: **141.23**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 3, success rate: 33.33%, avg next close: 0.55%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.82%
- Next close return data: -0.92%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 12. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.10 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [공시]AP위성, 한국전자통신연구원과 147억원 규모 개발 계약 | 기업공시 [12월 1일] | AP위성, 162억원 규모 군집위성용 AIS 탑재체 개발 계약

### 5. AP위성 (211270)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **150.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.10**
- Adjusted recommendation score: **141.23**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 3, success rate: 33.33%, avg next close: 0.55%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.82%
- Next close return data: -0.92%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 12. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.10 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [공시]AP위성, 한국전자통신연구원과 147억원 규모 개발 계약 | 기업공시 [12월 1일] | AP위성, 162억원 규모 군집위성용 AIS 탑재체 개발 계약

### 6. AP위성 (211270)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **150.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.10**
- Adjusted recommendation score: **141.23**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 3, success rate: 33.33%, avg next close: 0.55%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.82%
- Next close return data: -0.92%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 12. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.10 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [공시]AP위성, 한국전자통신연구원과 147억원 규모 개발 계약 | 기업공시 [12월 1일] | AP위성, 162억원 규모 군집위성용 AIS 탑재체 개발 계약

### 7. AP위성 (211270)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **150.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.10**
- Adjusted recommendation score: **141.23**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 3, success rate: 33.33%, avg next close: 0.55%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.82%
- Next close return data: -0.92%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 12. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.10 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [공시]AP위성, 한국전자통신연구원과 147억원 규모 개발 계약 | 기업공시 [12월 1일] | AP위성, 162억원 규모 군집위성용 AIS 탑재체 개발 계약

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
