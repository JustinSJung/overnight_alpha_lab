# Daily Stock Candidate Report - 2026-12-09

Generated at: 2026-12-09 07:28:18

ML dataset: `data/processed/ml_dataset_20261209.csv`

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
| 424870 | 이뮨온시아 | 10 | 10 | 100.00% | 16.52% | relatively_positive_history | 9.00 |
| 365330 | 에스와이스틸텍 | 3 | 3 | 100.00% | 4.62% | relatively_positive_history | 9.00 |
| 006280 | 녹십자 | 13 | 13 | 100.00% | 4.07% | relatively_positive_history | 9.00 |
| 200130 | 콜마비앤에이치 | 15 | 15 | 100.00% | 3.14% | relatively_positive_history | 9.00 |
| 052460 | 아이크래프트 | 12 | 12 | 100.00% | 3.50% | relatively_positive_history | 9.00 |
| 010170 | 대한광통신 | 46 | 46 | 100.00% | 3.06% | relatively_positive_history | 9.00 |
| 012030 | DB | 3 | 3 | 100.00% | 7.97% | relatively_positive_history | 9.00 |
| 037350 | 성도이엔지 | 3 | 3 | 100.00% | 3.87% | relatively_positive_history | 9.00 |
| 122830 | 원포유 | 9 | 9 | 100.00% | 6.26% | relatively_positive_history | 9.00 |
| 288180 | 케이피항공산업 | 13 | 13 | 92.31% | 5.06% | relatively_positive_history | 8.87 |

## Event-Type Success Rate Adjustment

The recommender also applies event-type performance adjustments based on historical success rates and average next-day returns.

| Event Type | Total | Evaluated | Success Rate | Avg Next Close | Total Adj |
|---|---:|---:|---:|---:|---:|
| merger | 1203 | 1042 | 47.12% | 4.20% | 4.00 |
| convertible_bond | 1991 | 1618 | 57.29% | 0.35% | 3.00 |
| investment_decision | 779 | 652 | 47.09% | 0.17% | 0.00 |
| bonus_issue | 166 | 159 | 54.09% | 0.77% | 0.00 |
| paid_in_capital_increase | 3614 | 3033 | 54.63% | -0.10% | 0.00 |
| lawsuit | 854 | 711 | 52.88% | -0.23% | 0.00 |
| disclosure_violation | 256 | 182 | 42.86% | -0.88% | -3.00 |
| bond_with_warrant | 184 | 172 | 37.21% | 0.21% | -3.00 |
| supply_contract | 2454 | 2059 | 40.07% | -0.48% | -3.00 |
| major_shareholder_change | 3894 | 3201 | 39.27% | -0.54% | -3.00 |
| spin_off | 188 | 152 | 34.87% | 0.79% | -6.00 |
| earnings_guidance | 113 | 102 | 27.45% | -1.52% | -8.00 |

## Error-Note Learning Adjustment

The recommender also reads past error notes and applies event-type level confidence adjustments from `confidence_adjustment` values.

| Event Type | Notes | Success | Failure | Pending | Adjustment |
|---|---:|---:|---:|---:|---:|
| convertible_bond | 1991 | 927 | 691 | 373 | 1.29 |
| paid_in_capital_increase | 3614 | 1657 | 1376 | 581 | 1.15 |
| lawsuit | 854 | 376 | 335 | 143 | 1.02 |
| bonus_issue | 166 | 86 | 73 | 7 | 0.36 |
| disclosure_violation | 256 | 78 | 104 | 74 | 0.30 |
| bond_with_warrant | 184 | 64 | 108 | 12 | -0.02 |
| supply_contract | 2454 | 825 | 1234 | 395 | -0.64 |
| investment_decision | 779 | 307 | 345 | 127 | -1.13 |
| merger | 1203 | 491 | 551 | 161 | -1.17 |
| earnings_guidance | 113 | 28 | 74 | 11 | -1.29 |

## Positive Candidates

