# Daily Stock Candidate Report - 2026-12-04

Generated at: 2026-12-04 11:58:44

ML dataset: `data/processed/ml_dataset_20261204.csv`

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
| 122830 | 원포유 | 9 | 9 | 100.00% | 6.26% | relatively_positive_history | 9.00 |
| 012030 | DB | 3 | 3 | 100.00% | 7.97% | relatively_positive_history | 9.00 |
| 052460 | 아이크래프트 | 12 | 12 | 100.00% | 3.50% | relatively_positive_history | 9.00 |
| 200130 | 콜마비앤에이치 | 15 | 15 | 100.00% | 3.14% | relatively_positive_history | 9.00 |
| 010170 | 대한광통신 | 46 | 46 | 100.00% | 3.06% | relatively_positive_history | 9.00 |
| 365330 | 에스와이스틸텍 | 3 | 3 | 100.00% | 4.62% | relatively_positive_history | 9.00 |
| 475460 | 미트박스 | 13 | 13 | 100.00% | 5.44% | relatively_positive_history | 9.00 |
| 036830 | 솔브레인홀딩스 | 5 | 5 | 100.00% | 4.60% | relatively_positive_history | 9.00 |
| 037350 | 성도이엔지 | 3 | 3 | 100.00% | 3.87% | relatively_positive_history | 9.00 |
| 006280 | 녹십자 | 13 | 13 | 100.00% | 4.07% | relatively_positive_history | 9.00 |

## Event-Type Success Rate Adjustment

The recommender also applies event-type performance adjustments based on historical success rates and average next-day returns.

| Event Type | Total | Evaluated | Success Rate | Avg Next Close | Total Adj |
|---|---:|---:|---:|---:|---:|
| merger | 1133 | 972 | 48.97% | 4.52% | 4.00 |
| convertible_bond | 1908 | 1535 | 56.74% | 0.33% | 3.00 |
| investment_decision | 734 | 607 | 49.75% | 0.17% | 0.00 |
| bonus_issue | 152 | 145 | 49.66% | 0.29% | 0.00 |
| paid_in_capital_increase | 3465 | 2884 | 54.40% | -0.12% | 0.00 |
| lawsuit | 779 | 636 | 49.21% | -0.17% | 0.00 |
| disclosure_violation | 242 | 168 | 44.05% | -0.82% | -3.00 |
| bond_with_warrant | 183 | 171 | 36.84% | 0.21% | -3.00 |
| spin_off | 159 | 123 | 39.02% | 0.81% | -3.00 |
| major_shareholder_change | 3785 | 3092 | 39.20% | -0.62% | -3.00 |
| supply_contract | 2362 | 1967 | 39.30% | -0.52% | -3.00 |
| earnings_guidance | 113 | 102 | 27.45% | -1.52% | -8.00 |

## Error-Note Learning Adjustment

The recommender also reads past error notes and applies event-type level confidence adjustments from `confidence_adjustment` values.

| Event Type | Notes | Success | Failure | Pending | Adjustment |
|---|---:|---:|---:|---:|---:|
| convertible_bond | 1908 | 871 | 664 | 373 | 1.24 |
| paid_in_capital_increase | 3465 | 1569 | 1315 | 581 | 1.13 |
| lawsuit | 779 | 313 | 323 | 143 | 0.77 |
| disclosure_violation | 242 | 74 | 94 | 74 | 0.36 |
| bond_with_warrant | 183 | 63 | 108 | 12 | -0.05 |
| bonus_issue | 152 | 72 | 73 | 7 | -0.07 |
| supply_contract | 2362 | 773 | 1194 | 395 | -0.70 |
| investment_decision | 734 | 302 | 305 | 127 | -0.85 |
| merger | 1133 | 476 | 496 | 161 | -0.96 |
| earnings_guidance | 113 | 28 | 74 | 11 | -1.29 |

## Positive Candidates

### 1. 케이씨텍 (281820)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **150.00**
- Error-note adjustment score: **-0.70**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **8.31**
- Adjusted recommendation score: **154.61**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 3, success rate: 66.67%, avg next close: 4.96%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 2.26%
- Next close return data: -0.69%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 12. Historical error notes subtracted 0.70 points. Event-type performance subtracted 3.00 points. Stock-specific history added 8.31 points. Stock pattern label is relatively_positive_history.
- Related news examples: [특징주] 한화비전, 美 필라델피아 반도체 강세·TC본더 수주 전망에 장... | 엑시콘 주가 장중 18%대 상승, 미국 장비주 강세에 반도체 소부장 오름... | [특징주] 그린리소스, 美 필라델피아 반도체 급등·초전도체 테마 1위 질...

