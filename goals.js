// ---- Goal, plan, expenditure and weekly check-in (the MacroFactor idea, kept small) ----
// plan (stored on the member row, visible to the partner like the old goals):
// { goalLb, rateLb (per week, negative = lose), startLb, startDay, tdee (kcal/day), split (weekend different),
//   weekday: {kcal, P, F, C}, weekend: {kcal, P, F, C}, lastCheckin: 'YYYY-MM-DD' }
Object.assign(T.zh, {
  planH: '目标和计划', goalLb: '目标体重 lb', rateLb: '每周 lb', tdeeL: '每日消耗 kcal', rateHint: '每周变化填负数表示减重，比如 −1 就是每周减 1 lb。', wkdayH: '工作日（周一到周五）',
  wkendH: '周末（周六、周日）', splitL: '周末用不同的目标', styleL: '饮食类型', stBal: '均衡', stLowfat: '低脂', stLowcarb: '低碳', stKeto: '生酮', protL: '蛋白 g / lb 体重', highL: '高热量日', highPctL: '高热量日多吃', calcBtn: '按设置算出目标', normalH: '普通日', highH: d => `高热量日（${d}）`, calcNote: '先选好上面的设置点「算出目标」，下面的数字也可以再手动改。', kcalS: '热量', pS: '蛋白', fS: '脂肪', cS: '碳水', planSave: '保存计划', planEditBtn: '修改', planCancel: '取消', planSaved: '计划已保存。',
  planNone: '还没有计划：设一个目标体重和速度，每天的热量和三大营养素目标就有了。', planSetup: '设置计划',
  ciH: '每周检查', ciNext: d => `下次检查：${d}`, ciReady: '本周检查已经可以做了', ciGo: '开始检查', ciDo: '查看建议',
  ciNoData: (n, w) => `数据还不够（近 3 周记了 ${n} 天饮食、${w} 次体重），先沿用当前的消耗 ${''}估算。连续记 2–3 周后会按你的真实数据算。`,
  ciData: (n, w) => `根据近 3 周 ${n} 天饮食记录和 ${w} 次体重估算。`,
  ciNew: '建议的新目标', ciApply: '采用新目标', ciKeep: '保持不变', ciDone: '已更新目标。', ciKept: '目标没有改动，下周再检查。',
  ciBanner: '本周检查可以做了：去「我 → 设置」看看要不要调整目标。',
  expH: '每日消耗（估算）', expSub: (n) => n ? `按 ${n} 天记录估算` : '初始估算，记满 2–3 周后会按你的数据更新', balH: '近 7 天能量差',
  balV: v => `${v > 0 ? '盈余' : '缺口'} ${Math.abs(v)} kcal/天`, balNone: '近 7 天还没记饮食', progH: '目标进度',
  progV: (now, goal, pct) => `${now} → ${goal} lb · ${pct}%`, weekdayShort: '工作日', weekendShort: '周末',
});
Object.assign(T.en, {
  planH: 'Goal & plan', goalLb: 'Goal weight (lb)', rateLb: 'Lb per week', tdeeL: 'Expenditure (kcal)', rateHint: 'Lb per week: negative to lose, e.g. −1 loses 1 lb a week.', wkdayH: 'Weekdays (Mon–Fri)',
  wkendH: 'Weekend (Sat–Sun)', splitL: 'Different targets on the weekend', styleL: 'Diet style', stBal: 'Balanced', stLowfat: 'Low fat', stLowcarb: 'Low carb', stKeto: 'Keto', protL: 'Protein g per lb', highL: 'High days', highPctL: 'Extra on high days', calcBtn: 'Calculate targets', normalH: 'Normal days', highH: d => `High days (${d})`, calcNote: 'Pick the settings above and tap Calculate; you can still edit the numbers below.', kcalS: 'Calories', pS: 'Protein', fS: 'Fat', cS: 'Carbs', planSave: 'Save plan', planEditBtn: 'Edit', planCancel: 'Cancel', planSaved: 'Plan saved.',
  planNone: 'No plan yet: set a goal weight and pace, and you get daily calorie and macro targets.', planSetup: 'Set up a plan',
  ciH: 'Weekly check-in', ciNext: d => `Next check-in: ${d}`, ciReady: 'This week’s check-in is ready', ciGo: 'Start check-in', ciDo: 'See suggestion',
  ciNoData: (n, w) => `Not enough data yet (${n} days of food and ${w} weigh-ins in the last 3 weeks), so the current expenditure is kept. After 2–3 weeks of steady logging it uses your real numbers.`,
  ciData: (n, w) => `Estimated from ${n} days of food and ${w} weigh-ins in the last 3 weeks.`,
  ciNew: 'Suggested new targets', ciApply: 'Use new targets', ciKeep: 'Keep as is', ciDone: 'Targets updated.', ciKept: 'Targets unchanged; next check-in in a week.',
  ciBanner: 'Your weekly check-in is ready: see Me → Settings to adjust your targets.',
  expH: 'Expenditure (estimated)', expSub: (n) => n ? `Estimated from ${n} logged days` : 'Starting estimate; updates from your data after 2–3 weeks', balH: 'Energy balance, last 7 days',
  balV: v => `${v > 0 ? 'surplus' : 'deficit'} ${Math.abs(v)} kcal/day`, balNone: 'No food logged in the last 7 days', progH: 'Goal progress',
  progV: (now, goal, pct) => `${now} → ${goal} lb · ${pct}%`, weekdayShort: 'Weekdays', weekendShort: 'Weekend',
});

