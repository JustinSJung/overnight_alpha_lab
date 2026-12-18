# Daily Stock Candidate Report - 2026-12-18

Generated at: 2026-12-18 03:40:16

ML dataset: `data/processed/ml_dataset_20261218.csv`

## Important Notice

This report is generated for research and portfolio purposes only. It is not financial advice or a buy/sell recommendation.

## Method

Candidates are ranked using a rule-based score that combines event score, news sentiment, news attention, prediction direction, simple risk filters, historical confidence adjustments, event-type performance adjustments, and stock-specific historical pattern adjustments.

## Stock-Specific Pattern Adjustment

The recommender now applies a stock-specific historical adjustment. Stocks with relatively positive historical reactions can receive a small positive adjustment, while stocks with weak historical reactions can receive a conservative penalty.

| Stock | Company | Total | Evaluated | Success Rate | Avg Next Close | Pattern Label | Stock Adj |
|---|---|---:|---:|---:|---:|---|---:|
| 950260 | 인제니아테라퓨틱스 | 9 | 9 | 100.00% | 3.04% | relatively_positive_history | 9.00 |
| 475460 | 미트박스 | 13 | 13 | 100.00% | 5.44% | relatively_positive_history | 9.00 |
| 052460 | 아이크래프트 | 12 | 12 | 100.00% | 3.50% | relatively_positive_history | 9.00 |
| 122830 | 원포유 | 9 | 9 | 100.00% | 6.26% | relatively_positive_history | 9.00 |
| 012030 | DB | 3 | 3 | 100.00% | 7.97% | relatively_positive_history | 9.00 |
| 365330 | 에스와이스틸텍 | 3 | 3 | 100.00% | 4.62% | relatively_positive_history | 9.00 |
| 290740 | 액트로 | 13 | 13 | 100.00% | 3.13% | relatively_positive_history | 9.00 |
| 037350 | 성도이엔지 | 3 | 3 | 100.00% | 3.87% | relatively_positive_history | 9.00 |
| 200130 | 콜마비앤에이치 | 15 | 15 | 100.00% | 3.14% | relatively_positive_history | 9.00 |
| 010170 | 대한광통신 | 46 | 46 | 100.00% | 3.06% | relatively_positive_history | 9.00 |
| 424870 | 이뮨온시아 | 10 | 10 | 100.00% | 16.52% | relatively_positive_history | 9.00 |
| 006280 | 녹십자 | 14 | 14 | 92.86% | 3.72% | relatively_positive_history | 8.88 |

## Event-Type Success Rate Adjustment

The recommender also applies event-type performance adjustments based on historical success rates and average next-day returns.

| Event Type | Total | Evaluated | Success Rate | Avg Next Close | Total Adj |
|---|---:|---:|---:|---:|---:|
| merger | 1308 | 1124 | 46.71% | 3.78% | 4.00 |
| convertible_bond | 2207 | 1818 | 57.48% | 0.32% | 3.00 |
| investment_decision | 860 | 729 | 48.83% | -0.00% | 0.00 |
| bonus_issue | 200 | 193 | 45.60% | 0.33% | 0.00 |
| paid_in_capital_increase | 4019 | 3413 | 54.64% | -0.08% | 0.00 |
| lawsuit | 883 | 739 | 52.50% | -0.18% | 0.00 |
| disclosure_violation | 273 | 199 | 42.21% | -0.75% | -3.00 |
| bond_with_warrant | 199 | 186 | 41.40% | 0.02% | -3.00 |
| spin_off | 196 | 160 | 36.25% | 0.97% | -3.00 |
| major_shareholder_change | 4400 | 3660 | 42.02% | -0.27% | -3.00 |
| supply_contract | 2839 | 2385 | 38.99% | -0.49% | -3.00 |
| earnings_guidance | 113 | 102 | 27.45% | -1.52% | -8.00 |

## Error-Note Learning Adjustment

The recommender also reads past error notes and applies event-type level confidence adjustments from `confidence_adjustment` values.

