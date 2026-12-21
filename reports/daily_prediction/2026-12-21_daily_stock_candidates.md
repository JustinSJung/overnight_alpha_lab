# Daily Stock Candidate Report - 2026-12-21

Generated at: 2026-12-21 03:25:41

ML dataset: `data/processed/ml_dataset_20261221.csv`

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
| 365330 | 에스와이스틸텍 | 3 | 3 | 100.00% | 4.62% | relatively_positive_history | 9.00 |
| 200130 | 콜마비앤에이치 | 15 | 15 | 100.00% | 3.14% | relatively_positive_history | 9.00 |
| 122830 | 원포유 | 9 | 9 | 100.00% | 6.26% | relatively_positive_history | 9.00 |
| 290740 | 액트로 | 13 | 13 | 100.00% | 3.13% | relatively_positive_history | 9.00 |
| 424870 | 이뮨온시아 | 10 | 10 | 100.00% | 16.52% | relatively_positive_history | 9.00 |
| 012030 | DB | 3 | 3 | 100.00% | 7.97% | relatively_positive_history | 9.00 |
| 010170 | 대한광통신 | 46 | 46 | 100.00% | 3.06% | relatively_positive_history | 9.00 |
| 037350 | 성도이엔지 | 3 | 3 | 100.00% | 3.87% | relatively_positive_history | 9.00 |
| 006280 | 녹십자 | 14 | 14 | 92.86% | 3.72% | relatively_positive_history | 8.88 |

## Event-Type Success Rate Adjustment

The recommender also applies event-type performance adjustments based on historical success rates and average next-day returns.

| Event Type | Total | Evaluated | Success Rate | Avg Next Close | Total Adj |
|---|---:|---:|---:|---:|---:|
| merger | 1324 | 1139 | 46.27% | 3.73% | 4.00 |
| convertible_bond | 2221 | 1832 | 57.31% | 0.33% | 3.00 |
| investment_decision | 871 | 740 | 48.65% | 0.02% | 0.00 |
| bonus_issue | 200 | 193 | 45.60% | 0.33% | 0.00 |
| paid_in_capital_increase | 4125 | 3519 | 54.28% | -0.16% | 0.00 |
| lawsuit | 886 | 742 | 52.43% | -0.18% | 0.00 |
| spin_off | 203 | 167 | 36.53% | 1.06% | -1.00 |
| bond_with_warrant | 199 | 186 | 41.40% | 0.02% | -3.00 |
| disclosure_violation | 274 | 200 | 42.00% | -0.75% | -3.00 |
| major_shareholder_change | 4585 | 3845 | 43.51% | -0.52% | -3.00 |
| supply_contract | 2924 | 2470 | 39.92% | -0.45% | -3.00 |
| earnings_guidance | 114 | 103 | 27.18% | -1.51% | -8.00 |

## Error-Note Learning Adjustment

The recommender also reads past error notes and applies event-type level confidence adjustments from `confidence_adjustment` values.

| Event Type | Notes | Success | Failure | Pending | Adjustment |
|---|---:|---:|---:|---:|---:|
| convertible_bond | 2221 | 1050 | 782 | 389 | 1.31 |
| paid_in_capital_increase | 4125 | 1910 | 1609 | 606 | 1.14 |
| lawsuit | 886 | 389 | 353 | 144 | 1.00 |
| bond_with_warrant | 199 | 77 | 109 | 13 | 0.29 |
| disclosure_violation | 274 | 84 | 116 | 74 | 0.26 |
| bonus_issue | 200 | 88 | 105 | 7 | -0.38 |
| supply_contract | 2924 | 986 | 1484 | 454 | -0.66 |
| investment_decision | 871 | 360 | 380 | 131 | -0.99 |
| merger | 1324 | 527 | 612 | 185 | -1.25 |
| earnings_guidance | 114 | 28 | 75 | 11 | -1.31 |

## Positive Candidates

