# Daily Stock Candidate Report - 2026-12-03

Generated at: 2026-12-03 22:22:22

ML dataset: `data/processed/ml_dataset_20261203.csv`

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Method

Candidates are ranked using a rule-based score that combines event score, news sentiment, news attention, prediction direction, simple risk filters, historical confidence adjustments, event-type performance adjustments, and stock-specific historical pattern adjustments.

## Stock-Specific Pattern Adjustment

The recommender now applies a stock-specific historical adjustment. Stocks with relatively positive historical reactions can receive a small positive adjustment, while stocks with weak historical reactions can receive a conservative penalty.

| Stock | Company | Total | Evaluated | Success Rate | Avg Next Close | Pattern Label | Stock Adj |
|---|---|---:|---:|---:|---:|---|---:|
| 122830 | 원포유 | 9 | 9 | 100.00% | 6.26% | relatively_positive_history | 9.00 |
| 052460 | 아이크래프트 | 12 | 12 | 100.00% | 3.50% | relatively_positive_history | 9.00 |
| 037350 | 성도이엔지 | 3 | 3 | 100.00% | 3.87% | relatively_positive_history | 9.00 |
| 036830 | 솔브레인홀딩스 | 5 | 5 | 100.00% | 4.60% | relatively_positive_history | 9.00 |
| 200130 | 콜마비앤에이치 | 15 | 15 | 100.00% | 3.14% | relatively_positive_history | 9.00 |
| 424870 | 이뮨온시아 | 10 | 10 | 100.00% | 16.52% | relatively_positive_history | 9.00 |
| 365330 | 에스와이스틸텍 | 3 | 3 | 100.00% | 4.62% | relatively_positive_history | 9.00 |
| 950260 | 인제니아테라퓨틱스 | 9 | 9 | 100.00% | 3.04% | relatively_positive_history | 9.00 |
| 012030 | DB | 3 | 3 | 100.00% | 7.97% | relatively_positive_history | 9.00 |
| 010170 | 대한광통신 | 46 | 46 | 100.00% | 3.06% | relatively_positive_history | 9.00 |
| 475460 | 미트박스 | 13 | 13 | 100.00% | 5.44% | relatively_positive_history | 9.00 |
| 006280 | 녹십자 | 13 | 13 | 100.00% | 4.07% | relatively_positive_history | 9.00 |

## Event-Type Success Rate Adjustment

The recommender also applies event-type performance adjustments based on historical success rates and average next-day returns.

| Event Type | Total | Evaluated | Success Rate | Avg Next Close | Total Adj |
|---|---:|---:|---:|---:|---:|
| merger | 1085 | 924 | 51.41% | 4.73% | 4.00 |
| convertible_bond | 1888 | 1515 | 56.17% | 0.43% | 3.00 |
| investment_decision | 731 | 604 | 49.50% | 0.18% | 0.00 |
| bonus_issue | 148 | 141 | 48.23% | 0.24% | 0.00 |
| paid_in_capital_increase | 3417 | 2836 | 54.27% | -0.20% | 0.00 |
| lawsuit | 772 | 629 | 49.28% | -0.15% | 0.00 |
| disclosure_violation | 238 | 164 | 42.68% | -0.79% | -3.00 |
| bond_with_warrant | 183 | 171 | 36.84% | 0.21% | -3.00 |
| spin_off | 159 | 123 | 39.02% | 0.81% | -3.00 |
| major_shareholder_change | 3749 | 3056 | 39.10% | -0.59% | -3.00 |
| supply_contract | 2323 | 1928 | 40.04% | -0.45% | -3.00 |
| earnings_guidance | 107 | 96 | 29.17% | -1.54% | -8.00 |

## Error-Note Learning Adjustment

The recommender also reads past error notes and applies event-type level confidence adjustments from `confidence_adjustment` values.

| Event Type | Notes | Success | Failure | Pending | Adjustment |
|---|---:|---:|---:|---:|---:|
| convertible_bond | 1888 | 851 | 664 | 373 | 1.20 |
| paid_in_capital_increase | 3417 | 1539 | 1297 | 581 | 1.11 |
| lawsuit | 772 | 310 | 319 | 143 | 0.77 |
| disclosure_violation | 238 | 70 | 94 | 74 | 0.29 |
| bond_with_warrant | 183 | 63 | 108 | 12 | -0.05 |
| bonus_issue | 148 | 68 | 73 | 7 | -0.21 |
| supply_contract | 2323 | 772 | 1156 | 395 | -0.65 |
| merger | 1085 | 475 | 449 | 161 | -0.71 |
| investment_decision | 731 | 299 | 305 | 127 | -0.88 |
| earnings_guidance | 107 | 28 | 68 | 11 | -1.20 |

