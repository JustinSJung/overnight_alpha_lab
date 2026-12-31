# Daily Stock Candidate Report - 2026-12-31

Generated at: 2026-12-31 03:34:07

ML dataset: `data/processed/ml_dataset_20261231.csv`

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Method

Candidates are ranked using a rule-based score that combines event score, news sentiment, news attention, prediction direction, simple risk filters, historical confidence adjustments, event-type performance adjustments, and stock-specific historical pattern adjustments.

## Stock-Specific Pattern Adjustment

The recommender now applies a stock-specific historical adjustment. Stocks with relatively positive historical reactions can receive a small positive adjustment, while stocks with weak historical reactions can receive a conservative penalty.

| Stock | Company | Total | Evaluated | Success Rate | Avg Next Close | Pattern Label | Stock Adj |
|---|---|---:|---:|---:|---:|---|---:|
| 475460 | 미트박스 | 13 | 13 | 100.00% | 5.44% | relatively_positive_history | 9.00 |
| 365330 | 에스와이스틸텍 | 3 | 3 | 100.00% | 4.62% | relatively_positive_history | 9.00 |
| 950260 | 인제니아테라퓨틱스 | 9 | 9 | 100.00% | 3.04% | relatively_positive_history | 9.00 |
| 122830 | 원포유 | 9 | 9 | 100.00% | 6.26% | relatively_positive_history | 9.00 |
| 424870 | 이뮨온시아 | 10 | 10 | 100.00% | 16.52% | relatively_positive_history | 9.00 |
| 037350 | 성도이엔지 | 3 | 3 | 100.00% | 3.87% | relatively_positive_history | 9.00 |
| 290740 | 액트로 | 13 | 13 | 100.00% | 3.13% | relatively_positive_history | 9.00 |
| 010170 | 대한광통신 | 46 | 46 | 100.00% | 3.06% | relatively_positive_history | 9.00 |
| 012030 | DB | 3 | 3 | 100.00% | 7.97% | relatively_positive_history | 9.00 |
| 006280 | 녹십자 | 14 | 14 | 92.86% | 3.72% | relatively_positive_history | 8.88 |
| 161000 | 애경케미칼 | 25 | 25 | 92.00% | 3.49% | relatively_positive_history | 8.86 |
| 052460 | 아이크래프트 | 14 | 12 | 100.00% | 3.50% | relatively_positive_history | 8.86 |

## Event-Type Success Rate Adjustment

The recommender also applies event-type performance adjustments based on historical success rates and average next-day returns.

| Event Type | Total | Evaluated | Success Rate | Avg Next Close | Total Adj |
|---|---:|---:|---:|---:|---:|
| merger | 1468 | 1270 | 47.17% | 3.60% | 4.00 |
| convertible_bond | 2536 | 2097 | 56.89% | 0.06% | 3.00 |
| bonus_issue | 218 | 203 | 47.78% | 0.38% | 0.00 |
| bond_with_warrant | 220 | 201 | 45.77% | -0.55% | 0.00 |
| paid_in_capital_increase | 4412 | 3668 | 54.77% | -0.24% | 0.00 |
| investment_decision | 980 | 808 | 48.39% | 0.07% | 0.00 |
| lawsuit | 937 | 768 | 53.26% | -0.37% | 0.00 |
| disclosure_violation | 282 | 205 | 41.95% | -0.78% | -3.00 |
| spin_off | 217 | 173 | 37.57% | 0.77% | -3.00 |
| major_shareholder_change | 5150 | 4147 | 42.42% | -0.52% | -3.00 |
| supply_contract | 3546 | 2772 | 39.47% | -0.40% | -3.00 |
| earnings_guidance | 128 | 109 | 27.52% | -1.39% | -8.00 |

## Error-Note Learning Adjustment

The recommender also reads past error notes and applies event-type level confidence adjustments from `confidence_adjustment` values.

| Event Type | Notes | Success | Failure | Pending | Adjustment |
|---|---:|---:|---:|---:|---:|
| convertible_bond | 2536 | 1193 | 904 | 439 | 1.28 |
| paid_in_capital_increase | 4412 | 2009 | 1659 | 744 | 1.15 |
| lawsuit | 937 | 409 | 359 | 169 | 1.03 |
| bond_with_warrant | 220 | 92 | 109 | 19 | 0.60 |
| disclosure_violation | 282 | 86 | 119 | 77 | 0.26 |
| bonus_issue | 218 | 97 | 106 | 15 | -0.17 |
| supply_contract | 3546 | 1094 | 1678 | 774 | -0.63 |
| investment_decision | 980 | 391 | 417 | 172 | -0.98 |
| merger | 1468 | 599 | 671 | 198 | -1.16 |
| earnings_guidance | 128 | 30 | 79 | 19 | -1.18 |

