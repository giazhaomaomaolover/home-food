import sys; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib2 import *

CR = 'Monica Lee《Sohn-mat》'
def src(pages):
    return (f'出自 Monica Lee《Sohn-mat》第 {pages} 页（从 Sohn-mat 网站整理）。一锅一人份，不含米饭。',
            f'From Monica Lee’s Sohn-mat, pp. {pages} (via the Sohn-mat site). One pot serves one; rice not included.')

# shared rows
def broth(q=1, kind='beef'):
    if kind == 'beef':
        return I('beef-broth', ('牛肉高汤（自制或买的）', 'Beef broth (homemade or store-bought)'), q, 'cup', 'pantry')
    if kind == 'water':
        return I('water', '水', q, 'cup', 'other', 'x')
    return I('anchovy-broth', ('鳀鱼昆布高汤', 'Anchovy & dashi broth'), q, 'cup', 'pantry')
DADAEGI = lambda q, u='tbsp': I('dadaegi', ('辣椒调味酱（dadaegi，按口味增减）', 'Dadaegi seasoned red pepper paste (to taste)'), q, u, 'pantry', '', ('书里的基础酱：粗辣椒粉、蒜、盐等调成，可用 1:1 韩式辣椒粉 + 蒜泥代替', 'The book’s base paste of coarse gochugaru, garlic and salt; gochugaru mixed with garlic works in a pinch'))
GARLIC = lambda q=1, u='tsp': I('garlic', ('蒜泥', 'Blended garlic'), q, u, 'veg')
TOFU = lambda q=1: I('soft-tofu', ('特嫩豆腐（11 oz 一盒）', 'Extra-soft tofu (11-oz pack)'), q, '盒', 'veg')
FIN = [I('sesame-oil', ('麻油（收尾）', 'Toasted sesame oil (to finish)'), None, ''), I('green-onion', '葱花', 1, '把', 'veg'), I('egg', '小鸡蛋', 1, '个', 'meat')]
def RIB(q):
    return G(('腌牛肉', 'Marinated beef'), [I('short-rib', ('牛小排边角肉，切小块', 'Short rib trimmings, bite-size'), q, 'cup', 'meat'), GARLIC(q / 2), I('sesame-oil', '麻油', q / 2, 'tsp'), I('salt', '海盐', q / 2, 'tsp')])

TOFU_STEPS = [('分三次下豆腐：先放半盒豆腐和剩下的高汤，用勺子划成大块，沿锅底轻轻推；撇掉浮沫。滚起来后放 ¼ 盒，再滚起来放最后 ¼ 盒。',
               'Add the tofu in three rounds: half the pack with the rest of the broth, broken into big pieces with a spoon and stirred gently along the bottom; skim. Return to a boil, add a quarter, boil again, add the last quarter.'),
              ('大火滚到锅中心冒大泡，约 10 分钟。淋一点麻油、撒葱花，打一个蛋别搅，等蛋白凝固，连锅垫着上桌配饭。',
               'Boil hard until the center bubbles vigorously, about 10 minutes. Add a splash of sesame oil and the green onions, crack in the egg and leave it until the white sets; bring the pot to the table on a trivet with rice.')]
MARINATE = ('牛肉切小块，用蒜、麻油和盐抓匀，腌 20–30 分钟，同时准备其他材料。', 'Toss the bite-size beef with the garlic, sesame oil and salt and marinate 20–30 minutes while you prep the rest.')

def soon(id, zh, en, ko, pages, time, blurb, hero, groups, steps, calc, light=None, extra_note=None):
    bn = src(pages)
    if extra_note:
        bn = (bn[0] + extra_note[0], bn[1] + ' ' + extra_note[1])
    R(id, zh, en + f' ({ko})', ('韩式', 'Korean'), 'M', CR, SM, 'sohnmat-' + id, 1, time, blurb, bn, hero,
      V(groups, steps, {'div': 1, 'items': calc}), light)

BASE = [['beef_broth', 240], ['dadaegi', 34], ['garlic', 5], ['soft_tofu', 312], ['sesame_oil', 4], ['green_onion', 15], ['egg', 44]]
def base(**kw):
    d = dict(BASE); d.update(kw); return [[k, v] for k, v in d.items() if v]