const wdOf = ds => (new Date(ds + 'T12:00:00').getDay() + 6) % 7;
const highDaysOf = p => Array.isArray(p.highDays) ? p.highDays : (p.split ? [5, 6] : []);
const FAT_SHARE = { balanced: 0.29, lowfat: 0.2, lowcarb: 0.4, keto: 0.65 };
function planOf(uid) { return (S.goals[uid] || {}).plan || null; }
// the targets that apply on a given day
function targetsFor(uid, ds) {
  const g = S.goals[uid] || {}, p = g.plan;
  if (p && p.weekday) { const x = highDaysOf(p).includes(wdOf(ds)) ? p.weekend : p.weekday; return { kcal: +x.kcal || 0, P: +x.P || 0, C: +x.C || 0, F: +x.F || 0 }; }
  return { kcal: +g.kcal || 0, P: +g.protein || 0, C: 0, F: 0 };
}

// expenditure = average intake minus the energy in the trend-weight change (≈7700 kcal per kg),
// blended with the previous estimate until there are three weeks of data
function expenditure(uid, endDs) {
  const p = planOf(uid) || {}, prior = +p.tdee || 0;
  const end = new Date(endDs + 'T12:00:00'), days = [];
  for (let i = 21; i >= 1; i--) { const d = new Date(end); d.setDate(d.getDate() - i); days.push(ymdOf(d)); }
  const kcalOf = ds => S.intake.filter(e => e.user === uid && e.date === ds).reduce((a, e) => a + (e.kcal || 0), 0);
  const logged = days.filter(ds => kcalOf(ds) > 0);
  const mineW = uid === me() ? S.weights : {};
  const weighs = days.filter(ds => mineW[ds]);
  if (logged.length < 10 || weighs.length < 6 || uid !== me()) return { value: prior, ready: false, logged: logged.length, weighs: weighs.length };
  const tr = weightTrend(days[days.length - 1]) || {};
  const first = days.find(ds => tr[ds] != null), last = days[days.length - 1];
  const span = (new Date(last) - new Date(first)) / 864e5;
  if (!first || span < 14) return { value: prior, ready: false, logged: logged.length, weighs: weighs.length };
  const avgIn = logged.reduce((a, ds) => a + kcalOf(ds), 0) / logged.length;
  const raw = avgIn - (tr[last] - tr[first]) * 7700 / span;
  const w = Math.min(1, logged.length / 21);
  const value = Math.round(prior ? prior * (1 - w) + raw * w : raw);
  return { value: Math.max(1000, Math.min(4500, value)), ready: true, logged: logged.length, weighs: weighs.length };
}