## Positive Candidates

### 1. 신도기연 (290520)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **142.00**
- Error-note adjustment score: **-0.65**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.00**
- Adjusted recommendation score: **138.35**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 0, success rate: 0.00%, avg next close: 0.00%, pattern: mostly_pending
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Negative keyword count is 1. Historical error notes subtracted 0.65 points. Event-type performance subtracted 3.00 points. Stock-specific history did not change the score. Stock pattern label is mostly_pending.
- Related news examples: [N2 모닝 경제 브리핑-12월 4일] 美 증시, 빅테크 약세 속 혼조…반도체... | [종목 브리핑] 신도기연, 베트남에 디스플레이 장비 44억원 공급 | [공시]신도기연, LG디스플레이 베트남법인에 44억원 규모 장비 공급

### 2. 비트플래닛 (049470)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **132.00**
- Error-note adjustment score: **-0.65**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **4.36**
- Adjusted recommendation score: **132.71**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 6, success rate: 100.00%, avg next close: -1.18%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 9. Negative keyword count is 1. Historical error notes subtracted 0.65 points. Event-type performance subtracted 3.00 points. Stock-specific history added 4.36 points. Stock pattern label is relatively_positive_history.
- Related news examples: [N2 모닝 경제 브리핑-12월 4일] 美 증시, 빅테크 약세 속 혼조…반도체... | 비트플래닛 보안서버 계약액, 지난해 매출의 15.42% | 메타플래닛 2,100 BTC 이전은 신규 매수가 아니다…합산하면 같은 코인 ...

### 3. 두산퓨얼셀 (336260)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **127.00**
- Error-note adjustment score: **-0.65**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.76**
- Adjusted recommendation score: **129.11**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 41, success rate: 90.24%, avg next close: 0.26%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 1. Historical error notes subtracted 0.65 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.76 points. Stock pattern label is relatively_positive_history.
- Related news examples: [N2 모닝 경제 브리핑-12월 4일] 美 증시, 빅테크 약세 속 혼조…반도체... | 한달만에… 반갑다, '5500피' | 두산퓨얼셀, 매출 6.82% 규모 연료전지 공급 계약

### 4. 비츠로넥스텍 (488900)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **129.00**
- Error-note adjustment score: **-0.65**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **3.33**
- Adjusted recommendation score: **128.68**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 1, success rate: 100.00%, avg next close: 2.40%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 9. Negative keyword count is 2. Historical error notes subtracted 0.65 points. Event-type performance subtracted 3.00 points. Stock-specific history added 3.33 points. Stock pattern label is relatively_positive_history.
- Related news examples: [N2 모닝 경제 브리핑-12월 4일] 美 증시, 빅테크 약세 속 혼조…반도체... | [종목 브리핑] 비츠로넥스텍, 텅스텐 계약 매출의 12.5% | 비츠로테크 자회사 비츠로넥스텍, 46억원 규모 공급계약

### 5. HD한국조선해양 (009540)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **127.00**
- Error-note adjustment score: **-0.65**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **1.43**
- Adjusted recommendation score: **124.78**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 22, success rate: 50.00%, avg next close: 1.09%, pattern: not_enough_data
- Disclosure title: 단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 1. Historical error notes subtracted 0.65 points. Event-type performance subtracted 3.00 points. Stock-specific history added 1.43 points. Stock pattern label is not_enough_data.
- Related news examples: 미국 고용시장 예상 밖 강세…삼성전자·SK하이닉스 금리 부담 커지나 | HD한국조선해양, 9892억원 규모 LNG운반선 3척 수주 | HD한국조선해양, 자회사 LNG선 3척 9892억원 수주

