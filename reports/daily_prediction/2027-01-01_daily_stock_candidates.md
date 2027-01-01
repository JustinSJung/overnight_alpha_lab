# Daily Stock Candidate Report - 2027-01-01

Generated at: 2027-01-01 03:25:25

ML dataset: `data/processed/ml_dataset_20270101.csv`

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Method

Candidates are ranked using a rule-based score that combines event score, news sentiment, news attention, prediction direction, simple risk filters, historical confidence adjustments, event-type performance adjustments, and stock-specific historical pattern adjustments.

## Stock-Specific Pattern Adjustment

The recommender now applies a stock-specific historical adjustment. Stocks with relatively positive historical reactions can receive a small positive adjustment, while stocks with weak historical reactions can receive a conservative penalty.

| Stock | Company | Total | Evaluated | Success Rate | Avg Next Close | Pattern Label | Stock Adj |
|---|---|---:|---:|---:|---:|---|---:|
| 950260 | 인제니아테라퓨틱스 | 9 | 9 | 100.00% | 3.04% | relatively_positive_history | 9.00 |
| 037350 | 성도이엔지 | 3 | 3 | 100.00% | 3.87% | relatively_positive_history | 9.00 |
| 290740 | 액트로 | 13 | 13 | 100.00% | 3.13% | relatively_positive_history | 9.00 |
| 012030 | DB | 3 | 3 | 100.00% | 7.97% | relatively_positive_history | 9.00 |
| 365330 | 에스와이스틸텍 | 3 | 3 | 100.00% | 4.62% | relatively_positive_history | 9.00 |
| 122830 | 원포유 | 9 | 9 | 100.00% | 6.26% | relatively_positive_history | 9.00 |
| 010170 | 대한광통신 | 46 | 46 | 100.00% | 3.06% | relatively_positive_history | 9.00 |
| 424870 | 이뮨온시아 | 10 | 10 | 100.00% | 16.52% | relatively_positive_history | 9.00 |
| 475460 | 미트박스 | 13 | 13 | 100.00% | 5.44% | relatively_positive_history | 9.00 |
| 006280 | 녹십자 | 14 | 14 | 92.86% | 3.72% | relatively_positive_history | 8.88 |
| 052460 | 아이크래프트 | 14 | 12 | 100.00% | 3.50% | relatively_positive_history | 8.86 |
| 161000 | 애경케미칼 | 25 | 25 | 92.00% | 3.49% | relatively_positive_history | 8.86 |

## Event-Type Success Rate Adjustment

The recommender also applies event-type performance adjustments based on historical success rates and average next-day returns.

| Event Type | Total | Evaluated | Success Rate | Avg Next Close | Total Adj |
|---|---:|---:|---:|---:|---:|
| merger | 1512 | 1270 | 47.17% | 3.60% | 4.00 |
| convertible_bond | 2566 | 2097 | 56.89% | 0.06% | 3.00 |
| bonus_issue | 218 | 203 | 47.78% | 0.38% | 0.00 |
| bond_with_warrant | 220 | 201 | 45.77% | -0.55% | 0.00 |
| paid_in_capital_increase | 4433 | 3668 | 54.77% | -0.24% | 0.00 |
| investment_decision | 988 | 808 | 48.39% | 0.07% | 0.00 |
| lawsuit | 941 | 768 | 53.26% | -0.37% | 0.00 |
| disclosure_violation | 282 | 205 | 41.95% | -0.78% | -3.00 |
| spin_off | 217 | 173 | 37.57% | 0.77% | -3.00 |
| major_shareholder_change | 5166 | 4147 | 42.42% | -0.52% | -3.00 |
| supply_contract | 3696 | 2772 | 39.47% | -0.40% | -3.00 |
| earnings_guidance | 129 | 109 | 27.52% | -1.39% | -8.00 |

## Error-Note Learning Adjustment

The recommender also reads past error notes and applies event-type level confidence adjustments from `confidence_adjustment` values.

| Event Type | Notes | Success | Failure | Pending | Adjustment |
|---|---:|---:|---:|---:|---:|
| convertible_bond | 2566 | 1193 | 904 | 469 | 1.27 |
| paid_in_capital_increase | 4433 | 2009 | 1659 | 765 | 1.14 |
| lawsuit | 941 | 409 | 359 | 173 | 1.03 |
| bond_with_warrant | 220 | 92 | 109 | 19 | 0.60 |
| disclosure_violation | 282 | 86 | 119 | 77 | 0.26 |
| bonus_issue | 218 | 97 | 106 | 15 | -0.17 |
| supply_contract | 3696 | 1094 | 1678 | 924 | -0.60 |
| investment_decision | 988 | 391 | 417 | 180 | -0.98 |
| merger | 1512 | 599 | 671 | 242 | -1.13 |
| earnings_guidance | 129 | 30 | 79 | 20 | -1.17 |

