# Daily Stock Candidate Report - 2026-12-08

Generated at: 2026-12-08 08:27:36

ML dataset: `data/processed/ml_dataset_20261208.csv`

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
| 122830 | 원포유 | 9 | 9 | 100.00% | 6.26% | relatively_positive_history | 9.00 |
| 037350 | 성도이엔지 | 3 | 3 | 100.00% | 3.87% | relatively_positive_history | 9.00 |
| 950260 | 인제니아테라퓨틱스 | 9 | 9 | 100.00% | 3.04% | relatively_positive_history | 9.00 |
| 424870 | 이뮨온시아 | 10 | 10 | 100.00% | 16.52% | relatively_positive_history | 9.00 |
| 012030 | DB | 3 | 3 | 100.00% | 7.97% | relatively_positive_history | 9.00 |
| 010170 | 대한광통신 | 46 | 46 | 100.00% | 3.06% | relatively_positive_history | 9.00 |
| 006280 | 녹십자 | 13 | 13 | 100.00% | 4.07% | relatively_positive_history | 9.00 |
| 200130 | 콜마비앤에이치 | 15 | 15 | 100.00% | 3.14% | relatively_positive_history | 9.00 |
| 052460 | 아이크래프트 | 12 | 12 | 100.00% | 3.50% | relatively_positive_history | 9.00 |
| 161000 | 애경케미칼 | 25 | 25 | 92.00% | 3.49% | relatively_positive_history | 8.86 |

## Event-Type Success Rate Adjustment

The recommender also applies event-type performance adjustments based on historical success rates and average next-day returns.

| Event Type | Total | Evaluated | Success Rate | Avg Next Close | Total Adj |
|---|---:|---:|---:|---:|---:|
| merger | 1155 | 994 | 48.39% | 4.43% | 4.00 |
| convertible_bond | 1931 | 1558 | 56.23% | 0.42% | 3.00 |
| investment_decision | 759 | 632 | 48.58% | 0.22% | 0.00 |
| bonus_issue | 154 | 147 | 50.34% | 0.36% | 0.00 |
| paid_in_capital_increase | 3530 | 2949 | 53.85% | -0.08% | 0.00 |
| lawsuit | 793 | 650 | 48.46% | -0.16% | 0.00 |
| disclosure_violation | 249 | 175 | 44.57% | -0.94% | -3.00 |
| bond_with_warrant | 184 | 172 | 37.21% | 0.21% | -3.00 |
| spin_off | 168 | 132 | 40.15% | 0.86% | -3.00 |
| major_shareholder_change | 3872 | 3179 | 39.41% | -0.55% | -3.00 |
| supply_contract | 2433 | 2038 | 40.24% | -0.48% | -3.00 |
| earnings_guidance | 113 | 102 | 27.45% | -1.52% | -8.00 |

## Error-Note Learning Adjustment

The recommender also reads past error notes and applies event-type level confidence adjustments from `confidence_adjustment` values.

| Event Type | Notes | Success | Failure | Pending | Adjustment |
|---|---:|---:|---:|---:|---:|
| convertible_bond | 1931 | 876 | 682 | 373 | 1.21 |
| paid_in_capital_increase | 3530 | 1588 | 1361 | 581 | 1.09 |
| lawsuit | 793 | 315 | 335 | 143 | 0.72 |
| disclosure_violation | 249 | 78 | 97 | 74 | 0.40 |
| bonus_issue | 154 | 74 | 73 | 7 | -0.01 |
| bond_with_warrant | 184 | 64 | 108 | 12 | -0.02 |
| supply_contract | 2433 | 820 | 1218 | 395 | -0.63 |
| investment_decision | 759 | 307 | 325 | 127 | -0.97 |
| merger | 1155 | 481 | 513 | 161 | -1.03 |
| earnings_guidance | 113 | 28 | 74 | 11 | -1.29 |

## Positive Candidates

### 1. 에스티아이 (039440)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **150.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.50**
- Adjusted recommendation score: **148.87**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 1, success rate: 100.00%, avg next close: 0.95%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -3.82%
- Next close return data: 0.95%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 12. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.50 points. Stock pattern label is relatively_positive_history.
- Related news examples: 바이오프린팅 기대감 커지나… 티앤알바이오팹·로킷헬스케어 상승랠리 | 삼성전자·SK하이닉스 국내 투자 확대에 코스닥 장비기업 수주 확대 '호... | 12월 7일 주식시장 주요공시

### 2. 코닉오토메이션 (391710)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **150.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **1.44**
- Adjusted recommendation score: **147.81**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 4, success rate: 50.00%, avg next close: 1.83%, pattern: not_enough_data
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.51%
- Next close return data: -2.73%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 12. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history added 1.44 points. Stock pattern label is not_enough_data.
- Related news examples: 공장 자동화 투자 확대 기대…포스코DX·이삭엔지니어링 '훨훨' | 12월 7일 주식시장 주요공시 | [N2 모닝 경제 브리핑-12월 8일] 美 증시, AI주 매도세에 3대 지수 동반...

