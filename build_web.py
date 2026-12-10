"""Build the GitHub Pages site in web/: the same app plus Supabase sync, install-to-home-screen files and a keep-alive job."""
import json, os, shutil, subprocess
from PIL import Image, ImageDraw, ImageFont
subprocess.run(['python3', 'build2.py'], check=True)
cfg = json.load(open('supabase/config.json'))
OUT = 'web'
if os.path.exists(OUT):
    for n in os.listdir(OUT):
        if n != '.git': shutil.rmtree(os.path.join(OUT, n)) if os.path.isdir(os.path.join(OUT, n)) else os.remove(os.path.join(OUT, n))
os.makedirs(OUT, exist_ok=True)
head = f'''<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="HomeState">
<meta name="theme-color" content="#F4F4F2">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<script>window.HF_CONFIG = {json.dumps(cfg)};</script>
<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/dist/umd/supabase.min.js"></script>
<script>if ('serviceWorker' in navigator) addEventListener('load', () => navigator.serviceWorker.register('sw.js').catch(() => {{}}));</script>'''
html = open('index.html').read().replace('<!--__HEAD__-->', head)
open(f'{OUT}/index.html', 'w').write(html)
shutil.copytree('covers', f'{OUT}/covers')
os.makedirs(f'{OUT}/brand', exist_ok=True)
for n in ['hop.mp4', 'hop-poster.jpg']: shutil.copy(f'brand/{n}', f'{OUT}/brand/{n}')
os.makedirs(f'{OUT}/icons', exist_ok=True)
src = Image.open('brand/icon-1024.png').convert('RGB'); msk = Image.open('brand/maskable-1024.png').convert('RGB')
for name, size, im0 in [('icon-192.png', 192, src), ('icon-512.png', 512, src), ('apple-touch-icon.png', 180, src), ('maskable-512.png', 512, msk)]:
    im0.resize((size, size), Image.LANCZOS).save(f'{OUT}/icons/{name}')
json.dump({'name': 'HomeState', 'short_name': 'HomeState', 'start_url': './', 'scope': './', 'display': 'standalone',
           'background_color': '#F4F4F2', 'theme_color': '#F4F4F2', 'lang': 'zh-Hans',
           'icons': [{'src': 'icons/icon-192.png', 'sizes': '192x192', 'type': 'image/png'},
                     {'src': 'icons/icon-512.png', 'sizes': '512x512', 'type': 'image/png'},
                     {'src': 'icons/maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}]},
          open(f'{OUT}/manifest.webmanifest', 'w'), ensure_ascii=False, indent=1)
ver = subprocess.run(['sha1sum', f'{OUT}/index.html'], capture_output=True, text=True).stdout[:10]
open(f'{OUT}/sw.js', 'w').write(f'''// Offline support: the app page is network-first (always fresh when online), photos are cache-first.
const CACHE = 'hf-{ver}';
self.addEventListener('install', e => {{ self.skipWaiting(); e.waitUntil(caches.open(CACHE).then(c => c.addAll(['./', 'index.html']))); }});
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {{
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.hostname.endsWith('supabase.co') || u.pathname.endsWith('.mp4')) return;
  if (u.pathname.includes('/covers/') || u.hostname === 'cdn.jsdelivr.net' || u.hostname.includes('fonts.g')) {{
    e.respondWith(caches.match(e.request).then(r => r || fetch(e.request).then(res => {{ const c = res.clone(); caches.open(CACHE).then(x => x.put(e.request, c)); return res; }})));
    return;
  }}
  e.respondWith(fetch(e.request).then(res => {{ const c = res.clone(); caches.open(CACHE).then(x => x.put(e.request, c)); return res; }}).catch(() => caches.match(e.request).then(r => r || caches.match('index.html'))));
}});
''')
os.makedirs(f'{OUT}/.github/workflows', exist_ok=True)
open(f'{OUT}/.github/workflows/keepalive.yml', 'w').write(f'''# Calls the database once a day so the free Supabase project is never paused for inactivity.
name: keep-supabase-awake
on:
  schedule: [{{ cron: '17 15 * * *' }}]
  workflow_dispatch: {{}}
jobs:
  ping:
    runs-on: ubuntu-latest
    steps:
      - run: |
          curl -fsS -X POST "{cfg['url']}/rest/v1/rpc/ping" -H "apikey: {cfg['key']}" -H "Content-Type: application/json" -d '{{}}'
''')
open(f'{OUT}/.nojekyll', 'w').write('')
open(f'{OUT}/README.md', 'w').write('''# HomeState

Our private cooking app: 81 recipes, a shared weekly plan, and a shopping list that adds itself up.
Open it on your phone and use "Add to Home Screen". Sign in with your email (a 6-digit code, no password).

The recipe text and pictures are public in this repository; the plan, shopping list, favorites and health data live in Supabase behind sign-in.
Built from the source in `home-food-app-source.zip` with `python3 build_web.py`.
''')
print('web/ ready:', sum(len(f) for _, _, f in os.walk(OUT)), 'files')
