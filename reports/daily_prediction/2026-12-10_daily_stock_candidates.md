# Daily Stock Candidate Report - 2026-12-10

Generated at: 2026-12-10 11:00:10

ML dataset: `data/processed/ml_dataset_20261210.csv`

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Method

Candidates are ranked using a rule-based score that combines event score, news sentiment, news attention, prediction direction, simple risk filters, historical confidence adjustments, event-type performance adjustments, and stock-specific historical pattern adjustments.

## Stock-Specific Pattern Adjustment

The recommender now applies a stock-specific historical adjustment. Stocks with relatively positive historical reactions can receive a small positive adjustment, while stocks with weak historical reactions can receive a conservative penalty.

| Stock | Company | Total | Evaluated | Success Rate | Avg Next Close | Pattern Label | Stock Adj |
|---|---|---:|---:|---:|---:|---|---:|
| 950260 | 인제니아테라퓨틱스 | 9 | 9 | 100.00% | 3.04% | relatively_positive_history | 9.00 |
| 200130 | 콜마비앤에이치 | 15 | 15 | 100.00% | 3.14% | relatively_positive_history | 9.00 |
| 037350 | 성도이엔지 | 3 | 3 | 100.00% | 3.87% | relatively_positive_history | 9.00 |
| 365330 | 에스와이스틸텍 | 3 | 3 | 100.00% | 4.62% | relatively_positive_history | 9.00 |
| 122830 | 원포유 | 9 | 9 | 100.00% | 6.26% | relatively_positive_history | 9.00 |
| 290740 | 액트로 | 13 | 13 | 100.00% | 3.13% | relatively_positive_history | 9.00 |
| 010170 | 대한광통신 | 46 | 46 | 100.00% | 3.06% | relatively_positive_history | 9.00 |
| 052460 | 아이크래프트 | 12 | 12 | 100.00% | 3.50% | relatively_positive_history | 9.00 |
| 012030 | DB | 3 | 3 | 100.00% | 7.97% | relatively_positive_history | 9.00 |
| 424870 | 이뮨온시아 | 10 | 10 | 100.00% | 16.52% | relatively_positive_history | 9.00 |
| 475460 | 미트박스 | 13 | 13 | 100.00% | 5.44% | relatively_positive_history | 9.00 |
| 006280 | 녹십자 | 14 | 14 | 92.86% | 3.72% | relatively_positive_history | 8.88 |

## Event-Type Success Rate Adjustment

The recommender also applies event-type performance adjustments based on historical success rates and average next-day returns.

| Event Type | Total | Evaluated | Success Rate | Avg Next Close | Total Adj |
|---|---:|---:|---:|---:|---:|
| merger | 1206 | 1045 | 46.99% | 4.19% | 4.00 |
| convertible_bond | 2001 | 1628 | 57.06% | 0.37% | 3.00 |
| investment_decision | 782 | 655 | 47.18% | 0.16% | 0.00 |
| bonus_issue | 167 | 160 | 54.37% | 0.81% | 0.00 |
| paid_in_capital_increase | 3648 | 3066 | 54.17% | -0.06% | 0.00 |
| lawsuit | 854 | 711 | 52.88% | -0.23% | 0.00 |
| disclosure_violation | 260 | 186 | 43.55% | -0.93% | -3.00 |
| bond_with_warrant | 184 | 172 | 37.21% | 0.21% | -3.00 |
| supply_contract | 2495 | 2100 | 40.48% | -0.44% | -3.00 |
| major_shareholder_change | 3949 | 3256 | 39.83% | -0.43% | -3.00 |
| spin_off | 188 | 152 | 34.87% | 0.79% | -6.00 |
| earnings_guidance | 113 | 102 | 27.45% | -1.52% | -8.00 |

## Error-Note Learning Adjustment

The recommender also reads past error notes and applies event-type level confidence adjustments from `confidence_adjustment` values.

| Event Type | Notes | Success | Failure | Pending | Adjustment |
|---|---:|---:|---:|---:|---:|
| convertible_bond | 2001 | 929 | 699 | 373 | 1.27 |
| paid_in_capital_increase | 3648 | 1661 | 1405 | 582 | 1.12 |
| lawsuit | 854 | 376 | 335 | 143 | 1.02 |
| bonus_issue | 167 | 87 | 73 | 7 | 0.38 |
| disclosure_violation | 260 | 81 | 105 | 74 | 0.35 |
| bond_with_warrant | 184 | 64 | 108 | 12 | -0.02 |
| supply_contract | 2495 | 850 | 1250 | 395 | -0.61 |
| investment_decision | 782 | 309 | 346 | 127 | -1.12 |
| merger | 1206 | 491 | 554 | 161 | -1.18 |
| earnings_guidance | 113 | 28 | 74 | 11 | -1.29 |

