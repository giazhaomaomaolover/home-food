// place-search: restaurant suggestions for "Eating out", from Google Places Autocomplete (New).
//   {q: "hidden thai", lat?, lng?, session?} -> {items: [{id, name, addr}]}
// Only the Autocomplete request is used (no Place Details), so each keystroke batch is one "Autocomplete Requests" event.
// The key lives in the Supabase secret GOOGLE_PLACES_KEY; it never reaches the app.
const CORS = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': 'authorization, x-client-info, apikey, content-type', 'Access-Control-Allow-Methods': 'POST, OPTIONS' };
const json = (b: unknown, status = 200) => new Response(JSON.stringify(b), { status, headers: { ...CORS, 'Content-Type': 'application/json' } });

Deno.serve(async (req) => {
  if (req.method === 'OPTIONS') return new Response('ok', { headers: CORS });
  const key = Deno.env.get('GOOGLE_PLACES_KEY');
  if (!key) return json({ items: [], error: 'not_configured' });
  let b: Record<string, unknown> = {};
  try { b = await req.json(); } catch { /* empty */ }
  const q = String(b.q || '').trim().slice(0, 120);
  if (q.length < 2) return json({ items: [] });
  const body: Record<string, unknown> = { input: q, languageCode: String(b.lang || 'en') === 'zh' ? 'zh-CN' : 'en', regionCode: 'us' };
  if (typeof b.session === 'string' && b.session) body.sessionToken = b.session;
  const lat = Number(b.lat), lng = Number(b.lng);
  if (isFinite(lat) && isFinite(lng) && (lat || lng)) body.locationBias = { circle: { center: { latitude: lat, longitude: lng }, radius: 30000 } };
  const r = await fetch('https://places.googleapis.com/v1/places:autocomplete', {
    method: 'POST', headers: { 'Content-Type': 'application/json', 'X-Goog-Api-Key': key }, body: JSON.stringify(body),
  });
  const d = await r.json().catch(() => ({}));
  if (!r.ok) return json({ items: [], error: (d as any)?.error?.status || 'google_error' }, 200);
  const items = ((d as any).suggestions || []).map((s: any) => s.placePrediction).filter(Boolean).slice(0, 6).map((p: any) => ({
    id: p.placeId, name: p.structuredFormat?.mainText?.text || p.text?.text || '', addr: p.structuredFormat?.secondaryText?.text || '',
  }));
  return json({ items });
});