soon('sm-combo-soon-tofu', '综合嫩豆腐锅', 'Combination soon tofu', '섞어 순두부', '80–82', ('50–65 分钟', '50–65 min'),
     ('牛小排、花蛤和生蚝一起煮进辣汤，分三次下特嫩豆腐，最后打一个蛋。', 'Short rib, clams and oysters boiled in the red broth, extra-soft tofu added in three rounds and an egg cracked in at the end.'),
     ['tofu', 'clam', 'egg'],
     [G(('汤', 'Stew'), [broth(), DADAEGI(2), GARLIC(), I('clams', ('小花蛤（最好 Manila）', 'Baby clams (preferably Manila)'), 3, '个', 'meat'), I('oysters', '去壳小生蚝', 3, '个', 'meat'), TOFU()] + FIN), RIB(0.25)],
     [MARINATE, ('锅放大火，先倒一半高汤，加辣椒酱、蒜泥和腌好的牛肉，煮滚到牛肉熟。', 'Over high heat add half the broth, stir in the dadaegi, garlic and beef, and boil until the beef is cooked.'),
      ('放花蛤和生蚝煮 4–6 分钟，花蛤开口、生蚝熟透；不开口的花蛤扔掉。', 'Add the clams and oysters and cook 4–6 minutes until the clams open and the oysters are cooked; discard clams that stay shut.')] + TOFU_STEPS,
     base(beef_trim=40, clams=30, oysters=45, salt=0))

soon('sm-mushroom-soon-tofu', '香菇牛肉嫩豆腐锅', 'Mushroom & beef soon tofu', '버섯 소고기 순두부', '85–87', ('45–55 分钟', '45–55 min'),
     ('腌过的牛小排和蘑菇片煮进辣汤，分三次下嫩豆腐，打蛋收尾。', 'Marinated short rib and sliced mushrooms boiled in the red broth, tofu in three rounds, finished with an egg.'),
     ['tofu', 'beef', 'mushroom'],
     [G(('汤', 'Stew'), [broth(), DADAEGI(2), GARLIC(), I('mushroom', ('口蘑，切片', 'Button mushrooms, sliced'), 0.5, 'cup', 'veg'), TOFU()] + FIN), RIB(0.5)],
     [MARINATE, ('大火，一半高汤加腌牛肉、辣椒酱、蒜泥和蘑菇，大滚约 5 分钟到牛肉熟。', 'Over high heat, boil half the broth with the beef, dadaegi, garlic and mushrooms about 5 minutes until the beef is cooked.')] + TOFU_STEPS,
     base(beef_trim=80, mushroom=35, sesame_oil=5))

soon('sm-veg-soon-tofu', '蔬菜嫩豆腐锅', 'Vegetable soon tofu', '야채 순두부', '104–105', ('25–35 分钟', '25–35 min'),
     ('清水加辣椒酱煮开，放西葫芦、洋葱、蘑菇和白萝卜，分三次下嫩豆腐。', 'Water and dadaegi boiled with zucchini, onion, mushrooms and Korean radish, tofu added in three rounds.'),
     ['tofu', 'zucchini', 'egg'],
     [G('', [broth(1, 'water'), DADAEGI(2.25), GARLIC(), I('mixed-veg', ('综合蔬菜（西葫芦、洋葱、蘑菇、韩国白萝卜，切 1 寸块）', 'Mixed vegetables (zucchini, onion, mushrooms, Korean radish, 1-inch pieces)'), 1, 'cup', 'veg'), TOFU()] + FIN)],
     [('大火，一半的水加辣椒酱和蒜泥搅开，滚 5 分钟。', 'Over high heat stir half the water with the dadaegi and garlic and boil 5 minutes.'),
      ('放蔬菜和剩下的水，滚 4–6 分钟到萝卜软。', 'Add the vegetables and the rest of the water and boil 4–6 minutes until the radish is tender.')] + TOFU_STEPS,
     [['dadaegi', 38], ['garlic', 5], ['zucchini', 40], ['onion', 30], ['mushroom', 20], ['daikon', 30], ['soft_tofu', 312], ['sesame_oil', 4], ['green_onion', 15], ['egg', 44]])

