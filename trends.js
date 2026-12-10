// ---- Trends: last 7 or 30 days, one small chart per measure (Phase 5d) ----
// Single-series charts in the app's spice colour; goal shown as a dashed reference line.
Object.assign(T.zh, {
  viewDay: '今天', viewTrends: '趋势', viewSettings: '设置', range7: '7 天', range30: '30 天', avg: n => `平均 ${n}`, latest: n => `最近 ${n}`,
  tKcal: '每天吃的热量', tProtein: '每天的蛋白质', tSteps: '步数', tActive: '活动消耗', tWeight: '体重', tSleepScore: '睡眠分（Oura）',
  tReadiness: 'Readiness 准备度（Oura）', tHrv: 'HRV（Oura）', tRhr: '静息心率', tSleep: '睡眠时长', noData: '这段时间还没有数据。',
  goalLine: n => `虚线是目标 ${n}`, tWTrend: '体重趋势（平滑后）', tapHint: '点柱子或点看当天的数字。', ouraLater: '连上 Oura 后，这里会出现睡眠分、Readiness 和 HRV。',
  daysLogged: (n, d) => `${d} 天里记了 ${n} 天`,
});
Object.assign(T.en, {
  viewDay: 'Today', viewTrends: 'Trends', viewSettings: 'Settings', range7: '7 days', range30: '30 days', avg: n => `avg ${n}`, latest: n => `latest ${n}`,
  tKcal: 'Calories eaten', tProtein: 'Protein', tSteps: 'Steps', tActive: 'Active energy', tWeight: 'Weight', tSleepScore: 'Sleep score (Oura)',
  tReadiness: 'Readiness (Oura)', tHrv: 'HRV (Oura)', tRhr: 'Resting heart rate', tSleep: 'Sleep', noData: 'No data for this period yet.',
  goalLine: n => `dashed line: goal ${n}`, tapHint: 'Tap a bar or point to see that day.', tWTrend: 'Weight trend (smoothed)', ouraLater: 'Once Oura is connected, sleep score, Readiness and HRV appear here.',
  daysLogged: (n, d) => `logged ${n} of ${d} days`,
});
Object.assign(S, { meView: 'trends', trendRange: 7 });

function trendDays(n) {
  const out = [];
  for (let i = n - 1; i >= 0; i--) out.push(dateAt(-i));
  return out;
}
const fmtN = v => (Math.round(v) || 0).toLocaleString();
const shortDay = d => LANG === 'en' ? d.toLocaleDateString('en-US', { month: 'numeric', day: 'numeric' }) : `${d.getMonth() + 1}/${d.getDate()}`;

