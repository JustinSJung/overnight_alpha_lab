# Social Attention Feature Report - 2026-12-11

## Purpose

This report summarizes investor attention, rumor-noise, and risk-noise signals derived from existing disclosure and news text.

This layer does not treat rumors as facts. It only treats rumor-like language as a noise and attention feature for research purposes.

## Summary

- Total rows: **118**
- High attention rows: **5**
- Medium attention rows: **56**
- Rumor-noise detected rows: **0**
- Risk-noise detected rows: **69**

## Top Social Attention Signals

| stock_code | corp_name | event_type | social_attention_score | rumor_noise_score | risk_noise_score | attention_label | rumor_label | risk_label |
|---|---|---|---|---|---|---|---|---|
| 027040 | 서울전자통신 | major_shareholder_change | 15.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 040910 | 아이씨디 | supply_contract | 13.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 216080 | 제테마 | investment_decision | 12.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 301300 | 바이브컴퍼니 | paid_in_capital_increase | 12.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 382150 | 온코크로스 | investment_decision | 12.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 083470 | 이엠앤아이 | major_shareholder_change | 11.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 083470 | 이엠앤아이 | major_shareholder_change | 11.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 013120 | 동원개발 | supply_contract | 11.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 089150 | 케이씨티 | disclosure_violation | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 058110 | 멕아이씨에스 | supply_contract | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 083790 | CG인바이츠 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 277880 | 티에스아이 | supply_contract | 10.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 355390 | 크라우드웍스 | disclosure_violation | 9.5 | 0 | 6 | medium_attention | no_rumor_signal | risk_noise_detected |
| 083470 | 이엠앤아이 | paid_in_capital_increase | 9.5 | 0 | 6 | medium_attention | no_rumor_signal | risk_noise_detected |
| 083470 | 이엠앤아이 | paid_in_capital_increase | 9.5 | 0 | 6 | medium_attention | no_rumor_signal | risk_noise_detected |
| 352940 | 인바이오 | supply_contract | 9.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 005690 | 파미셀 | supply_contract | 9.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 004990 | 롯데지주 | investment_decision | 9.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 002990 | 금호건설 | supply_contract | 9.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 002990 | 금호건설 | supply_contract | 9.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |

## Interpretation

- High social attention may indicate stronger short-term investor interest.
- Rumor-noise should not be interpreted as truth. It is only a noise signal.
- Risk-noise may help explain why seemingly positive events fail.
- This layer should be combined with event score, market-adjusted return, and trading volume reaction.
