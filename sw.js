// Offline support: the app page is network-first (always fresh when online), photos are cache-first.
const CACHE = 'hf-10a692b1bf';
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(caches.open(CACHE).then(c => c.addAll(['index.html']))); });
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.hostname.endsWith('supabase.co') || u.pathname.endsWith('.mp4')) return;
  if (u.pathname.includes('/covers/') || u.hostname === 'cdn.jsdelivr.net' || u.hostname.includes('fonts.g')) {
    e.respondWith(caches.match(e.request).then(r => r || fetch(e.request).then(res => { const c = res.clone(); caches.open(CACHE).then(x => x.put(e.request, c)); return res; })));
    return;
  }
  // GitHub's CDN has served empty 200s for "./"; never show or cache an empty page.
  const good = res => res && res.ok && res.headers.get('content-length') !== '0';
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
