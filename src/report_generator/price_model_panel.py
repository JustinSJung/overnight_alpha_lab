"""Dependency-light public UI for precomputed, absolute-return ML forecasts."""
from datetime import datetime, timedelta, timezone
from html import escape
import json
import math
from pathlib import Path


def load_public_forecast(path):
    try:
        path = Path(path)
        if path.stat().st_size > 10_000_000:
            return None
        data = json.loads(path.read_text(encoding='utf-8'))
        if (data['schema'] != 'public_price_forecast_v1' or data['model_state'] not in {'research', 'validated', 'stale'}
                or type(data['recommendation_enabled']) is not bool or not 1 <= data['horizon_sessions'] <= 20
                or not 0 <= data['cost_assumption'] < 1 or not data['stocks']):
            return None
        price_date = datetime.strptime(data['price_date'], '%Y-%m-%d').date()
        target = data.get('prediction_target', 'signal_close')
        if target not in {'signal_close', 'next_open_to_fifth_close_v1'}:
            return None
        next_open = target == 'next_open_to_fifth_close_v1'
        if next_open and (data['horizon_sessions'] != 5 or data['cost_assumption'] != .003
                          or datetime.strptime(data['learned_labels_through'], '%Y-%m-%d').date() > price_date
                          or data['forward'].get('scope') != 'learning_system'
                          or data.get('prediction_origin') not in {'frozen_original', 'research_snapshot'}):
            return None
        now = datetime.now(timezone(timedelta(hours=9)))
        generated = datetime.fromisoformat(data['generated_at'])
        if generated.tzinfo is None or generated > now + timedelta(minutes=5) or price_date > now.date():
            return None
        stale = (now.date() - price_date).days > 7 or (now - generated).days > 7
        codes = set()
        for row in data['stocks']:
            code = row['stock_code']
            if not isinstance(code, str) or len(code) != 6 or not code.isascii() or not code.isalnum() or code in codes:
                return None
            codes.add(code)
            if (not isinstance(row['stock_name'], str) or not isinstance(row['aliases'], list)
                    or not all(isinstance(alias, str) for alias in row['aliases'])
                    or not math.isfinite(row['probability']) or not 0 <= row['probability'] <= 1
                    or (row['predicted_return'] is not None if next_open else not math.isfinite(row['predicted_return']))
                    or type(row['recommended']) is not bool
                    or type(row['stale']) is not bool):
                return None
            signal = datetime.strptime(row['signal_date'], '%Y-%m-%d').date()
            if signal > price_date:
                return None
            row['stale'] = row['stale'] or (now.date() - signal).days > 7 or stale
            row['recommended'] = row['recommended'] and not row['stale'] and row['signal_date'] == data['price_date']
        for key in ['recorded', 'resolved', 'pending', 'signal_dates', 'integrity_issues']:
            if type(data['forward'][key]) is not int or data['forward'][key] < 0:
                return None
        if next_open and (type(data['forward'].get('unavailable')) is not int
                          or data['forward']['unavailable'] < 0
                          or data['forward']['recorded'] != data['forward']['resolved'] + data['forward']['pending'] + data['forward']['unavailable']):
            return None
        performance = data.get('observed_performance')
        if performance is not None:
            counts = ['evaluated_cases', 'success_count', 'failure_count', 'signal_dates', 'selected_cases',
                      'selected_evaluated_cases', 'selected_pending_or_unavailable', 'selected_success_count',
                      'selected_failure_count', 'selected_signal_dates']
            if any(type(performance[key]) is not int or performance[key] < 0 for key in counts):
                return None
            if (performance['evaluated_cases'] != data['forward']['resolved']
                    or performance['success_count'] + performance['failure_count'] != performance['evaluated_cases']
                    or performance['selected_success_count'] + performance['selected_failure_count'] != performance['selected_evaluated_cases']
                    or performance['selected_evaluated_cases'] + performance['selected_pending_or_unavailable'] != performance['selected_cases']
                    or performance['selected_cases'] > data['forward']['recorded']
                    or performance['selected_evaluated_cases'] > performance['evaluated_cases']):
                return None
            for prefix in ['', 'selected_']:
                count = performance[prefix + 'evaluated_cases']
                rate = performance[prefix + 'success_rate']
                if (rate is not None if count == 0 else
                        rate is None or not math.isclose(float(rate), performance[prefix + 'success_count'] / count, abs_tol=1e-12)):
                    return None
        enabled = (not next_open and data['recommendation_enabled'] and data['model_state'] == 'validated'
                   and data['forward']['passed'] is True and data['forward']['resolved'] >= 200
                   and data['forward']['signal_dates'] >= 60 and data['forward']['integrity_issues'] == 0 and not stale)
        if not isinstance(data['recommendations'], list) or not isinstance(data['watchlist'], list):
            return None
        data['recommendation_enabled'] = bool(enabled)
        if data['model_state'] == 'validated' and not enabled:
            data['model_state'] = 'research'
        data['recommendations'] = [row['stock_code'] for row in data['stocks'] if row['recommended'] and enabled][:20]
        data['watchlist'] = [code for code in data['watchlist'] if code in codes]
        if stale:
            data['model_state'] = 'stale'
        return data
    except (OSError, ValueError, KeyError, TypeError, OverflowError, AttributeError):
        return None