// values: array of {d, v} with v null for no data. kind: 'bar' | 'line'
function chart(id, values, { kind = 'bar', goal = null, unit = '', fmt = fmtN, connect = false }) {
  const W = 340, H = 128, padL = 34, padR = 6, padT = 10, padB = 20;
  const vals = values.map(x => x.v).filter(v => v !== null && v !== undefined);
  if (!vals.length) return `<p class="muted">${t('noData')}</p>`;
  let lo = kind === 'bar' ? 0 : Math.min(...vals), hi = Math.max(...vals, goal || 0);
  if (kind === 'line') { const span = Math.max(hi - lo, 1); lo -= span * 0.25; hi += span * 0.25; if (lo < 0 && Math.min(...vals) >= 0) lo = 0; }
  if (hi === lo) hi = lo + 1;
  // tidy top tick
  const step = Math.pow(10, Math.floor(Math.log10(hi - lo))) / (hi - lo < 3 * Math.pow(10, Math.floor(Math.log10(hi - lo))) ? 2 : 1);
  hi = Math.ceil(hi / step) * step; if (kind === 'line') lo = Math.floor(lo / step) * step;
  const n = values.length, iw = W - padL - padR, ih = H - padT - padB;
  const x = i => padL + (i + 0.5) * iw / n, y = v => padT + ih - (v - lo) / (hi - lo) * ih;
  const bw = Math.max(2, Math.min(18, iw / n - 2));
  const ticks = [lo, (lo + hi) / 2, hi];
  let marks = '';
  if (kind === 'bar') {
    marks = values.map((p, i) => p.v === null || p.v === undefined ? '' : (() => {
      const top = y(p.v), h = Math.max(1, padT + ih - top), r = Math.min(4, bw / 2, h);
      // rounded at the data end, square at the baseline
      return `<path class="bar" d="M${x(i) - bw / 2},${padT + ih} v${-(h - r)} q0,${-r} ${r},${-r} h${bw - 2 * r} q${r},0 ${r},${r} v${h - r} z"/>`;
    })()).join('');
  } else {
    let seg = '', pts = '';
    values.forEach((p, i) => {
      if (p.v === null || p.v === undefined) { if (!connect) seg += ' '; return; }
      seg += (seg.trim() && !seg.endsWith(' ') ? ' L' : ' M') + `${x(i).toFixed(1)},${y(p.v).toFixed(1)}`;
      pts += `<circle class="pt" cx="${x(i).toFixed(1)}" cy="${y(p.v).toFixed(1)}" r="4"/>`;
    });
    marks = `<path class="line" d="${seg.replace(/\s+/g, ' ').trim()}"/>${pts}`;
  }
  const hits = values.map((p, i) => `<rect class="hit" x="${(padL + i * iw / n).toFixed(1)}" y="${padT}" width="${(iw / n).toFixed(1)}" height="${ih + padB}" data-chart="${id}" data-tip="${esc(`${shortDay(p.d)}: ${p.v === null || p.v === undefined ? '–' : fmt(p.v) + (unit ? ' ' + unit : '')}`)}"/>`).join('');
  const every = Math.ceil(n / 7);
  const xl = values.map((p, i) => (i % every === (n - 1) % every) ? `<text class="xl" x="${x(i).toFixed(1)}" y="${H - 5}">${shortDay(p.d)}</text>` : '').join('');
  const yl = ticks.map(v => `<line class="grid" x1="${padL}" x2="${W - padR}" y1="${y(v).toFixed(1)}" y2="${y(v).toFixed(1)}"/><text class="yl" x="${padL - 5}" y="${(y(v) + 3.5).toFixed(1)}">${fmt(v)}</text>`).join('');
  const g = goal ? `<line class="goal" x1="${padL}" x2="${W - padR}" y1="${y(goal).toFixed(1)}" y2="${y(goal).toFixed(1)}"/>` : '';
  return `<svg class="tchart" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(values.filter(p => p.v != null).map(p => `${shortDay(p.d)} ${fmt(p.v)}`).join(', '))}">${yl}${g}${marks}${xl}${hits}</svg>
    <p class="tip" id="tip-${id}" aria-live="polite">&nbsp;</p>`;
}

function trendCard(id, title, values, opts = {}) {
  const vals = values.map(x => x.v).filter(v => v !== null && v !== undefined);
  const fmt = opts.fmt || fmtN, unit = opts.unit || '';
  const head = !vals.length ? '' : opts.kind === 'line'
    ? t('latest', `${fmt(vals[vals.length - 1])}${unit ? ' ' + unit : ''}`)
    : t('avg', `${fmt(vals.reduce((a, b) => a + b, 0) / vals.length)}${unit ? ' ' + unit : ''}`);
  const cat = (METRIC[id] || {}).cat || 'food';
  return `<section class="panel tcard" style="--mc:${CAT_COLOR[cat]}"><div class="thead">${metricTitle(id, title)}<b>${head}</b></div>${metricInfo(id)}
    ${chart(id, values, opts)}${opts.goal && vals.length ? `<p class="muted tnote">${t('goalLine', `${fmtN(opts.goal)}${unit ? ' ' + unit : ''}`)}</p>` : ''}${opts.note ? `<p class="muted tnote">${opts.note}</p>` : ''}</section>`;
}