## Positive Candidates

### 1. 지엔씨에너지 (119850)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **175.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **6.72**
- Adjusted recommendation score: **178.09**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 6, success rate: 66.67%, avg next close: 2.92%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 17. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history added 6.72 points. Stock pattern label is relatively_positive_history.
- Related news examples: 30일 기업 주요 공시… SK하이닉스 9조3135억 장비·삼성SDI 1조821억 지분... | [코스닥 기관] 에코프로비엠·에코프로 쌍끌이 매수…2차전지株에 뭉칫... | 기업공시 [12월 30일]

### 2. 코오롱 (002020)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **150.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **6.93**
- Adjusted recommendation score: **153.30**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 76, success rate: 75.00%, avg next close: 2.33%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 12. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history added 6.93 points. Stock pattern label is relatively_positive_history.
- Related news examples: 시지메드텍, CDMO·자체 의료기기 '투트랙' 성장 전략 본격화 | 시지메드텍 리젠허브, 인체조직·의료기기 생산체계 마련 | [위클리오늘] 올해 노도강 아파트값 11~13%대 상승···강남·서초는 하...

### 3. 코오롱 (002020)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **150.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **6.93**
- Adjusted recommendation score: **153.30**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 76, success rate: 75.00%, avg next close: 2.33%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 12. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history added 6.93 points. Stock pattern label is relatively_positive_history.
- Related news examples: 시지메드텍, CDMO·자체 의료기기 '투트랙' 성장 전략 본격화 | 시지메드텍 리젠허브, 인체조직·의료기기 생산체계 마련 | [위클리오늘] 올해 노도강 아파트값 11~13%대 상승···강남·서초는 하...

### 4. 코오롱 (002020)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **150.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **6.93**
- Adjusted recommendation score: **153.30**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 76, success rate: 75.00%, avg next close: 2.33%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 12. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history added 6.93 points. Stock pattern label is relatively_positive_history.
- Related news examples: 시지메드텍, CDMO·자체 의료기기 '투트랙' 성장 전략 본격화 | 시지메드텍 리젠허브, 인체조직·의료기기 생산체계 마련 | [위클리오늘] 올해 노도강 아파트값 11~13%대 상승···강남·서초는 하...

### 5. 코오롱 (002020)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **150.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **6.93**
- Adjusted recommendation score: **153.30**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 76, success rate: 75.00%, avg next close: 2.33%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 12. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history added 6.93 points. Stock pattern label is relatively_positive_history.
- Related news examples: 시지메드텍, CDMO·자체 의료기기 '투트랙' 성장 전략 본격화 | 시지메드텍 리젠허브, 인체조직·의료기기 생산체계 마련 | [위클리오늘] 올해 노도강 아파트값 11~13%대 상승···강남·서초는 하...

### 6. 코오롱 (002020)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **150.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **6.93**
- Adjusted recommendation score: **153.30**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 76, success rate: 75.00%, avg next close: 2.33%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 12. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history added 6.93 points. Stock pattern label is relatively_positive_history.
- Related news examples: 시지메드텍, CDMO·자체 의료기기 '투트랙' 성장 전략 본격화 | 시지메드텍 리젠허브, 인체조직·의료기기 생산체계 마련 | [위클리오늘] 올해 노도강 아파트값 11~13%대 상승···강남·서초는 하...

### 7. 코오롱 (002020)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **150.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **6.93**
- Adjusted recommendation score: **153.30**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 76, success rate: 75.00%, avg next close: 2.33%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 12. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history added 6.93 points. Stock pattern label is relatively_positive_history.
- Related news examples: 시지메드텍, CDMO·자체 의료기기 '투트랙' 성장 전략 본격화 | 시지메드텍 리젠허브, 인체조직·의료기기 생산체계 마련 | [위클리오늘] 올해 노도강 아파트값 11~13%대 상승···강남·서초는 하...

### 8. 코오롱 (002020)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **150.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **6.93**
- Adjusted recommendation score: **153.30**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 76, success rate: 75.00%, avg next close: 2.33%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 12. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history added 6.93 points. Stock pattern label is relatively_positive_history.
- Related news examples: 시지메드텍, CDMO·자체 의료기기 '투트랙' 성장 전략 본격화 | 시지메드텍 리젠허브, 인체조직·의료기기 생산체계 마련 | [위클리오늘] 올해 노도강 아파트값 11~13%대 상승···강남·서초는 하...

