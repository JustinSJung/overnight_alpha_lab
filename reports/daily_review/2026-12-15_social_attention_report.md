# Social Attention Feature Report - 2026-12-15

## Purpose

This report summarizes investor attention, rumor-noise, and risk-noise signals derived from existing disclosure and news text.

This layer does not treat rumors as facts. It only treats rumor-like language as a noise and attention feature for research purposes.

## Summary

- Total rows: **82**
- High attention rows: **8**
- Medium attention rows: **50**
- Rumor-noise detected rows: **1**
- Risk-noise detected rows: **32**

## Top Social Attention Signals

| stock_code | corp_name | event_type | social_attention_score | rumor_noise_score | risk_noise_score | attention_label | rumor_label | risk_label |
|---|---|---|---|---|---|---|---|---|
| 126720 | 수산인더스트리 | supply_contract | 16.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 014710 | 사조씨푸드 | major_shareholder_change | 14.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 137080 | 나래나노텍 | supply_contract | 13.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 038290 | 마크로젠 | supply_contract | 13.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 011000 | 진원생명과학 | paid_in_capital_increase | 12.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 064290 | 인텍플러스 | supply_contract | 12.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 001260 | 남광토건 | supply_contract | 12.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 017000 | 신원종합개발 | supply_contract | 12.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 095910 | 에스에너지 | bond_with_warrant | 11.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 081660 | 미스토홀딩스 | major_shareholder_change | 11.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 004960 | 한신공영 | supply_contract | 11.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 186230 | 그린플러스 | supply_contract | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 255220 | SG | supply_contract | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 094820 | 일진파워 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 127120 | 제이에스링크 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 373170 | 엠아이큐브솔루션 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 106240 | 파인테크닉스 | convertible_bond | 9.5 | 0 | 9 | medium_attention | no_rumor_signal | high_risk_noise |
| 009410 | 태영건설 | supply_contract | 9.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 246960 | SCL사이언스 | merger | 9.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 277880 | 티에스아이 | supply_contract | 9.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |

## Interpretation

- High social attention may indicate stronger short-term investor interest.
- Rumor-noise should not be interpreted as truth. It is only a noise signal.
- Risk-noise may help explain why seemingly positive events fail.
- This layer should be combined with event score, market-adjusted return, and trading volume reaction.
