# Daily Stock Candidate Report - 2026-12-07

Generated at: 2026-12-07 05:17:13

ML dataset: `data/processed/ml_dataset_20261207.csv`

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
| 006280 | 녹십자 | 13 | 13 | 100.00% | 4.07% | relatively_positive_history | 9.00 |
| 037350 | 성도이엔지 | 3 | 3 | 100.00% | 3.87% | relatively_positive_history | 9.00 |
| 012030 | DB | 3 | 3 | 100.00% | 7.97% | relatively_positive_history | 9.00 |
| 010170 | 대한광통신 | 46 | 46 | 100.00% | 3.06% | relatively_positive_history | 9.00 |
| 122830 | 원포유 | 9 | 9 | 100.00% | 6.26% | relatively_positive_history | 9.00 |
| 200130 | 콜마비앤에이치 | 15 | 15 | 100.00% | 3.14% | relatively_positive_history | 9.00 |
| 475460 | 미트박스 | 13 | 13 | 100.00% | 5.44% | relatively_positive_history | 9.00 |
| 052460 | 아이크래프트 | 12 | 12 | 100.00% | 3.50% | relatively_positive_history | 9.00 |
| 161000 | 애경케미칼 | 25 | 25 | 92.00% | 3.49% | relatively_positive_history | 8.86 |

## Event-Type Success Rate Adjustment

The recommender also applies event-type performance adjustments based on historical success rates and average next-day returns.

| Event Type | Total | Evaluated | Success Rate | Avg Next Close | Total Adj |
|---|---:|---:|---:|---:|---:|
| merger | 1135 | 974 | 48.87% | 4.51% | 4.00 |
| convertible_bond | 1919 | 1546 | 56.34% | 0.43% | 3.00 |
| investment_decision | 744 | 617 | 49.11% | 0.19% | 0.00 |
| bonus_issue | 152 | 145 | 49.66% | 0.29% | 0.00 |
| paid_in_capital_increase | 3493 | 2912 | 54.02% | -0.09% | 0.00 |
| lawsuit | 788 | 645 | 48.68% | -0.16% | 0.00 |
| disclosure_violation | 249 | 175 | 44.57% | -0.94% | -3.00 |
| bond_with_warrant | 183 | 171 | 36.84% | 0.21% | -3.00 |
| spin_off | 161 | 125 | 39.20% | 0.77% | -3.00 |
| major_shareholder_change | 3820 | 3127 | 39.30% | -0.59% | -3.00 |
| supply_contract | 2403 | 2008 | 39.64% | -0.50% | -3.00 |
| earnings_guidance | 113 | 102 | 27.45% | -1.52% | -8.00 |

## Error-Note Learning Adjustment

The recommender also reads past error notes and applies event-type level confidence adjustments from `confidence_adjustment` values.

| Event Type | Notes | Success | Failure | Pending | Adjustment |
|---|---:|---:|---:|---:|---:|
| convertible_bond | 1919 | 871 | 675 | 373 | 1.21 |
| paid_in_capital_increase | 3493 | 1573 | 1339 | 581 | 1.10 |
| lawsuit | 788 | 314 | 331 | 143 | 0.73 |
| disclosure_violation | 249 | 78 | 97 | 74 | 0.40 |
| bond_with_warrant | 183 | 63 | 108 | 12 | -0.05 |
| bonus_issue | 152 | 72 | 73 | 7 | -0.07 |
| supply_contract | 2403 | 796 | 1212 | 395 | -0.67 |
| investment_decision | 744 | 303 | 314 | 127 | -0.92 |
| merger | 1135 | 476 | 498 | 161 | -0.97 |
| earnings_guidance | 113 | 28 | 74 | 11 | -1.29 |

## Positive Candidates

### 1. 일진하이솔루스 (271940)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **145.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **4.00**
- Adjusted recommendation score: **145.33**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 2, success rate: 100.00%, avg next close: 1.86%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: 3.16%
- Next close return data: 0.99%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history added 4.00 points. Stock pattern label is relatively_positive_history.
- Related news examples: 12월 4일 주식시장 주요공시 | 일진하이솔루스, 동화엔텍에 35억5500만원 수소 장비 공급 | [공시]일진하이솔루스·동화엔텍 '수소 튜브트레일러' 36억원 계약

### 2. 티에스아이 (277880)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **129.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.50**
- Adjusted recommendation score: **127.83**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 10, success rate: 60.00%, avg next close: 0.53%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.75%
- Next close return data: 0.75%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 9. Negative keyword count is 2. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.50 points. Stock pattern label is relatively_positive_history.
- Related news examples: AI 서버가 부른 MLCC 품귀 기대…삼성전기·파이버프로 매수 온기 | 12월 4일 주식시장 주요공시 | 티에스아이, 646억원 믹싱 장비 계약 종료일 변경