### 1. M83 (476080)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **142.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **7.15**
- Adjusted recommendation score: **145.49**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 5, success rate: 80.00%, avg next close: 1.02%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: -0.18%
- Next close return data: -1.23%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Negative keyword count is 1. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 7.15 points. Stock pattern label is relatively_positive_history.
- Related news examples: 12월 18일 주식시장 주요공시 | M83, 드라마 VFX 공급계약 22.7% 증액 | M83, 드라마 VFX 공급계약 68억7000만원으로 증액

### 2. 특수건설 (026150)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **144.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.03**
- Adjusted recommendation score: **140.37**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 8, success rate: 50.00%, avg next close: -0.87%, pattern: not_enough_data
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -0.40%
- Next close return data: 1.74%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 12. Negative keyword count is 2. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 0.03 points. Stock pattern label is not_enough_data.
- Related news examples: 12월 18일 주식시장 주요공시 | [N2 모닝 경제 브리핑-12월 21일] 美 증시, 기술株 강세에 3대지수 상승... | [공시]특수건설, 서울시 광암정수센터 취수원 안정화 공사 수주···559억...

### 3. 계룡건설산업 (013580)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **134.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **4.05**
- Adjusted recommendation score: **134.39**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 38, success rate: 55.26%, avg next close: 1.45%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 1.90%
- Next close return data: 4.36%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Negative keyword count is 2. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 4.05 points. Stock pattern label is relatively_positive_history.
- Related news examples: 계룡건설산업, 매출 3.32% 규모 남양주왕숙 S-8BL 아파트 공사 수주 | 출 4조 원 향한 질주…'계룡건설', 외형 성장 뒤 숨은 유동성 주목 | 계룡건설, 960억 규모 남양주왕숙 아파트 건설공사 수주

### 4. 계룡건설산업 (013580)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **134.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **4.05**
- Adjusted recommendation score: **134.39**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 38, success rate: 55.26%, avg next close: 1.45%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 1.90%
- Next close return data: 4.36%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Negative keyword count is 2. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 4.05 points. Stock pattern label is relatively_positive_history.
- Related news examples: 계룡건설산업, 매출 3.32% 규모 남양주왕숙 S-8BL 아파트 공사 수주 | 출 4조 원 향한 질주…'계룡건설', 외형 성장 뒤 숨은 유동성 주목 | 계룡건설, 960억 규모 남양주왕숙 아파트 건설공사 수주

### 5. 계룡건설산업 (013580)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **134.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **4.05**
- Adjusted recommendation score: **134.39**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 38, success rate: 55.26%, avg next close: 1.45%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 1.90%
- Next close return data: 4.36%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Negative keyword count is 2. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 4.05 points. Stock pattern label is relatively_positive_history.
- Related news examples: 계룡건설산업, 매출 3.32% 규모 남양주왕숙 S-8BL 아파트 공사 수주 | 출 4조 원 향한 질주…'계룡건설', 외형 성장 뒤 숨은 유동성 주목 | 계룡건설, 960억 규모 남양주왕숙 아파트 건설공사 수주

### 6. 계룡건설산업 (013580)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **134.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **4.05**
- Adjusted recommendation score: **134.39**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 38, success rate: 55.26%, avg next close: 1.45%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 1.90%
- Next close return data: 4.36%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Negative keyword count is 2. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 4.05 points. Stock pattern label is relatively_positive_history.
- Related news examples: 계룡건설산업, 매출 3.32% 규모 남양주왕숙 S-8BL 아파트 공사 수주 | 출 4조 원 향한 질주…'계룡건설', 외형 성장 뒤 숨은 유동성 주목 | 계룡건설, 960억 규모 남양주왕숙 아파트 건설공사 수주