### 1. 빅텍 (065450)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **155.00**
- Error-note adjustment score: **-0.64**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.54**
- Adjusted recommendation score: **156.90**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 26, success rate: 76.92%, avg next close: 0.20%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: 1.80%
- Next close return data: 1.08%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 13. Historical error notes subtracted 0.64 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.54 points. Stock pattern label is relatively_positive_history.
- Related news examples: 12월 8일 주식시장 주요공시 | [코스피·코스닥,SK하이닉스 LIG디펜스앤에어로스페이스 멜콘 빅텍 카카... | 빅텍, 한화시스템과 K2 전차 열상 유닛 공급 계약

### 2. 팬엔터테인먼트 (068050)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **150.00**
- Error-note adjustment score: **-0.64**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.50**
- Adjusted recommendation score: **151.86**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 1, success rate: 100.00%, avg next close: 9.76%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.94%
- Next close return data: 9.76%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 12. Historical error notes subtracted 0.64 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.50 points. Stock pattern label is relatively_positive_history.
- Related news examples: 12월 8일 주식시장 주요공시 | [N2 모닝 경제 브리핑-12월 9일] 美 증시, 3대 지수 동반 상승…반도체주... | 기업 공시 [12월 8일]

### 3. 라이콤 (388790)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.64**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-1.38**
- Adjusted recommendation score: **134.98**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 2, success rate: 50.00%, avg next close: -1.00%, pattern: not_enough_data
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -0.43%
- Next close return data: -2.56%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.64 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 1.38 points. Stock pattern label is not_enough_data.
- Related news examples: 12월 8일 주식시장 주요공시 | [코스피·코스닥,SK하이닉스 LIG디펜스앤에어로스페이스 멜콘 빅텍 카카... | [N2 모닝 경제 브리핑-12월 9일] 美 증시, 3대 지수 동반 상승…반도체주...

### 4. 케이피항공산업 (288180)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **0.36**
- Event-type performance adjustment score: **0.00**
- Stock-specific pattern adjustment score: **8.87**
- Adjusted recommendation score: **129.23**
- Risk level: **LOW**
- Event type: `bonus_issue`
- Stock-specific evaluated cases: 13, success rate: 92.31%, avg next close: 5.06%, pattern: relatively_positive_history
- Disclosure title: 주권매매거래정지              (무상증자)
- Next open return data: -0.30%
- Next close return data: 5.71%
- Reason: Event type is bonus_issue. Initial direction is positive. Event score is 60. News attention score is 5. News sentiment score is 8. Historical error notes added 0.36 points. Event-type performance did not change the score. Stock-specific history added 8.87 points. Stock pattern label is relatively_positive_history.
- Related news examples: 12월 8일 주식시장 주요공시 | [코스피·코스닥,SK하이닉스 LIG디펜스앤에어로스페이스 멜콘 빅텍 카카... | [아주증시포커스] 5년 전보다 더 두려운 '반도체의 겨울'

### 5. 케이피항공산업 (288180)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **0.36**
- Event-type performance adjustment score: **0.00**
- Stock-specific pattern adjustment score: **8.87**
- Adjusted recommendation score: **129.23**
- Risk level: **LOW**
- Event type: `bonus_issue`
- Stock-specific evaluated cases: 13, success rate: 92.31%, avg next close: 5.06%, pattern: relatively_positive_history
- Disclosure title: 주권매매거래정지              (무상증자)
- Next open return data: -0.30%
- Next close return data: 5.71%
- Reason: Event type is bonus_issue. Initial direction is positive. Event score is 60. News attention score is 5. News sentiment score is 8. Historical error notes added 0.36 points. Event-type performance did not change the score. Stock-specific history added 8.87 points. Stock pattern label is relatively_positive_history.
- Related news examples: 12월 8일 주식시장 주요공시 | [코스피·코스닥,SK하이닉스 LIG디펜스앤에어로스페이스 멜콘 빅텍 카카... | [아주증시포커스] 5년 전보다 더 두려운 '반도체의 겨울'

### 6. 케이피항공산업 (288180)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **0.36**
- Event-type performance adjustment score: **0.00**
- Stock-specific pattern adjustment score: **8.87**
- Adjusted recommendation score: **129.23**
- Risk level: **LOW**
- Event type: `bonus_issue`
- Stock-specific evaluated cases: 13, success rate: 92.31%, avg next close: 5.06%, pattern: relatively_positive_history
- Disclosure title: 주권매매거래정지              (무상증자)
- Next open return data: -0.30%
- Next close return data: 5.71%
- Reason: Event type is bonus_issue. Initial direction is positive. Event score is 60. News attention score is 5. News sentiment score is 8. Historical error notes added 0.36 points. Event-type performance did not change the score. Stock-specific history added 8.87 points. Stock pattern label is relatively_positive_history.
- Related news examples: 12월 8일 주식시장 주요공시 | [코스피·코스닥,SK하이닉스 LIG디펜스앤에어로스페이스 멜콘 빅텍 카카... | [아주증시포커스] 5년 전보다 더 두려운 '반도체의 겨울'

### 7. 케이피항공산업 (288180)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **0.36**
- Event-type performance adjustment score: **0.00**
- Stock-specific pattern adjustment score: **8.87**
- Adjusted recommendation score: **129.23**
- Risk level: **LOW**
- Event type: `bonus_issue`
- Stock-specific evaluated cases: 13, success rate: 92.31%, avg next close: 5.06%, pattern: relatively_positive_history
- Disclosure title: 주권매매거래정지              (무상증자)
- Next open return data: -0.30%
- Next close return data: 5.71%
- Reason: Event type is bonus_issue. Initial direction is positive. Event score is 60. News attention score is 5. News sentiment score is 8. Historical error notes added 0.36 points. Event-type performance did not change the score. Stock-specific history added 8.87 points. Stock pattern label is relatively_positive_history.
- Related news examples: 12월 8일 주식시장 주요공시 | [코스피·코스닥,SK하이닉스 LIG디펜스앤에어로스페이스 멜콘 빅텍 카카... | [아주증시포커스] 5년 전보다 더 두려운 '반도체의 겨울'

### 8. 케이피항공산업 (288180)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **0.36**
- Event-type performance adjustment score: **0.00**
- Stock-specific pattern adjustment score: **8.87**
- Adjusted recommendation score: **129.23**
- Risk level: **LOW**
- Event type: `bonus_issue`
- Stock-specific evaluated cases: 13, success rate: 92.31%, avg next close: 5.06%, pattern: relatively_positive_history
- Disclosure title: 주권매매거래정지              (무상증자)
- Next open return data: -0.30%
- Next close return data: 5.71%
- Reason: Event type is bonus_issue. Initial direction is positive. Event score is 60. News attention score is 5. News sentiment score is 8. Historical error notes added 0.36 points. Event-type performance did not change the score. Stock-specific history added 8.87 points. Stock pattern label is relatively_positive_history.
- Related news examples: 12월 8일 주식시장 주요공시 | [코스피·코스닥,SK하이닉스 LIG디펜스앤에어로스페이스 멜콘 빅텍 카카... | [아주증시포커스] 5년 전보다 더 두려운 '반도체의 겨울'

### 9. 케이피항공산업 (288180)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **0.36**
- Event-type performance adjustment score: **0.00**
- Stock-specific pattern adjustment score: **8.87**
- Adjusted recommendation score: **129.23**
- Risk level: **LOW**
- Event type: `bonus_issue`
- Stock-specific evaluated cases: 13, success rate: 92.31%, avg next close: 5.06%, pattern: relatively_positive_history
- Disclosure title: 주권매매거래정지              (무상증자)
- Next open return data: -0.30%
- Next close return data: 5.71%
- Reason: Event type is bonus_issue. Initial direction is positive. Event score is 60. News attention score is 5. News sentiment score is 8. Historical error notes added 0.36 points. Event-type performance did not change the score. Stock-specific history added 8.87 points. Stock pattern label is relatively_positive_history.
- Related news examples: 12월 8일 주식시장 주요공시 | [코스피·코스닥,SK하이닉스 LIG디펜스앤에어로스페이스 멜콘 빅텍 카카... | [아주증시포커스] 5년 전보다 더 두려운 '반도체의 겨울'

### 10. 케이피항공산업 (288180)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **120.00**
- Error-note adjustment score: **0.36**
- Event-type performance adjustment score: **0.00**
- Stock-specific pattern adjustment score: **8.87**
- Adjusted recommendation score: **129.23**
- Risk level: **LOW**
- Event type: `bonus_issue`
- Stock-specific evaluated cases: 13, success rate: 92.31%, avg next close: 5.06%, pattern: relatively_positive_history
- Disclosure title: 주권매매거래정지              (무상증자)
- Next open return data: -0.30%
- Next close return data: 5.71%
- Reason: Event type is bonus_issue. Initial direction is positive. Event score is 60. News attention score is 5. News sentiment score is 8. Historical error notes added 0.36 points. Event-type performance did not change the score. Stock-specific history added 8.87 points. Stock pattern label is relatively_positive_history.
- Related news examples: 12월 8일 주식시장 주요공시 | [코스피·코스닥,SK하이닉스 LIG디펜스앤에어로스페이스 멜콘 빅텍 카카... | [아주증시포커스] 5년 전보다 더 두려운 '반도체의 겨울'

## Volatile Watchlist

No candidates in this section.

## General Watchlist

No candidates in this section.

## Risk / Avoid Review List

### 1. 우원개발 (046940)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **149.00**
- Error-note adjustment score: **-0.64**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.69**
- Adjusted recommendation score: **142.67**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 7, success rate: 42.86%, avg next close: -0.44%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -0.59%
- Next close return data: 1.19%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 13. Negative keyword count is 2. Historical error notes subtracted 0.64 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.69 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 12월 8일 주식시장 주요공시 | 철도 인프라 투자 기대 커지자… 대아티아이·유신도 '휘파람' | [단독] 우원미래산업, 신안산선 '납품' 계약으로 시공까지?…무등록·재...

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