### 3. 티에스아이 (277880)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **129.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.50**
- Adjusted recommendation score: **127.83**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 10, success rate: 60.00%, avg next close: 0.53%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.75%
- Next close return data: 0.75%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 9. Negative keyword count is 2. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.50 points. Stock pattern label is relatively_positive_history.
- Related news examples: AI 서버가 부른 MLCC 품귀 기대…삼성전기·파이버프로 매수 온기 | 12월 4일 주식시장 주요공시 | 티에스아이, 646억원 믹싱 장비 계약 종료일 변경

### 4. M83 (476080)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **124.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **7.50**
- Adjusted recommendation score: **127.83**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 4, success rate: 100.00%, avg next close: 1.58%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: -1.98%
- Next close return data: 1.58%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 2. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history added 7.50 points. Stock pattern label is relatively_positive_history.
- Related news examples: 12월 4일 주식시장 주요공시 | M83, 56억원 드라마 VFX 계약 2027년 3월까지 연장 | M83 자회사 피앤티링크, 네이버 서버 630억원 수주

### 5. M83 (476080)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **124.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **7.50**
- Adjusted recommendation score: **127.83**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 4, success rate: 100.00%, avg next close: 1.58%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: -1.98%
- Next close return data: 1.58%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 2. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history added 7.50 points. Stock pattern label is relatively_positive_history.
- Related news examples: 12월 4일 주식시장 주요공시 | M83, 56억원 드라마 VFX 계약 2027년 3월까지 연장 | M83 자회사 피앤티링크, 네이버 서버 630억원 수주

### 6. M83 (476080)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **124.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **7.50**
- Adjusted recommendation score: **127.83**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 4, success rate: 100.00%, avg next close: 1.58%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: -1.98%
- Next close return data: 1.58%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 2. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history added 7.50 points. Stock pattern label is relatively_positive_history.
- Related news examples: 12월 4일 주식시장 주요공시 | M83, 56억원 드라마 VFX 계약 2027년 3월까지 연장 | M83 자회사 피앤티링크, 네이버 서버 630억원 수주

### 7. M83 (476080)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **124.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **7.50**
- Adjusted recommendation score: **127.83**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 4, success rate: 100.00%, avg next close: 1.58%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: -1.98%
- Next close return data: 1.58%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 2. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history added 7.50 points. Stock pattern label is relatively_positive_history.
- Related news examples: 12월 4일 주식시장 주요공시 | M83, 56억원 드라마 VFX 계약 2027년 3월까지 연장 | M83 자회사 피앤티링크, 네이버 서버 630억원 수주

### 8. 워트 (396470)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **125.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.30**
- Adjusted recommendation score: **126.63**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 4, success rate: 75.00%, avg next close: 0.41%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: 1.88%
- Next close return data: 1.03%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.30 points. Stock pattern label is relatively_positive_history.
- Related news examples: 커세어, 미드타워 PC 케이스 '워트호그 RS' 국내 출시 | 미국발 반도체 쇼크 국내 증시 덮쳤다…이수페타시스·원익IPS 향방은? | 12월 4일 주식시장 주요공시

### 9. 동아지질 (028100)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **127.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-0.11**
- Adjusted recommendation score: **123.22**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 14, success rate: 50.00%, avg next close: -0.57%, pattern: not_enough_data
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -1.97%
- Next close return data: -0.31%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 1. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 0.11 points. Stock pattern label is not_enough_data.
- Related news examples: 건설업종 거래대금 513억원 돌파… DL이앤씨·IPARK현대산업개발 상승랠... | 12월 4일 주식시장 주요공시 | [더벨][동아지질 성장전략 해부] "수주 연속성에 방점, 현지 파트너·엔...

### 10. 아센디오 (012170)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **122.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.34**
- Adjusted recommendation score: **120.67**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 17, success rate: 70.59%, avg next close: -3.98%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: -0.46%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Negative keyword count is 1. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.34 points. Stock pattern label is relatively_positive_history.
- Related news examples: 12월 4일 주식시장 주요공시 | [상폐호흡기] '동전주' 늪에 빠진 코스피…대주주 배만 불렸다 | [공시]아센디오, UAE에 11억원 규모 화장품 공급

## Volatile Watchlist

No candidates in this section.

## General Watchlist

No candidates in this section.

## Risk / Avoid Review List

### 1. 남광토건 (001260)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **106.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.70**
- Adjusted recommendation score: **96.63**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 54, success rate: 22.22%, avg next close: -0.47%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.80%
- Next close return data: 1.60%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 5. Negative keyword count is 3. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.70 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 건설업종 거래대금 513억원 돌파… DL이앤씨·IPARK현대산업개발 상승랠... | 12월 4일 주식시장 주요공시 | 남광토건 포항 남방파제 공사 계약액 1534억원으로 증액

