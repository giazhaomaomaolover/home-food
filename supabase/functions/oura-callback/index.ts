// oura-callback: Oura sends the person back here after they approve; we keep the tokens and pull recent days.
import { createClient } from 'npm:@supabase/supabase-js@2';
const APP = 'https://giazhaomaomaolover.github.io/home-food/';
const REDIRECT = `${Deno.env.get('SUPABASE_URL')}/functions/v1/oura-callback`;
const back = (status: string) => new Response(null, { status: 302, headers: { Location: `${APP}?oura=${status}` } });

Deno.serve(async (req) => {
  const q = new URL(req.url).searchParams;
  const code = q.get('code'), state = q.get('state');
  if (q.get('error') || !code || !state) return back('cancelled');
  const secret = JSON.parse(Deno.env.get('SUPABASE_SECRET_KEYS') || '{}').default || Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!;
  const admin = createClient(Deno.env.get('SUPABASE_URL')!, secret);
  const { data: st } = await admin.from('oura_states').select('user_id, created_at').eq('state', state).maybeSingle();
  await admin.from('oura_states').delete().eq('state', state);
  if (!st || Date.now() - new Date(st.created_at).getTime() > 30 * 60_000) return back('expired');

  const r = await fetch('https://api.ouraring.com/oauth/token', {
    method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({ grant_type: 'authorization_code', code, redirect_uri: REDIRECT,
      client_id: Deno.env.get('OURA_CLIENT_ID')!, client_secret: Deno.env.get('OURA_CLIENT_SECRET')! }),
  });
  if (!r.ok) { console.error('oura token', r.status, await r.text()); return back('failed'); }
  const tok = await r.json();
  const { error } = await admin.from('oura_tokens').upsert({ user_id: st.user_id, access_token: tok.access_token, refresh_token: tok.refresh_token,
    expires_at: new Date(Date.now() + (tok.expires_in || 86400) * 1000).toISOString(), connected_at: new Date().toISOString(), last_error: null });
  if (error) { console.error(error); return back('failed'); }
  // first pull: the last 30 days
  await fetch(`${Deno.env.get('SUPABASE_URL')}/functions/v1/oura-sync`, { method: 'POST',
    headers: { 'Content-Type': 'application/json', 'x-internal-key': secret }, body: JSON.stringify({ user_id: st.user_id, days: 30 }) }).catch(() => null);
  return back('connected');
});