### 7. 계룡건설산업 (013580)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **134.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **4.05**
- Adjusted recommendation score: **134.39**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 38, success rate: 55.26%, avg next close: 1.45%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: 1.90%
- Next close return data: 4.36%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Negative keyword count is 2. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 4.05 points. Stock pattern label is relatively_positive_history.
- Related news examples: 계룡건설산업, 매출 3.32% 규모 남양주왕숙 S-8BL 아파트 공사 수주 | 출 4조 원 향한 질주…'계룡건설', 외형 성장 뒤 숨은 유동성 주목 | 계룡건설, 960억 규모 남양주왕숙 아파트 건설공사 수주

### 8. 계룡건설산업 (013580)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **134.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **4.05**
- Adjusted recommendation score: **134.39**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 38, success rate: 55.26%, avg next close: 1.45%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 1.90%
- Next close return data: 4.36%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Negative keyword count is 2. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 4.05 points. Stock pattern label is relatively_positive_history.
- Related news examples: 계룡건설산업, 매출 3.32% 규모 남양주왕숙 S-8BL 아파트 공사 수주 | 출 4조 원 향한 질주…'계룡건설', 외형 성장 뒤 숨은 유동성 주목 | 계룡건설, 960억 규모 남양주왕숙 아파트 건설공사 수주

### 9. 계룡건설산업 (013580)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **134.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **4.05**
- Adjusted recommendation score: **134.39**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 38, success rate: 55.26%, avg next close: 1.45%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 1.90%
- Next close return data: 4.36%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Negative keyword count is 2. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 4.05 points. Stock pattern label is relatively_positive_history.
- Related news examples: 계룡건설산업, 매출 3.32% 규모 남양주왕숙 S-8BL 아파트 공사 수주 | 출 4조 원 향한 질주…'계룡건설', 외형 성장 뒤 숨은 유동성 주목 | 계룡건설, 960억 규모 남양주왕숙 아파트 건설공사 수주

### 10. 계룡건설산업 (013580)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **134.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **4.05**
- Adjusted recommendation score: **134.39**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 38, success rate: 55.26%, avg next close: 1.45%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 1.90%
- Next close return data: 4.36%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Negative keyword count is 2. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history added 4.05 points. Stock pattern label is relatively_positive_history.
- Related news examples: 계룡건설산업, 매출 3.32% 규모 남양주왕숙 S-8BL 아파트 공사 수주 | 출 4조 원 향한 질주…'계룡건설', 외형 성장 뒤 숨은 유동성 주목 | 계룡건설, 960억 규모 남양주왕숙 아파트 건설공사 수주

## Volatile Watchlist

No candidates in this section.

## General Watchlist

No candidates in this section.

## Risk / Avoid Review List