## Positive Candidates

### 1. 미래컴퍼니 (049950)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **135.00**
- Error-note adjustment score: **-0.61**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.10**
- Adjusted recommendation score: **131.49**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 4, success rate: 50.00%, avg next close: 0.60%, pattern: not_enough_data
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: -0.08%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 9. Historical error notes subtracted 0.61 points. Event-type performance subtracted 3.00 points. Stock-specific history added 0.10 points. Stock pattern label is not_enough_data.
- Related news examples: 12월 9일 주식시장 주요공시 | [코스피·코스닥, 삼성전자 코오롱 한화오션 대신정보통신 미래컴퍼니 ... | [N2 모닝 경제 브리핑-12월 10일] 美 증시, 연준 매파 기조에도 3대 지수...

### 2. 에이디테크놀로지 (200710)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **125.00**
- Error-note adjustment score: **-0.61**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **6.92**
- Adjusted recommendation score: **128.31**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 3, success rate: 66.67%, avg next close: 1.37%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 4.27%
- Next close return data: -0.70%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Historical error notes subtracted 0.61 points. Event-type performance subtracted 3.00 points. Stock-specific history added 6.92 points. Stock pattern label is relatively_positive_history.
- Related news examples: [부음] 박준규(에이디테크놀로지 대표이사) 씨 부친상 | TSMC 디자인하우스·AI 반도체 IP 부각… 에이직랜드·오픈엣지테크놀로... | [특징주] 오픈엣지테크놀로지, 온디바이스 AI 테마 강세·AI 업종 투심 개...

### 3. 액트로 (290740)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **117.00**
- Error-note adjustment score: **0.38**
- Event-type performance adjustment score: **0.00**
- Stock-specific pattern adjustment score: **9.00**
- Adjusted recommendation score: **126.38**
- Risk level: **LOW**
- Event type: `bonus_issue`
- Stock-specific evaluated cases: 13, success rate: 100.00%, avg next close: 3.13%, pattern: relatively_positive_history
- Disclosure title: 권리락              (무상증자)
- Next open return data: 4.02%
- Next close return data: 7.43%
- Reason: Event type is bonus_issue. Initial direction is positive. Event score is 60. News attention score is 5. News sentiment score is 8. Negative keyword count is 1. Historical error notes added 0.38 points. Event-type performance did not change the score. Stock-specific history added 9.00 points. Stock pattern label is relatively_positive_history.
- Related news examples: "스마트팩토리·자동화 수요 확대"... 레인보우로보틱스·두산로보틱스... | [특징주] 해성에어로보틱스, 고정밀 사이클로이드 감속기 기술력 부각되... | [특징주] 액트로, 자율주행·휴머노이드 자동화 설비 투자 부각되며 매...

### 4. 녹십자 (006280)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **-0.61**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **8.88**
- Adjusted recommendation score: **125.27**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 14, success rate: 92.86%, avg next close: 3.72%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.08%
- Next close return data: -0.72%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Historical error notes subtracted 0.61 points. Event-type performance subtracted 3.00 points. Stock-specific history added 8.88 points. Stock pattern label is relatively_positive_history.
- Related news examples: [현장] "이대로면 200일 개발 불가능"…mRNA 업계, 플랫폼 단위 심사 촉... | 의수협, 제3회 제약무역인의 밤 행사 개최 | GC녹십자, 중국 수출계약 424억원 줄었다···현지 공급 확대 제동 걸렸...

### 5. 다스코 (058730)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **125.00**
- Error-note adjustment score: **-0.61**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.51**
- Adjusted recommendation score: **123.90**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 17, success rate: 58.82%, avg next close: -0.68%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: -0.90%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Historical error notes subtracted 0.61 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.51 points. Stock pattern label is relatively_positive_history.
- Related news examples: [취재석] 호남 반도체 시대의 초석을 놓다…한상원 광주상의 회장 향후... | 12월 9일 주식시장 주요공시 | [코스피·코스닥, 삼성전자 코오롱 한화오션 대신정보통신 미래컴퍼니 ...

### 6. 알체라 (347860)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **122.00**
- Error-note adjustment score: **-0.61**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.50**
- Adjusted recommendation score: **123.89**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 1, success rate: 100.00%, avg next close: 3.83%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: 1.50%
- Next close return data: 3.83%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Negative keyword count is 1. Historical error notes subtracted 0.61 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.50 points. Stock pattern label is relatively_positive_history.
- Related news examples: 12월 9일 주식시장 주요공시 | [N2 모닝 경제 브리핑-12월 10일] 美 증시, 연준 매파 기조에도 3대 지수... | 현대약품 상한가·에스투더블유 25% 급등

### 7. 한진중공업홀딩스 (003480)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **115.00**
- Error-note adjustment score: **-0.61**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **4.00**
- Adjusted recommendation score: **115.39**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 2, success rate: 100.00%, avg next close: 1.03%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: -0.11%
- Next close return data: 0.64%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 5. Historical error notes subtracted 0.61 points. Event-type performance subtracted 3.00 points. Stock-specific history added 4.00 points. Stock pattern label is relatively_positive_history.
- Related news examples: 12월 9일 주식시장 주요공시 | 지주사 주가 들썩… 금융·에너지·산업재까지 매수 확산 | 임직원 기업인수와 종업원지주제의 가능성과 과제

### 8. 코오롱 (002020)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **110.00**
- Error-note adjustment score: **-0.61**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **6.95**
- Adjusted recommendation score: **113.34**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 64, success rate: 73.44%, avg next close: 2.10%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: 0.67%
- Next close return data: 3.37%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 4. Historical error notes subtracted 0.61 points. Event-type performance subtracted 3.00 points. Stock-specific history added 6.95 points. Stock pattern label is relatively_positive_history.
- Related news examples: 코오롱인더, 전자재료 사업부문 IMM PE에 매각…2208억 규모 | 코오롱인더스트리, 전자재료 사업 2208억원에 매각…IMM PE와 본계약 체... | 코오롱인더, 범용 전자재료 사업부문 2200억에 사모펀드에 매각

### 9. 코오롱 (002020)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **110.00**
- Error-note adjustment score: **-0.61**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **6.95**
- Adjusted recommendation score: **113.34**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 64, success rate: 73.44%, avg next close: 2.10%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: 0.67%
- Next close return data: 3.37%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 4. Historical error notes subtracted 0.61 points. Event-type performance subtracted 3.00 points. Stock-specific history added 6.95 points. Stock pattern label is relatively_positive_history.
- Related news examples: 코오롱인더, 전자재료 사업부문 IMM PE에 매각…2208억 규모 | 코오롱인더스트리, 전자재료 사업 2208억원에 매각…IMM PE와 본계약 체... | 코오롱인더, 범용 전자재료 사업부문 2200억에 사모펀드에 매각

### 10. 에코심플렉스 (038870)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **109.00**
- Error-note adjustment score: **-0.61**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.17**
- Adjusted recommendation score: **110.56**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 6, success rate: 66.67%, avg next close: 0.44%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: -2.40%
- Next close return data: 0.59%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 5. Negative keyword count is 2. Historical error notes subtracted 0.61 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.17 points. Stock pattern label is relatively_positive_history.
- Related news examples: 12월 9일 주식시장 주요공시 | [이넷뉴스 브랜드평판] 씨에스윈드, 에너지장비 상장기업 12월 1위···비... | 태양광·연료전지 매물 쏟아졌다…우진엔텍·비에이치아이 무슨 호재 있...

## Volatile Watchlist

No candidates in this section.

## General Watchlist

No candidates in this section.

## Risk / Avoid Review List

### 1. 동아지질 (028100)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **94.00**
- Error-note adjustment score: **-0.61**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.74**
- Adjusted recommendation score: **87.65**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 16, success rate: 43.75%, avg next close: -0.57%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -0.87%
- Next close return data: -0.56%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 2. Negative keyword count is 2. Historical error notes subtracted 0.61 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.74 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [Biz&Law] 동아지질, 싱가포르 직원 뇌물 사건 잇따라 | 오늘의 메모[12월 11일] | 12월 9일 주식시장 주요공시

### 2. 동아지질 (028100)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **94.00**
- Error-note adjustment score: **-0.61**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.74**
- Adjusted recommendation score: **87.65**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 16, success rate: 43.75%, avg next close: -0.57%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -0.87%
- Next close return data: -0.56%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 2. Negative keyword count is 2. Historical error notes subtracted 0.61 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.74 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [Biz&Law] 동아지질, 싱가포르 직원 뇌물 사건 잇따라 | 오늘의 메모[12월 11일] | 12월 9일 주식시장 주요공시

### 3. 한화오션 (042660)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **99.00**
- Error-note adjustment score: **-0.61**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.25**
- Adjusted recommendation score: **90.14**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 23, success rate: 34.78%, avg next close: -0.37%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 2.71%
- Next close return data: 0.97%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 3. Negative keyword count is 2. Historical error notes subtracted 0.61 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.25 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 한화오션·오넥스 손잡은 3국 조선 협력, 남유럽 거점 구상 본격화 | 에너지 안보 훈풍에… 한화오션, 이틀 만 3.7조 수주 | [사설] 사회대통합위 권고, 도정 반영으로 이어져야

### 4. 유신 (054930)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **100.00**
- Error-note adjustment score: **-0.61**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.53**
- Adjusted recommendation score: **90.86**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 6, success rate: 16.67%, avg next close: -0.13%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.77%
- Next close return data: -1.03%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 2. Historical error notes subtracted 0.61 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.53 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 대구시, 신공항 배후 705만㎡ ‘글로벌 첨단산업 거점’ 조성 추진 | 2026~2027 한국인의 선택《조희대 탄핵》… 이것이냐, 저것이냐? [류근일... | TK공항 배후지 ‘경제자유구역’ 수립 착수…반도체·방산 거점 조성

### 5. 오브젠 (417860)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **91.00**
- Error-note adjustment score: **-0.61**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **6.00**
- Adjusted recommendation score: **93.39**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 3, success rate: 100.00%, avg next close: 0.65%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -3.55%
- Next close return data: 0.53%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 2. Negative keyword count is 3. Historical error notes subtracted 0.61 points. Event-type performance subtracted 3.00 points. Stock-specific history added 6.00 points. Stock pattern label is relatively_positive_history.
- Related news examples: 12월 9일 주식시장 주요공시 | [개장 전 주요 공시] 와이지-원·피노·OCI·SK케미칼 등 | ['클릭' 증시] 엔비디아 GPU 中 밀반출 '연결고리' 추가 기소

### 6. 코오롱글로벌 (003070)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **100.00**
- Error-note adjustment score: **-0.61**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.60**
- Adjusted recommendation score: **93.79**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 53, success rate: 43.40%, avg next close: 0.36%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -1.21%
- Next close return data: -0.84%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 2. Historical error notes subtracted 0.61 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.60 points. Stock pattern label is weak_historical_reaction.
- Related news examples: IMM PE, 코오롱 소재 사업부 인수…SPA 체결 [시그널] | 코오롱그룹, 장애인스포츠단 ‘우수선수 포상식’ 개최 | 독바위역세권·전농12구역 재개발 시공사 입찰 불발

### 7. 코오롱글로벌 (003070)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **100.00**
- Error-note adjustment score: **-0.61**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.60**
- Adjusted recommendation score: **93.79**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 53, success rate: 43.40%, avg next close: 0.36%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -1.21%
- Next close return data: -0.84%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 2. Historical error notes subtracted 0.61 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.60 points. Stock pattern label is weak_historical_reaction.
- Related news examples: IMM PE, 코오롱 소재 사업부 인수…SPA 체결 [시그널] | 코오롱그룹, 장애인스포츠단 ‘우수선수 포상식’ 개최 | 독바위역세권·전농12구역 재개발 시공사 입찰 불발

### 8. 인스웨이브 (450520)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **102.00**
- Error-note adjustment score: **-0.61**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-1.20**
- Adjusted recommendation score: **97.19**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 5, success rate: 40.00%, avg next close: 1.29%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 5.19%
- Next close return data: 3.07%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 3. Negative keyword count is 1. Historical error notes subtracted 0.61 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 1.20 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 인스웨이브, KOTRA 일본 지자체 AX 밋업서 '웹스퀘어 AI' 제안 | 12월 9일 주식시장 주요공시 | [공시] 12월 10일, 코스닥 상장사 73개 종목 자사주 매수 신청

### 9. 우리기술 (032820)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **110.00**
- Error-note adjustment score: **-0.61**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-8.72**
- Adjusted recommendation score: **97.67**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 9, success rate: 11.11%, avg next close: -4.30%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 3.49%
- Next close return data: 2.48%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 4. Historical error notes subtracted 0.61 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 8.72 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 향기로 되찾는 인간 고유의 감각…더프트앤도프트, 대한민국 웰니스 브... | '제2우주센터 고흥 유치' 공은 누구에…통합특별시 '시험대' | 美 ‘반도체 3법’ 불똥 튄 ASML “중국 자립만 돕는다” 반발

### 10. 신원종합개발 (017000)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **116.00**
- Error-note adjustment score: **-0.61**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-7.36**
- Adjusted recommendation score: **105.03**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 5, success rate: 0.00%, avg next close: -2.43%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.48%
- Next close return data: -0.48%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Negative keyword count is 3. Historical error notes subtracted 0.61 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 7.36 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 12월 9일 주식시장 주요공시 | 12월 재개발·재건축 시공자 선정 동향(2026.11.23.~2026.12.20.) | 건설업종 거래대금 513억원 돌파… DL이앤씨·IPARK현대산업개발 상승랠...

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