// targets from the settings: weekly average = expenditure + pace (3500 kcal per lb); high days get a % more and the
// other days a bit less so the week adds up; protein from body weight, fat from the diet style, carbs fill the rest
function calcTargets(p, tdee, weightLb) {
  const avg = Math.round(tdee + (+p.rateLb || 0) * 3500 / 7);
  const hd = highDaysOf(p), pct = hd.length ? (+p.highPct || 0) / 100 : 0;
  const normal = Math.round(avg * 7 / (7 - hd.length + hd.length * (1 + pct))), high = Math.round(normal * (1 + pct));
  const P = Math.round((+p.protPerLb || 0.8) * (weightLb || +p.startLb || 0)) || (p.weekday && +p.weekday.P) || 0;
  const share = FAT_SHARE[p.style] ?? (p.weekday && p.weekday.kcal ? (+p.weekday.F * 9) / +p.weekday.kcal : 0.29);
  const mk = kcal => { const F = Math.round(kcal * share / 9); return { kcal, P, F, C: Math.max(0, Math.round((kcal - P * 4 - F * 9) / 4)) }; };
  return { weekday: mk(normal), weekend: mk(high) };
}
function currentLb() { const d = ymdOf(new Date()), tr = (weightTrend(d) || {})[d]; const last = Object.keys(S.weights).sort().pop(); return tr != null ? toLb(tr) : last ? toLb(S.weights[last].kg) : null; }
function proposeTargets(p, tdee) { return calcTargets(p, tdee, currentLb()); }
function nextCheckin(p) { const d = new Date((p.lastCheckin || p.startDay) + 'T12:00:00'); d.setDate(d.getDate() + 7); return ymdOf(d); }
function checkinDue(uid) { const p = planOf(uid); return !!(p && p.weekday && ymdOf(new Date()) >= nextCheckin(p)); }

