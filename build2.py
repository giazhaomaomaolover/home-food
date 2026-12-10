"""Build Home Food preview: recipes/*.json -> nutrition + status -> index.html (+ covers/)."""
import json, portion_fix, glob, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from nutdb import N
ORDER = {r['path'].rstrip('/').split('/')[-1]: r['n'] for r in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'classified_paths.json')))}
MEAL = {'M', 'B'}

def tot(items):
    s = [0.0] * 5
    for k, g in items:
        if k not in N: raise KeyError(f'nutdb missing: {k}')
        for i, v in enumerate(N[k]): s[i] += v * g / 100
    return s

def per_person(calc):
    t = tot(calc['items']); d = calc['div']
    p = tot(calc.get('plate', []))
    return [t[i] / d + p[i] for i in range(5)]

def fmt(lo, hi):
    def r(x, step): return int(round(x / step) * step)
    if hi is None or abs(hi[0] - lo[0]) < 25:
        return {'kcal': f"{r(lo[0],10):,}", 'P': str(r(lo[1],1)), 'C': str(r(lo[2],1)), 'F': str(r(lo[3],1)), 'Fib': str(r(lo[4],1))}
    def rng(i, step): a, b = sorted((r(lo[i], step), r(hi[i], step))); return f"{a:,}" if a == b else f"{a:,}–{b:,}"
    return {'kcal': rng(0, 10), 'P': rng(1, 1), 'C': rng(2, 1), 'F': rng(3, 1), 'Fib': rng(4, 1)}

def status(rtype, lo, hi):
    if rtype not in MEAL: return 'na'
    a = round(lo[0] / 10) * 10; b = round(hi[0] / 10) * 10 if hi else a
    a, b = min(a, b), max(a, b)
    if a > 650: return 'over'
    if b > 650: return 'maybe'
    return 'ok'

D_EN = json.load(open('i18n/dict_en.json')); L_EN = json.load(open('i18n/long_en.json')); MISS = set()
def tr(x):
    if x in (None, ''): return x
    if x not in D_EN: MISS.add(x); return x
    return D_EN[x]
def en_rows(rows):
    out = []
    for row in rows:
        key, name, q, u, aisle = row[:5]; f = row[5] if len(row) > 5 else ''
        fl, _, note = (f or '').partition('|')
        out.append([key, tr(name), q, u, aisle, fl + ('|' + tr(note) if note else '')])
    return out
def attach_en(r):
    L = L_EN[r['id']]; e = {'cuisine': tr(r['cuisine']), 'time': tr(r['time']), 'blurb': L.get('blurb', ''), 'basenote': L.get('basenote', ''), 'v': {}}
    for vk, lk in (('orig', 'o'), ('light', 'l')):
        v = r['versions'].get(vk)
        if not v: continue
        lv = L.get(lk, {})
        if len(lv.get('steps', [])) != len(v['steps']): print('STEP COUNT', r['id'], vk)
        ev = {'groups': [[tr(g), en_rows(rows)] for g, rows in v['groups']], 'steps': lv.get('steps', v['steps']), 'nnote': lv.get('nnote', '')}
        if v.get('changes'):
            if len(lv.get('changes', [])) != len(v['changes']): print('CHG COUNT', r['id'])
            ev['changes'] = lv.get('changes', v['changes'])
        e['v'][vk] = ev
    r['i18n'] = {'en': e}

out = []
for f in sorted(glob.glob('recipes/*.json')):
    r = portion_fix.apply(json.load(open(f)), L_EN)
    if not r.get('fixed'):
        vers = {}
        for vk in ('orig', 'light'):
            v = r.get(vk)
            if not v: continue
            lo = per_person(v['calc'])
            hi = per_person({**v['calc'], **v['calc']['alt']}) if v['calc'].get('alt') else None
            vv = {k: v[k] for k in v if k != 'calc'}
            vv['n'] = fmt(lo, hi); vv['status'] = status(r['type'], lo, hi); vv['kcal_num'] = round(max(lo[0], hi[0] if hi else 0))
            vers[vk] = vv
        r = {k: r[k] for k in r if k not in ('orig', 'light')}; r['versions'] = vers
        o = vers['orig']
        if r['type'] in MEAL and o['status'] in ('over', 'maybe') and 'light' not in vers and not r.get('bakery'):
            print('NEEDS LIGHT:', r['id'], o['n']['kcal'])
        if 'light' in vers and vers['light']['status'] != 'ok':
            print('LIGHT STILL HIGH:', r['id'], vers['light']['n']['kcal'])
    r['order'] = ORDER.get(r.get('src'), 999)
    if r.get('cover') is None and os.path.exists(f"covers/{r['id']}.jpg"): r['cover'] = f"covers/{r['id']}.jpg"
    attach_en(r)
    out.append(r)
out.sort(key=lambda r: r['order'])
data = 'const RECIPES = ' + json.dumps(out, ensure_ascii=False) + ';\n' + open('helpers.js').read()
icons = open('sm-icons.js').read().replace('"use strict";', '') + '\n' + open('icons-extra.js').read()
html = open('shell2.html').read().replace('/*__ICONS__*/', icons).replace('/*__RECIPES__*/', data).replace('/*__APP__*/', open('sync.js').read() + '\n' + open('app2.js').read() + '\n' + open('fitness.js').read() + '\n' + open('trends.js').read() + '\n' + open('goals.js').read() + '\nrender();\nSync.init();\n')
open('index.html', 'w').write(html)
if MISS: print('MISSING EN', len(MISS), sorted(MISS))
print('built', len(out), 'recipes;', sum(1 for r in out if r.get('cover')), 'with covers')