def model_status(data):
    if not data:
        return 'NOT CONNECTED', '모델 연결 대기', 'badge-gray'
    if data['model_state'] == 'stale':
        return 'UPDATE NEEDED', '가격 갱신 필요', 'badge-orange'
    if data['recommendation_enabled']:
        return 'VALIDATED', '검증 기준 통과', 'badge-green'
    return 'BETA / UNDER VALIDATION', '검증 중', 'badge-orange'


PANEL_CSS = """
    .ml-section h2, .ml-section h3 { margin:0; }
    .ml-form { display:flex; gap:10px; margin:0; }
    .ml-form input { flex:1 1 auto; min-width:0; min-height:54px; padding:0 16px; border:1.5px solid #9fb0bf; border-radius:12px; font:inherit; font-size:17px; color:var(--ink); background:white; }
    .ml-form button { flex:none; min-height:54px; padding:0 24px; border:0; border-radius:12px; background:var(--accent); color:white; font:inherit; font-size:16px; font-weight:700; cursor:pointer; }
    .ml-form :focus-visible, .ml-stock-button:focus-visible, .ml-example:focus-visible, summary:focus-visible { outline:3px solid #58a891; outline-offset:2px; }
    .ml-examples { display:flex; flex-wrap:wrap; align-items:center; gap:8px; margin-top:12px; color:var(--muted); font-size:14px; }
    .ml-example { min-height:44px; padding:0 14px; border:1px solid var(--line); border-radius:999px; background:white; color:var(--ink); font:inherit; cursor:pointer; }
    #ml-search-candidates { list-style:none; margin:8px 0 0; padding:0; border:1px solid var(--line); border-radius:12px; background:white; overflow:hidden; }
    #ml-search-candidates li + li { border-top:1px solid var(--line); }
    #ml-search-candidates .ml-stock-button { display:block; width:100%; min-height:46px; padding:10px 16px; color:var(--ink); text-decoration:none; }
    #ml-search-candidates .ml-stock-button:hover { background:var(--bg); }
    .ml-error { margin:10px 0 0; color:#a12a3a; font-size:15px; line-height:1.5; }
    .ml-error:empty { display:none; }
    .ml-result { margin-top:20px; padding-top:20px; border-top:1px solid var(--line); }
    .ml-result h3 { font-size:18px; }
    .ml-result-main { margin:10px 0 0; font-size:28px; font-weight:750; line-height:1.3; word-break:keep-all; }
    .ml-result-text { margin:8px 0 0; font-size:16px; line-height:1.6; word-break:keep-all; }
    .ml-scale { margin:22px 0 6px; }
    .ml-scale-track { position:relative; height:12px; border-radius:999px; background:#dfe6ec; }
    .ml-scale-fill { height:100%; border-radius:inherit; background:var(--accent); }
    .ml-scale-half { position:absolute; left:50%; top:-5px; width:2px; height:22px; background:var(--ink); }
    .ml-scale-labels { display:grid; grid-template-columns:1fr auto 1fr; margin-top:10px; color:var(--muted); font-size:13px; }
    .ml-scale-labels span:last-child { text-align:right; }
    .ml-caption { margin:8px 0 0; font-size:14px; color:var(--muted); line-height:1.6; word-break:keep-all; overflow-wrap:anywhere; }
    .ml-today strong { display:block; font-size:20px; line-height:1.4; word-break:keep-all; }
    .ml-watchlist { margin-top:14px; border-top:1px solid var(--line); }
    .ml-watchlist summary { min-height:44px; padding:14px 0 0; cursor:pointer; font-weight:650; }
    .ml-table { width:100%; margin-top:8px; border-collapse:collapse; font-size:15px; }
    .ml-table th { text-align:left; font-size:13px; color:var(--muted); font-weight:600; }
    .ml-table td, .ml-table th { padding:8px 0; border-bottom:1px solid var(--line); }
    .ml-table .ml-numeric { white-space:nowrap; text-align:right; font-variant-numeric:tabular-nums; }
    .ml-stock-button { min-height:44px; padding:0; border:0; background:none; color:var(--accent); font:inherit; text-decoration:underline; text-underline-offset:3px; cursor:pointer; text-align:left; overflow-wrap:anywhere; }
    @media(max-width:480px) { .ml-form button { padding:0 18px; } .ml-result-main { font-size:24px; } }
"""