function macroRow(prefix, x) {
  return `<div class="four">${[['kcal', 'kcalS'], ['P', 'pS'], ['F', 'fS'], ['C', 'cS']].map(([k, l]) =>
    `<label class="field"><span>${t(l)}</span><input id="${prefix}-${k}" type="number" inputmode="numeric" min="0" max="6000" value="${x && x[k] != null ? x[k] : ''}"></label>`).join('')}</div>`;
}
// Me → Settings: replaces the old two-number goals panel
function goalsPanel() {
  const uid = me(), g = S.goals[uid] || {}, p = g.plan;
  const msg = S.planMsg ? `<p class="toast" role="status">${esc(S.planMsg)}</p>` : '';
  if (!p && !S.planEdit) {
    return `<section class="panel"><span class="label">${t('planH')}</span><p class="muted">${t('planNone')}</p>
      <button class="action" data-act="pl-setup">${t('planSetup')}</button>${msg}</section>`;
  }
  const q = S.planDraft || p || { goalLb: '', rateLb: -1, tdee: '', split: false, weekday: { kcal: g.kcal || '', P: g.protein || '' }, weekend: {} };
  const ex = expenditure(uid, ymdOf(new Date()));
  let ci = '';
  if (p && p.weekday) {
    if (S.ciShow) {
      const tdee = ex.ready ? ex.value : +p.tdee, nt = proposeTargets(p, tdee);
      const row = (lab, x) => `<div class="cirow"><b>${lab}</b><span>${x.kcal} kcal · P ${x.P} · F ${x.F} · C ${x.C}</span></div>`;
      ci = `<div class="ci"><span class="label">${t('ciNew')}</span><p class="muted small">${esc(ex.ready ? t('ciData', ex.logged, ex.weighs) : t('ciNoData', ex.logged, ex.weighs))}</p>
        <div class="cirow"><b>${t('tdeeL')}</b><span>${tdee} kcal</span></div>${row(highDaysOf(p).length ? t('normalH') : t('weekdayShort'), nt.weekday)}${highDaysOf(p).length ? row(t('highH', highDaysOf(p).map(i => DAYS_I[LANG][i]).join(LANG === 'en' ? ', ' : '、')), nt.weekend) : ''}
        <div class="row"><button class="action" data-act="ci-apply">${t('ciApply')}</button><button class="ghost" data-act="ci-keep">${t('ciKeep')}</button></div></div>`;
    } else {
      const due = checkinDue(uid);
      ci = `<div class="ci"><span class="label">${t('ciH')}</span><p class="muted small">${due ? t('ciReady') : esc(t('ciNext', nextCheckin(p)))}</p>
        <button class="${due ? 'action' : 'ghost'}" data-act="ci-show">${due ? t('ciGo') : t('ciDo')}</button></div>`;
    }
  }
  if (p && !S.planEdit) {
    const hd = highDaysOf(p), st = { balanced: 'stBal', lowfat: 'stLowfat', lowcarb: 'stLowcarb', keto: 'stKeto' }[p.style || 'balanced'];
    const kv = (k, v) => `<div class="kv"><span>${k}</span><b>${esc(String(v))}</b></div>`;
    const mrow = (lab, x) => x && x.kcal ? `<div class="cirow"><b>${esc(lab)}</b><span>${x.kcal} kcal · P ${x.P} · F ${x.F} · C ${x.C}</span></div>` : '';
    return `<section class="panel"><div class="row between"><span class="label">${t('planH')}</span><button class="ghost sm" data-act="pl-setup">${t('planEditBtn')}</button></div>
      <div class="kvs">${kv(t('goalLb'), p.goalLb ?? '—')}${kv(t('rateLb'), p.rateLb ?? '—')}${kv(t('tdeeL'), p.tdee ? p.tdee + ' kcal' : '—')}${kv(t('styleL'), t(st))}${kv(t('protL'), p.protPerLb ?? 0.8)}${hd.length ? kv(t('highL'), hd.map(i => DAYS_I[LANG][i]).join(LANG === 'en' ? ', ' : '、') + ' · +' + (+p.highPct || 0) + '%') : ''}</div>
      ${mrow(hd.length ? t('normalH') : t('wkdayH').replace(/（.*）| \(.*\)/, ''), p.weekday)}${hd.length ? mrow(t('highH', hd.map(i => DAYS_I[LANG][i]).join(LANG === 'en' ? ', ' : '、')), p.weekend) : ''}
      ${msg}${ci}</section>`;
  }
  return `<section class="panel"><span class="label">${t('planH')}</span>
    <div class="three"><label class="field"><span>${t('goalLb')}</span><input id="pl-goal" type="number" inputmode="decimal" step="0.1" value="${q.goalLb ?? ''}"></label>
      <label class="field"><span>${t('rateLb')}</span><input id="pl-rate" type="number" inputmode="decimal" step="0.1" value="${q.rateLb ?? ''}"></label>
      <label class="field"><span>${t('tdeeL')}</span><input id="pl-tdee" type="number" inputmode="numeric" value="${q.tdee ?? ''}"></label></div>
    <p class="muted small">${t('rateHint')}</p>
    <span class="label sub">${t('styleL')}</span><div class="seg wrap">${[['balanced', 'stBal'], ['lowfat', 'stLowfat'], ['lowcarb', 'stLowcarb'], ['keto', 'stKeto']].map(([k, l]) => `<button data-act="pl-style" data-v="${k}" aria-pressed="${(q.style || 'balanced') === k}">${t(l)}</button>`).join('')}</div>
    <div class="three"><label class="field"><span>${t('protL')}</span><input id="pl-prot" type="number" inputmode="decimal" step="0.05" value="${q.protPerLb ?? 0.8}"></label></div>
    <span class="label sub">${t('highL')}</span><div class="dayrow">${DAYS_I[LANG].map((d, i) => `<button class="chip" data-act="pl-day" data-d="${i}" aria-pressed="${highDaysOf(q).includes(i)}">${d}</button>`).join('')}</div>
    ${highDaysOf(q).length ? `<div class="row"><span class="label">${t('highPctL')}</span><div class="seg">${[0, 10, 20, 30].map(v => `<button data-act="pl-pct" data-v="${v}" aria-pressed="${(+q.highPct || 0) === v}">${v ? '+' + v + '%' : '0'}</button>`).join('')}</div></div>` : ''}
    <button class="ghost" data-act="pl-calc">${t('calcBtn')}</button><p class="muted small">${t('calcNote')}</p>
    <span class="label sub">${highDaysOf(q).length ? t('normalH') : t('wkdayH').replace(/（.*）| \(.*\)/, '')}</span>${macroRow('pd', q.weekday)}
    ${highDaysOf(q).length ? `<span class="label sub">${esc(t('highH', highDaysOf(q).map(i => DAYS_I[LANG][i]).join(LANG === 'en' ? ', ' : '、')))}</span>${macroRow('pe', q.weekend)}` : ''}
    <div class="row"><button class="action" data-act="pl-save">${t('planSave')}</button>${p ? `<button class="ghost" data-act="pl-cancel">${t('planCancel')}</button>` : ''}</div>${msg}
    <p class="muted">${t('goalsHint')}</p></section>`;
}