### 3. 삼일씨엔에스 (004440)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **150.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-0.14**
- Adjusted recommendation score: **146.23**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 4, success rate: 50.00%, avg next close: -0.11%, pattern: not_enough_data
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -3.41%
- Next close return data: 0.57%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 12. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 0.14 points. Stock pattern label is not_enough_data.
- Related news examples: 해상풍력 시장 커지나… 세아제강·씨에스윈드 매수 온기 뚜렷 | 철도 인프라 투자 기대 커지자… 대아티아이·유신도 '휘파람' | 12월 7일 주식시장 주요공시

### 4. 테스 (095610)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **7.50**
- Adjusted recommendation score: **143.87**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 3, success rate: 100.00%, avg next close: 2.91%, pattern: relatively_positive_history
- Disclosure title: 단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: -4.61%
- Next close return data: 0.67%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history added 7.50 points. Stock pattern label is relatively_positive_history.
- Related news examples: 메리츠증권 "반도체 장비 시장 2000억달러 돌파…2027년 장비주 슈퍼사... | [코스닥 기관] 자금 바이오·이차전지로…에코프로비엠·리가켐바이오 ... | "킬러 본능 여기 있다, 돈 내놔라"…UFC 회장의 혹평 비웃은 마차도 개리...

### 5. IPARK현대산업개발 (294870)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **135.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **4.07**
- Adjusted recommendation score: **135.44**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 37, success rate: 56.76%, avg next close: 2.36%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -1.77%
- Next close return data: 0.59%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 9. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history added 4.07 points. Stock pattern label is relatively_positive_history.
- Related news examples: 빠른 인허가로 탄력받은 송파 한양1차, 시공사 선정도 빨라질까 | 용적률 인센티브에도 밀렸던 대구 건설사…'브랜드 장벽' 넘을 수 있을... | "7단지도 단독입찰?"…반환점 돈 '30조 목동 재건축' 경쟁입찰 제로

### 6. IPARK현대산업개발 (294870)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **135.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **4.07**
- Adjusted recommendation score: **135.44**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 37, success rate: 56.76%, avg next close: 2.36%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -1.77%
- Next close return data: 0.59%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 9. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history added 4.07 points. Stock pattern label is relatively_positive_history.
- Related news examples: 빠른 인허가로 탄력받은 송파 한양1차, 시공사 선정도 빨라질까 | 용적률 인센티브에도 밀렸던 대구 건설사…'브랜드 장벽' 넘을 수 있을... | "7단지도 단독입찰?"…반환점 돈 '30조 목동 재건축' 경쟁입찰 제로

