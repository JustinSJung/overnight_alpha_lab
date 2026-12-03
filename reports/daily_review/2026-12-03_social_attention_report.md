# Social Attention Feature Report - 2026-12-03

## Purpose

This report summarizes investor attention, rumor-noise, and risk-noise signals derived from existing disclosure and news text.

This layer does not treat rumors as facts. It only treats rumor-like language as a noise and attention feature for research purposes.

## Summary

- Total rows: **100**
- High attention rows: **7**
- Medium attention rows: **51**
- Rumor-noise detected rows: **1**
- Risk-noise detected rows: **63**

## Top Social Attention Signals

| stock_code | corp_name | event_type | social_attention_score | rumor_noise_score | risk_noise_score | attention_label | rumor_label | risk_label |
|---|---|---|---|---|---|---|---|---|
| 307870 | 비투엔 | major_shareholder_change | 16.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 090470 | 제이스로보틱스 | supply_contract | 14.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 310210 | 보로노이 | investment_decision | 13.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 468760 | 유진스팩10호 | merger | 12.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 468760 | 유진스팩10호 | merger | 12.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 468760 | 유진스팩10호 | merger | 12.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 009540 | HD한국조선해양 | supply_contract | 12.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 001420 | 태원물산 | lawsuit | 11.5 | 0 | 6 | medium_attention | no_rumor_signal | risk_noise_detected |
| 468760 | 유진스팩10호 | merger | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 468760 | 유진스팩10호 | merger | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 468760 | 유진스팩10호 | merger | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 468760 | 유진스팩10호 | merger | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 468760 | 유진스팩10호 | merger | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 468760 | 유진스팩10호 | merger | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 388050 | 지투파워 | supply_contract | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 272210 | 한화시스템 | supply_contract | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 272210 | 한화시스템 | supply_contract | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 272210 | 한화시스템 | supply_contract | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 272210 | 한화시스템 | supply_contract | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 042370 | 비츠로테크 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |

## Interpretation

- High social attention may indicate stronger short-term investor interest.
- Rumor-noise should not be interpreted as truth. It is only a noise signal.
- Risk-noise may help explain why seemingly positive events fail.
- This layer should be combined with event score, market-adjusted return, and trading volume reaction.
