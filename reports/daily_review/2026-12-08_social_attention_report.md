# Social Attention Feature Report - 2026-12-08

## Purpose

This report summarizes investor attention, rumor-noise, and risk-noise signals derived from existing disclosure and news text.

This layer does not treat rumors as facts. It only treats rumor-like language as a noise and attention feature for research purposes.

## Summary

- Total rows: **101**
- High attention rows: **9**
- Medium attention rows: **35**
- Rumor-noise detected rows: **2**
- Risk-noise detected rows: **37**

## Top Social Attention Signals

| stock_code | corp_name | event_type | social_attention_score | rumor_noise_score | risk_noise_score | attention_label | rumor_label | risk_label |
|---|---|---|---|---|---|---|---|---|
| 058730 | 다스코 | supply_contract | 22.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 450520 | 인스웨이브 | supply_contract | 21.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 039440 | 에스티아이 | supply_contract | 19.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 036530 | SNT홀딩스 | supply_contract | 19.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 100840 | SNT에너지 | supply_contract | 19.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 064400 | LG씨엔에스 | supply_contract | 14.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 320000 | 한울반도체 | major_shareholder_change | 14.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 010140 | 삼성중공업 | major_shareholder_change | 12.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 012630 | HDC | supply_contract | 12.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 065060 | 지엔코 | major_shareholder_change | 11.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 391710 | 코닉오토메이션 | supply_contract | 11.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 053350 | 이니텍 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 294870 | IPARK현대산업개발 | supply_contract | 9.5 | 4 | 0 | medium_attention | medium_rumor_noise | no_risk_noise |
| 002780 | 진흥기업 | supply_contract | 9.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 005690 | 파미셀 | supply_contract | 9.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 004440 | 삼일씨엔에스 | supply_contract | 9.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 010960 | 삼호개발 | supply_contract | 9.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 014790 | HL D&I | supply_contract | 9.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 001570 | 금양 | spin_off | 9.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 043260 | 성호전자 | merger | 8.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |

## Interpretation

- High social attention may indicate stronger short-term investor interest.
- Rumor-noise should not be interpreted as truth. It is only a noise signal.
- Risk-noise may help explain why seemingly positive events fail.
- This layer should be combined with event score, market-adjusted return, and trading volume reaction.
