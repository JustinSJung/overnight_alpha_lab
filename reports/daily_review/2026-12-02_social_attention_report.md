# Social Attention Feature Report - 2026-12-02

## Purpose

This report summarizes investor attention, rumor-noise, and risk-noise signals derived from existing disclosure and news text.

This layer does not treat rumors as facts. It only treats rumor-like language as a noise and attention feature for research purposes.

## Summary

- Total rows: **72**
- High attention rows: **7**
- Medium attention rows: **44**
- Rumor-noise detected rows: **5**
- Risk-noise detected rows: **27**

## Top Social Attention Signals

| stock_code | corp_name | event_type | social_attention_score | rumor_noise_score | risk_noise_score | attention_label | rumor_label | risk_label |
|---|---|---|---|---|---|---|---|---|
| 002990 | 금호건설 | supply_contract | 17.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 049120 | 파인디앤씨 | supply_contract | 16.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 049120 | 파인디앤씨 | supply_contract | 16.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 010060 | OCI홀딩스 | supply_contract | 15.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 010060 | OCI홀딩스 | supply_contract | 15.5 | 0 | 0 | high_attention | no_rumor_signal | no_risk_noise |
| 049120 | 파인디앤씨 | paid_in_capital_increase | 14.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 049120 | 파인디앤씨 | paid_in_capital_increase | 14.5 | 0 | 3 | high_attention | no_rumor_signal | risk_noise_detected |
| 276730 | 한울앤제주 | convertible_bond | 11.5 | 0 | 6 | medium_attention | no_rumor_signal | risk_noise_detected |
| 276730 | 한울앤제주 | convertible_bond | 11.5 | 0 | 6 | medium_attention | no_rumor_signal | risk_noise_detected |
| 276730 | 한울앤제주 | convertible_bond | 11.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 276730 | 한울앤제주 | convertible_bond | 11.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 900300 | 오가닉티코스메틱 | paid_in_capital_increase | 11.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 420770 | 기가비스 | supply_contract | 11.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 004960 | 한신공영 | supply_contract | 11.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 017000 | 신원종합개발 | supply_contract | 11.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 010060 | OCI홀딩스 | investment_decision | 11.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 010060 | OCI홀딩스 | investment_decision | 11.5 | 0 | 0 | medium_attention | no_rumor_signal | no_risk_noise |
| 217320 | 썬테크 | paid_in_capital_increase | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 088390 | 이녹스 | supply_contract | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |
| 307180 | 아이엘 | supply_contract | 10.5 | 0 | 3 | medium_attention | no_rumor_signal | risk_noise_detected |

## Interpretation

- High social attention may indicate stronger short-term investor interest.
- Rumor-noise should not be interpreted as truth. It is only a noise signal.
- Risk-noise may help explain why seemingly positive events fail.
- This layer should be combined with event score, market-adjusted return, and trading volume reaction.