def render_observed_performance(data):
    m = data.get('observed_performance')
    if not m:
        return ''
    all_rate = '미확정' if m['success_rate'] is None else f'{m["success_rate"]:.1%}'
    selected_rate = '미확정' if m['selected_success_rate'] is None else f'{m["selected_success_rate"]:.1%}'
    as_failure = m.get('success_rate_unavailable_as_failure')
    reasons = m.get('unavailable_by_reason') or {}
    unavailable_note = ''
    if m.get('unavailable_cases') is not None:
        detail = ', '.join(f'{escape(str(k))} {v:,}' for k, v in sorted(reasons.items())) or '없음'
        failure_rate = '미확정' if as_failure is None else f'{as_failure:.1%}'
        unavailable_note = (f"<p class=\"ml-caption\">가격 없는 사례 제외 {all_rate} · 실패로 계산 {failure_rate}"
                            f" (가격 없음 {m['unavailable_cases']:,}건: {detail})</p>")
    return f'''<section class="detail-block" id="ml-observed-performance">
      <h3>학습 모델의 사전 예측 결과</h3>
      <dl class="rows">
        <div><dt>예측한 전체 종목 중 이익이 난 비율<small>시장 흐름을 보여주는 값이며 모델 적중률이 아닙니다.</small></dt>
          <dd>{all_rate}<small>{m['evaluated_cases']:,}건 중 {m['success_count']:,}건</small></dd></div>
        <div><dt>모델이 기준에 따라 고른 종목 중 이익이 난 비율<small>건수가 적으면 우연일 수 있습니다.</small></dt>
          <dd>{selected_rate}<small>{m['selected_evaluated_cases']:,}건 중 {m['selected_success_count']:,}건 · 결과 미확인 {m['selected_pending_or_unavailable']:,}건</small></dd></div>
        <div><dt>결과를 확인한 날</dt><dd>{m['signal_dates']:,}일<small>고른 종목이 있던 날 {m['selected_signal_dates']:,}일</small></dd></div>
      </dl>{unavailable_note}
    </section>'''


def korean_date(text):
    day = datetime.strptime(text, '%Y-%m-%d')
    return f'{day.month}월 {day.day}일'