soon('sm-kimchi-soon-tofu', '泡菜肉片嫩豆腐锅', 'Beef or pork kimchi soon tofu', '고기 김치 순두부', '88–90', ('40–50 分钟', '40–50 min'),
     ('牛小排或猪五花和老泡菜一起煮，辣度靠辣椒酱调，分三次下嫩豆腐。', 'Short rib or pork belly boiled with overripe kimchi; heat set by the dadaegi; tofu in three rounds.'),
     ['tofu', 'kimchi', 'pork'],
     [G(('汤', 'Stew'), [broth(), I('kimchi', ('老泡菜，切碎', 'Overripe kimchi, chopped'), 0.25, 'cup', 'veg'), DADAEGI(4.5, 'tsp'), GARLIC(), TOFU()] + FIN + [I('jalapeno', ('墨西哥辣椒片（可选）', 'Jalapeño slices (optional)'), None, '', 'veg')]),
      G(('腌肉', 'Marinated meat'), [I('pork-belly', ('牛小排边角肉、猪颈肉或五花肉，切小块', 'Short rib trimmings, pork neck or pork belly, bite-size'), 0.5, 'cup', 'meat'), GARLIC(0.25), I('sesame-oil', '麻油', 0.25, 'tsp'), I('salt', '海盐', 0.25, 'tsp')])],
     [('肉切小块，用蒜、麻油和盐腌 20–30 分钟。', 'Toss the meat with the garlic, sesame oil and salt and marinate 20–30 minutes.'),
      ('一半高汤加肉、泡菜、辣椒酱和蒜泥（想更辣加墨西哥辣椒），大滚约 5 分钟到肉熟。不太能吃辣就从 1 小匙辣椒酱开始，书里最辣用到 2 汤匙。', 'Boil half the broth with the meat, kimchi, dadaegi and garlic (plus jalapeño for more heat) about 5 minutes until cooked. For less heat start at 1 tsp dadaegi; the book goes up to 2 tbsp for a hot pot.')] + TOFU_STEPS,
     base(dadaegi=26, kimchi=40, pork_belly=80, sesame_oil=5),
     V([G(('汤', 'Stew'), [broth(), I('kimchi', ('老泡菜，切碎', 'Overripe kimchi, chopped'), 0.25, 'cup', 'veg'), DADAEGI(4.5, 'tsp'), GARLIC(), TOFU()] + FIN),
        G(('腌肉', 'Marinated meat'), [I('pork-tenderloin', ('猪里脊或瘦猪肩，切小块', 'Pork tenderloin or lean shoulder, bite-size'), 0.5, 'cup', 'meat'), GARLIC(0.25), I('sesame-oil', '麻油', 0.25, 'tsp'), I('salt', '海盐', 0.25, 'tsp')])],
       [('瘦猪肉切小块，用蒜、麻油和盐腌 20–30 分钟。', 'Marinate the lean pork with the garlic, sesame oil and salt for 20–30 minutes.'),
        ('一半高汤加肉、泡菜、辣椒酱和蒜泥，大滚约 5 分钟到肉熟。', 'Boil half the broth with the pork, kimchi, dadaegi and garlic about 5 minutes until cooked.')] + TOFU_STEPS,
       {'div': 1, 'items': base(dadaegi=26, kimchi=40, pork_tenderloin=80, sesame_oil=5)},
       changes=[(('肉', 'Meat'), ('五花肉 → 猪里脊或瘦猪肩', 'Pork belly → tenderloin or lean shoulder'), (('泡菜和辣汤够香，不缺油', 'The kimchi and red broth carry the flavor'))), (('其他', 'Everything else'), ('不变', 'Unchanged'), None)]))