| Event Type | Notes | Success | Failure | Pending | Adjustment |
|---|---:|---:|---:|---:|---:|
| convertible_bond | 2207 | 1045 | 773 | 389 | 1.32 |
| paid_in_capital_increase | 4019 | 1865 | 1548 | 606 | 1.16 |
| lawsuit | 883 | 388 | 351 | 144 | 1.00 |
| bond_with_warrant | 199 | 77 | 109 | 13 | 0.29 |
| disclosure_violation | 273 | 84 | 115 | 74 | 0.27 |
| bonus_issue | 200 | 88 | 105 | 7 | -0.38 |
| supply_contract | 2839 | 930 | 1455 | 454 | -0.74 |
| investment_decision | 860 | 356 | 373 | 131 | -0.97 |
| merger | 1308 | 525 | 599 | 184 | -1.20 |
| earnings_guidance | 113 | 28 | 74 | 11 | -1.29 |

## Positive Candidates

### 1. 제너셈 (217190)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.74**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-1.42**
- Adjusted recommendation score: **134.84**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 2, success rate: 50.00%, avg next close: -1.07%, pattern: not_enough_data
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -1.72%
- Next close return data: -4.31%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.74 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 1.42 points. Stock pattern label is not_enough_data.
- Related news examples: 제너셈, SK하이닉스에 80억원 규모 반도체 후공정 장비 공급 | 제너셈, SK하이닉스에 80억원 규모 반도체 후공정 장비 공급 | 제너셈, SK하이닉스와 80억 규모 반도체 후공정 장비 공급계약

### 2. E8 (418620)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **135.00**
- Error-note adjustment score: **-0.74**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.84**
- Adjusted recommendation score: **134.10**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 93, success rate: 93.55%, avg next close: -6.54%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 12.06%
- Next close return data: 26.24%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 9. Historical error notes subtracted 0.74 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.84 points. Stock pattern label is relatively_positive_history.
- Related news examples: [더벨][i-point] E8, 강원 GPU 팜 운영플랫폼 구축 사업 수주 | E8, 강원 GPU 팜 구축 사업 19억 수주…지난해 매출의 115% | E8 주가, 상한가... 이유는?

### 3. HJ중공업 (097230)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **130.00**
- Error-note adjustment score: **-0.74**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.41**
- Adjusted recommendation score: **131.67**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 73, success rate: 71.23%, avg next close: 0.59%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 1.00%
- Next close return data: 3.67%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Historical error notes subtracted 0.74 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.41 points. Stock pattern label is relatively_positive_history.
- Related news examples: HD현대중공업·HD한국조선해양 6%대 껑충…조선주 일제히 강세 | 동반위, 방산·온라인플랫폼 상생평가 발표…한화시스템·땡겨요·네이... | 군산, 해상풍력 산업거점 조성 속도

### 4. HJ중공업 (097230)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **130.00**
- Error-note adjustment score: **-0.74**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.41**
- Adjusted recommendation score: **131.67**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 73, success rate: 71.23%, avg next close: 0.59%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 1.00%
- Next close return data: 3.67%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Historical error notes subtracted 0.74 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.41 points. Stock pattern label is relatively_positive_history.
- Related news examples: HD현대중공업·HD한국조선해양 6%대 껑충…조선주 일제히 강세 | 동반위, 방산·온라인플랫폼 상생평가 발표…한화시스템·땡겨요·네이... | 군산, 해상풍력 산업거점 조성 속도

### 5. HJ중공업 (097230)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **130.00**
- Error-note adjustment score: **-0.74**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.41**
- Adjusted recommendation score: **131.67**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 73, success rate: 71.23%, avg next close: 0.59%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 1.00%
- Next close return data: 3.67%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Historical error notes subtracted 0.74 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.41 points. Stock pattern label is relatively_positive_history.
- Related news examples: HD현대중공업·HD한국조선해양 6%대 껑충…조선주 일제히 강세 | 동반위, 방산·온라인플랫폼 상생평가 발표…한화시스템·땡겨요·네이... | 군산, 해상풍력 산업거점 조성 속도

