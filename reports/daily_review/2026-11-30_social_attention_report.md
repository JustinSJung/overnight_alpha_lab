# Social Attention Feature Report - 2026-11-30

## Purpose

This report summarizes investor attention, rumor-noise, and risk-noise signals derived from existing disclosure and news text.

This layer does not treat rumors as facts. It only treats rumor-like language as a noise and attention feature for research purposes.

## Summary

- Total rows: **116**
- High attention rows: **8**
- Medium attention rows: **53**
- Rumor-noise detected rows: **7**
- Risk-noise detected rows: **49**

## Top Social Attention Signals

| stock_code | corp_name | event_type | social_attention_score | rumor_noise_score | risk_noise_score | attention_label | rumor_label | risk_label |
|---|---|---|---|---|---|---|---|---|
| 431190 | 케이쓰리아이 | major_shareholder_change | 18.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 090710 | 휴림로봇 | investment_decision | 17.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 223220 | 로지스몬 | lawsuit | 12.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 223220 | 로지스몬 | lawsuit | 12.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 223220 | 로지스몬 | lawsuit | 12.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 223220 | 로지스몬 | lawsuit | 12.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 028300 | HLB | merger | 12.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 251120 | 바이오에프디엔씨 | supply_contract | 12.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 004960 | 한신공영 | supply_contract | 11.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 282720 | 금양그린파워 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 126340 | 비나텍 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 011560 | 세보엠이씨 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 464580 | 닷밀 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 487400 | 케이앤에스아이앤씨 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 336260 | 두산퓨얼셀 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 028260 | 삼성물산 | supply_contract | 9.5 | 4 | 0 | medium_attention | medium_rumor_noise | no_risk_noise |
| 050090 | 비케이홀딩스 | convertible_bond | 9.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 009730 | 이렘 | paid_in_capital_increase | 9.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 012450 | 한화에어로스페이스 | supply_contract | 9.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 006740 | 블루산업개발 | major_shareholder_change | 9.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |

## Interpretation

- High social attention may indicate stronger short-term investor interest.
- Rumor-noise should not be interpreted as truth. It is only a noise signal.
- Risk-noise may help explain why seemingly positive events fail.
- This layer should be combined with event score, market-adjusted return, and trading volume reaction.