## Positive Candidates

### 1. 두산퓨얼셀 (336260)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **235.00**
- Error-note adjustment score: **-0.60**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.62**
- Adjusted recommendation score: **237.02**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 43, success rate: 86.05%, avg next close: -0.06%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 29. Historical error notes subtracted 0.60 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.62 points. Stock pattern label is relatively_positive_history.
- Related news examples: 두산 박정원 회장 "AI 시대 기회 잡자"…적기 투자·실행 강조 | [2027 신년사] 박정원 두산 회장 "적기 투자로 AI 시대 성장기반 공고히... | 박정원의 '적기 투자'···3대 사업축에 힘 싣고 AI 시대 성장기반 다진...

### 2. 노타 (486990)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.60**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **1.38**
- Adjusted recommendation score: **137.78**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 2, success rate: 50.00%, avg next close: 1.17%, pattern: not_enough_data
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.60 points. Event-type performance subtracted 3.00 points. Stock-specific history added 1.38 points. Stock pattern label is not_enough_data.
- Related news examples: 강원에너지 44.3%·바이넥스 42.4% 누적 상승 | 노타, 삼성전자와 AI 소프트웨어 개발·공급계약 체결 | [2026 VC 리그테이블] [회수] 상반기 2932억 챙긴 인터베스트…KB 추격 뿌...