### 2. 코윈로보틱스 (282880)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **109.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-7.50**
- Adjusted recommendation score: **97.83**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 8, success rate: 12.50%, avg next close: -2.19%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -0.77%
- Next close return data: 0.22%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 5. Negative keyword count is 2. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 7.50 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 전력 인프라·로봇 투자가 기계株 깨웠다… 대성하이텍·레인보우로보틱... | 12월 4일 주식시장 주요공시 | 코윈로보틱스, 갑진 계약 23.42% 이행 후 종료

### 3. 이지케어텍 (099750)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **112.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.31**
- Adjusted recommendation score: **103.02**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 3, success rate: 33.33%, avg next close: -0.86%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -1.72%
- Next close return data: -2.81%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 5. Negative keyword count is 1. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.31 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 병원도 AI 시대…씨어스·코어라인소프트에 매수 봇물 | 12월 4일 주식시장 주요공시 | 이지케어텍, 원주세브란스 계약 종료일 2027년 3월로 변경

### 4. 금호건설 (002990)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **117.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-4.25**
- Adjusted recommendation score: **109.08**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 66, success rate: 43.94%, avg next close: -1.64%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: -2.76%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Negative keyword count is 1. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 4.25 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 두 번 퇴짜 맞은 마천5구역…현대건설이 1조원에 잡았다 | 민간 침체에 수주 전략도 각자도생…도시정비·공공 파고드는 중견사 | 유찰 거듭한 마천5구역, 현대건설 '디에이치 프라우드'로

### 5. 테크윙 (089030)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **119.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-6.00**
- Adjusted recommendation score: **109.33**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 5, success rate: 40.00%, avg next close: -4.19%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: 0.28%
- Next close return data: -5.24%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Negative keyword count is 2. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 6.00 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 12월 4일 주식시장 주요공시 | 테크윙, 매출 5.39% 규모 HBM 검사장비 공급 계약 | 기업 공시 [12월 4일]

### 6. 씨앤지하이테크 (264660)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **135.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-3.75**
- Adjusted recommendation score: **127.58**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 1, success rate: 0.00%, avg next close: -1.81%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -0.68%
- Next close return data: -1.81%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 9. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 3.75 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 미국발 반도체 쇼크 국내 증시 덮쳤다…이수페타시스·원익IPS 향방은? | 12월 4일 주식시장 주요공시 | 메모리 메가팹 발주 본격화...소부장 수주 공시 잇따라

### 7. 한텍 (098070)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **142.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.75**
- Adjusted recommendation score: **132.58**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 3, success rate: 0.00%, avg next close: -0.73%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.68%
- Next close return data: -0.88%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Negative keyword count is 1. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.75 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 핀릿 “웰크론, 고부가 방산 소재기업으로 재평가…2029년 방산 매출 50... | 태양광·연료전지 매물 쏟아졌다…우진엔텍·비에이치아이 무슨 호재 있... | 채무인수 리스크 털어낸 웰크론… 부가장갑·자회사 업고 재평가 노린다

### 8. 한텍 (098070)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **142.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.75**
- Adjusted recommendation score: **132.58**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 3, success rate: 0.00%, avg next close: -0.73%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.68%
- Next close return data: -0.88%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Negative keyword count is 1. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.75 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 핀릿 “웰크론, 고부가 방산 소재기업으로 재평가…2029년 방산 매출 50... | 태양광·연료전지 매물 쏟아졌다…우진엔텍·비에이치아이 무슨 호재 있... | 채무인수 리스크 털어낸 웰크론… 부가장갑·자회사 업고 재평가 노린다

### 9. 한텍 (098070)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **142.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.75**
- Adjusted recommendation score: **132.58**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 3, success rate: 0.00%, avg next close: -0.73%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.68%
- Next close return data: -0.88%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Negative keyword count is 1. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.75 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 핀릿 “웰크론, 고부가 방산 소재기업으로 재평가…2029년 방산 매출 50... | 태양광·연료전지 매물 쏟아졌다…우진엔텍·비에이치아이 무슨 호재 있... | 채무인수 리스크 털어낸 웰크론… 부가장갑·자회사 업고 재평가 노린다

### 10. 한텍 (098070)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **142.00**
- Error-note adjustment score: **-0.67**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.75**
- Adjusted recommendation score: **132.58**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 3, success rate: 0.00%, avg next close: -0.73%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.68%
- Next close return data: -0.88%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Negative keyword count is 1. Historical error notes subtracted 0.67 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.75 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 핀릿 “웰크론, 고부가 방산 소재기업으로 재평가…2029년 방산 매출 50... | 태양광·연료전지 매물 쏟아졌다…우진엔텍·비에이치아이 무슨 호재 있... | 채무인수 리스크 털어낸 웰크론… 부가장갑·자회사 업고 재평가 노린다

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