soon('sm-seafood-soon-tofu', '海鲜嫩豆腐锅', 'Seafood soon tofu', '해물 순두부', '91–93', ('25–35 分钟', '25–35 min'),
     ('青口、生蚝、带壳虾和花蛤一起煮进辣汤，分三次下嫩豆腐，打蛋收尾。', 'Mussels, oysters, shell-on shrimp and clams boiled in the red broth, tofu in three rounds and an egg to finish.'),
     ['tofu', 'shrimp', 'clam'],
     [G('', [broth(), DADAEGI(2), GARLIC(), I('mussels', ('青口，洗净', 'Green mussels, cleaned'), 2, '个', 'meat'), I('oysters', '去壳小生蚝', 2, '个', 'meat'),
             I('shrimp', ('带头带壳虾（61/70 规格）', 'Whole shrimp, heads and shells on (61/70)'), 2, '只', 'meat'), I('clams', '小花蛤', 2, '个', 'meat'), TOFU()] + FIN)],
     [('小砂锅大火，一半高汤加辣椒酱和蒜泥，大滚约 5 分钟。', 'In a small clay pot over high heat, boil half the broth with the dadaegi and garlic about 5 minutes.'),
      ('放青口、生蚝、虾和花蛤，煮到虾变色、贝壳打开；不开口的扔掉。', 'Add the mussels, oysters, shrimp and clams and boil until the shrimp are opaque and the shells open; discard any that stay shut.')] + TOFU_STEPS,
     base(mussels=40, oysters=30, shrimp_raw=20, clams=20))

soon('sm-roe-soon-tofu', '鳕鱼子嫩豆腐锅', 'Roe soon tofu', '알 순두부', '95–97', ('25–35 分钟 + 解冻过夜、冷冻 2 小时', '25–35 min + overnight thaw, 2 hr freezing'),
     ('冷冻鳕鱼子先解冻、抹盐再冻硬，和蔬菜一起下辣汤，分三次加嫩豆腐。', 'Frozen cod roe thawed, salted and refrozen, then simmered with vegetables in the red broth; tofu in three rounds.'),
     ['tofu', 'roe', 'zucchini'],
     [G(('汤', 'Stew'), [I('beef-broth', ('牛肉高汤（不够可再加 ¼ 杯）', 'Beef broth (up to ¼ cup more if needed)'), 1, 'cup'), DADAEGI(2), GARLIC(),
             I('mixed-veg', ('综合蔬菜（西葫芦、洋葱、蘑菇、白萝卜）', 'Mixed vegetables (zucchini, onion, mushrooms, radish)'), 0.5, 'cup', 'veg'), TOFU()] + FIN),
      G(('腌鱼子', 'Roe'), [I('cod-roe', ('冷冻无盐鳕鱼子（或明太子）', 'Frozen unsalted cod roe (or pollock roe)'), 0.5, 'cup', 'frozen'), I('salt', '海盐', None, '')])],
     [('鱼子放冰箱解冻一夜，冷水略冲擦干，切 1 寸段，四面抹盐，再冷冻至少 2 小时，要煮时才拿出来。', 'Thaw the roe in the fridge overnight, rinse briefly and pat dry, cut into 1-inch pieces, salt all over and freeze at least 2 hours; take it out only when cooking.'),
      ('小砂锅大火，一半高汤加辣椒酱和蒜泥，大滚约 5 分钟。', 'In a clay pot over high heat, boil half the broth with the dadaegi and garlic about 5 minutes.'),
      ('放蔬菜、冻鱼子和剩下的高汤，轻轻拨开，滚到蔬菜软；鱼子吸汤太多就再加最多 ¼ 杯高汤。', 'Add the vegetables, frozen roe and remaining broth, spread them gently and boil until the vegetables are tender; add up to ¼ cup more broth if the roe soaks it up.'),
      ('分三次下豆腐，每次划成大块沿锅底推，滚起来再加下一份。', 'Add the tofu in three portions, breaking it up and stirring along the bottom, returning to a boil between additions.'),
      TOFU_STEPS[1]],
     base(cod_roe=80, zucchini=20, onion=15, mushroom=10, daikon=15))

soon('sm-shrimp-veg-soon-tofu', '鲜虾蔬菜嫩豆腐锅', 'Shrimp and vegetable soon tofu', '새우 야채 순두부', '98–100', ('25–30 分钟', '25–30 min'),
     ('带壳虾和综合蔬菜在辣汤里煮 2–3 分钟，分三次下嫩豆腐，打蛋。', 'Shell-on shrimp and mixed vegetables boiled 2–3 minutes in the red broth, tofu in three rounds and an egg.'),
     ['tofu', 'shrimp', 'egg'],
     [G('', [broth(), DADAEGI(2), GARLIC(), I('shrimp', ('带头带壳虾（61/70）', 'Whole shrimp, heads and shells on (61/70)'), 4, '只', 'meat'),
             I('mixed-veg', ('综合蔬菜（西葫芦、洋葱、蘑菇、白萝卜）', 'Mixed vegetables (zucchini, onion, mushrooms, radish)'), 0.5, 'cup', 'veg'), TOFU()] + FIN)],
     [('小砂锅大火，一半高汤加辣椒酱和蒜泥，大滚约 5 分钟。', 'In a clay pot over high heat, boil half the broth with the dadaegi and garlic about 5 minutes.'),
      ('放虾、蔬菜和剩下的高汤，滚 2–3 分钟到虾变色、蔬菜软。', 'Add the shrimp, vegetables and the rest of the broth and boil 2–3 minutes until the shrimp are opaque and the vegetables tender.')] + TOFU_STEPS,
     base(shrimp_raw=40, zucchini=20, onion=15, mushroom=10, daikon=15))

