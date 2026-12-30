# Social Attention Feature Report - 2026-12-30

## Purpose

This report summarizes investor attention, rumor-noise, and risk-noise signals derived from existing disclosure and news text.

This layer does not treat rumors as facts. It only treats rumor-like language as a noise and attention feature for research purposes.

## Summary

- Total rows: **161**
- High attention rows: **5**
- Medium attention rows: **93**
- Rumor-noise detected rows: **3**
- Risk-noise detected rows: **51**

## Top Social Attention Signals

| stock_code | corp_name | event_type | social_attention_score | rumor_noise_score | risk_noise_score | attention_label | rumor_label | risk_label |
|---|---|---|---|---|---|---|---|---|
| 384470 | 코어라인소프트 | paid_in_capital_increase | 15.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 373200 | 엑스플러스 | major_shareholder_change | 14.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 338220 | 뷰노 | supply_contract | 13.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 438700 | 버넥트 | supply_contract | 12.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 308430 | 셀비온 | investment_decision | 12.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 012630 | HDC | supply_contract | 11.5 | 4 | 0 | medium_attention | medium_rumor_noise | no_risk_noise |
| 307180 | 아이엘 | convertible_bond | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 319660 | 피에스케이 | supply_contract | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 000250 | 삼천당제약 | supply_contract | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 203400 | 에이비온 | major_shareholder_change | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 412350 | 레이저쎌 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 122640 | 예스티 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 018260 | 삼성에스디에스 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 117670 | 알파칩스 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 018700 | 졸스 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 297090 | 씨에스베어링 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 092870 | 엑시콘 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 039200 | 오스코텍 | investment_decision | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 274400 | 이노시뮬레이션 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 058730 | 다스코 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |

## Interpretation

- High social attention may indicate stronger short-term investor interest.
- Rumor-noise should not be interpreted as truth. It is only a noise signal.
- Risk-noise may help explain why seemingly positive events fail.
- This layer should be combined with event score, market-adjusted return, and trading volume reaction.