function viewTrends() {
  const who = S.whose || me(), mine = who === me(), days = trendDays(S.trendRange), g = S.goals[who] || {};
  const daily = k => days.map(d => {
    const rows = S.intake.filter(e => e.user === who && e.date === ymdOf(d));
    return { d, v: rows.length ? rows.reduce((a, e) => a + (e[k] || 0), 0) : null };
  });
  const kcal = daily('kcal'), logged = kcal.filter(p => p.v !== null).length;
  const hv = (src, k, f = v => v) => days.map(d => { const r = (S.health[ymdOf(d)] || {})[src]; return { d, v: r && r[k] != null ? f(r[k]) : null }; });
  const pick = k => days.map(d => { const h = S.health[ymdOf(d)] || {}; const v = h.oura && h.oura[k] != null ? h.oura[k] : h.apple && h.apple[k] != null ? h.apple[k] : null; return { d, v }; });
  const lb = v => Math.round(v / 0.45359237 * 10) / 10;
  const oneDec = v => (Math.round(v * 10) / 10).toLocaleString();
  const hrs = v => `${Math.floor(v / 60)}:${String(Math.round(v % 60)).padStart(2, '0')}`;
  const hasOura = days.some(d => (S.health[ymdOf(d)] || {}).oura);
  let cards = trendCard('kcal', t('tKcal'), kcal, { goal: g.kcal, unit: 'kcal', note: t('daysLogged', logged, S.trendRange) })
    + trendCard('protein', t('tProtein'), daily('P'), { goal: g.protein, unit: 'g' });
  if (mine) {
    cards += trendCard('steps', t('tSteps'), hv('apple', 'steps'))
      + trendCard('active', t('tActive'), hv('apple', 'active_kcal'), { unit: 'kcal' })
      + trendCard('weight', t('tWeight'), days.map(d => { const k = ymdOf(d), w = (S.weights || {})[k], a = (S.health[k] || {}).apple; return { d, v: w ? lb(w.kg) : a && a.weight_kg != null ? lb(a.weight_kg) : null }; }), { kind: 'line', unit: 'lb', fmt: oneDec, connect: true })
      + trendCard('wtrend', t('tWTrend'), (() => { const last = ymdOf(days[days.length - 1]), tr = weightTrend(last) || {}; return days.map(d => ({ d, v: tr[ymdOf(d)] != null ? lb(tr[ymdOf(d)]) : null })); })(), { kind: 'line', unit: 'lb', fmt: oneDec, connect: true })
      + trendCard('rhr', t('tRhr'), pick('resting_hr'), { kind: 'line', unit: 'bpm' });
    cards += hasOura
      ? trendCard('sleepscore', t('tSleepScore'), hv('oura', 'sleep_score'), { kind: 'line' })
        + trendCard('readiness', t('tReadiness'), hv('oura', 'readiness'), { kind: 'line' })
        + trendCard('hrv', t('tHrv'), hv('oura', 'hrv_ms'), { kind: 'line', unit: 'ms' })
        + trendCard('sleep', t('tSleep'), pick('sleep_min'), { kind: 'bar', fmt: hrs, unit: '' })
      : `<p class="muted">${t('ouraLater')}</p>`;
  }
  const people = Sync.enabled && Sync.st.members.length > 1 ? Sync.st.members : null;
  const whoSeg = people ? `<div class="seg" role="group" aria-label="${t('whose')}" style="align-self:flex-start">${people.map(m => `<button data-act="whose" data-u="${m.user_id}" aria-pressed="${m.user_id === who}">${esc(m.display_name || '—')}</button>`).join('')}</div>` : '';
  return `${whoSeg}${insightCards(who)}<div class="seg" role="group" aria-label="${t('viewTrends')}" style="align-self:flex-start">${[7, 30].map(n => `<button data-act="trange" data-n="${n}" aria-pressed="${S.trendRange === n}">${t(n === 7 ? 'range7' : 'range30')}</button>`).join('')}</div>
    <p class="muted">${t('tapHint')}</p>${catLegend()}${cards}`;
}

// tooltips without re-rendering the page
function showTip(el) {
  const p = document.getElementById('tip-' + el.dataset.chart); if (!p) return;
  p.textContent = el.dataset.tip;
  el.closest('svg').querySelectorAll('.hit.on').forEach(h => h.classList.remove('on')); el.classList.add('on');
}
document.addEventListener('pointerover', ev => { if (ev.target.classList && ev.target.classList.contains('hit')) showTip(ev.target); });
document.addEventListener('click', ev => { if (ev.target.classList && ev.target.classList.contains('hit')) { ev.stopPropagation(); showTip(ev.target); } }, true);

