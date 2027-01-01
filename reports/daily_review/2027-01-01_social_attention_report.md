# Social Attention Feature Report - 2027-01-01

## Purpose

This report summarizes investor attention, rumor-noise, and risk-noise signals derived from existing disclosure and news text.

This layer does not treat rumors as facts. It only treats rumor-like language as a noise and attention feature for research purposes.

## Summary

- Total rows: **129**
- High attention rows: **9**
- Medium attention rows: **80**
- Rumor-noise detected rows: **9**
- Risk-noise detected rows: **37**

## Top Social Attention Signals

| stock_code | corp_name | event_type | social_attention_score | rumor_noise_score | risk_noise_score | attention_label | rumor_label | risk_label |
|---|---|---|---|---|---|---|---|---|
| 046940 | 우원개발 | supply_contract | 21.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 046940 | 우원개발 | supply_contract | 21.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 046940 | 우원개발 | supply_contract | 21.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 046940 | 우원개발 | supply_contract | 21.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 053350 | 이니텍 | major_shareholder_change | 14.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 012200 | 계양전기 | supply_contract | 12.5 | 0 | 6 | high_attention | no_rumor_signal | risk_noise_detected |
| 012200 | 계양전기 | supply_contract | 12.5 | 0 | 6 | high_attention | no_rumor_signal | risk_noise_detected |
| 001360 | 삼성제약 | supply_contract | 12.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 200710 | 에이디테크놀로지 | supply_contract | 12.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 090150 | 아이윈 | merger | 11.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 137080 | 나래나노텍 | supply_contract | 11.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 373110 | 엑셀세라퓨틱스 | paid_in_capital_increase | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 334970 | 프레스티지바이오로직스 | supply_contract | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 398120 | 에스지헬스케어 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 282880 | 코윈로보틱스 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 007820 | 엠엑스로보틱스 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 315640 | 딥노이드 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 022100 | 포스코DX | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 004960 | 한신공영 | supply_contract | 9.5 | 4 | 0 | medium_attention | medium_rumor_noise | no_risk_noise |
| 001840 | 이화공영 | supply_contract | 9.5 | 0 | 6 | medium_attention | no_rumor_signal | risk_noise_detected |

## Interpretation

- High social attention may indicate stronger short-term investor interest.
- Rumor-noise should not be interpreted as truth. It is only a noise signal.
- Risk-noise may help explain why seemingly positive events fail.
- This layer should be combined with event score, market-adjusted return, and trading volume reaction.
