"""Public goal progress, explicitly distinct from model accuracy or confidence."""
from datetime import datetime, timedelta, timezone
from html import escape
import json
import math
from pathlib import Path


def render_goal_progress(path, now=None):
    try:
        path = Path(path)
        if path.stat().st_size > 100_000:
            return ''
        data = json.loads(path.read_text())
        if data['schema'] != 'public_reliability_goal_v1' or data['recommendation_enabled'] is not False:
            return ''
        now = now or datetime.now(timezone(timedelta(hours=9)))
        generated = datetime.fromisoformat(data['generated_at'])
        day = datetime.strptime(data['price_date'], '%Y-%m-%d').date()
        if generated.tzinfo is None or generated > now + timedelta(minutes=5) or day > now.date():
            return ''
        for key in ['minimum_cases', 'minimum_dates', 'evaluated_cases', 'selected_signal_dates']:
            if type(data[key]) is not int or data[key] < 0:
                return ''
        if data['minimum_cases'] == 0 or data['minimum_dates'] == 0:
            return ''
        target, lower = float(data['target_success_rate']), float(data['target_lower'])
        if not (0 < target <= 1 and 0 < lower <= 1):
            return ''
        actual = data['actual_success_rate']
        if actual is not None and (not math.isfinite(float(actual)) or not 0 <= float(actual) <= 1):
            return ''
        measured = '미확정' if actual is None else f'{float(actual):.1%}'
        cases, days = data['evaluated_cases'], data['selected_signal_dates']
        case_goal, day_goal = data['minimum_cases'], data['minimum_dates']
        case_width, day_width = min(100, cases / case_goal * 100), min(100, days / day_goal * 100)
    except (OSError, ValueError, KeyError, TypeError, OverflowError):
        return ''
    return f'''<div class="goal" id="ml-goal-progress">
      <h3>추천을 시작하기 위한 검증</h3>
      <div class="goal-row"><span>결과를 확인한 종목</span><strong>{cases:,} / 최소 {case_goal:,}건</strong></div>
      <div class="goal-bar" role="progressbar" aria-label="평가 건수 진행률" aria-valuemin="0" aria-valuemax="{case_goal}" aria-valuenow="{min(cases, case_goal)}"><span style="width:{case_width:.1f}%"></span></div>
      <div class="goal-row"><span>결과를 확인한 날</span><strong>{days:,} / 최소 {day_goal:,}일</strong></div>
      <div class="goal-bar" role="progressbar" aria-label="평가 신호일 진행률" aria-valuemin="0" aria-valuemax="{day_goal}" aria-valuenow="{min(days, day_goal)}"><span style="width:{day_width:.1f}%"></span></div>
      <p class="ml-caption">지금의 기준을 정한 뒤에 기록한 예측만 셉니다. 목표는 적중률 {target:.0%} 이상이고, 현재 적중률은 {escape(measured)}입니다. 건수만 채웠다고 추천을 승인하지 않습니다. 손익과 시장 대비 성과도 함께 봅니다.</p>
    </div>'''