// ---- what each measure means: tap a title to read it; four colours, one per kind of measure ----
const CAT_COLOR = { food: '#E8590C', move: '#2F7A47', body: '#2563EB', rest: '#7C5CD6' };
const MI = { // 24×24 stroke icons
  flame: 'M12 3c-3 4-6 6.8-6 10.5a6 6 0 0 0 12 0c0-2.4-1.1-4-2.6-5.6-.4 2.2-1.6 3-2.7 3 1-3 0-6-.7-7.9z',
  prot: 'M15 4a5 5 0 0 1 1.5 7.6l-3 3-4-4 3-3A5 5 0 0 1 15 4zM9.5 10.6l4 4-2.4 2.4a2 2 0 1 1-2.8 2.8 2 2 0 1 1-2.8-2.8z',
  walk: 'M13 4.5a1.5 1.5 0 1 0 0-.01M9 21l2.5-6.5L14 17v4M8 12l3-4.5 3 1.5 2.5 3.5M11 7.5l1.5 7',
  bolt: 'M13 2L5 13h6l-1 9 8-11h-6z',
  scale: 'M4 7h16v12a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2zM8 7a4 4 0 0 1 8 0M12 7l1.5-2',
  trend: 'M3 17l5-5 4 3 8-8M15 7h5v5',
  heart: 'M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10zM7 12h2.5l1.5-3 2 6 1.5-3H17',
  moon: 'M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z',
  battery: 'M3 8h15v8H3zM21 11v2M6 11h6v2H6z',
  wave: 'M2 12h3l2-6 3 12 3-9 2 5 2-2h5',
  target: 'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM12 16a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM12 12h.01',
  balance: 'M12 4v16M5 8h14M5 8l-3 6a3 3 0 0 0 6 0zM19 8l-3 6a3 3 0 0 0 6 0z',
};
const METRIC = {
  kcal: { cat: 'food', ic: 'flame' }, protein: { cat: 'food', ic: 'prot' },
  steps: { cat: 'move', ic: 'walk' }, active: { cat: 'move', ic: 'bolt' },
  weight: { cat: 'body', ic: 'scale' }, wtrend: { cat: 'body', ic: 'trend' },
  rhr: { cat: 'rest', ic: 'heart' }, sleepscore: { cat: 'rest', ic: 'moon' }, readiness: { cat: 'rest', ic: 'battery' },
  hrv: { cat: 'rest', ic: 'wave' }, sleep: { cat: 'rest', ic: 'moon' },
  exp: { cat: 'food', ic: 'flame' }, bal: { cat: 'food', ic: 'balance' }, prog: { cat: 'body', ic: 'target' },
};
Object.assign(T.zh, {
  catfood: '吃的', catmove: '活动', catbody: '身体', catrest: '恢复', infoHint: '点标题看这个指标是什么意思',
  i_kcal: '当天记录的所有食物热量加起来。虚线是你那天的目标（工作日和周末可以不同）。',
  i_protein: '当天吃了多少克蛋白质。减脂时吃够蛋白能帮你保住肌肉、更耐饿。',
  i_steps: 'iPhone / Apple Watch 记的步数。每天 7,000–10,000 步是常见目标。',
  i_active: '活动消耗：走路、运动这些"动起来"额外烧掉的热量，不包括身体静止时本来就消耗的那部分。来自 Apple Health。',
  i_weight: '每天称的体重。喝水、吃饭、盐分都会让它一天上下跳 1–3 lb，单看一天意义不大。',
  i_wtrend: '把每天的波动抹平后的体重，更能看出真实的方向。看它一周的变化比看某一天准。',
  i_rhr: '静息心率：安静时每分钟心跳次数。比你平时低通常说明恢复得好；压力大、生病、喝酒、没睡好时会升高。',
  i_sleepscore: 'Oura 给昨晚睡眠打的 0–100 分（看时长、效率、入睡时间等）。85 以上很好，70–84 不错，70 以下要注意。',
  i_readiness: 'Oura 估计你今天恢复得怎么样（0–100），综合 HRV、静息心率、体温和睡眠。85 以上可以多练，70 以下今天放轻松。',
  i_hrv: '心率变异性：睡觉时心跳之间间隔的变化（毫秒）。只跟你自己平时比：比平时高 = 恢复好；明显偏低 = 累了或压力大。',
  i_sleep: '昨晚实际睡着的总时长（不包括躺着醒着的时间）。',
  i_exp: '每日消耗（TDEE）：你一天总共消耗的热量。一开始用 MacroFactor 的估算，记满 2–3 周饮食和体重后，会按"吃了多少 + 体重怎么变"反推出你的真实数字。',
  i_bal: '能量差：近 7 天平均每天吃的 减去 每日消耗。缺口（负数）会减重，盈余（正数）会增重；大约 3,500 kcal ≈ 1 lb。',
  i_prog: '从开始体重到目标体重，你已经走了百分之多少（用平滑后的趋势体重算）。',
});
Object.assign(T.en, {
  catfood: 'Food', catmove: 'Activity', catbody: 'Body', catrest: 'Recovery', infoHint: 'Tap a title to see what it means',
  i_kcal: 'All the calories you logged that day added up. The dashed line is that day’s target (weekdays and weekends can differ).',
  i_protein: 'Grams of protein you logged that day. Enough protein helps keep muscle and stay full while losing fat.',
  i_steps: 'Steps counted by your iPhone / Apple Watch. 7,000–10,000 a day is a common target.',
  i_active: 'Active energy: calories burned by moving and exercise, on top of what your body burns at rest. From Apple Health.',
  i_weight: 'Your daily weigh-ins. Water, food and salt move it 1–3 lb from day to day, so one day alone says little.',
  i_wtrend: 'Your weight with the daily swings smoothed out, so you see the real direction. Its change over a week is what matters.',
  i_rhr: 'Resting heart rate: beats per minute at rest. Lower than your usual often means good recovery; stress, illness, alcohol or poor sleep push it up.',
  i_sleepscore: 'Oura’s 0–100 rating of last night’s sleep (length, efficiency, timing…). 85+ great, 70–84 good, under 70 needs attention.',
  i_readiness: 'Oura’s 0–100 estimate of how recovered you are today, from HRV, resting heart rate, temperature and sleep. 85+ go for it; under 70 take it easy.',
  i_hrv: 'Heart rate variability: how much the gap between heartbeats varies during sleep (ms). Compare only with yourself: higher than usual = well recovered.',
  i_sleep: 'How long you were actually asleep last night (not time awake in bed).',
  i_exp: 'Expenditure (TDEE): all the calories you burn in a day. It starts from MacroFactor’s estimate; after 2–3 weeks of logging food and weight it is worked out from what you ate and how your weight moved.',
  i_bal: 'Energy balance: what you ate per day over the last 7 days minus your expenditure. A deficit (minus) loses weight, a surplus gains; about 3,500 kcal ≈ 1 lb.',
  i_prog: 'How far you are from your starting weight to your goal weight, using the smoothed trend weight.',
});
function metricIcon(id) { const m = METRIC[id] || {}; return `<span class="mico" style="--mc:${CAT_COLOR[m.cat] || '#111'}" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="${MI[m.ic] || ''}"/></svg></span>`; }
function metricTitle(id, title) {
  const open = !!(S.tInfo || {})[id];
  return `<button class="mtitle" data-act="tinfo" data-id="${id}" aria-expanded="${open}">${metricIcon(id)}<span>${title}</span><span class="qm" aria-hidden="true">?</span></button>`;
}
function metricInfo(id) { return (S.tInfo || {})[id] ? `<p class="minfo">${esc(t('i_' + id))}</p>` : ''; }
function catLegend() { return `<div class="legend">${Object.keys(CAT_COLOR).map(c => `<span><i style="background:${CAT_COLOR[c]}"></i>${t('cat' + c)}</span>`).join('')}<em>${t('infoHint')}</em></div>`; }