### 6. 케이씨텍 (281820)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **122.00**
- Error-note adjustment score: **-0.65**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.17**
- Adjusted recommendation score: **123.52**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 2, success rate: 100.00%, avg next close: 7.79%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Negative keyword count is 1. Historical error notes subtracted 0.65 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.17 points. Stock pattern label is relatively_positive_history.
- Related news examples: [N2 모닝 경제 브리핑-12월 4일] 美 증시, 빅테크 약세 속 혼조…반도체... | [종목 브리핑] 케이씨텍, 삼성전자에 반도체 장비 333억원 공급 | [공시] 12월 4일, 코스피 상장사 59개 종목 자사주 매수 신청

### 7. HD현대 (267250)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **-0.65**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **6.79**
- Adjusted recommendation score: **123.14**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 34, success rate: 70.59%, avg next close: 2.25%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Historical error notes subtracted 0.65 points. Event-type performance subtracted 3.00 points. Stock-specific history added 6.79 points. Stock pattern label is relatively_positive_history.
- Related news examples: 노동자 숨진 기업에 경총 안전문화혁신대상? | 미국 고용시장 예상 밖 강세…삼성전자·SK하이닉스 금리 부담 커지나 | '역시 유럽 진출이 답이다!' 김예건과 김민수 동시에 데뷔골 폭발…한국...

### 8. 콜마바이오텍 (215380)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **122.00**
- Error-note adjustment score: **-0.65**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **3.62**
- Adjusted recommendation score: **121.97**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 3, success rate: 66.67%, avg next close: -1.93%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Negative keyword count is 1. Historical error notes subtracted 0.65 points. Event-type performance subtracted 3.00 points. Stock-specific history added 3.62 points. Stock pattern label is relatively_positive_history.
- Related news examples: [N2 모닝 경제 브리핑-12월 4일] 美 증시, 빅테크 약세 속 혼조…반도체... | [브랜드평판] 씨젠, 생명과학서비스 상장기업 12월 1위... 제이에스링크... | 콜마바이오텍, CMG제약 공사 62억5700만원 수주

### 9. 한신공영 (004960)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **-0.65**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.79**
- Adjusted recommendation score: **119.14**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 14, success rate: 64.29%, avg next close: -0.39%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Historical error notes subtracted 0.65 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.79 points. Stock pattern label is relatively_positive_history.
- Related news examples: '왕숙 한신더휴 센텀', 일반공급 평균 83.4대 1 | 남양주 '왕숙 한신더휴 센텀' 일반공급 평균 경쟁률 83.4대 1 | 국토위, 가덕도신공항 특별법 소위 회부…공사비 조정 특례 추진

## Volatile Watchlist

No candidates in this section.

## General Watchlist

No candidates in this section.

## Risk / Avoid Review List

### 1. 한화시스템 (272210)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **117.00**
- Error-note adjustment score: **-0.65**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-1.26**
- Adjusted recommendation score: **112.09**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 12, success rate: 41.67%, avg next close: 1.86%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Negative keyword count is 1. Historical error notes subtracted 0.65 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 1.26 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [N2 모닝 경제 브리핑-12월 4일] 美 증시, 빅테크 약세 속 혼조…반도체... | '한미 조선 협력' 속도 내는 美…저민감 방산 품목부터 무허가 이전 추... | '주가 누르기' 방지법 통과…제약사 경영승계 셈법 변화 주목

### 2. 한화시스템 (272210)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **117.00**
- Error-note adjustment score: **-0.65**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-1.26**
- Adjusted recommendation score: **112.09**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 12, success rate: 41.67%, avg next close: 1.86%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Negative keyword count is 1. Historical error notes subtracted 0.65 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 1.26 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [N2 모닝 경제 브리핑-12월 4일] 美 증시, 빅테크 약세 속 혼조…반도체... | '한미 조선 협력' 속도 내는 美…저민감 방산 품목부터 무허가 이전 추... | '주가 누르기' 방지법 통과…제약사 경영승계 셈법 변화 주목

### 3. 한화시스템 (272210)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **117.00**
- Error-note adjustment score: **-0.65**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-1.26**
- Adjusted recommendation score: **112.09**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 12, success rate: 41.67%, avg next close: 1.86%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Negative keyword count is 1. Historical error notes subtracted 0.65 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 1.26 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [N2 모닝 경제 브리핑-12월 4일] 美 증시, 빅테크 약세 속 혼조…반도체... | '한미 조선 협력' 속도 내는 美…저민감 방산 품목부터 무허가 이전 추... | '주가 누르기' 방지법 통과…제약사 경영승계 셈법 변화 주목

