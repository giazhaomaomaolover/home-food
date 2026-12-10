# Portion overlay: makes each serving a normal one-meal amount per person.
# Applied by build2.py after loading recipes/*.json, so re-running batches/ doesn't undo it.
# base: new servings (orig/light calc.div scale with it; ingredient amounts unchanged).
# type: 'S' = side soup (served with rice and a main), not a meal on its own.

SIDE_ZH = '这是配汤：按韩国家常吃法和米饭、一道主菜一起吃，单独一碗不够一餐，所以放在「小吃小菜」。'
SIDE_EN = 'This is a side soup: in a Korean home meal it goes with rice and a main dish, so on its own it is not a full meal and is filed under Snack & side.'

FIX = {
    'sm-spicy-bbq-pork':          {'base': 8,  'zh': '按每人约 200 g 生猪肉改成 8 人份。', 'en': 'Rebased to 8 servings (about 200 g raw pork each).'},
    'sm-slow-cooked-brisket':     {'base': 16, 'zh': '按每人约 225 g 生牛胸（煮熟约 140 g）改成 16 人份。', 'en': 'Rebased to 16 servings (about 225 g raw brisket, ~140 g cooked, each).'},
    'sm-la-galbi':                {'base': 11, 'zh': '按每人约 250 g 带骨排骨改成 11 人份。', 'en': 'Rebased to 11 servings (about 250 g bone-in ribs each).'},
    'sm-spicy-bbq-chicken':       {'base': 6,  'zh': '按每人约 225 g 鸡腿肉改成 6 人份。', 'en': 'Rebased to 6 servings (about 225 g chicken thigh each).'},
    'sm-bulgogi':                 {'base': 9,  'zh': '按每人约 200 g 生牛肉改成 9 人份。', 'en': 'Rebased to 9 servings (about 200 g raw beef each).'},
    'sm-braised-spicy-pork-ribs': {'base': 5,  'zh': '按每人约 220 g 带骨排骨改成 5 人份。', 'en': 'Rebased to 5 servings (about 220 g bone-in ribs each).'},
    'sm-soy-bbq-pork-ribs':       {'base': 5,  'zh': '按每人约 220 g 带骨排骨改成 5 人份。', 'en': 'Rebased to 5 servings (about 220 g bone-in ribs each).'},
    'sm-spicy-bbq-squid':         {'base': 10, 'zh': '按每人约 250 g 鱿鱼改成 10 人份。', 'en': 'Rebased to 10 servings (about 250 g squid each).'},
    'salmon-coconut-rice-bowl':   {'base': 5,  'zh': '按每人约 135 g 三文鱼、¾ 碗饭改成 5 人份。', 'en': 'Rebased to 5 servings (about 135 g salmon and ¾ bowl of rice each).'},
    'sm-gochujang-tofu-stew':     {'base': 3,  'zh': '一锅按 3 人吃一餐算（配米饭）。', 'en': 'One pot counted as a meal for 3 (with rice).'},
    'garlic-butter-steak-rice':   {'rice': 400, 'zh': '米饭从 750 g 减到 400 g（每人一碗）。', 'en': 'Rice cut from 750 g to 400 g (one bowl each).'},
    'cauli-sushi-rolls':          {'type': 'S', 'zh': '一卷只有约 320 kcal、10 g 蛋白，当小吃或配菜。', 'en': 'One roll is only ~320 kcal and 10 g protein, so it is filed as a snack/side.'},
}
for i in ('sm-beef-radish-soup', 'sm-birthday-seaweed-soup', 'sm-bok-choy-kimchi-chigae', 'sm-doenjang-cabbage-soup',
          'sm-kimchi-soup', 'sm-soybean-sprout-soup', 'sm-spinach-clam-doenjang-soup'):
    FIX[i] = {'type': 'S', 'zh': SIDE_ZH, 'en': SIDE_EN}


def apply(r, L_EN):
    f = FIX.get(r['id'])
    if not f: return r
    if 'base' in f and f['base'] != r['base']:
        nb = f['base']
        r['orig']['calc']['div'] = round(r['orig']['calc']['div'] * nb / r['base'], 3)
        # light versions already carry their own per-person amounts: keep those,
        # and scale the light ingredient list so it is written for the new base.
        lt = r.get('light')
        if lt and lt.get('calc'):
            k = nb / lt['calc']['div']
            for g, rows in lt['groups']:
                for x in rows:
                    if isinstance(x[2], (int, float)): x[2] = round(x[2] * k, 3)
            for key in ('items', 'alt'):
                if isinstance(lt['calc'].get(key), list):
                    lt['calc'][key] = [[a, round(b * k, 1)] for a, b in lt['calc'][key]]
            lt['calc']['div'] = nb
        r['base'] = nb
    if 'rice' in f:
        old = None
        for g, rows in r['orig']['groups']:
            for x in rows:
                if x[0] == 'rice': old = x[2]; x[2] = f['rice']
        r['orig']['calc']['items'] = [[k, f['rice'] if k == 'rice_cooked' else g] for k, g in r['orig']['calc']['items']]
    if 'type' in f: r['type'] = f['type']
    if r.get('light'): apply_text(r, L_EN)
    r['basenote'] = (r.get('basenote', '') + ' ' + f['zh']).strip()
    if r['id'] in L_EN: L_EN[r['id']]['basenote'] = (L_EN[r['id']].get('basenote', '') + ' ' + f['en']).strip()
    return r

