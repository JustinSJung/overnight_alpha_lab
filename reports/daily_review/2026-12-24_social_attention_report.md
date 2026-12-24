# Social Attention Feature Report - 2026-12-24

## Purpose

This report summarizes investor attention, rumor-noise, and risk-noise signals derived from existing disclosure and news text.

This layer does not treat rumors as facts. It only treats rumor-like language as a noise and attention feature for research purposes.

## Summary

- Total rows: **145**
- High attention rows: **18**
- Medium attention rows: **73**
- Rumor-noise detected rows: **6**
- Risk-noise detected rows: **58**

## Top Social Attention Signals

| stock_code | corp_name | event_type | social_attention_score | rumor_noise_score | risk_noise_score | attention_label | rumor_label | risk_label |
|---|---|---|---|---|---|---|---|---|
| 263700 | 원익에이치앤엑스 | merger | 17.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 475400 | 씨메스로보틱스 | convertible_bond | 15.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 475400 | 씨메스로보틱스 | convertible_bond | 15.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 475400 | 씨메스로보틱스 | paid_in_capital_increase | 15.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 475400 | 씨메스로보틱스 | paid_in_capital_increase | 15.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 347860 | 알체라 | convertible_bond | 15.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 207940 | 삼성바이오로직스 | supply_contract | 15.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 038870 | 에코심플렉스 | supply_contract | 14.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 048410 | 현대바이오 | investment_decision | 13.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 048410 | 현대바이오 | investment_decision | 13.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 048410 | 현대바이오 | investment_decision | 13.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 048410 | 현대바이오 | investment_decision | 13.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 356890 | 싸이버원 | supply_contract | 13.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 210540 | 디와이파워 | major_shareholder_change | 13.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 010960 | 삼호개발 | supply_contract | 12.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 002020 | 코오롱 | supply_contract | 12.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 003070 | 코오롱글로벌 | supply_contract | 12.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 013120 | 동원개발 | supply_contract | 12.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 431190 | 케이쓰리아이 | supply_contract | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 136150 | 원일티엔아이 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |

## Interpretation

- High social attention may indicate stronger short-term investor interest.
- Rumor-noise should not be interpreted as truth. It is only a noise signal.
- Risk-noise may help explain why seemingly positive events fail.
- This layer should be combined with event score, market-adjusted return, and trading volume reaction.