soon('sm-squid-sprout-soon-tofu', '鱿鱼豆芽嫩豆腐锅', 'Squid and soybean sprout soon tofu', '오징어 콩나물 순두부', '101–103', ('30–40 分钟', '30–40 min'),
     ('鱿鱼块、黄豆芽和蔬菜在辣汤里煮 10–15 分钟，再分三次下嫩豆腐。', 'Squid, soybean sprouts and vegetables boiled 10–15 minutes in the red broth before the tofu goes in.'),
     ['tofu', 'squid', 'sprouts'],
     [G('', [broth(), DADAEGI(2), GARLIC(), I('squid', ('鱿鱼，洗净切小块', 'Squid, cleaned and bite-size'), 0.5, 'cup', 'meat'),
             I('mixed-veg', ('综合蔬菜（西葫芦、洋葱、蘑菇、白萝卜）', 'Mixed vegetables (zucchini, onion, mushrooms, radish)'), 0.5, 'cup', 'veg'), I('soybean-sprouts', ('黄豆芽，洗净', 'Soybean sprouts, rinsed'), 0.5, 'cup', 'veg'), TOFU()] + FIN)],
     [('小砂锅大火，一半高汤加辣椒酱和蒜泥，大滚约 5 分钟。', 'In a clay pot over high heat, boil half the broth with the dadaegi and garlic about 5 minutes.'),
      ('放鱿鱼、蔬菜、豆芽和剩下的高汤，滚 10–15 分钟到菜软。', 'Add the squid, vegetables, sprouts and remaining broth and boil 10–15 minutes until tender.')] + TOFU_STEPS,
     base(squid=60, zucchini=20, onion=15, mushroom=10, daikon=15, bean_sprouts=35))

soon('sm-seaweed-soon-tofu', '海苔清汤嫩豆腐锅', 'Seaweed soon tofu', '김 순두부', '106–108', ('25–30 分钟', '25–30 min'),
     ('不辣的版本：清牛肉汤加蒜和盐煮一锅半盒半盒下的嫩豆腐，配干烤海苔碎和豆腐酱油。', 'The non-spicy one: clear beef broth with garlic and salt, extra-soft tofu added half a pack at a time, served with toasted seaweed and tofu sauce.'),
     ['tofu', 'seaweed', 'broth'],
     [G('', [I('nori', ('无盐无油干海苔', 'Dried seaweed sheets, unsalted and unoiled'), 2, '张'), broth(), GARLIC(), I('salt', '海盐', None, ''), I('soft-tofu', ('特嫩豆腐', 'Extra-soft tofu'), 1.5, '盒', 'veg'),
             I('sesame-oil', ('麻油（收尾）', 'Toasted sesame oil (to finish)'), None, ''), I('tofu-sauce', ('豆腐酱油（蘸）', 'Tofu sauce (on the side)'), 1, 'tbsp', 'pantry', 'a')])],
     [('海苔一张张用干锅小火烤，勤翻面，放凉撕成小片。', 'Toast the sheets one at a time in a dry skillet over low heat, flipping often; cool and tear into small pieces.'),
      ('一半高汤加蒜和一撮盐，大火滚约 5 分钟。', 'Boil half the broth with the garlic and a pinch of salt over high heat, about 5 minutes.'),
      ('下半盒豆腐划大块沿锅底推，倒剩下的高汤；滚起来再下半盒，再滚再下最后半盒。', 'Add half a pack of tofu in big pieces, stirring along the bottom, then the rest of the broth; boil, add another half pack, boil again and add the last half.'),
      ('滚到中心冒大泡约 10 分钟，淋麻油，配饭、海苔碎和豆腐酱油分开上。', 'Boil until the center bubbles hard, about 10 minutes, add sesame oil, and serve with rice, the seaweed and tofu sauce on the side.')],
     [['beef_broth', 240], ['garlic', 5], ['soft_tofu', 468], ['sesame_oil', 4], ['nori', 6], ['light_soy', 15]])