# Light-version change notes that quoted old totals; now written per person / relative,
# since the light ingredient list is rescaled to the new base.
LCHG = {
    'salmon-coconut-rice-bowl': {
        0: (['椰香饭', '米减到原来的约四成，全脂椰奶 → 淡椰奶加水', '椰香还在，每人约半碗多'], ['Coconut rice', 'Rice cut to about 40% of the original; full-fat coconut milk → light coconut milk and water', 'Still tastes of coconut; a bit over half a bowl each']),
        2: (['三文鱼', '每人约 135 g → 约 115 g', ''], ['Salmon', 'About 135 g → 115 g per person', '']),
        3: (['莎莎里的蜂蜜', '减到三分之一', '芒果本身够甜'], ['Honey in the salsa', 'Cut to a third', 'The mango is sweet enough']),
        4: (['甜辣酱', '蛋黄酱减到四分之一，其余用 0% 希腊酸奶', ''], ['Spicy mayo', 'Mayo cut to a quarter; the rest is 0% Greek yogurt', '']),
        5: (['牛油果', '减半', ''], ['Avocado', 'Halved', '']),
    },
    'sm-braised-spicy-pork-ribs': {
        0: (['肉', '带骨肋排 → 修过肥的猪肩（或去皮鸡腿），重量减半', ''], ['Meat', 'Bone-in spareribs → trimmed shoulder (or skinless thighs), half the weight', '']),
        1: (['糖和油', '糖减到三分之一，麻油只放一点', ''], ['Sugar and oil', 'Sugar cut to a third; just a little sesame oil', '']),
        2: (['加萝卜', '+ 白萝卜，每人约 110 g', '吸满汤汁，补体积'], ['Add radish', '+ Korean radish, about 110 g each', 'Soaks up the sauce, adds volume']),
    },
    'sm-bulgogi': {
        0: (['牛肉', '肋眼 → 瘦西冷，重量减半', '每人约 150 g 熟肉'], ['Beef', 'Rib eye → lean sirloin, half the weight', 'About 150 g cooked per person']),
        1: (['腌汁', '减半；去掉玉米糖浆，糖只放原来的约五分之一', ''], ['Marinade', 'Halved; no corn syrup, sugar cut to about a fifth', '']),
    },
    'sm-la-galbi': {
        0: (['份量', '每人约 250 g 带骨排骨 → 约 155 g', ''], ['Portion', 'About 250 g bone-in ribs each → about 155 g', '']),
    },
    'sm-soy-bbq-pork-ribs': {
        1: (['糖和油', '糖减半，不拌麻油', ''], ['Sugar and oil', 'Half the sugar; no sesame oil', '']),
    },
    'sm-spicy-bbq-pork': {
        0: (['肉', '肩肉加五花 → 瘦里脊或修过肥的肩肉，每人约 225 g', ''], ['Meat', 'Shoulder and belly → lean tenderloin or trimmed shoulder, about 225 g each', '']),
        1: (['腌酱', '糖和麻油都减到五分之一，不放糖浆', ''], ['Marinade', 'Sugar and sesame oil cut to a fifth; no syrup', '']),
        2: (['加菜', '洋葱加倍，+ 卷心菜', ''], ['More veg', 'Double the onion, + cabbage', '']),
    },
}
LSTEP = {'sm-la-galbi': [('烤好后剪掉肥边，4 人分，每人约 3–4 条。', '烤好后剪掉肥边，每人约 3–4 条。',
                          'Grill, trim off the fatty edges and share among 4, about 3–4 strips each.', 'Grill, trim off the fatty edges; about 3–4 strips each.')]}


def apply_text(r, L_EN):
    i = r['id']; le = L_EN.get(i, {}).get('l', {})
    for n, (zh, en) in LCHG.get(i, {}).items():
        r['light']['changes'][n] = zh
        if le.get('changes'): le['changes'][n] = en
    for zo, zn, eo, en in LSTEP.get(i, []):
        r['light']['steps'] = [zn if s == zo else s for s in r['light']['steps']]
        if le.get('steps'): le['steps'] = [en if s == eo else s for s in le['steps']]