def render_model_panel(data, lookup=None):
    """Search, one plain answer and today's recommendation state. Evidence lives in render_trust_section."""
    if not data:
        return '<section class="panel ml-section" id="ml-forecasts"><h2>지금은 예측을 볼 수 없습니다</h2><p class="ml-caption">모델 예측 데이터가 아직 연결되지 않았습니다. 다음 갱신 후 다시 확인해 주세요.</p></section>', ''
    safe = {key: data[key] for key in ['price_date', 'generated_at', 'horizon_sessions', 'cost_assumption',
                                       'recommendation_enabled', 'recommendations', 'watchlist']}
    fields = ['stock_code', 'stock_name', 'aliases', 'signal_date', 'probability', 'predicted_return', 'stale', 'recommended']
    safe['stocks'] = [{key: row[key] for key in fields} for row in data['stocks']]
    if lookup is not None:
        safe['lookup'] = {key: lookup[key] for key in ['catalog', 'forecasts', 'states']}
    safe['prediction_target'] = data.get('prediction_target', 'signal_close')
    encoded = json.dumps(safe, ensure_ascii=False, allow_nan=False).replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')
    html = f'''
    <section class="panel ml-section" id="ml-forecasts">
      <div id="ml-search">
        <p class="ml-error" id="ml-runtime-warning" hidden>가격 정보가 오래됐습니다. 아래 값은 지난 예측이니 지금 판단에 쓰지 마세요.</p>
        <form class="ml-form" id="ml-search-form"><input id="ml-stock-input" type="search" aria-label="종목 이름 또는 6자리 종목코드" placeholder="종목 이름 또는 코드" autocomplete="off" enterkeyhint="search" required><button type="submit">조회</button></form>
        <p class="ml-error" id="ml-search-error" role="alert"></p>
        <ul id="ml-search-candidates" aria-label="검색된 종목" hidden></ul>
        <div class="ml-examples" id="ml-examples"></div>
        <div class="ml-result" id="ml-stock-result" hidden aria-live="polite">
          <h3 id="ml-result-name"></h3>
          <p class="ml-result-main" id="ml-result-main"></p>
          <p class="ml-result-text" id="ml-result-text"></p>
          <div class="ml-scale" id="ml-result-scale" aria-hidden="true">
            <div class="ml-scale-track"><div class="ml-scale-fill" id="ml-result-fill"></div><div class="ml-scale-half"></div></div>
            <div class="ml-scale-labels"><span>0%</span><span>50% 반반</span><span>100%</span></div>
          </div>
          <p class="ml-result-text"><strong id="ml-result-decision"></strong></p>
          <p class="ml-caption" id="ml-result-note"></p>
        </div>
      </div>
    </section>
    <section class="panel ml-section ml-today" aria-labelledby="ml-today-title">
      <h2 id="ml-today-title">오늘의 추천</h2>
      <strong id="ml-recommendation-title"></strong>
      <p class="ml-caption" id="ml-recommendation-note"></p>
      <div id="ml-recommendations"></div>
      <details class="ml-watchlist"><summary>예측값 상위 5종목 보기 (추천 아님)</summary><p class="ml-caption" id="ml-watchlist-note"></p><div id="ml-watchlist"></div></details>
    </section>
    <script id="ml-public-data" type="application/json">{encoded}</script>'''
    return html, PANEL_SCRIPT


def render_trust_section(data, goal_html='', comparison_line=None):
    """Plain answer to 'can I rely on this?'. Shares of risen stocks are never called accuracy."""
    if not data:
        return ''
    m = data.get('observed_performance') or {}
    points = []
    if m.get('success_rate') is not None:
        points.append(f"<li><b>비교 기준:</b> 최근 확인한 {m['signal_dates']:,}일 동안, 예측한 종목 100개 중 약 {m['success_rate'] * 100:.0f}개가 비용을 빼고 이익이 났습니다. 모델이 도움이 되려면 이보다 꾸준히 잘 골라야 합니다.</li>")
    if m.get('selected_evaluated_cases'):
        few = ' 아직 너무 적어서 실력인지 우연인지 알 수 없습니다.' if m['selected_evaluated_cases'] < 300 else ''
        points.append(f"<li><b>모델이 고른 종목:</b> {m['selected_evaluated_cases']:,}건 중 {m['selected_success_count']:,}건이 이익이었습니다.{few}</li>")
    if comparison_line:
        points.append(f'<li><b>예전 방식:</b> {escape(comparison_line)}</li>')
    verdict = '검증 기준을 통과했습니다. 그래도 수익이 보장되지는 않습니다.' if data['recommendation_enabled'] else '아직은 참고만 해 주세요. 검증이 끝나지 않았습니다.'
    return f'''<section class="panel ml-section" id="trust">
      <h2>얼마나 믿을 수 있나요?</h2>
      <p class="trust-verdict" id="ml-trust-verdict">{verdict}</p>
      {goal_html}
      <ul class="trust-points">{''.join(points)}</ul>
    </section>'''


