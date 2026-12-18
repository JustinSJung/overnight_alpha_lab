# Social Attention Feature Report - 2026-12-18

## Purpose

This report summarizes investor attention, rumor-noise, and risk-noise signals derived from existing disclosure and news text.

This layer does not treat rumors as facts. It only treats rumor-like language as a noise and attention feature for research purposes.

## Summary

- Total rows: **122**
- High attention rows: **14**
- Medium attention rows: **63**
- Rumor-noise detected rows: **5**
- Risk-noise detected rows: **34**

## Top Social Attention Signals

| stock_code | corp_name | event_type | social_attention_score | rumor_noise_score | risk_noise_score | attention_label | rumor_label | risk_label |
|---|---|---|---|---|---|---|---|---|
| 112290 | 와이씨켐 | bond_with_warrant | 15.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 112290 | 와이씨켐 | bond_with_warrant | 15.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 302430 | 이노메트리 | supply_contract | 14.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 112290 | 와이씨켐 | bond_with_warrant | 13.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 112290 | 와이씨켐 | bond_with_warrant | 13.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 363280 | 티와이홀딩스 | supply_contract | 13.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 363280 | 티와이홀딩스 | supply_contract | 13.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 363280 | 티와이홀딩스 | supply_contract | 13.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 363280 | 티와이홀딩스 | supply_contract | 13.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 048410 | 현대바이오 | investment_decision | 13.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 0091L0 | 엔키화이트햇 | supply_contract | 12.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 418620 | E8 | supply_contract | 12.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 017000 | 신원종합개발 | supply_contract | 12.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 079550 | LIG디펜스앤에어로스페이스 | supply_contract | 12.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 373220 | LG에너지솔루션 | supply_contract | 10.5 | 4 | 0 | medium_attention | medium_rumor_noise | no_risk_noise |
| 277880 | 티에스아이 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 373200 | 엑스플러스 | bond_with_warrant | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 097230 | HJ중공업 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 097230 | HJ중공업 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 006360 | GS건설 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |

## Interpretation

- High social attention may indicate stronger short-term investor interest.
- Rumor-noise should not be interpreted as truth. It is only a noise signal.
- Risk-noise may help explain why seemingly positive events fail.
- This layer should be combined with event score, market-adjusted return, and trading volume reaction.