### 1. 한국주강 (025890)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **neutral_positive**
- Base recommendation score: **142.00**
- Error-note adjustment score: **-1.31**
- Event-type performance adjustment score: **-8.00**
- Stock-specific pattern adjustment score: **-7.79**
- Adjusted recommendation score: **124.90**
- Risk level: **HIGH**
- Event type: `earnings_guidance`
- Stock-specific evaluated cases: 7, success rate: 0.00%, avg next close: -1.86%, pattern: weak_historical_reaction
- Disclosure title: 영업실적등에대한전망(공정공시)              
- Next open return data: 3.29%
- Next close return data: -0.62%
- Reason: Event type is earnings_guidance. Initial direction is neutral_positive. Event score is 50. News attention score is 5. News sentiment score is 15. Negative keyword count is 1. Historical error notes subtracted 1.31 points. Event-type performance subtracted 8.00 points. Stock-specific history subtracted 7.79 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 한국주강, 1000억원 수주에도 저평가…내년 영업익 14배 전망-리서치알... | 석탄 버리고 원전으로…조용히 들썩이는 기계·로봇주, 지금이 마지막 ... | 한국주강, 1000억원 잉곳 수주로 내년 영업익 1302% 증가 전망 [리서치알...

### 2. KCC건설 (021320)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **160.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-4.12**
- Adjusted recommendation score: **152.22**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 26, success rate: 42.31%, avg next close: -1.10%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.73%
- Next close return data: 1.45%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 14. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 4.12 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [개장 전 주요 공시] 현대로템·LIG D&A·대덕전자·유안타증권·포스코... | 12월 18일 주식시장 주요공시 | 수주 ‘훈풍’에도 돈 안 도는 건설사…순차입금 4년 새 4배↑

### 3. KCC건설 (021320)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **160.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-4.12**
- Adjusted recommendation score: **152.22**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 26, success rate: 42.31%, avg next close: -1.10%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.73%
- Next close return data: 1.45%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 14. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 4.12 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [개장 전 주요 공시] 현대로템·LIG D&A·대덕전자·유안타증권·포스코... | 12월 18일 주식시장 주요공시 | 수주 ‘훈풍’에도 돈 안 도는 건설사…순차입금 4년 새 4배↑

### 4. KCC건설 (021320)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **160.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-4.12**
- Adjusted recommendation score: **152.22**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 26, success rate: 42.31%, avg next close: -1.10%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.73%
- Next close return data: 1.45%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 14. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 4.12 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [개장 전 주요 공시] 현대로템·LIG D&A·대덕전자·유안타증권·포스코... | 12월 18일 주식시장 주요공시 | 수주 ‘훈풍’에도 돈 안 도는 건설사…순차입금 4년 새 4배↑

### 5. KCC건설 (021320)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **160.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-4.12**
- Adjusted recommendation score: **152.22**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 26, success rate: 42.31%, avg next close: -1.10%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: 0.73%
- Next close return data: 1.45%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 14. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 4.12 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [개장 전 주요 공시] 현대로템·LIG D&A·대덕전자·유안타증권·포스코... | 12월 18일 주식시장 주요공시 | 수주 ‘훈풍’에도 돈 안 도는 건설사…순차입금 4년 새 4배↑

### 6. KCC건설 (021320)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **160.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-4.12**
- Adjusted recommendation score: **152.22**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 26, success rate: 42.31%, avg next close: -1.10%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: 0.73%
- Next close return data: 1.45%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 14. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 4.12 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [개장 전 주요 공시] 현대로템·LIG D&A·대덕전자·유안타증권·포스코... | 12월 18일 주식시장 주요공시 | 수주 ‘훈풍’에도 돈 안 도는 건설사…순차입금 4년 새 4배↑

### 7. KCC건설 (021320)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **160.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-4.12**
- Adjusted recommendation score: **152.22**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 26, success rate: 42.31%, avg next close: -1.10%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: 0.73%
- Next close return data: 1.45%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 14. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 4.12 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [개장 전 주요 공시] 현대로템·LIG D&A·대덕전자·유안타증권·포스코... | 12월 18일 주식시장 주요공시 | 수주 ‘훈풍’에도 돈 안 도는 건설사…순차입금 4년 새 4배↑

### 8. KCC건설 (021320)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **160.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-4.12**
- Adjusted recommendation score: **152.22**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 26, success rate: 42.31%, avg next close: -1.10%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: 0.73%
- Next close return data: 1.45%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 14. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 4.12 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [개장 전 주요 공시] 현대로템·LIG D&A·대덕전자·유안타증권·포스코... | 12월 18일 주식시장 주요공시 | 수주 ‘훈풍’에도 돈 안 도는 건설사…순차입금 4년 새 4배↑

### 9. KCC건설 (021320)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **160.00**
- Error-note adjustment score: **-0.66**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-4.12**
- Adjusted recommendation score: **152.22**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 26, success rate: 42.31%, avg next close: -1.10%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.73%
- Next close return data: 1.45%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 14. Historical error notes subtracted 0.66 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 4.12 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [개장 전 주요 공시] 현대로템·LIG D&A·대덕전자·유안타증권·포스코... | 12월 18일 주식시장 주요공시 | 수주 ‘훈풍’에도 돈 안 도는 건설사…순차입금 4년 새 4배↑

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
