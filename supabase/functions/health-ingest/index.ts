// health-ingest: the daily iOS Shortcut posts the day's Apple Health numbers here with the person's upload code.
import { createClient } from 'npm:@supabase/supabase-js@2';

const json = (b: unknown, status = 200) => new Response(JSON.stringify(b), { status, headers: { 'Content-Type': 'application/json' } });
// Shortcuts may send "8,123", "8 123" or "62.5 kg": keep the first number
const num = (v: unknown) => {
  if (v === null || v === undefined || v === '') return null;
  const m = String(v).replace(/[,\s](?=\d{3}\b)/g, '').match(/-?\d+(\.\d+)?/);
  return m ? Number(m[0]) : null;
};
const int = (v: unknown) => { const n = num(v); return n === null ? null : Math.round(n); };

Deno.serve(async (req) => {
  // values can come as JSON (POST) or in the address itself (?steps=..&t=..), which is easier to build in Shortcuts
  if (req.method !== 'POST' && req.method !== 'GET') return json({ ok: false, error: 'use GET or POST' }, 405);
  let body: Record<string, unknown> = {};
  if (req.method === 'POST') { try { body = await req.json(); } catch { body = {}; } }
  for (const [k, v] of new URL(req.url).searchParams) if (body[k] === undefined) body[k] = v;
  const token = (req.headers.get('x-hf-token') || String(body.token || body.t || '')).trim();
  if (!token.startsWith('hf_')) return json({ ok: false, error: 'missing upload code' }, 401);

  const hash = Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(token))))
    .map((b) => b.toString(16).padStart(2, '0')).join('');
  const secret = JSON.parse(Deno.env.get('SUPABASE_SECRET_KEYS') || '{}').default || Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!;
  const admin = createClient(Deno.env.get('SUPABASE_URL')!, secret);
  const { data: t } = await admin.from('ingest_tokens').select('user_id').eq('token_hash', hash).maybeSingle();
  if (!t) return json({ ok: false, error: 'upload code not recognized' }, 401);

  // the day: given as YYYY-MM-DD, or today in Los Angeles
  const day = /^\d{4}-\d{2}-\d{2}$/.test(String(body.date || '')) ? String(body.date)
    : new Intl.DateTimeFormat('en-CA', { timeZone: String(body.tz || 'America/Los_Angeles') }).format(new Date());
  let weight = num(body.weight_kg);
  if (weight === null && num(body.weight_lb) !== null) weight = Math.round(num(body.weight_lb)! * 0.45359237 * 10) / 10;
  if (weight !== null && (weight < 25 || weight > 250)) weight = null;        // not a real body weight: ignore it
  // body composition from a smart scale (e.g. VeSync → Apple Health)
  let fat = num(body.body_fat);
  if (fat !== null && fat <= 1) fat = Math.round(fat * 1000) / 10;            // Shortcuts may send 0.26 for 26 %
  if (fat !== null && (fat < 2 || fat > 75)) fat = null;
  let lean = num(body.lean_kg);
  if (lean === null && num(body.lean_lb) !== null) lean = Math.round(num(body.lean_lb)! * 0.45359237 * 10) / 10;
  if (lean !== null && (lean < 10 || lean > 200)) lean = null;
  let bmi = num(body.bmi); if (bmi !== null && (bmi < 8 || bmi > 80)) bmi = null;
  const row = {
    user_id: t.user_id, day, source: 'apple',
    steps: int(body.steps), active_kcal: int(body.active_kcal), resting_hr: int(body.resting_hr),
    exercise_min: int(body.exercise_min), sleep_min: int(body.sleep_min), weight_kg: weight, body_fat_pct: fat, lean_kg: lean, bmi,
    raw: body, updated_at: new Date().toISOString(),
  };
  delete (row.raw as Record<string, unknown>).token; delete (row.raw as Record<string, unknown>).t;
  const { error } = await admin.from('health_daily').upsert(row);
  if (error) return json({ ok: false, error: error.message }, 500);
  return json({ ok: true, day, saved: Object.fromEntries(Object.entries(row).filter(([k, v]) => v !== null && !['raw', 'user_id', 'updated_at'].includes(k))) });
});
