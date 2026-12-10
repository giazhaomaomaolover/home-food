// oura-start: a signed-in user asks to link Oura; returns the Oura sign-in address.
import { createClient } from 'npm:@supabase/supabase-js@2';
const CORS = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': 'authorization, x-client-info, apikey, content-type', 'Access-Control-Allow-Methods': 'POST, OPTIONS' };
const json = (b: unknown, status = 200) => new Response(JSON.stringify(b), { status, headers: { ...CORS, 'Content-Type': 'application/json' } });
const REDIRECT = `${Deno.env.get('SUPABASE_URL')}/functions/v1/oura-callback`;

Deno.serve(async (req) => {
  if (req.method === 'OPTIONS') return new Response('ok', { headers: CORS });
  const pub = JSON.parse(Deno.env.get('SUPABASE_PUBLISHABLE_KEYS') || '{}').default || Deno.env.get('SUPABASE_ANON_KEY')!;
  const uc = createClient(Deno.env.get('SUPABASE_URL')!, pub, { global: { headers: { Authorization: req.headers.get('Authorization') || '' } } });
  const { data: u } = await uc.auth.getUser();
  if (!u?.user) return json({ error: 'not_signed_in' }, 401);
  const clientId = Deno.env.get('OURA_CLIENT_ID');
  if (!clientId || !Deno.env.get('OURA_CLIENT_SECRET')) return json({ error: 'not_configured' }, 503);

  const secret = JSON.parse(Deno.env.get('SUPABASE_SECRET_KEYS') || '{}').default || Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!;
  const admin = createClient(Deno.env.get('SUPABASE_URL')!, secret);
  const state = Array.from(crypto.getRandomValues(new Uint8Array(24))).map((b) => b.toString(16).padStart(2, '0')).join('');
  await admin.from('oura_states').delete().lt('created_at', new Date(Date.now() - 3600_000).toISOString());
  const { error } = await admin.from('oura_states').insert({ state, user_id: u.user.id });
  if (error) return json({ error: error.message }, 500);
  const url = new URL('https://cloud.ouraring.com/oauth/authorize');
  url.searchParams.set('response_type', 'code');
  url.searchParams.set('client_id', clientId);
  url.searchParams.set('redirect_uri', REDIRECT);
  url.searchParams.set('scope', 'personal daily heartrate');
  url.searchParams.set('state', state);
  return json({ url: url.toString() });
});