### 4. 한화시스템 (272210)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **117.00**
- Error-note adjustment score: **-0.65**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-1.26**
- Adjusted recommendation score: **112.09**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 12, success rate: 41.67%, avg next close: 1.86%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Negative keyword count is 1. Historical error notes subtracted 0.65 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 1.26 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [N2 모닝 경제 브리핑-12월 4일] 美 증시, 빅테크 약세 속 혼조…반도체... | '한미 조선 협력' 속도 내는 美…저민감 방산 품목부터 무허가 이전 추... | '주가 누르기' 방지법 통과…제약사 경영승계 셈법 변화 주목

### 5. 한화시스템 (272210)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **117.00**
- Error-note adjustment score: **-0.65**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-1.26**
- Adjusted recommendation score: **112.09**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 12, success rate: 41.67%, avg next close: 1.86%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Negative keyword count is 1. Historical error notes subtracted 0.65 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 1.26 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [N2 모닝 경제 브리핑-12월 4일] 美 증시, 빅테크 약세 속 혼조…반도체... | '한미 조선 협력' 속도 내는 美…저민감 방산 품목부터 무허가 이전 추... | '주가 누르기' 방지법 통과…제약사 경영승계 셈법 변화 주목

### 6. 한화시스템 (272210)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **117.00**
- Error-note adjustment score: **-0.65**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-1.26**
- Adjusted recommendation score: **112.09**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 12, success rate: 41.67%, avg next close: 1.86%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Negative keyword count is 1. Historical error notes subtracted 0.65 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 1.26 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [N2 모닝 경제 브리핑-12월 4일] 美 증시, 빅테크 약세 속 혼조…반도체... | '한미 조선 협력' 속도 내는 美…저민감 방산 품목부터 무허가 이전 추... | '주가 누르기' 방지법 통과…제약사 경영승계 셈법 변화 주목

### 7. 한화시스템 (272210)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **117.00**
- Error-note adjustment score: **-0.65**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-1.26**
- Adjusted recommendation score: **112.09**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 12, success rate: 41.67%, avg next close: 1.86%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Negative keyword count is 1. Historical error notes subtracted 0.65 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 1.26 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [N2 모닝 경제 브리핑-12월 4일] 美 증시, 빅테크 약세 속 혼조…반도체... | '한미 조선 협력' 속도 내는 美…저민감 방산 품목부터 무허가 이전 추... | '주가 누르기' 방지법 통과…제약사 경영승계 셈법 변화 주목

### 8. 한화시스템 (272210)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **117.00**
- Error-note adjustment score: **-0.65**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-1.26**
- Adjusted recommendation score: **112.09**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 12, success rate: 41.67%, avg next close: 1.86%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Negative keyword count is 1. Historical error notes subtracted 0.65 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 1.26 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [N2 모닝 경제 브리핑-12월 4일] 美 증시, 빅테크 약세 속 혼조…반도체... | '한미 조선 협력' 속도 내는 美…저민감 방산 품목부터 무허가 이전 추... | '주가 누르기' 방지법 통과…제약사 경영승계 셈법 변화 주목

### 9. 한화시스템 (272210)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **117.00**
- Error-note adjustment score: **-0.65**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-1.26**
- Adjusted recommendation score: **112.09**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 12, success rate: 41.67%, avg next close: 1.86%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Negative keyword count is 1. Historical error notes subtracted 0.65 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 1.26 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [N2 모닝 경제 브리핑-12월 4일] 美 증시, 빅테크 약세 속 혼조…반도체... | '한미 조선 협력' 속도 내는 美…저민감 방산 품목부터 무허가 이전 추... | '주가 누르기' 방지법 통과…제약사 경영승계 셈법 변화 주목

### 10. 지투파워 (388050)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **122.00**
- Error-note adjustment score: **-0.65**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-3.38**
- Adjusted recommendation score: **114.97**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 1, success rate: 0.00%, avg next close: -2.78%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: Not available
- Next close return data: Not available
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Negative keyword count is 1. Historical error notes subtracted 0.65 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 3.38 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [N2 모닝 경제 브리핑-12월 4일] 美 증시, 빅테크 약세 속 혼조…반도체... | 아톤 회전율 70.94%…드림시큐리티·아이씨티케이 50%대 | 아이씨티케이·엑스게이트 상한가…HD현대일렉트릭 20%↑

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