### 3. 위드텍 (348350)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **117.00**
- Error-note adjustment score: **-0.60**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **6.75**
- Adjusted recommendation score: **120.15**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 3, success rate: 66.67%, avg next close: 1.21%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Negative keyword count is 1. Historical error notes subtracted 0.60 points. Event-type performance subtracted 3.00 points. Stock-specific history added 6.75 points. Stock pattern label is relatively_positive_history.
- Related news examples: [코스피·코스닥, 대우건설 삼성SDI HD현대일렉트릭 포스코퓨처엠 삼성... | [N2 모닝 경제 브리핑-12월 31일] 美 증시, AI 투자 불안·긴축 우려에 3... | 위드텍, 34억 규모 반도체 설비 유지보수 위탁 계약

### 4. 효성화학 (298000)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **115.00**
- Error-note adjustment score: **-0.60**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **7.30**
- Adjusted recommendation score: **118.70**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 4, success rate: 100.00%, avg next close: 2.22%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 5. Historical error notes subtracted 0.60 points. Event-type performance subtracted 3.00 points. Stock-specific history added 7.30 points. Stock pattern label is relatively_positive_history.
- Related news examples: [신년사] 조현준 효성그룹 회장, 전 업무에 AI 접목 주문…"AI 변화에 대... | [2027 it피플] 효성 조현준, AI 전력 호황에 그룹 수익구조 재편 박차 | [줌인] 조현준의 'AI 에이스'…효성, AI 시대 제조업 경쟁력 다시 짠다

### 5. 중앙첨단소재 (051980)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **-0.60**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.15**
- Adjusted recommendation score: **118.55**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 15, success rate: 66.67%, avg next close: -5.42%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Historical error notes subtracted 0.60 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.15 points. Stock pattern label is relatively_positive_history.
- Related news examples: 용인 반도체 36.8㎞ 물길 열렸다…이상일, 정부에 2단계 속도전 주문 | 안성시, 반도체 소부장 안성캠퍼스 산업단지계획 승인·고시 | 북한, 탄도미사일 요격 시험 성공 주장…김정은 “적들은 우리 능력 몰...

### 6. 중앙첨단소재 (051980)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **-0.60**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.15**
- Adjusted recommendation score: **118.55**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 15, success rate: 66.67%, avg next close: -5.42%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Historical error notes subtracted 0.60 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.15 points. Stock pattern label is relatively_positive_history.
- Related news examples: 용인 반도체 36.8㎞ 물길 열렸다…이상일, 정부에 2단계 속도전 주문 | 안성시, 반도체 소부장 안성캠퍼스 산업단지계획 승인·고시 | 북한, 탄도미사일 요격 시험 성공 주장…김정은 “적들은 우리 능력 몰...

### 7. 현대무벡스 (319400)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **115.00**
- Error-note adjustment score: **-0.60**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.00**
- Adjusted recommendation score: **116.40**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 1, success rate: 100.00%, avg next close: 3.51%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 5. Historical error notes subtracted 0.60 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.00 points. Stock pattern label is relatively_positive_history.
- Related news examples: 장인화·현정은·신동빈…'붉은 양의 해' 이끌 재계 인사는 | 2027년 ‘붉은 양’의 해… 한성숙부터 안유진까지, 세상을 움직이는 양... | 2027년 재계 빛낼 '양띠 경영인'…장인화·신동빈·현정은 등 활약 기대

### 8. 삼성물산 (028260)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **110.00**
- Error-note adjustment score: **-0.60**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.23**
- Adjusted recommendation score: **111.63**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 37, success rate: 70.27%, avg next close: 0.65%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 4. Historical error notes subtracted 0.60 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.23 points. Stock pattern label is relatively_positive_history.
- Related news examples: 이재용 신년 사장단 만찬 2일… 삼성 CES 2027서 휴머노이드 첫 공개 | [신년기획 / K뷰티·패션 성장 전략①] 세계로 뻗는 K뷰티·패션···외형... | 삼성바이오로직스 채용·연봉·복지… 존 림 대표와 순수 CDMO

### 9. 에이치브이엠 (295310)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **110.00**
- Error-note adjustment score: **-0.60**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.11**
- Adjusted recommendation score: **111.51**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 20, success rate: 65.00%, avg next close: 0.10%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 4. Historical error notes subtracted 0.60 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.11 points. Stock pattern label is relatively_positive_history.
- Related news examples: [주간 코스닥 기관] 에코프로 형제부터 대주전자재료까지…2차전지 소재... | [코스닥 기관] 에코프로비엠·에코프로 쌍끌이 매수…2차전지株에 뭉칫... | 대기권 재진입 열기 버티는 금속은 따로 있다…에이치브이엠이 쥔 '초고...

### 10. 하이즈항공 (221840)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **112.00**
- Error-note adjustment score: **-0.60**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.00**
- Adjusted recommendation score: **108.40**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 0, success rate: 0.00%, avg next close: 0.00%, pattern: mostly_pending
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 5. Negative keyword count is 1. Historical error notes subtracted 0.60 points. Event-type performance subtracted 3.00 points. Stock-specific history did not change the score. Stock pattern label is mostly_pending.
- Related news examples: 보잉·에어버스 공장 풀가동 예고?... 한국항공우주·한화에어로 수혜 ... | [데이터 뉴스룸] 운송업체 50곳 영업익 30% 넘게 늘어…HD현대중공업 1년... | 하늘길 여는 UAM 시장…항공 부품·통신 인프라株 노려라

## Volatile Watchlist

No candidates in this section.

## General Watchlist

No candidates in this section.

## Risk / Avoid Review List

### 1. 피엔티엠에스 (257370)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **109.00**
- Error-note adjustment score: **-0.60**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-4.00**
- Adjusted recommendation score: **101.40**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 2, success rate: 0.00%, avg next close: -2.08%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 5. Negative keyword count is 2. Historical error notes subtracted 0.60 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 4.00 points. Stock pattern label is weak_historical_reaction.
- Related news examples: "배터리 셀 말고 기계에 먼저 실탄 꽂혔다"…연말 마지막 2차전지 주도... | 주도주 빠지니 이쪽으로 우르르…에코프로비엠·LG엔솔에 번진 순환매 ... | LG에너지솔루션 12월 브랜드평판 1위…삼성SDI·에코프로비엠 추격

### 2. 씨엔플러스 (115530)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **106.00**
- Error-note adjustment score: **-0.60**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-0.45**
- Adjusted recommendation score: **101.95**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 5, success rate: 60.00%, avg next close: -6.65%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 5. Negative keyword count is 3. Historical error notes subtracted 0.60 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 0.45 points. Stock pattern label is relatively_positive_history.
- Related news examples: 빛나는 태양광株…국내 전력망 제약 완화에 설치 확대 기대 | AI 전력난이 부른 대반전…풍력·전력망株 동반 질주, 진짜 승자는 누구... | 원전·플랜트 훈풍에 몸값 뛰는 설비주… 한텍·디티에스 급부상

### 3. 씨엔플러스 (115530)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **106.00**
- Error-note adjustment score: **-0.60**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-0.45**
- Adjusted recommendation score: **101.95**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 5, success rate: 60.00%, avg next close: -6.65%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 5. Negative keyword count is 3. Historical error notes subtracted 0.60 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 0.45 points. Stock pattern label is relatively_positive_history.
- Related news examples: 빛나는 태양광株…국내 전력망 제약 완화에 설치 확대 기대 | AI 전력난이 부른 대반전…풍력·전력망株 동반 질주, 진짜 승자는 누구... | 원전·플랜트 훈풍에 몸값 뛰는 설비주… 한텍·디티에스 급부상

### 4. 포스코DX (022100)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **112.00**
- Error-note adjustment score: **-0.60**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.83**
- Adjusted recommendation score: **102.57**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 5, success rate: 20.00%, avg next close: -0.47%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 5. Negative keyword count is 1. Historical error notes subtracted 0.60 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.83 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 포스코그룹, 연말 강세로 2026년 마감…새해 개장 관전 포인트는 | [2026 재계 결산⑦] 포스코그룹, 에너지·건설이 실적 견인…철강·이차... | 포스코DX-더존비즈온, 제조업 AI 전환 시장 공략

### 5. 프레스티지바이오로직스 (334970)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **101.00**
- Error-note adjustment score: **-0.60**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.75**
- Adjusted recommendation score: **103.15**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 3, success rate: 100.00%, avg next close: 0.58%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 4. Negative keyword count is 3. Historical error notes subtracted 0.60 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.75 points. Stock pattern label is relatively_positive_history.
- Related news examples: 충북 상장사 10곳 중 8곳 주가 하락…심텍홀딩스 상승률 1위 | 30일 기업 주요 공시… SK하이닉스 9조3135억 장비·삼성SDI 1조821억 지분... | 2026년 폐장일, 양 제약지수 급등

### 6. 아이에스동서 (010780)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **112.00**
- Error-note adjustment score: **-0.60**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-3.56**
- Adjusted recommendation score: **104.84**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 2, success rate: 0.00%, avg next close: -1.69%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 5. Negative keyword count is 1. Historical error notes subtracted 0.60 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 3.56 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 아이에스동서, 공사계약 종료일 2027년 2월28일로 정정… 변경계약은 미... | 동부·코오롱·계룡건설, 반도체 투자 ‘낙수효과’...생산 부속시설 수... | [르포]판교 아닌 성수에 '크래프톤 타운'

### 7. 동부건설 (005960)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **115.00**
- Error-note adjustment score: **-0.60**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.32**
- Adjusted recommendation score: **106.08**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 36, success rate: 27.78%, avg next close: -0.90%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 5. Historical error notes subtracted 0.60 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.32 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [2027 건설산업 전망] 건설사, 도시정비 넘어 첨단산업으로…반도체·AI... | 윤학수 회장·전건협 집행부, 추운 세모에도 전문건설 권익 수호에 총력 | 지난해 도시정비 수주 83조원 돌파…현대건설·삼성물산·GS건설 3강

### 8. 싸이버원 (356890)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **-0.60**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-7.86**
- Adjusted recommendation score: **108.54**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 10, success rate: 0.00%, avg next close: -1.00%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Historical error notes subtracted 0.60 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 7.86 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 싸이버원, EBS와 39억원 규모 정보보안 계약…지난해 매출의 11.58% | 싸이버원, EBS 정보보안 사업 재수주…3년간 39억원 규모 | 싸이버원, 매출 대비 11.58% EBS ISMS-P 사업 장기계속계약

### 9. 남광토건 (001260)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **-0.60**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.67**
- Adjusted recommendation score: **110.73**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 63, success rate: 22.22%, avg next close: -0.44%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Historical error notes subtracted 0.60 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.67 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [2027 건설산업 전망] 건설사, 도시정비 넘어 첨단산업으로…반도체·AI... | [아유경제_부동산] LH, 올해 직접시행 물량 6808가구… 목표 대비 134% 달... | [2026 건설산업시장 결산] 남광, 기술형 휩쓸며 공공수주 ‘정상’…쌍...

### 10. 한신공영 (004960)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **117.00**
- Error-note adjustment score: **-0.60**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.59**
- Adjusted recommendation score: **110.81**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 39, success rate: 35.90%, avg next close: -0.86%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Negative keyword count is 1. Historical error notes subtracted 0.60 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.59 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [아유경제_부동산] LH, 올해 직접시행 물량 6808가구… 목표 대비 134% 달... | [2026 부동산 결산]영업정지에도 수주 늘린 건설사···검단 입주는 4년... | [단독] 김포~파주 '제 2공구' 고속도로 공사비 당초보다 1213억 증액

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
