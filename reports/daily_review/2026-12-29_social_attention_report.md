# Social Attention Feature Report - 2026-12-29

## Purpose

This report summarizes investor attention, rumor-noise, and risk-noise signals derived from existing disclosure and news text.

This layer does not treat rumors as facts. It only treats rumor-like language as a noise and attention feature for research purposes.

## Summary

- Total rows: **146**
- High attention rows: **7**
- Medium attention rows: **83**
- Rumor-noise detected rows: **3**
- Risk-noise detected rows: **72**

## Top Social Attention Signals

| stock_code | corp_name | event_type | social_attention_score | rumor_noise_score | risk_noise_score | attention_label | rumor_label | risk_label |
|---|---|---|---|---|---|---|---|---|
| 323350 | 다원넥스뷰 | supply_contract | 13.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 207940 | 삼성바이오로직스 | supply_contract | 13.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 420770 | 기가비스 | supply_contract | 13.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 456070 | 이엔셀 | investment_decision | 12.5 | 4 | 0 | high_attention | medium_rumor_noise | no_risk_noise |
| 109960 | 앱토크롬 | investment_decision | 12.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 358570 | 지아이이노베이션 | investment_decision | 12.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 109070 | 주성코퍼레이션 | merger | 12.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 299660 | 셀리드 | investment_decision | 11.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 196170 | 알테오젠 | merger | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 196170 | 알테오젠 | merger | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 196170 | 알테오젠 | merger | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 196170 | 알테오젠 | merger | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 196170 | 알테오젠 | merger | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 196170 | 알테오젠 | merger | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 196170 | 알테오젠 | merger | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 196170 | 알테오젠 | merger | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 196170 | 알테오젠 | merger | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 101680 | 한국정밀기계 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 412350 | 레이저쎌 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 381620 | 제닉스로보틱스 | investment_decision | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |

## Interpretation

- High social attention may indicate stronger short-term investor interest.
- Rumor-noise should not be interpreted as truth. It is only a noise signal.
- Risk-noise may help explain why seemingly positive events fail.
- This layer should be combined with event score, market-adjusted return, and trading volume reaction.