def render_model_details(data):
    if not data:
        return ''
    forward = data['forward']
    next_open = data.get('prediction_target') == 'next_open_to_fifth_close_v1'
    learning = f"<div><dt>학습에 쓴 결과의 마지막 날</dt><dd>{escape(data['learned_labels_through'])}</dd></div>" if next_open else ''
    origin = (('표시된 확률은 장 시작 전에 기록한 원본입니다. 재학습 후에도 과거 예측을 바꾸지 않습니다.'
               if data.get('prediction_origin') == 'frozen_original' else
               '현재 값은 사전 기록되지 않은 연구용 추정치이며 실제 미래 평가에 포함하지 않습니다.') if next_open else '')
    unavailable = f" · 확인 불가 {forward['unavailable']:,}건" if forward.get('unavailable', 0) else ''
    return f'''{render_observed_performance(data)}
    <section class="detail-block"><h3>학습 모델 정보</h3><dl class="rows">
      <div><dt>가격 기준일</dt><dd>{escape(data['price_date'])}</dd></div>{learning}
      <div><dt>매일 예측하는 종목</dt><dd>{len(data['stocks']):,}개</dd></div>
      <div><dt>{'학습 시스템의 실제 미래 평가' if next_open else '이 모델의 실제 미래 평가'}</dt><dd>{forward['resolved']:,}건<small>대기 {forward['pending']:,}건{unavailable}</small></dd></div>
    </dl><p class="ml-caption">{origin}</p></section>'''