function readPlanForm(old) {
  const v = id => (document.getElementById(id) || {}).value, n = id => { const x = parseFloat(v(id)); return isFinite(x) ? x : null; };
  const row = pre => ({ kcal: Math.round(n(pre + '-kcal') || 0), P: Math.round(n(pre + '-P') || 0), F: Math.round(n(pre + '-F') || 0), C: Math.round(n(pre + '-C') || 0) });
  const base = S.planDraft || old || {};
  const highDays = highDaysOf(base);
  const split = highDays.length > 0;
  const weekday = row('pd');
  const weekend = document.getElementById('pe-kcal') ? row('pe') : (old && old.weekend && old.weekend.kcal ? old.weekend : { ...weekday });
  const lastW = Object.keys(S.weights).sort().pop();
  return { ...(old || {}), style: base.style || 'balanced', highDays, highPct: base.highPct ?? 10, protPerLb: n('pl-prot') ?? base.protPerLb ?? 0.8, goalLb: n('pl-goal'), rateLb: n('pl-rate') ?? 0, tdee: Math.round(n('pl-tdee') || 0) || null, split, weekday, weekend,
    startLb: old && old.startLb ? old.startLb : (lastW ? toLb(S.weights[lastW].kg) : null),
    startDay: old && old.startDay ? old.startDay : ymdOf(new Date()), lastCheckin: old && old.lastCheckin ? old.lastCheckin : ymdOf(new Date()) };
}
function savePlan(p) {
  const uid = me();
  S.goals[uid] = { ...(S.goals[uid] || {}), plan: p, kcal: p.weekday.kcal || null, protein: p.weekday.P || null };
  persistFit(); Sync.op('plan_save', p);
}
function goalsClick(a, b) {
  const uid = me(), p = planOf(uid);
  switch (a) {
    case 'tinfo': S.tInfo = { ...(S.tInfo || {}), [b.dataset.id]: !(S.tInfo || {})[b.dataset.id] }; break;
    case 'pl-setup': S.planEdit = true; S.planMsg = ''; break;
    case 'pl-cancel': S.planEdit = false; S.planDraft = null; S.planMsg = ''; break;
    case 'pl-style': S.planDraft = { ...readPlanForm(p), style: b.dataset.v }; break;
    case 'pl-day': { const d0 = readPlanForm(p), i = +b.dataset.d, hd = highDaysOf(d0); const nh = hd.includes(i) ? hd.filter(x => x !== i) : [...hd, i].sort(); S.planDraft = { ...d0, highDays: nh, split: nh.length > 0 }; break; }
    case 'pl-pct': S.planDraft = { ...readPlanForm(p), highPct: +b.dataset.v }; break;
    case 'pl-calc': { const d0 = readPlanForm(p); const nt = calcTargets(d0, +d0.tdee || 0, currentLb() || d0.startLb); S.planDraft = { ...d0, weekday: nt.weekday, weekend: nt.weekend }; S.planMsg = ''; break; }
    case 'pl-save': { const np = readPlanForm(p); savePlan(np); S.planDraft = null; S.planMsg = t('planSaved'); S.planEdit = false; break; }
    case 'ci-show': S.ciShow = true; S.planMsg = ''; break;
    case 'ci-apply': {
      const ex = expenditure(uid, ymdOf(new Date())), tdee = ex.ready ? ex.value : +p.tdee, nt = proposeTargets(p, tdee);
      savePlan({ ...p, tdee, weekday: nt.weekday, weekend: nt.weekend, lastCheckin: ymdOf(new Date()) }); S.ciShow = false; S.planMsg = t('ciDone'); break;
    }
    case 'ci-keep': savePlan({ ...p, lastCheckin: ymdOf(new Date()) }); S.ciShow = false; S.planMsg = t('ciKept'); break;
    default: return false;
  }
  render(); return true;
}
// Me → Trends: expenditure, energy balance and goal progress at the top
function insightCards(who) {
  if (who !== me()) return '';
  const today = ymdOf(new Date()), p = planOf(who), ex = expenditure(who, today);
  const cells = [];
  if (ex.value) cells.push(`<div class="ins" style="--mc:${CAT_COLOR.food}">${metricTitle('exp', t('expH'))}${metricInfo('exp')}<b>${ex.value.toLocaleString()} <small>kcal</small></b><em>${esc(t('expSub', ex.ready ? ex.logged : 0))}</em></div>`);
  if (ex.value) {
    const last7 = []; for (let i = 1; i <= 7; i++) { const d = new Date(); d.setDate(d.getDate() - i); last7.push(ymdOf(d)); }
    const per = last7.map(ds => S.intake.filter(e => e.user === who && e.date === ds).reduce((a, e) => a + (e.kcal || 0), 0)).filter(v => v > 0);
    cells.push(`<div class="ins" style="--mc:${CAT_COLOR.food}">${metricTitle('bal', t('balH'))}${metricInfo('bal')}${per.length ? `<b>${esc(t('balV', Math.round(per.reduce((a, b) => a + b, 0) / per.length - ex.value)))}</b>` : `<em>${t('balNone')}</em>`}</div>`);
  }
  const lastW = Object.keys(S.weights).filter(d => d <= today).sort().pop();
  const firstW = p ? Object.keys(S.weights).filter(d => d >= (p.startDay || '')).sort()[0] : null;
  const startLb = p && (p.startLb || (firstW ? toLb(S.weights[firstW].kg) : null));
  if (p && p.goalLb && startLb && lastW) {
    const now = toLb((weightTrend(today) || {})[today] ?? S.weights[lastW].kg);
    const pct = Math.max(0, Math.min(100, Math.round((startLb - now) / (startLb - p.goalLb) * 100)));
    cells.push(`<div class="ins" style="--mc:${CAT_COLOR.body}">${metricTitle('prog', t('progH'))}${metricInfo('prog')}<b>${esc(t('progV', now.toFixed(1), p.goalLb, pct))}</b><div class="mtrack"><i style="width:${pct}%;background:var(--mc)"></i></div></div>`);
  }
  return cells.length ? `<div class="insights">${cells.join('')}</div>` : '';
}
