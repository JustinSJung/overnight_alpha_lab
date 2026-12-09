# Social Attention Feature Report - 2026-12-09

## Purpose

This report summarizes investor attention, rumor-noise, and risk-noise signals derived from existing disclosure and news text.

This layer does not treat rumors as facts. It only treats rumor-like language as a noise and attention feature for research purposes.

## Summary

- Total rows: **111**
- High attention rows: **0**
- Medium attention rows: **36**
- Rumor-noise detected rows: **7**
- Risk-noise detected rows: **68**

## Top Social Attention Signals

| stock_code | corp_name | event_type | social_attention_score | rumor_noise_score | risk_noise_score | attention_label | rumor_label | risk_label |
|---|---|---|---|---|---|---|---|---|
| 046940 | 우원개발 | supply_contract | 11.5 | 4 | 0 | medium_attention | medium_rumor_noise | no_risk_noise |
| 001260 | 남광토건 | supply_contract | 11.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 217320 | 썬테크 | paid_in_capital_increase | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 028300 | HLB | merger | 9.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 018000 | 유니슨 | supply_contract | 9.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 260870 | SK시그넷 | merger | 8.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 260870 | SK시그넷 | merger | 8.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 299660 | 셀리드 | lawsuit | 8.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 260870 | SK시그넷 | merger | 8.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 260870 | SK시그넷 | merger | 8.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 003960 | 사조대림 | merger | 8.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 403810 | 아이엘로보틱스 | supply_contract | 7.5 | 4 | 0 | medium_attention | medium_rumor_noise | no_risk_noise |
| 035720 | 카카오 | merger | 7.5 | 4 | 0 | medium_attention | medium_rumor_noise | no_risk_noise |
| 035720 | 카카오 | merger | 7.5 | 4 | 0 | medium_attention | medium_rumor_noise | no_risk_noise |
| 067630 | HLB생명과학 | merger | 7.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 065420 | 에스아이리소스 | supply_contract | 7.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 187660 | 페니트리움바이오 | supply_contract | 7.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 078160 | 메디포스트 | merger | 7.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 078160 | 메디포스트 | merger | 7.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 054930 | 유신 | supply_contract | 7.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |

## Interpretation

- High social attention may indicate stronger short-term investor interest.
- Rumor-noise should not be interpreted as truth. It is only a noise signal.
- Risk-noise may help explain why seemingly positive events fail.
- This layer should be combined with event score, market-adjusted return, and trading volume reaction.
