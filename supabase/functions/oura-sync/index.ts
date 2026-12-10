// oura-sync: copies Oura readiness, sleep score, HRV, lowest heart rate and sleep time into health_daily (source 'oura').
// Called three ways: by the app for the signed-in person, by the daily schedule for everyone, and right after linking.
import { createClient, SupabaseClient } from 'npm:@supabase/supabase-js@2';
const CORS = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': 'authorization, x-client-info, apikey, content-type', 'Access-Control-Allow-Methods': 'POST, OPTIONS' };
const json = (b: unknown, status = 200) => new Response(JSON.stringify(b), { status, headers: { ...CORS, 'Content-Type': 'application/json' } });
const ymd = (d: Date) => new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Los_Angeles' }).format(d);

async function freshToken(admin: SupabaseClient, row: any) {
  if (new Date(row.expires_at).getTime() - Date.now() > 5 * 60_000) return row.access_token;
  const r = await fetch('https://api.ouraring.com/oauth/token', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({ grant_type: 'refresh_token', refresh_token: row.refresh_token, client_id: Deno.env.get('OURA_CLIENT_ID')!, client_secret: Deno.env.get('OURA_CLIENT_SECRET')! }) });
  if (!r.ok) throw new Error(`refresh failed ${r.status}`);
  const t = await r.json();
  await admin.from('oura_tokens').update({ access_token: t.access_token, refresh_token: t.refresh_token || row.refresh_token,
    expires_at: new Date(Date.now() + (t.expires_in || 86400) * 1000).toISOString() }).eq('user_id', row.user_id);
  return t.access_token;
}

async function syncUser(admin: SupabaseClient, row: any, days: number) {
  const token = await freshToken(admin, row);
  const start = ymd(new Date(Date.now() - days * 86400_000)), end = ymd(new Date(Date.now() + 86400_000));
  const get = async (path: string) => {
    const r = await fetch(`https://api.ouraring.com/v2/usercollection/${path}?start_date=${start}&end_date=${end}`, { headers: { Authorization: `Bearer ${token}` } });
    if (!r.ok) throw new Error(`${path} ${r.status}`);
    return (await r.json()).data || [];
  };
  const [readiness, dailySleep, sleep] = await Promise.all([get('daily_readiness'), get('daily_sleep'), get('sleep')]);
  const byDay: Record<string, any> = {};
  const at = (d: string) => (byDay[d] = byDay[d] || { user_id: row.user_id, day: d, source: 'oura', raw: {} });
  for (const x of readiness) { at(x.day).readiness = x.score ?? null; }
  for (const x of dailySleep) { at(x.day).sleep_score = x.score ?? null; }
  // the main sleep of each night: longest period, preferring Oura's "long_sleep"
  const main: Record<string, any> = {};
  for (const s of sleep) {
    const cur = main[s.day];
    const better = !cur || (s.type === 'long_sleep' && cur.type !== 'long_sleep') || (s.type === cur.type && (s.total_sleep_duration || 0) > (cur.total_sleep_duration || 0));
    if (better) main[s.day] = s;
  }
  for (const [d, s] of Object.entries(main)) {
    const r = at(d);
    r.hrv_ms = s.average_hrv != null ? Math.round(s.average_hrv) : null;
    r.resting_hr = s.lowest_heart_rate ?? null;
    r.sleep_min = s.total_sleep_duration != null ? Math.round(s.total_sleep_duration / 60) : null;
  }
  const rows = Object.values(byDay).map((r) => ({ ...r, updated_at: new Date().toISOString() }));
  if (rows.length) { const { error } = await admin.from('health_daily').upsert(rows); if (error) throw new Error(error.message); }
  await admin.from('oura_tokens').update({ last_sync: new Date().toISOString(), last_error: null }).eq('user_id', row.user_id);
  return rows.length;
}

Deno.serve(async (req) => {
  if (req.method === 'OPTIONS') return new Response('ok', { headers: CORS });
  const secret = JSON.parse(Deno.env.get('SUPABASE_SECRET_KEYS') || '{}').default || Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!;
  const admin = createClient(Deno.env.get('SUPABASE_URL')!, secret);
  if (!Deno.env.get('OURA_CLIENT_ID') || !Deno.env.get('OURA_CLIENT_SECRET')) return json({ error: 'not_configured' }, 503);
  let body: any = {}; try { body = await req.json(); } catch { body = {}; }

  let users: string[] | null = null, days = Math.min(Math.max(Number(body.days) || 7, 1), 60);
  if (req.headers.get('x-internal-key') === secret && body.user_id) users = [body.user_id];
  else if (req.headers.get('x-cron-secret')) {
    const { data: ok } = await admin.rpc('check_cron_secret', { s: req.headers.get('x-cron-secret') });
    if (!ok) return json({ error: 'forbidden' }, 403);
    users = null; // everyone linked
  } else {
    const pub = JSON.parse(Deno.env.get('SUPABASE_PUBLISHABLE_KEYS') || '{}').default || Deno.env.get('SUPABASE_ANON_KEY')!;
    const uc = createClient(Deno.env.get('SUPABASE_URL')!, pub, { global: { headers: { Authorization: req.headers.get('Authorization') || '' } } });
    const { data: u } = await uc.auth.getUser();
    if (!u?.user) return json({ error: 'not_signed_in' }, 401);
    users = [u.user.id];
  }
  let q = admin.from('oura_tokens').select('*');
  if (users) q = q.in('user_id', users);
  const { data: rows } = await q;
  if (!rows || !rows.length) return json({ error: 'not_connected' }, 404);
  const out: Record<string, unknown> = {};
  for (const row of rows) {
    try { out[row.user_id] = await syncUser(admin, row, days); }
    catch (e) { out[row.user_id] = String(e); await admin.from('oura_tokens').update({ last_error: String(e).slice(0, 200) }).eq('user_id', row.user_id); }
  }
  return json({ ok: true, days, result: users && users.length === 1 ? out[users[0]] : out });
});
