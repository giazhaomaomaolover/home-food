"""Bilingual recipe writer: each recipe is written once with zh and en side by side.
Writes recipes/<id>.json and merges strings into i18n/dict_en.json + i18n/long_en.json."""
import json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = json.load(open('i18n/dict_en.json'))
L = json.load(open('i18n/long_en.json'))
IG = 'https://www.instagram.com'
SM = 'https://sohn-mat-kitchen.giaz.chatgpt.site/#recipes'


def tx(p):
    """p is (zh, en) or a plain string (same in both)."""
    if isinstance(p, tuple):
        if p[0]:
            D[p[0]] = p[1]
        return p[0]
    return p


def I(key, name, q=None, u='', aisle='pantry', flags='', note=None):
    f = flags
    if note:
        f += '|' + tx(note)
    return [key, tx(name), q, u, aisle, f]


def G(name, rows):
    return [tx(name) if name else '', rows]


def V(groups, steps, calc, nnote=None, changes=None):
    v = {'groups': groups, 'steps': [s[0] for s in steps], 'calc': calc,
         '_en': {'steps': [s[1] for s in steps], 'nnote': nnote[1] if nnote else ''}}
    if nnote:
        v['nnote'] = nnote[0]
    if changes:
        v['changes'] = [[c[0][0], c[1][0], c[2][0] if c[2] else ''] for c in changes]
        v['_en']['changes'] = [[c[0][1], c[1][1], c[2][1] if c[2] else ''] for c in changes]
    return v


def R(id, zh, en, cuisine, rtype, creator, url, src, base, time, blurb, basenote, hero, orig, light=None):
    r = {'id': id, 'zh': zh, 'en': en, 'cuisine': tx(cuisine), 'type': rtype, 'creator': creator, 'url': url, 'src': src,
         'base': base, 'time': tx(time), 'blurb': blurb[0], 'basenote': basenote[0] if basenote else '', 'hero': hero}
    le = {'blurb': blurb[1], 'basenote': basenote[1] if basenote else ''}
    for k, lk, v in (('orig', 'o', orig), ('light', 'l', light)):
        if not v:
            continue
        e = v.pop('_en')
        r[k] = v
        le[lk] = {'steps': e['steps'], 'changes': e.get('changes', []), 'nnote': e['nnote']}
    L[id] = le
    json.dump(r, open(f'recipes/{id}.json', 'w'), ensure_ascii=False, indent=1)


def done():
    json.dump(D, open('i18n/dict_en.json', 'w'), ensure_ascii=False, indent=0)
    json.dump(L, open('i18n/long_en.json', 'w'), ensure_ascii=False, indent=0)