### 9. 코오롱 (002020)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **150.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **6.93**
- Adjusted recommendation score: **153.30**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 76, success rate: 75.00%, avg next close: 2.33%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 12. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history added 6.93 points. Stock pattern label is relatively_positive_history.
- Related news examples: 시지메드텍, CDMO·자체 의료기기 '투트랙' 성장 전략 본격화 | 시지메드텍 리젠허브, 인체조직·의료기기 생산체계 마련 | [위클리오늘] 올해 노도강 아파트값 11~13%대 상승···강남·서초는 하...

### 10. 나인테크 (267320)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **155.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.06**
- Adjusted recommendation score: **151.43**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 2, success rate: 50.00%, avg next close: -0.37%, pattern: not_enough_data
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 13. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history added 0.06 points. Stock pattern label is not_enough_data.
- Related news examples: 올해 마지막 달군 '2차전지'···中 공급 조절, 반사이익 기대 | "배터리 셀 말고 기계에 먼저 실탄 꽂혔다"…연말 마지막 2차전지 주도... | 유럽 ESS 시장 문 열린다… 애경케미칼·나인테크도 수혜 부각

## Volatile Watchlist

No candidates in this section.

## General Watchlist

No candidates in this section.

## Risk / Avoid Review List

### 1. 동원개발 (013120)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **135.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-7.25**
- Adjusted recommendation score: **124.12**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 4, success rate: 0.00%, avg next close: -1.99%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 9. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 7.25 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 주진·흥등지구 도시개발사업 준공 1년 연장 | 정부, 핵잠 개발 속도낸다… “내년 상세설계·건조 착수” | 입찰보증금 30억 낮춰도 건설사 '외면'…부산 연산11구역 세 번째 유찰

### 2. HD현대일렉트릭 (267260)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **130.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.25**
- Adjusted recommendation score: **124.12**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 1, success rate: 0.00%, avg next close: -0.74%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.25 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 반도체 넘어 전력·조선까지 번진 AI 특수…수익성 검증 ‘시험대’ [Ah... | 변압기 호황 2막…HD현대일렉·효성重·LS일렉, 영업익 4조 시대 | HD현대 정기선 "새해 화두는 '시장·AI·안전'…中 추격에 주도권 내줄 ...

### 3. 아스트 (067390)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.60**
- Adjusted recommendation score: **130.77**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 4, success rate: 0.00%, avg next close: 0.53%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.60 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 무한대·스트레인저 댄 헤븐 등, 새해 함께할 1월 기대작 | 항공유 부담 낮아지면 누가 웃나…대한항공·진에어 실적 기대 | 덩치 키우기 멈추고 '실속' 챙기는 유암코... 2~3년 뒤의 성과 준비

### 4. 일성건설 (013360)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **145.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-6.69**
- Adjusted recommendation score: **134.68**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 20, success rate: 35.00%, avg next close: -2.90%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 6.69 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 12월 28일 주식시장 주요공시 | [코스피·코스닥,현대로템 한화오션 브이엠 SNT에너지 IPARK현대산업개발... | [N2 모닝 경제 브리핑-12월 29일] 美 증시, 쿠바 공습·반도체 수출규제...

### 5. 에코프로에이치엔 (383310)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **150.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.44**
- Adjusted recommendation score: **140.93**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 11, success rate: 27.27%, avg next close: 0.09%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 12. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.44 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 에코프로 4형제 연말 동반 급등…2027년은 이차전지의 시간이 될까 | 개미들 버티길 잘했네…"8만원 주식이 11만원 됐다" 환호 [분석+] | 에코프로 "전고체·반도체·ESS사업 확장… 내년 흑자 굳힌다"

### 6. 비아트론 (141000)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **146.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.45**
- Adjusted recommendation score: **147.82**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 4, success rate: 75.00%, avg next close: 0.09%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 13. Negative keyword count is 3. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.45 points. Stock pattern label is relatively_positive_history.
- Related news examples: 구형 패널 시대는 끝났다…OLED 설비 투자에 아이컴포넌트·미래나노텍... | 이노테크·아이컴포넌트 주가 신바람…디스플레이 장비주는 차익실현 | OLEDoS 시장 확대 기대…디스플레이 부품주에도 훈풍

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
