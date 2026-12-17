// Offline support: the app page is network-first (always fresh when online), photos are cache-first.
const CACHE = 'hf-d4249b4997', PICS = 'hf-pics-1';
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(caches.open(CACHE).then(c => c.addAll(['index.html']))); });
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE && k !== PICS).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.hostname.endsWith('supabase.co') || u.pathname.endsWith('.mp4')) return;
  // GitHub's CDN has served empty 200s for "./"; never show or cache an empty page (or an empty picture).
  const good = res => res && res.ok && res.headers.get('content-length') !== '0';
  // pictures: cache-first in their own cache, kept across app updates (their URLs carry a content hash, so a changed
  // picture is a new URL). Only good responses are stored: one bad response used to stick until the next update.
  if (u.pathname.includes('/covers/') || u.pathname.includes('/steps/')) {
    e.respondWith(caches.open(PICS).then(pc => pc.match(e.request).then(r => r || fetch(e.request).then(res => {
      if (good(res) && (res.headers.get('content-type') || '').startsWith('image/')) pc.put(e.request, res.clone());
      return res; }).catch(() => pc.match(e.request, { ignoreSearch: true }).then(r => r || Response.error())))));
    return;
  }
  if (u.hostname === 'cdn.jsdelivr.net' || u.hostname.includes('fonts.g')) {
    e.respondWith(caches.match(e.request).then(r => r || fetch(e.request).then(res => { if (good(res)) { const c = res.clone(); caches.open(CACHE).then(x => x.put(e.request, c)); } return res; })));
    return;
  }
  if (e.request.mode === 'navigate') {
    e.respondWith((async () => {
      for (const url of [e.request.url, new URL('index.html', self.registration.scope).href]) {
        try { const res = await fetch(url, { cache: 'no-store' }); const txt = await res.clone().text();
          if (res.ok && txt.length > 2000) { caches.open(CACHE).then(x => x.put('index.html', res.clone())); return res; } } catch (err) {}
      }
      return (await caches.match('index.html')) || fetch(new URL('index.html', self.registration.scope).href);
    })());
    return;
  }
  e.respondWith(fetch(e.request).then(res => { if (good(res)) { const c = res.clone(); caches.open(CACHE).then(x => x.put(e.request, c)); return res; } return caches.match(e.request).then(r => r || res); }).catch(() => caches.match(e.request).then(r => r || caches.match('index.html'))));
});