### 6. HJ중공업 (097230)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **130.00**
- Error-note adjustment score: **-0.74**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.41**
- Adjusted recommendation score: **131.67**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 73, success rate: 71.23%, avg next close: 0.59%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 1.00%
- Next close return data: 3.67%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Historical error notes subtracted 0.74 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.41 points. Stock pattern label is relatively_positive_history.
- Related news examples: HD현대중공업·HD한국조선해양 6%대 껑충…조선주 일제히 강세 | 동반위, 방산·온라인플랫폼 상생평가 발표…한화시스템·땡겨요·네이... | 군산, 해상풍력 산업거점 조성 속도

### 7. 비아트론 (141000)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **125.00**
- Error-note adjustment score: **-0.74**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **3.92**
- Adjusted recommendation score: **125.18**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 3, success rate: 66.67%, avg next close: -1.11%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -1.32%
- Next close return data: 1.32%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Historical error notes subtracted 0.74 points. Event-type performance subtracted 3.00 points. Stock-specific history added 3.92 points. Stock pattern label is relatively_positive_history.
- Related news examples: 폴더블 돈길 열리나…삼성전자·주성엔지니어링 내달린다 | OLED 세대교체 바람 탔다…웰킵스하이텍·원익IPS·디바이스 치고 나간다 | [52주] 최고가 7개, 최저가 11개... 코스피 5100선 회복

### 8. 현대건설 (000720)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **-0.74**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.63**
- Adjusted recommendation score: **118.89**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 28, success rate: 57.14%, avg next close: 0.12%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.39%
- Next close return data: 4.40%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Historical error notes subtracted 0.74 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.63 points. Stock pattern label is relatively_positive_history.
- Related news examples: [한국 건설, 80년의 기록]㉚ 미장 견습공이 세운 중흥…'고래' 삼킨 아들... | 현대건설, 도시정비사업 수주 15조 돌파…업계 최초 | 현대건설, 도시정비사업 수주 15조원 돌파

### 9. LIG디펜스앤에어로스페이스 (079550)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **124.00**
- Error-note adjustment score: **-0.74**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-1.45**
- Adjusted recommendation score: **118.81**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 10, success rate: 50.00%, avg next close: -2.84%, pattern: not_enough_data
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -0.13%
- Next close return data: -0.38%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 2. Historical error notes subtracted 0.74 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 1.45 points. Stock pattern label is not_enough_data.
- Related news examples: [N2 모닝 경제 브리핑-12월 18일] 美 증시, 반도체주 급등에 일제히 '껑... | LIG디펜스앤에어로스페이스, 위성 8호 탑재체 2337억원 계약 | ‘방사청 제재’ 딛고… LIG D&A, 8000억 릴레이 수주

## Volatile Watchlist

No candidates in this section.

## General Watchlist

No candidates in this section.

## Risk / Avoid Review List

### 1. 태영건설 (009410)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **125.00**
- Error-note adjustment score: **-0.74**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.82**
- Adjusted recommendation score: **118.44**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 45, success rate: 35.56%, avg next close: -0.53%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: -1.16%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Historical error notes subtracted 0.74 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.82 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 땅속 낡은 관로 갈아 엎는다…삼성E&A 향하는 거센 매수 훈풍 | 태영건설, ‘구미 파크원 데시앙’ 선착순 계약 | '구미 파크원 데시앙', 19일 선착순 동·호지정 계약

### 2. 태영건설 (009410)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **125.00**
- Error-note adjustment score: **-0.74**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.82**
- Adjusted recommendation score: **118.44**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 45, success rate: 35.56%, avg next close: -0.53%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: -1.16%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Historical error notes subtracted 0.74 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.82 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 땅속 낡은 관로 갈아 엎는다…삼성E&A 향하는 거센 매수 훈풍 | 태영건설, ‘구미 파크원 데시앙’ 선착순 계약 | '구미 파크원 데시앙', 19일 선착순 동·호지정 계약

### 3. 태영건설 (009410)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **125.00**
- Error-note adjustment score: **-0.74**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.82**
- Adjusted recommendation score: **118.44**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 45, success rate: 35.56%, avg next close: -0.53%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: -1.16%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Historical error notes subtracted 0.74 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.82 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 땅속 낡은 관로 갈아 엎는다…삼성E&A 향하는 거센 매수 훈풍 | 태영건설, ‘구미 파크원 데시앙’ 선착순 계약 | '구미 파크원 데시앙', 19일 선착순 동·호지정 계약