PANEL_SCRIPT = r'''
  <script>
  (() => {
    const data = JSON.parse(document.getElementById('ml-public-data').textContent);
    const byCode = new Map(data.stocks.map(row => [row.stock_code, row]));
    const input = document.getElementById('ml-stock-input');
    const percent = value => Number.isFinite(value) ? new Intl.NumberFormat('ko-KR', {style:'percent', maximumFractionDigits:1}).format(value) : '미제공';
    const byId = id => document.getElementById(id);
    const today = new Intl.DateTimeFormat('en-CA', {timeZone:'Asia/Seoul', year:'numeric', month:'2-digit', day:'2-digit'}).format(new Date());
    const publicationStale = (Date.parse(today) - Date.parse(data.price_date)) / 86400000 > 7 || (Date.now() - Date.parse(data.generated_at)) / 86400000 > 7;
    const stale = row => row.stale || publicationStale || (Date.parse(today) - Date.parse(row.signal_date)) / 86400000 > 7;
    if (publicationStale) {
      data.recommendation_enabled = false;
      document.getElementById('ml-runtime-warning').hidden = false;
      const verdict = byId('ml-trust-verdict'); if (verdict) verdict.textContent = '가격 정보가 오래됐습니다. 지금 판단에 쓰지 마세요.';
      const state = byId('ml-hero-state'); if (state) state.textContent = '가격 갱신 필요';
    }
    const safeRecommendation = row => !row.lookup_only && data.recommendation_enabled && row.recommended && !stale(row) && row.signal_date === data.price_date;
    const catalog = data.lookup ? data.lookup.catalog : data.stocks;
    const extra = new Map((data.lookup ? data.lookup.forecasts : []).map(row => [row.stock_code, row]));
    const states = data.lookup ? data.lookup.states : {};
    const suggestions = document.getElementById('ml-search-candidates');
    const normalize = text => String(text).normalize('NFKC').toLocaleLowerCase().replace(/[\s\u200b-\u200d\ufeff]/g, '');
    const probabilities = data.stocks.map(row => row.probability);
    const average = probabilities.reduce((sum, value) => sum + value, 0) / probabilities.length;
    const buying = data.prediction_target === 'next_open_to_fifth_close_v1' ? '다음 거래일 시가에 사서 5번째 거래일 종가에 팔 때' : data.horizon_sessions + '거래일 뒤 종가에 팔 때';
    function reset(entry) {
      suggestions.hidden = true;
      suggestions.replaceChildren();
      byId('ml-search-error').textContent = '';
      byId('ml-result-name').textContent = entry.stock_name + ' (' + entry.stock_code + ')';
      byId('ml-stock-result').hidden = false;
    }
    function show(row) {
      reset(row);
      const old = stale(row);
      const chance = Math.round(row.probability * 100);
      byId('ml-result-main').textContent = (old ? '지난 예측: ' : '') + '이익이 날 가능성 ' + chance + '%';
      const side = chance < 50 ? '이익이 나지 않을 가능성이 더 높게 나왔습니다.' : chance > 50 ? '이익이 날 가능성이 더 높게 나왔습니다.' : '반반으로 나왔습니다.';
      let compare = '';
      if (!row.lookup_only) {
        const gap = row.probability - average;
        compare = ' 오늘 예측한 ' + probabilities.length + '종목의 평균(' + Math.round(average * 100) + '%)' + (gap > .02 ? '보다는 높은 편입니다.' : gap < -.02 ? '보다도 낮은 편입니다.' : '과 비슷합니다.');
      }
      byId('ml-result-text').textContent = side + compare;
      byId('ml-result-scale').hidden = false;
      byId('ml-result-fill').style.width = Math.max(0, Math.min(100, row.probability * 100)) + '%';
      byId('ml-result-decision').textContent = old ? '가격이 오래되어 판단할 수 없습니다.' : safeRecommendation(row) ? '검증 기준을 통과한 종목입니다. 수익은 보장되지 않습니다.' : '매수 추천이 아닙니다.';
      byId('ml-result-note').textContent = buying + ' 비용 ' + percent(data.cost_assumption) + '를 빼고도 남을 가능성입니다. ' + Number(row.signal_date.slice(5, 7)) + '월 ' + Number(row.signal_date.slice(8)) + '일 종가로 계산했고, 실제 적중률은 아직 검증 중입니다.' + (row.lookup_only ? ' 이 종목은 매일 검증하는 대상이 아니라 조회용으로만 계산한 값입니다.' : '');
    }
    function showEntry(entry) {
      const regular = byCode.get(entry.stock_code);
      if (regular) { show(regular); return; }
      const additional = extra.get(entry.stock_code);
      if (additional) { show({...entry, ...additional}); return; }
      reset(entry);
      byId('ml-result-main').textContent = '지금은 예측할 수 없습니다';
      byId('ml-result-scale').hidden = true;
      const reasons = {insufficient_history:'상장한 지 얼마 안 됐거나 가격 기록이 부족합니다.', not_current:'최근 가격이 아직 들어오지 않았습니다.', inactive:'최근 거래가 없는 종목입니다. 거래정지 여부를 확인해 보세요.', price_unavailable:'가격을 가져오지 못했습니다. 다음 갱신에서 다시 시도합니다.'};
      byId('ml-result-text').textContent = reasons[states[entry.stock_code]] || '아직 예측 데이터가 준비되지 않았습니다.';
      byId('ml-result-decision').textContent = '';
      byId('ml-result-note').textContent = '';
    }
    const contains = query => catalog.filter(row => row.stock_code.startsWith(query.toUpperCase()) || normalize(row.stock_name).includes(query) || row.aliases.some(name => normalize(name).includes(query)))
      .sort((a, b) => Number(normalize(b.stock_name).startsWith(query)) - Number(normalize(a.stock_name).startsWith(query)) || a.stock_name.length - b.stock_name.length);
    function offer(matches) {
      suggestions.replaceChildren();
      matches.slice(0, 8).forEach(row => {
        const li = document.createElement('li'); const button = document.createElement('button');
        button.type = 'button'; button.className = 'ml-stock-button';
        button.textContent = row.stock_name + ' (' + row.stock_code + ')';
        button.addEventListener('click', () => { input.value = row.stock_name; showEntry(row); });
        li.append(button); suggestions.append(li);
      });
      suggestions.hidden = matches.length === 0;
    }
    input.addEventListener('input', () => {
      byId('ml-search-error').textContent = '';
      const query = normalize(input.value);
      offer(query ? contains(query) : []);
    });
    ['005930', '000660', '035720'].map(code => catalog.find(row => row.stock_code === code)).filter(Boolean).forEach((row, index) => {
      if (!index) byId('ml-examples').append('예:');
      const button = document.createElement('button');
      button.type = 'button'; button.className = 'ml-example'; button.textContent = row.stock_name;
      button.addEventListener('click', () => { input.value = row.stock_name; showEntry(row); });
      byId('ml-examples').append(button);
    });
    byId('ml-search-form').addEventListener('submit', event => {
      event.preventDefault();
      suggestions.replaceChildren(); suggestions.hidden = true;
      const query = normalize(input.value);
      const formatted = query.match(/\(([0-9a-z]{6})\)$/) || query.match(/^a([0-9]{6})$/);
      const code = formatted ? formatted[1].toUpperCase() : query.toUpperCase();
      if (/^[0-9]+$/.test(query) && query.length !== 6) {
        document.getElementById('ml-stock-result').hidden = true;
        document.getElementById('ml-search-error').textContent = '종목코드는 숫자 6자리입니다. 예: 005930';
        return;
      }
      const matches = query ? catalog.filter(row => row.stock_code === code || normalize(row.stock_name) === query || row.aliases.some(name => normalize(name) === query)) : [];
      if (matches.length !== 1) {
        const close = matches.length ? matches : query ? contains(query) : [];
        if (close.length === 1) { input.value = close[0].stock_name; showEntry(close[0]); return; }
        byId('ml-stock-result').hidden = true;
        byId('ml-search-error').textContent = close.length ? '찾는 종목을 아래에서 골라 주세요.' : '찾는 종목이 없습니다. 이름을 다시 확인하거나 6자리 코드로 검색해 보세요. 모든 상장 종목이 들어 있지는 않습니다.';
        offer(close);
        return;
      }
      showEntry(matches[0]);
    });
    function table(target, codes, recommended) {
      const rows = codes.map(code => byCode.get(code)).filter(row => row && !stale(row) && (!recommended || safeRecommendation(row)));
      if (!rows.length) return 0;
      const table = document.createElement('table'); table.className = 'ml-table';
      const header = table.createTHead().insertRow();
      ['종목', '이익 가능성'].forEach((label, index) => { const th = document.createElement('th'); th.textContent = label; th.scope = 'col'; if (index) th.className = 'ml-numeric'; header.append(th); });
      const body = table.createTBody();
      rows.forEach(row => { const tr = body.insertRow(); const button = document.createElement('button'); button.type = 'button'; button.className = 'ml-stock-button'; button.textContent = row.stock_name; button.addEventListener('click', () => { input.value = row.stock_name; show(row); byId('ml-search').scrollIntoView({block:'start', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth'}); }); tr.insertCell().append(button);
        const td = tr.insertCell(); td.textContent = Math.round(row.probability * 100) + '%'; td.className = 'ml-numeric'; });
      document.getElementById(target).append(table); return rows.length;
    }
    const recommended = table('ml-recommendations', data.recommendations, true);
    const aboveHalf = probabilities.filter(value => value >= .5).length;
    byId('ml-recommendation-title').textContent = recommended ? recommended + '종목' : '추천할 종목이 없습니다';
    byId('ml-recommendation-note').textContent = publicationStale ? '가격 정보가 오래되어 추천을 멈췄습니다.' : recommended ? '검증 기준과 개별 조건을 통과한 종목입니다. 수익은 보장되지 않습니다.' : '모델이 아직 검증을 통과하지 못했습니다.' + (aboveHalf ? '' : ' 오늘 예측한 ' + probabilities.length + '종목 모두 이익 가능성이 50%보다 낮습니다.');
    const shown = table('ml-watchlist', data.watchlist, false);
    byId('ml-watchlist-note').textContent = shown ? '모델이 상대적으로 높게 본 종목일 뿐, 이 순위가 맞는지는 아직 확인되지 않았습니다.' : '새로운 가격으로 예측한 뒤에 표시됩니다.';
  })();
  </script>'''