soon('sm-doenjang-soon-tofu', '大酱嫩豆腐锅', 'Soybean paste soon tofu', '된장 순두부', '110–112', ('40–50 分钟', '40–50 min'),
     ('以韩式大酱为底，只放一点辣椒酱，加牛小排和蔬菜，分三次下嫩豆腐。', 'A doenjang base with just a little dadaegi, with short rib and vegetables; tofu in three rounds.'),
     ['tofu', 'doenjang', 'beef'],
     [G(('汤', 'Stew'), [I('beef-broth', ('牛肉高汤（或鳀鱼高汤、清水）', 'Beef broth (or anchovy broth or water)'), 1, 'cup'), I('doenjang', '韩式大酱', 3.75, 'tsp'), DADAEGI(0.5, 'tsp'),
             I('jalapeno', ('墨西哥辣椒片（可选）', 'Jalapeño slices (optional)'), None, '', 'veg'), GARLIC(), I('mixed-veg', ('综合蔬菜（西葫芦、洋葱、蘑菇、白萝卜）', 'Mixed vegetables (zucchini, onion, mushrooms, radish)'), 0.5, 'cup', 'veg'), TOFU()] + FIN), RIB(0.25)],
     [MARINATE, ('一半高汤加大酱、辣椒酱、蒜泥、腌牛肉、蔬菜（和辣椒），大火滚约 5 分钟到牛肉熟。', 'Boil half the broth with the doenjang, dadaegi, garlic, beef, vegetables (and jalapeño) over high heat about 5 minutes until the beef is cooked.')] + TOFU_STEPS,
     base(dadaegi=3, doenjang=22, beef_trim=40, zucchini=20, onion=15, mushroom=10, daikon=15))

R('sm-bok-choy-kimchi-chigae', '小白菜泡菜锅', 'Bok choy kimchi chigae', ('韩式', 'Korean'), 'M', CR, SM, 'sohnmat-bok-choy-kimchi-chigae', 4, ('35–40 分钟', '35–40 min'),
  ('熟透的小白菜泡菜加鳀鱼高汤和麻油大火煮半小时，煮到软透入味。', 'Overripe bok choy kimchi boiled half an hour in anchovy broth with sesame oil until soft and deeply flavored.'),
  ('出自 Monica Lee《Sohn-mat》第 213 页（从 Sohn-mat 网站整理）。4 人份，配米饭（不含在热量里）。', 'From Monica Lee’s Sohn-mat, p. 213 (via the Sohn-mat site). Serves 4 with rice (rice not counted).'),
  ['kimchi', 'bok-choy', 'broth'],
  V([G('', [I('kimchi', ('熟透的小白菜泡菜', 'Overripe bok choy kimchi'), 2, 'cup', 'veg'), I('anchovy-broth', ('鳀鱼昆布高汤（不够再加最多 ½ 杯）', 'Anchovy & dashi broth (plus up to ½ cup)'), 1.5, 'cup'),
          I('sesame-oil', '麻油', 1, 'tbsp'), I('green-onion', '葱花（装饰）', None, '', 'veg')])],
    [('泡菜、高汤和麻油下锅大火煮开，煮约 30 分钟；汤少了就一两汤匙地补高汤。', 'Bring the kimchi, broth and sesame oil to a boil over high heat and cook about 30 minutes, adding broth a spoonful or two at a time as it reduces.'),
     ('盛进碗里撒葱花，配白饭。', 'Ladle into a bowl, top with green onions and serve with rice.')],
    {'div': 4, 'items': [['kimchi', 300], ['anchovy_broth', 360], ['sesame_oil', 13], ['green_onion', 10]]},
    ('这是小菜级别的锅，建议配一份蛋白质（煎蛋或豆腐）。', 'Light on its own; pair it with some protein (a fried egg or tofu).')))

done()
print('ok')