### 4. 태영건설 (009410)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **125.00**
- Error-note adjustment score: **-0.74**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.82**
- Adjusted recommendation score: **118.44**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 45, success rate: 35.56%, avg next close: -0.53%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: -1.16%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Historical error notes subtracted 0.74 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.82 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 땅속 낡은 관로 갈아 엎는다…삼성E&A 향하는 거센 매수 훈풍 | 태영건설, ‘구미 파크원 데시앙’ 선착순 계약 | '구미 파크원 데시앙', 19일 선착순 동·호지정 계약

### 5. 태영건설 (009410)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **125.00**
- Error-note adjustment score: **-0.74**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.82**
- Adjusted recommendation score: **118.44**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 45, success rate: 35.56%, avg next close: -0.53%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: -1.16%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Historical error notes subtracted 0.74 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.82 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 땅속 낡은 관로 갈아 엎는다…삼성E&A 향하는 거센 매수 훈풍 | 태영건설, ‘구미 파크원 데시앙’ 선착순 계약 | '구미 파크원 데시앙', 19일 선착순 동·호지정 계약

### 6. 태영건설 (009410)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **125.00**
- Error-note adjustment score: **-0.74**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.82**
- Adjusted recommendation score: **118.44**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 45, success rate: 35.56%, avg next close: -0.53%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: -1.16%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Historical error notes subtracted 0.74 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.82 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 땅속 낡은 관로 갈아 엎는다…삼성E&A 향하는 거센 매수 훈풍 | 태영건설, ‘구미 파크원 데시앙’ 선착순 계약 | '구미 파크원 데시앙', 19일 선착순 동·호지정 계약

### 7. 태영건설 (009410)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **125.00**
- Error-note adjustment score: **-0.74**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.82**
- Adjusted recommendation score: **118.44**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 45, success rate: 35.56%, avg next close: -0.53%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: -1.16%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Historical error notes subtracted 0.74 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.82 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 땅속 낡은 관로 갈아 엎는다…삼성E&A 향하는 거센 매수 훈풍 | 태영건설, ‘구미 파크원 데시앙’ 선착순 계약 | '구미 파크원 데시앙', 19일 선착순 동·호지정 계약

### 8. 태영건설 (009410)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **125.00**
- Error-note adjustment score: **-0.74**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.82**
- Adjusted recommendation score: **118.44**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 45, success rate: 35.56%, avg next close: -0.53%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: -1.16%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Historical error notes subtracted 0.74 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.82 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 땅속 낡은 관로 갈아 엎는다…삼성E&A 향하는 거센 매수 훈풍 | 태영건설, ‘구미 파크원 데시앙’ 선착순 계약 | '구미 파크원 데시앙', 19일 선착순 동·호지정 계약

### 9. 태영건설 (009410)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **125.00**
- Error-note adjustment score: **-0.74**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.82**
- Adjusted recommendation score: **118.44**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 45, success rate: 35.56%, avg next close: -0.53%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: -1.16%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Historical error notes subtracted 0.74 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.82 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 땅속 낡은 관로 갈아 엎는다…삼성E&A 향하는 거센 매수 훈풍 | 태영건설, ‘구미 파크원 데시앙’ 선착순 계약 | '구미 파크원 데시앙', 19일 선착순 동·호지정 계약

### 10. 태영건설 (009410)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **125.00**
- Error-note adjustment score: **-0.74**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.82**
- Adjusted recommendation score: **118.44**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 45, success rate: 35.56%, avg next close: -0.53%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 0.00%
- Next close return data: -1.16%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 7. Historical error notes subtracted 0.74 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.82 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 땅속 낡은 관로 갈아 엎는다…삼성E&A 향하는 거센 매수 훈풍 | 태영건설, ‘구미 파크원 데시앙’ 선착순 계약 | '구미 파크원 데시앙', 19일 선착순 동·호지정 계약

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
