// ---- Cloud sync (Supabase) ----
// With no HF_CONFIG (the claude.ai preview) everything here is a no-op and the app keeps data on this device only.
// With HF_CONFIG (the GitHub Pages build): email-code sign-in, one shared household, and an outbox so changes made
// offline upload when the phone is back online.
const Sync = (() => {
  const CFG = window.HF_CONFIG || {};
  const enabled = !!(CFG.url && CFG.key && window.supabase);
  let sb = null, channel = null, pullTimer = null, flushing = false;
  const st = {
    stage: enabled ? 'loading' : 'ready',   // loading | email | code | household | ready
    email: '', mode: 'in', user: null, household: null, members: [], busy: false, error: '', status: 'idle', // idle | syncing | offline
  };

  const pad = n => String(n).padStart(2, '0');
  const ymd = d => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
  function weekStart(d = new Date()) { const x = new Date(d.getFullYear(), d.getMonth(), d.getDate()); x.setDate(x.getDate() - (x.getDay() + 6) % 7); return ymd(x); }
  const newId = () => (crypto.randomUUID ? crypto.randomUUID() : 'xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx'.replace(/[xy]/g, c => { const r = Math.random() * 16 | 0; return (c === 'x' ? r : (r & 3 | 8)).toString(16); }));

  const outbox = () => load('outbox', []);
  const setOutbox = o => save('outbox', o);
  // while the opening animation plays, hold re-renders (they would make it stutter) and do one when it's gone
  let held = false;
  const rerender = () => { if (typeof render !== 'function') return; if (document.getElementById('splash')) { if (!held) { held = true; const t = setInterval(() => { if (!document.getElementById('splash')) { clearInterval(t); held = false; render(); } }, 100); } return; } render(); };
  const fail = e => { st.busy = false; st.error = (e && (e.message || e.error_description)) || String(e); rerender(); };

  async function init() {
    if (!enabled) return;
    sb = window.supabase.createClient(CFG.url, CFG.key, { auth: { persistSession: true, autoRefreshToken: true } });
    const { data } = await sb.auth.getSession();
    if (data.session) {
      // the account may have been deleted on the server: check before trusting the saved login
      const u = await sb.auth.getUser();
      if (u.error && u.error.status !== undefined && u.error.status !== 0 && navigator.onLine) { await sb.auth.signOut({ scope: 'local' }); clearLocal(); st.stage = 'email'; rerender(); }
      else await afterLogin(data.session.user);
    } else { st.stage = 'email'; rerender(); }
    addEventListener('online', () => flush().then(pull));
    document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'visible' && st.stage === 'ready') flush().then(pull); });
  }

  // email + password; email confirmation is turned off in Supabase, so no email is ever sent
  async function signIn(email, password, isNew) {
    st.busy = true; st.error = ''; st.email = email; rerender();
    const res = isNew ? await sb.auth.signUp({ email, password }) : await sb.auth.signInWithPassword({ email, password });
    if (res.error) return fail(res.error);
    if (!res.data.session) return fail({ message: 'confirm email is on' });
    await afterLogin(res.data.user);
  }
  async function changePassword(pw) {
    st.busy = true; st.error = ''; st.pwMsg = ''; rerender();
    const { error } = await sb.auth.updateUser({ password: pw });
    st.busy = false;
    if (error) return fail(error);
    st.pwMsg = 'ok'; rerender();
  }
  // server functions and one-off calls used by the fitness tab
  async function invoke(name, body) {
    try {
      const { data, error } = await sb.functions.invoke(name, { body });
      if (error) {
        let detail = null; try { detail = await error.context.json(); } catch (e) { /* no body */ }
        return { error: (detail && detail.error) || error.message || 'failed' };
      }
      return data || {};
    } catch (e) { return { error: 'offline' }; }
  }
  async function rpc(name) { const { data, error } = await sb.rpc(name); return error ? { error: error.message } : { data }; }
  function setMode(m) { st.mode = m; st.error = ''; rerender(); }
  function backToEmail() { st.stage = 'email'; st.error = ''; rerender(); }

  async function afterLogin(user) {
    st.user = user; st.busy = false;
    const { data, error } = await sb.from('members').select('household_id, display_name, households(name, join_code)').eq('user_id', user.id).maybeSingle();
    if (error) { st.stage = 'email'; return fail(error); }
    if (!data) { st.stage = 'household'; rerender(); return; }
    st.household = { id: data.household_id, name: data.households.name, code: data.households.join_code };
    st.stage = 'ready';
    await flush(); await pull(); subscribe(); rerender();
  }

  async function createHousehold(name, display) {
    st.busy = true; st.error = ''; rerender();
    const { error } = await sb.rpc('create_household', { p_name: name, p_display: display });
    if (error) return fail(error);
    clearLocal(); await afterLogin(st.user);
  }
  async function joinHousehold(code, display) {
    st.busy = true; st.error = ''; rerender();
    const { error } = await sb.rpc('join_household', { p_code: code, p_display: display });
    if (error) return fail(error);
    clearLocal(); await afterLogin(st.user);
  }
  function clearLocal() { S.plans = {}; S.checked = {}; S.saved = {}; S.intake = []; S.goals = {}; S.health = {}; S.foods = []; S.workouts = []; save('workouts', []); S.weights = {}; save('weights', {}); save('foods', []); setOutbox([]); persist(); save('intake', []); save('goals', {}); save('health', {}); }

  async function signOut() {
    if (channel) { sb.removeChannel(channel); channel = null; }
    await sb.auth.signOut();
    Object.assign(st, { stage: 'email', mode: 'in', user: null, household: null, members: [], error: '' });
    clearLocal(); rerender();
  }

  // pull the shared week plus my private favorites; skipped while my own changes are still waiting to upload
  async function pull() {
    if (!enabled || st.stage !== 'ready' || outbox().length) return;
    const h = st.household.id, wk = typeof viewWeekKey === 'function' ? viewWeekKey() : weekStart(), weeks = [...new Set([weekStart(), wk])];
    const since = new Date(); since.setDate(since.getDate() - 35);
    const since2 = new Date(); since2.setDate(since2.getDate() - 120);
    const [plan, checks, favs, mem, health, foods, intake, wins, upds, wos] = await Promise.all([
      sb.from('plan_entries').select('id, week_start, day, recipe_id, ver, servings, kind, note, portion, meal').eq('household_id', h).in('week_start', weeks).order('updated_at'),
      sb.from('shopping_checks').select('item_key').eq('household_id', h).eq('week_start', wk),
      sb.from('favorites').select('user_id, recipe_id, rating'),
      sb.from('members').select('user_id, display_name, kcal_goal, protein_goal, plan').eq('household_id', h),
      sb.from('health_daily').select('day, source, steps, active_kcal, resting_hr, weight_kg, exercise_min, sleep_min, sleep_score, readiness, hrv_ms, body_fat_pct').eq('user_id', st.user.id).gte('day', ymd(since)),
      sb.from('saved_foods').select('id, name, kcal, protein_g, carbs_g, fat_g, uses, last_used').eq('household_id', h),
      sb.from('intake_logs').select('id, user_id, eaten_on, meal, recipe_id, ver, portion, label, kcal, protein_g, carbs_g, fat_g').gte('eaten_on', ymd(since)).order('created_at'),
      sb.from('weigh_ins').select('day, weight_kg, body_fat_pct').eq('user_id', st.user.id).gte('day', ymd(since2)),
      sb.from('recipe_updates').select('id, recipe_id, body, created_by, status, created_at').eq('household_id', h).order('created_at'),
      sb.from('workouts').select('id, user_id, day, kind, minutes, kcal').gte('day', ymd(since)).order('created_at'),
    ]);
    const err = plan.error || checks.error || favs.error || mem.error || intake.error || health.error || foods.error || wins.error || upds.error || wos.error;
    if (err) { st.status = 'offline'; rerender(); return; }
    for (const w of weeks) S.plans[w] = plan.data.filter(r => r.week_start === w && (r.kind === 'out' || RECIPES.some(x => x.id === r.recipe_id))).map(r => ({ uid: r.id, id: r.recipe_id, ver: r.ver, servings: r.servings, day: r.day, kind: r.kind || 'recipe', note: r.note || '', portion: +r.portion || 1, meal: r.meal || 'dinner' }));
    S.checked = Object.fromEntries(checks.data.map(r => [r.item_key, true]));
    st.members = mem.data; st.status = 'idle';
    const me = st.user.id, nameOf = id => (mem.data.find(m => m.user_id === id) || {}).display_name || '';
    S.saved = Object.fromEntries(favs.data.filter(r => r.user_id === me).map(r => [r.recipe_id, r.rating || true]));
    S.goals = Object.fromEntries(mem.data.map(m => [m.user_id, { kcal: m.kcal_goal, protein: m.protein_goal, plan: m.plan || null }]));
    S.intake = intake.data.map(r => ({ uid: r.id, user: r.user_id, date: r.eaten_on, meal: r.meal, recipe_id: r.recipe_id, ver: r.ver, portion: +r.portion, label: r.label || '', kcal: r.kcal || 0, P: r.protein_g || 0, C: r.carbs_g || 0, F: r.fat_g || 0 }));
    S.foods = foods.data.map(r => ({ id: r.id, name: r.name, kcal: r.kcal, P: r.protein_g, C: r.carbs_g, F: r.fat_g, uses: r.uses, last_used: r.last_used }));
    save('foods', S.foods);
    S.updates = upds.data.map(r => ({ id: r.id, recipe: r.recipe_id, body: r.body, by: r.created_by, status: r.status, at: r.created_at })); save('updates', S.updates);
    S.weights = {}; wins.data.forEach(r => { S.weights[r.day] = { kg: +r.weight_kg, bf: r.body_fat_pct != null ? +r.body_fat_pct : null }; }); save('weights', S.weights);
    S.workouts = wos.data.map(r => ({ uid: r.id, user: r.user_id, date: r.day, kind: r.kind, min: r.minutes, kcal: r.kcal || 0 })); save('workouts', S.workouts);
    S.health = {};
    health.data.forEach(r => { (S.health[r.day] = S.health[r.day] || {})[r.source] = r; });
    save('intake', S.intake); save('goals', S.goals); save('health', S.health);
    S.partnerSaved = {};
    favs.data.filter(r => r.user_id !== me).forEach(r => { (S.partnerSaved[r.recipe_id] = S.partnerSaved[r.recipe_id] || []).push({ name: nameOf(r.user_id), rating: r.rating }); });
    persist(); rerender();
  }
  function schedulePull() { clearTimeout(pullTimer); pullTimer = setTimeout(pull, 250); }
  const wake = () => { if (!enabled || !st.household || document.visibilityState !== 'visible' || st.stage !== 'ready') return; if (!channel) subscribe(); schedulePull(); };
  document.addEventListener('visibilitychange', wake); window.addEventListener('focus', wake); window.addEventListener('pageshow', wake); window.addEventListener('online', wake);
  setInterval(() => { if (enabled && st.household && document.visibilityState === 'visible' && st.stage === 'ready') schedulePull(); }, 20000);
  function subscribe() {
    if (channel) return;
    const f = `household_id=eq.${st.household.id}`;
    channel = sb.channel('hh-' + st.household.id)
      .on('postgres_changes', { event: '*', schema: 'public', table: 'plan_entries', filter: f }, schedulePull)
      .on('postgres_changes', { event: '*', schema: 'public', table: 'shopping_checks', filter: f }, schedulePull)
      .on('postgres_changes', { event: '*', schema: 'public', table: 'intake_logs' }, schedulePull)
      .on('postgres_changes', { event: '*', schema: 'public', table: 'health_daily' }, schedulePull)
      .on('postgres_changes', { event: '*', schema: 'public', table: 'favorites' }, schedulePull)
      .on('postgres_changes', { event: '*', schema: 'public', table: 'saved_foods', filter: f }, schedulePull)
      .on('postgres_changes', { event: '*', schema: 'public', table: 'recipe_updates', filter: f }, schedulePull)
      .on('postgres_changes', { event: '*', schema: 'public', table: 'workouts' }, schedulePull)
      .subscribe(status => { if (status === 'CHANNEL_ERROR' || status === 'TIMED_OUT' || status === 'CLOSED') { const c = channel; channel = null; try { sb.removeChannel(c); } catch (e) { /* gone */ } setTimeout(() => { if (st.stage === 'ready') subscribe(); }, 2000); } });
  }

  // every change goes into the outbox first, then uploads; replaying an op is safe
  function op(type, payload) {
    if (!enabled || st.stage !== 'ready') return;
    setOutbox([...outbox(), { type, payload, week: typeof viewWeekKey === 'function' ? viewWeekKey() : weekStart() }]);
    flush();
  }
  async function run({ type, payload: p, week }) {
    const h = st.household.id, me = st.user.id;
    if (type === 'plan_upsert') return sb.from('plan_entries').upsert({ id: p.uid, household_id: h, week_start: week, day: p.day, recipe_id: p.id, ver: p.ver || 'orig', servings: p.servings || 2, kind: p.kind || 'recipe', note: p.note || null, portion: +p.portion || 1, meal: p.meal || 'dinner', updated_at: new Date().toISOString() });
    if (type === 'plan_delete') return sb.from('plan_entries').delete().eq('id', p);
    if (type === 'check_add') return sb.from('shopping_checks').upsert({ household_id: h, week_start: week, item_key: p });
    if (type === 'check_del') return sb.from('shopping_checks').delete().match({ household_id: h, week_start: week, item_key: p });
    if (type === 'intake_upsert') return sb.from('intake_logs').upsert({ id: p.uid, user_id: p.user || me, created_by: me, eaten_on: p.date, meal: p.meal, recipe_id: p.recipe_id, ver: p.ver, portion: p.portion, label: p.label || null, kcal: p.kcal, protein_g: p.P, carbs_g: p.C, fat_g: p.F, updated_at: new Date().toISOString() });
    if (type === 'intake_delete') return sb.from('intake_logs').delete().eq('id', p);
    if (type === 'plan_save') return sb.from('members').update({ plan: p, kcal_goal: p.weekday.kcal || null, protein_goal: p.weekday.P || null }).eq('user_id', me);
    if (type === 'goals_save') return sb.from('members').update({ kcal_goal: p.kcal, protein_goal: p.protein }).eq('user_id', me);
    if (type === 'food_upsert') return sb.from('saved_foods').upsert({ id: p.id, household_id: h, name: p.name, kcal: p.kcal, protein_g: p.P, carbs_g: p.C, fat_g: p.F, uses: p.uses, last_used: p.last_used });
    if (type === 'food_delete') return sb.from('saved_foods').delete().eq('id', p);
    if (type === 'fav_add') return sb.from('favorites').upsert(typeof p === 'string' ? { user_id: me, recipe_id: p } : { user_id: me, recipe_id: p.id, rating: p.rating });
    if (type === 'weigh_upsert') return sb.from('weigh_ins').upsert({ user_id: me, day: p.day, weight_kg: p.kg, body_fat_pct: p.bf, updated_at: new Date().toISOString() });
    if (type === 'workout_upsert') return sb.from('workouts').upsert({ id: p.uid, user_id: me, day: p.date, kind: p.kind, minutes: p.min, kcal: p.kcal });
    if (type === 'workout_delete') return sb.from('workouts').delete().eq('id', p);
    if (type === 'weigh_delete') return sb.from('weigh_ins').delete().match({ user_id: me, day: p });
    if (type === 'upd_add') return sb.from('recipe_updates').upsert({ id: p.id, household_id: h, recipe_id: p.recipe, body: p.body });
    if (type === 'upd_del') return sb.from('recipe_updates').delete().eq('id', p);
    if (type === 'fav_del') return sb.from('favorites').delete().match({ user_id: me, recipe_id: p });
    return { error: null };
  }
  async function flush() {
    if (!enabled || st.stage !== 'ready' || flushing) return;
    flushing = true;
    if (outbox().length) { st.status = 'syncing'; rerender(); }
    // always read the queue fresh: changes made while uploading join the end and are not lost
    while (outbox().length) {
      const head = outbox()[0];
      let res;
      try { res = await run(head); } catch (e) { res = { error: e }; }
      const code = res.error && String(res.error.code || '');
      if (res.error && !/^(23|42|PGRST)/.test(code)) { st.status = 'offline'; break; }   // network trouble: keep and retry later
      // done, or a permanent error (duplicate, rule check) that would block every later change: remove it
      const rest = outbox(); if (rest.length && JSON.stringify(rest[0]) === JSON.stringify(head)) setOutbox(rest.slice(1));
    }
    const box = outbox();
    if (!box.length) st.status = 'idle';
    flushing = false; rerender();
  }

  return { enabled, st, init, signIn, setMode, changePassword, invoke, rpc, refresh: () => pull(), url: CFG.url, backToEmail, createHousehold, joinHousehold, signOut, op, newId, pending: () => outbox().length };
})();
