// food-photo: a signed-in user sends one food photo; returns an editable estimate of kcal, protein, carbs and fat.
// Needs the secret ANTHROPIC_API_KEY (set by the owner in Supabase → Edge Functions → Secrets).
import { createClient } from 'npm:@supabase/supabase-js@2';

const CORS = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Headers': 'authorization, x-client-info, apikey, content-type',
  'Access-Control-Allow-Methods': 'POST, OPTIONS',
};
const json = (b: unknown, status = 200) => new Response(JSON.stringify(b), { status, headers: { ...CORS, 'Content-Type': 'application/json' } });
const DAILY_CAP = 25;
const MODEL = Deno.env.get('FOOD_PHOTO_MODEL') || 'claude-sonnet-5-5';

const PROMPT = (lang: string) => `You estimate the nutrition of a meal from one photo, for a personal food log.
List each food you can see with an estimated weight in grams, then the totals for the whole plate as photographed.
Use typical home or restaurant portions when the size is unclear. Be honest about uncertainty.
Write the dish name, item names and the note in ${lang === 'en' ? 'English' : 'Simplified Chinese'}.
Reply with JSON only, no other text, in exactly this shape:
{"dish": string, "items": [{"name": string, "grams": number, "kcal": number, "protein_g": number, "carbs_g": number, "fat_g": number}],
 "total": {"kcal": number, "protein_g": number, "carbs_g": number, "fat_g": number}, "confidence": "low" | "medium" | "high", "note": string}
If the photo does not show food, reply {"error": "not_food"}.`;

Deno.serve(async (req) => {
  if (req.method === 'OPTIONS') return new Response('ok', { headers: CORS });
  if (req.method !== 'POST') return json({ error: 'method' }, 405);

  // who is calling: must be a signed-in Home Food user
  const auth = req.headers.get('Authorization') || '';
  const pub = JSON.parse(Deno.env.get('SUPABASE_PUBLISHABLE_KEYS') || '{}').default || Deno.env.get('SUPABASE_ANON_KEY')!;
  const userClient = createClient(Deno.env.get('SUPABASE_URL')!, pub, { global: { headers: { Authorization: auth } } });
  const { data: u, error: ue } = await userClient.auth.getUser();
  if (ue || !u?.user) return json({ error: 'not_signed_in' }, 401);

  const key = Deno.env.get('ANTHROPIC_API_KEY');
  if (!key) return json({ error: 'not_configured' }, 503);

  const secret = JSON.parse(Deno.env.get('SUPABASE_SECRET_KEYS') || '{}').default || Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!;
  const admin = createClient(Deno.env.get('SUPABASE_URL')!, secret);
  const since = new Date(Date.now() - 24 * 3600 * 1000).toISOString();
  const { count } = await admin.from('photo_estimates').select('id', { count: 'exact', head: true }).eq('user_id', u.user.id).gte('created_at', since);
  if ((count || 0) >= DAILY_CAP) return json({ error: 'daily_cap' }, 429);

  let body: { image?: string; lang?: string };
  try { body = await req.json(); } catch { return json({ error: 'bad_request' }, 400); }
  const image = (body.image || '').replace(/^data:image\/\w+;base64,/, '');
  if (!image || image.length > 3_000_000) return json({ error: 'bad_image' }, 400);

  await admin.from('photo_estimates').insert({ user_id: u.user.id });
  const r = await fetch('https://api.anthropic.com/v1/messages', {
    method: 'POST',
    headers: { 'x-api-key': key, 'anthropic-version': '2023-06-01', 'content-type': 'application/json' },
    body: JSON.stringify({
      model: MODEL, max_tokens: 900,
      messages: [{ role: 'user', content: [
        { type: 'image', source: { type: 'base64', media_type: 'image/jpeg', data: image } },
        { type: 'text', text: PROMPT(body.lang === 'en' ? 'en' : 'zh') },
      ] }],
    }),
  });
  if (!r.ok) return json({ error: 'ai_failed', status: r.status, detail: (await r.text()).slice(0, 300) }, 502);
  const out = await r.json();
  const text = (out.content || []).map((c: { text?: string }) => c.text || '').join('');
  const m = text.match(/\{[\s\S]*\}/);
  try { return json(JSON.parse(m ? m[0] : text)); } catch { return json({ error: 'unreadable', raw: text.slice(0, 300) }, 502); }
});