### 7. 한신공영 (004960)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **130.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.34**
- Adjusted recommendation score: **131.71**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 18, success rate: 66.67%, avg next close: -0.01%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -0.32%
- Next close return data: 0.48%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.34 points. Stock pattern label is relatively_positive_history.
- Related news examples: 한신공영, 10년째 배당…50억 규모 자사주 추가 소각 | 12월 7일 주식시장 주요공시 | [코스피·코스닥, 현대건설 에스티아이 LG에너지솔루션 코오롱글로벌 테...

### 8. 한신공영 (004960)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **130.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **5.34**
- Adjusted recommendation score: **131.71**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 18, success rate: 66.67%, avg next close: -0.01%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -0.32%
- Next close return data: 0.48%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history added 5.34 points. Stock pattern label is relatively_positive_history.
- Related news examples: 한신공영, 10년째 배당…50억 규모 자사주 추가 소각 | 12월 7일 주식시장 주요공시 | [코스피·코스닥, 현대건설 에스티아이 LG에너지솔루션 코오롱글로벌 테...

### 9. HDC (012630)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **127.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **0.00**
- Adjusted recommendation score: **123.37**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 23, success rate: 52.17%, avg next close: 0.09%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: 0.00%
- Next close return data: 2.14%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 1. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history did not change the score. Stock pattern label is relatively_positive_history.
- Related news examples: [마켓뷰] 반등 성공한 코스피, 2% 상승…지주사株 강세 | 서울시, 민관 협력 주거취약계층 240가구 집수리 | 철도 인프라 투자 기대 커지자… 대아티아이·유신도 '휘파람'

### 10. 다스코 (058730)

- Candidate type: **POSITIVE_CANDIDATE**
- Expected direction: **positive**
- Base recommendation score: **117.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **2.55**
- Adjusted recommendation score: **115.92**
- Risk level: **LOW**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 16, success rate: 62.50%, avg next close: -0.66%, pattern: relatively_positive_history
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결(자율공시)              
- Next open return data: -0.19%
- Next close return data: 1.88%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Negative keyword count is 1. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history added 2.55 points. Stock pattern label is relatively_positive_history.
- Related news examples: 전후 재건 테마 매수세 확산… 삼성물산·대우건설·HD건설기계 주목을 | 레이크머티리얼즈 12% 급등…KCC·한화까지 태양광 관련주 강세 | '심야 갑질'로 유명해진 그 회사서 지난 5년간 일어난 일 [이달의 기업살...

## Volatile Watchlist

### 1. 보로노이 (310210)

- Candidate type: **WATCHLIST_VOLATILE**
- Expected direction: **volatile**
- Base recommendation score: **85.00**
- Error-note adjustment score: **-0.97**
- Event-type performance adjustment score: **0.00**
- Stock-specific pattern adjustment score: **5.52**
- Adjusted recommendation score: **89.55**
- Risk level: **MEDIUM**
- Event type: `investment_decision`
- Stock-specific evaluated cases: 23, success rate: 82.61%, avg next close: -0.25%, pattern: relatively_positive_history
- Disclosure title: [기재정정]투자판단관련주요경영사항(임상시험계획변경승인)              (VRN110755의 제 1/2상 임상시험)
- Next open return data: -3.26%
- Next close return data: 10.34%
- Reason: Event type is investment_decision. Initial direction is volatile. Event score is 30. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.97 points. Event-type performance did not change the score. Stock-specific history added 5.52 points. Stock pattern label is relatively_positive_history.
- Related news examples: [바이오 마감 브리핑]제약주 동반 상승…엔젠바이오 상·코오롱티슈진 ... | 코스피, 외국인 1조원 '팔자'에도 2% 상승…5300선 회복 | 메리츠증권 "글로벌 제약사 특허 절벽 시작…한미약품 신약 기술수출 기...

## General Watchlist

No candidates in this section.

## Risk / Avoid Review List

### 1. 진흥기업 (002780)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **99.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.59**
- Adjusted recommendation score: **89.78**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 11, success rate: 27.27%, avg next close: -0.14%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -2.25%
- Next close return data: -0.37%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 3. Negative keyword count is 2. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.59 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 서울 공급 감소 우려 속 ‘해링턴 플레이스 장위포레’ 연내 분양 | 제주 설화부터 바다까지…융복합 문화콘텐츠 4종 선보여 | 하나은행, 외국인투자기업 국내 퇴직연금 정착 돕는다…맞춤형 컨설팅...

### 2. 메디포스트 (078160)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **volatile**
- Base recommendation score: **100.00**
- Error-note adjustment score: **-1.03**
- Event-type performance adjustment score: **4.00**
- Stock-specific pattern adjustment score: **-3.00**
- Adjusted recommendation score: **99.97**
- Risk level: **HIGH**
- Event type: `merger`
- Stock-specific evaluated cases: 2, success rate: 0.00%, avg next close: -0.76%, pattern: weak_historical_reaction
- Disclosure title: 주요사항보고서(회사합병결정)
- Next open return data: -5.30%
- Next close return data: -0.76%
- Reason: Event type is merger. Initial direction is volatile. Event score is 30. News attention score is 5. News sentiment score is 13. Historical error notes subtracted 1.03 points. Event-type performance added 4.00 points. Stock-specific history subtracted 3.00 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 메디포스트, 면역세포치료제 품는다…카티스템 日 허가·美 3상도 추진 | 메디포스트, 이뮤니크 6년 만에 흡수합병…달라진 R&D 셈법 | [제약·바이오 트렌드] 메디포스트, 자회사 이뮤니크 흡수합병…세포치...

### 3. 메디포스트 (078160)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **volatile**
- Base recommendation score: **100.00**
- Error-note adjustment score: **-1.03**
- Event-type performance adjustment score: **4.00**
- Stock-specific pattern adjustment score: **-3.00**
- Adjusted recommendation score: **99.97**
- Risk level: **HIGH**
- Event type: `merger`
- Stock-specific evaluated cases: 2, success rate: 0.00%, avg next close: -0.76%, pattern: weak_historical_reaction
- Disclosure title: 주요사항보고서(회사합병결정)
- Next open return data: -5.30%
- Next close return data: -0.76%
- Reason: Event type is merger. Initial direction is volatile. Event score is 30. News attention score is 5. News sentiment score is 13. Historical error notes subtracted 1.03 points. Event-type performance added 4.00 points. Stock-specific history subtracted 3.00 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 메디포스트, 면역세포치료제 품는다…카티스템 日 허가·美 3상도 추진 | 메디포스트, 이뮤니크 6년 만에 흡수합병…달라진 R&D 셈법 | [제약·바이오 트렌드] 메디포스트, 자회사 이뮤니크 흡수합병…세포치...

### 4. 코오롱글로벌 (003070)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **110.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-0.08**
- Adjusted recommendation score: **106.29**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 51, success rate: 45.10%, avg next close: 0.40%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.37%
- Next close return data: 1.72%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 4. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 0.08 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 2차전지 반등에 코스피 2% 상승…5300선 회복 | 美 임상 3상 두 번 실패에도 "한 걸음 더" … 코오롱, 영상 통해 재도전... | '아르크스 김포 하늘채', 김포 양촌읍에 1200세대 규모 공동주택 조성 추...

### 5. SNT홀딩스 (036530)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **117.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-6.08**
- Adjusted recommendation score: **107.29**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 12, success rate: 8.33%, avg next close: -0.15%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결(자회사의 주요경영사항)              
- Next open return data: -0.53%
- Next close return data: 8.55%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 6. Negative keyword count is 1. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 6.08 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [특징주] AK홀딩스, '주가 누르기 방지법'·자본시장 개혁 기대감에 10%대... | [특징주] SNT홀딩스, 지주사 테마 수급 확산에 후속 강세...방산·차부품... | 지주사 주가 들썩… 금융·에너지·산업재까지 매수 확산

### 6. 아우딘퓨쳐스 (227610)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **127.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.33**
- Adjusted recommendation score: **118.04**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 3, success rate: 33.33%, avg next close: -0.83%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약해지(자율공시)              
- Next open return data: -3.64%
- Next close return data: 0.43%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 8. Negative keyword count is 1. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.33 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 12월 7일 주식시장 주요공시 | [종목 브리핑] 아우딘퓨쳐스, 29억 공급계약 해지 | 아우딘퓨쳐스, 29억 규모 이차전지 장비 공급계약 해지

### 7. HL D&I (014790)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **129.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-4.12**
- Adjusted recommendation score: **121.25**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 5, success rate: 40.00%, avg next close: -1.17%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -0.20%
- Next close return data: 4.48%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 9. Negative keyword count is 2. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 4.12 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 12월 7일 주식시장 주요공시 | HL D&I 전주 감나무골 재개발 부분준공인가 | 부산진해경제자유구역청, 국내 대형건설사와 간담회 개최

### 8. 인스웨이브 (450520)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **140.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-5.50**
- Adjusted recommendation score: **130.87**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 4, success rate: 25.00%, avg next close: 0.85%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: 0.51%
- Next close return data: 9.97%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 10. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 5.50 points. Stock pattern label is weak_historical_reaction.
- Related news examples: AI 챗봇 관련주 급등세…코난테크놀로지 상한가, 에스피소프트·솔트룩... | [특징주] 인스웨이브, AI 테마 매수세 유입에 반등...웹 표준·AI 에이전... | 인스웨이브, 거래소 시장감시시스템 화면 개발 맡는다…'웹스퀘어 AI' 적...

### 9. 삼호개발 (010960)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **139.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-2.84**
- Adjusted recommendation score: **132.53**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 26, success rate: 42.31%, avg next close: 0.03%, pattern: weak_historical_reaction
- Disclosure title: [기재정정]단일판매ㆍ공급계약체결              
- Next open return data: -1.33%
- Next close return data: 1.50%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 11. Negative keyword count is 2. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 2.84 points. Stock pattern label is weak_historical_reaction.
- Related news examples: 12월 7일 주식시장 주요공시 | 삼호개발, 영동대로 3공구 계약금액 1303억원으로 증액 | 건설업종 거래대금 513억원 돌파… DL이앤씨·IPARK현대산업개발 상승랠...

### 10. 이니텍 (053350)

- Candidate type: **AVOID_OR_RISK_REVIEW**
- Expected direction: **positive**
- Base recommendation score: **150.00**
- Error-note adjustment score: **-0.63**
- Event-type performance adjustment score: **-3.00**
- Stock-specific pattern adjustment score: **-6.25**
- Adjusted recommendation score: **140.12**
- Risk level: **HIGH**
- Event type: `supply_contract`
- Stock-specific evaluated cases: 3, success rate: 0.00%, avg next close: -0.51%, pattern: weak_historical_reaction
- Disclosure title: 단일판매ㆍ공급계약체결              
- Next open return data: -2.73%
- Next close return data: -0.40%
- Reason: Event type is supply_contract. Initial direction is positive. Event score is 70. News attention score is 5. News sentiment score is 12. Historical error notes subtracted 0.63 points. Event-type performance subtracted 3.00 points. Stock-specific history subtracted 6.25 points. Stock pattern label is weak_historical_reaction.
- Related news examples: [특징주] 신영증권, 자본시장대전환위 출범·주주환원 기대감에 10%대 급... | 12월 7일 주식시장 주요공시 | [개장 전 주요 공시]롯데렌탈·코오롱티슈진·배럴·LIG D&A 등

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