### 2. 비츠로넥스텍 (488900)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **149.00**
- Error-note adjustment score: **-0.70**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-0.12**
- Adjusted recommendation score: **145.18**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 2, success rate: 50.00%, avg next close: 0.57%, pattern: not_enough_data
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 15.81%
- Next close return data: -1.26%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 13. Negative keyword count is 2. Historical error notes subtracted 0.70 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 0.12 points. Stock pattern label is not_enough_data.
- Related news examples: [특징주] 비츠로넥스텍, 매출 12.5% 규모 텅스텐 수주·핵융합 테마 강세... | [개장 전 주요 공시] HD현대삼호·CJ대한통운·두산밥캣·파라다이스 등 | [박정식의 국내 주식시황] 美 반도체 반등에 코스피 5500선 돌파…다음...

### 3. 비츠로테크 (042370)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **124.00**
- Error-note adjustment score: **-0.70**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-1.62**
- Adjusted recommendation score: **118.68**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 2, success rate: 50.00%, avg next close: -1.67%, pattern: not_enough_data
- Disclosure title: 단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: 8.85%
- Next close return data: -6.76%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 2. Historical error notes subtracted 0.70 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 1.62 points. Stock pattern label is not_enough_data.
- Related news examples: [특징주] 비츠로넥스텍, 매출 12.5% 규모 텅스텐 수주·핵융합 테마 강세... | 12월 4일 개장 전 주요 공시 | 비츠로테크 자회사 비츠로넥스텍, 46억원 규모 공급계약

### 4. 두산퓨얼셀 (336260)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **114.00**
- Error-note adjustment score: **-0.70**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.71**
- Adjusted recommendation score: **116.01**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 42, success rate: 88.10%, avg next close: 0.03%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -0.30%
- Next close return data: -9.09%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Negative keyword count is 2. Historical error notes subtracted 0.70 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.71 points. Stock pattern label is relatively_positive_history.
- Related news examples: 두산퓨얼셀, 연료전지 공급 넘어 유지보수 사업 확대···수익구조 바뀌... | [IPO X레이] 데스틴파워, 2028년 실적에 건 공모가…美 물량 85% 미계약 | [마감시황]코스피 5,241.55로 5.01% 급락 마감…외국인·개인 동반 매도

### 5. HD현대 (267250)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **105.00**
- Error-note adjustment score: **-0.70**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **6.76**
- Adjusted recommendation score: **108.06**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 35, success rate: 68.57%, avg next close: 2.06%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: -0.52%
- Next close return data: -4.29%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 3. Historical error notes subtracted 0.70 points. Event-type performance subtracted 3.00 points. Stock-specific history added 6.76 points. Stock pattern label is relatively_positive_history.
- Related news examples: 1.5조원 청구 이면의 '협상 딜레마'…카카오·TPG 중재전과 인적분할 향... | 울산 동구, '2026년 외국인주민지원위원회' 개최…2027년 계획 심의 | 삼성전자 2000억달러... SK하이닉스 700억달러 수출

### 6. 한익스프레스 (014130)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **97.00**
- Error-note adjustment score: **-0.07**
- Event-type performance adjustment score: **0.00**
- Stock-specific pattern adjustment score: **4.28**
- Adjusted recommendation score: **101.21**
- Risk level: **LOW**
- Event type: `bonus_issue`
- Stock-specific evaluated cases: 7, success rate: 100.00%, avg next close: -1.08%, pattern: relatively_positive_history
- Disclosure title: 주요사항보고서(무상증자결정)
- Next open return data: 5.22%
- Next close return data: 3.13%
- Reason: Event type is bonus_issue. Initial direction is positive. Event score is 60. News attention score is 5. News sentiment score is 4. Negative keyword count is 1. Historical error notes subtracted 0.07 points. Event-type performance did not change the score. Stock-specific history added 4.28 points. Stock pattern label is relatively_positive_history.
- Related news examples: 한익스프레스, 1주당 0.3주 무상증자 결정…주식 거래 여건 개선 | [전일 주요공시] 삼성E&AㆍHD한국조선해양ㆍ파라다이스 등 | [코스피·코스닥, 한화시스템 삼성E&A 두산퓨얼셀 계양전기 두산밥캣 신...

### 7. 한익스프레스 (014130)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **97.00**
- Error-note adjustment score: **-0.07**
- Event-type performance adjustment score: **0.00**
- Stock-specific pattern adjustment score: **4.28**
- Adjusted recommendation score: **101.21**
- Risk level: **LOW**
- Event type: `bonus_issue`
- Stock-specific evaluated cases: 7, success rate: 100.00%, avg next close: -1.08%, pattern: relatively_positive_history
- Disclosure title: 주요사항보고서(무상증자결정)
- Next open return data: 5.22%
- Next close return data: 3.13%
- Reason: Event type is bonus_issue. Initial direction is positive. Event score is 60. News attention score is 5. News sentiment score is 4. Negative keyword count is 1. Historical error notes subtracted 0.07 points. Event-type performance did not change the score. Stock-specific history added 4.28 points. Stock pattern label is relatively_positive_history.
- Related news examples: 한익스프레스, 1주당 0.3주 무상증자 결정…주식 거래 여건 개선 | [전일 주요공시] 삼성E&AㆍHD한국조선해양ㆍ파라다이스 등 | [코스피·코스닥, 한화시스템 삼성E&A 두산퓨얼셀 계양전기 두산밥캣 신...

### 8. 비트플래닛 (049470)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **97.00**
- Error-note adjustment score: **-0.70**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **4.16**
- Adjusted recommendation score: **97.46**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 7, success rate: 85.71%, avg next close: -2.78%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -0.26%
- Next close return data: -12.39%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 2. Negative keyword count is 1. Historical error notes subtracted 0.70 points. Event-type performance subtracted 3.00 points. Stock-specific history added 4.16 points. Stock pattern label is relatively_positive_history.
- Related news examples: 메타플래닛, 보유 비트코인 약 15% 처분 길 열어…연내 10만개 목표 철회 | [코인 시황] '양자컴퓨터 공포'에 비트코인 5만달러 위협…메타플래닛,... | '일본판 스트래티지' 메타플래닛, 4억달러 매각 가능성…10만BTC 목표 철...

### 9. 수산인더스트리 (126720)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **97.00**
- Error-note adjustment score: **-0.70**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **4.09**
- Adjusted recommendation score: **97.39**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 30, success rate: 83.33%, avg next close: -2.78%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.41%
- Next close return data: -3.40%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 2. Negative keyword count is 1. Historical error notes subtracted 0.70 points. Event-type performance subtracted 3.00 points. Stock-specific history added 4.09 points. Stock pattern label is relatively_positive_history.
- Related news examples: 국내 원전주 상승 마감…두산에너빌리티·한전기술 등 4일 장 흐름은? | 수산인더스트리, 보령화력 정비계약 982억원으로 정정 | 창원시, 역대 최대 국비 2조 3289억 확보…미래 도약 '가속페달'

## Volatile Watchlist

No candidates in this section.

## General Watchlist

No candidates in this section.

## Risk / Avoid Review List

### 1. 한화시스템 (272210)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **107.00**
- Error-note adjustment score: **-0.70**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-6.90**
- Adjusted recommendation score: **96.40**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 20, success rate: 25.00%, avg next close: -1.46%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 1.32%
- Next close return data: -6.45%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 4. Negative keyword count is 1. Historical error notes subtracted 0.70 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 6.90 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 국제 HIV 기금 삭감으로 에이즈 퇴치 성과 무너질 위기 | 한화시스템, 3,350억원 규모 초소형 SAR 군집위성 개발 계약 | 은행권 해킹 도미노…국책은행 산은도 고객정보 유출 가능성

### 2. 한화시스템 (272210)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **107.00**
- Error-note adjustment score: **-0.70**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-6.90**
- Adjusted recommendation score: **96.40**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 20, success rate: 25.00%, avg next close: -1.46%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 1.32%
- Next close return data: -6.45%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 4. Negative keyword count is 1. Historical error notes subtracted 0.70 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 6.90 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 국제 HIV 기금 삭감으로 에이즈 퇴치 성과 무너질 위기 | 한화시스템, 3,350억원 규모 초소형 SAR 군집위성 개발 계약 | 은행권 해킹 도미노…국책은행 산은도 고객정보 유출 가능성

### 3. 한화시스템 (272210)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **107.00**
- Error-note adjustment score: **-0.70**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-6.90**
- Adjusted recommendation score: **96.40**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 20, success rate: 25.00%, avg next close: -1.46%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 1.32%
- Next close return data: -6.45%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 4. Negative keyword count is 1. Historical error notes subtracted 0.70 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 6.90 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 국제 HIV 기금 삭감으로 에이즈 퇴치 성과 무너질 위기 | 한화시스템, 3,350억원 규모 초소형 SAR 군집위성 개발 계약 | 은행권 해킹 도미노…국책은행 산은도 고객정보 유출 가능성

### 4. 한화시스템 (272210)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **107.00**
- Error-note adjustment score: **-0.70**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-6.90**
- Adjusted recommendation score: **96.40**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 20, success rate: 25.00%, avg next close: -1.46%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 1.32%
- Next close return data: -6.45%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 4. Negative keyword count is 1. Historical error notes subtracted 0.70 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 6.90 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 국제 HIV 기금 삭감으로 에이즈 퇴치 성과 무너질 위기 | 한화시스템, 3,350억원 규모 초소형 SAR 군집위성 개발 계약 | 은행권 해킹 도미노…국책은행 산은도 고객정보 유출 가능성

### 5. 한화시스템 (272210)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **107.00**
- Error-note adjustment score: **-0.70**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-6.90**
- Adjusted recommendation score: **96.40**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 20, success rate: 25.00%, avg next close: -1.46%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 1.32%
- Next close return data: -6.45%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 4. Negative keyword count is 1. Historical error notes subtracted 0.70 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 6.90 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 국제 HIV 기금 삭감으로 에이즈 퇴치 성과 무너질 위기 | 한화시스템, 3,350억원 규모 초소형 SAR 군집위성 개발 계약 | 은행권 해킹 도미노…국책은행 산은도 고객정보 유출 가능성

### 6. 신도기연 (290520)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **105.00**
- Error-note adjustment score: **-0.70**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-4.88**
- Adjusted recommendation score: **96.42**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 1, success rate: 0.00%, avg next close: -3.59%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -0.39%
- Next close return data: -3.59%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 3. Historical error notes subtracted 0.70 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 4.88 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 신도기연, R&D 사령탑에 최영대…스마트 윈도우·TGCV 속도 | 신도기연, 경영진 확충…신사업 박차 | 신도기연, '30년 업력' 최영대 부사장과 이재환 전무 영입

### 7. 남광토건 (001260)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **107.00**
- Error-note adjustment score: **-0.70**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.73**
- Adjusted recommendation score: **97.57**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 53, success rate: 20.75%, avg next close: -0.51%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.79%
- Next close return data: -1.58%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 4. Negative keyword count is 1. Historical error notes subtracted 0.70 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.73 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [Invest]한밤 400명 소집의 청구서 '행동주의에 던져질 DL이앤씨' | 남광토건, 40억 손배 청구했다가 82억 배상 판결 | 해외 플랜트 발주 기대 커졌다…현대건설·DL이앤씨 매수세 유입

### 8. 아이빔테크놀로지 (460470)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **115.00**
- Error-note adjustment score: **-0.70**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-6.85**
- Adjusted recommendation score: **104.45**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 15, success rate: 6.67%, avg next close: -1.00%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.94%
- Next close return data: -1.23%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 5. Historical error notes subtracted 0.70 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 6.85 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 아이빔테크놀로지, 프랑스 연구기관 5.5억원 규모 생체현미경 공급 | [의료기기업계 소식] 12월 4일 | 아이빔테크놀로지, 프랑스 INSERM에 생체현미경 공급…유럽 시장 진출

### 9. 아이빔테크놀로지 (460470)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **115.00**
- Error-note adjustment score: **-0.70**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-6.85**
- Adjusted recommendation score: **104.45**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 15, success rate: 6.67%, avg next close: -1.00%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.94%
- Next close return data: -1.23%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 5. Historical error notes subtracted 0.70 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 6.85 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 아이빔테크놀로지, 프랑스 연구기관 5.5억원 규모 생체현미경 공급 | [의료기기업계 소식] 12월 4일 | 아이빔테크놀로지, 프랑스 INSERM에 생체현미경 공급…유럽 시장 진출

### 10. 아이빔테크놀로지 (460470)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **115.00**
- Error-note adjustment score: **-0.70**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-6.85**
- Adjusted recommendation score: **104.45**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 15, success rate: 6.67%, avg next close: -1.00%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.94%
- Next close return data: -1.23%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 5. Historical error notes subtracted 0.70 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 6.85 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 아이빔테크놀로지, 프랑스 연구기관 5.5억원 규모 생체현미경 공급 | [의료기기업계 소식] 12월 4일 | 아이빔테크놀로지, 프랑스 INSERM에 생체현미경 공급…유럽 시장 진출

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
