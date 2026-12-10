import sys; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib2 import *
from b12 import K, bn, GARLIC, GINGER, SOJ, RPM, DAD

AB = lambda q, u='cup': I('anchovy-broth', ('鳀鱼昆布高汤', 'Anchovy & dashi broth'), q, u)
RICE_NOTE = ('配米饭（不含在热量里）。', 'Served with rice (not counted).')

# ---------- Kimchi stew ----------
K('sm-kimchi-stew', '泡菜五花肉锅（kimchi jjigae）', 'Kimchi stew', '김치 찌개', 4, ('1 小时 45 分钟–2 小时 15 分钟', '1 hr 45 min–2 hr 15 min'),
  ('五花肉块先用蒜、糖、麻油和鱼露腌一下，和老泡菜、泡菜汁一起大火煮半小时，再小火炖一到一个半小时。', 'Pork belly cubes briefly marinated in garlic, sugar, sesame oil and fish sauce, boiled half an hour with overripe kimchi and its brine, then simmered low for 1–1½ hours.'),
  bn('311–312', '4 人份。', 'Serves 4.', RICE_NOTE), ['kimchi', 'pork', 'chili'],
  V([G('', [GARLIC(1), I('sugar', '白糖', 1, 'tbsp'), I('sesame-oil', ('麻油（腌肉 1 汤匙 + 收尾 1 小匙）', 'Toasted sesame oil (1 tbsp marinade + 1 tsp finish)'), 4, 'tsp'), I('fish-sauce', '鱼露', 1, 'tsp'), GINGER(0.5),
          I('black-pepper', '黑胡椒', 0.25, 'tsp'), I('pork-belly', ('五花肉，切 1 寸块', 'Pork belly, 1-inch cubes'), 1, 'lb', 'meat'), I('kimchi', ('老泡菜，切碎', 'Overripe kimchi, chopped'), 4, 'cup', 'veg'),
          I('kimchi-brine', '泡菜汁', 1, 'cup', 'veg'), I('jalapeno', ('墨西哥辣椒（可选）', 'Jalapeño (optional)'), 0.5, '个', 'veg'), I('oil', '植物油', 1, 'tbsp'), I('water', ('水（需要再加最多 1 杯）', 'Water (plus up to 1 cup)'), 4, 'cup', 'other', 'x')])],
    [('蒜、糖、1 汤匙麻油、鱼露、姜和胡椒拌匀，抓匀五花肉腌约 15 分钟。', 'Mix the garlic, sugar, 1 tbsp sesame oil, fish sauce, ginger and pepper; coat the pork belly and marinate about 15 minutes.'),
     ('肉、泡菜、辣椒和植物油放进汤锅，倒泡菜汁和水，盖盖大火煮开约 30 分钟；转小火搅一下，想多点汤就加水。', 'Put the pork, kimchi, jalapeño and oil in a stockpot, add the brine and water, cover and boil on high about 30 minutes; lower the heat, stir, and add water if you want more broth.'),
     ('盖盖小火炖 1–1½ 小时，尝味想辣再加辣椒；关火淋剩下的麻油，配热饭。', 'Cover and simmer on low 1–1½ hours; taste and add more jalapeño if you like. Off the heat add the reserved sesame oil and serve with hot rice.')],
    {'div': 4, 'items': [['garlic', 9], ['sugar', 12], ['sesame_oil', 18], ['fish_sauce', 6], ['pork_belly', 454], ['kimchi', 600], ['oil', 14]]}),
  V([G('', [GARLIC(1), I('sugar', '白糖', 1, 'tsp'), I('sesame-oil', '麻油', 1, 'tsp'), I('fish-sauce', '鱼露', 1, 'tsp'), GINGER(0.5), I('pork-shoulder', ('猪肩肉，修掉肥边切块', 'Pork shoulder, fat trimmed, in cubes'), 12, 'oz', 'meat'),
          I('kimchi', '老泡菜', 4, 'cup', 'veg'), I('kimchi-brine', '泡菜汁', 1, 'cup', 'veg'), I('tofu', ('老豆腐，切块', 'Firm tofu, in cubes'), 14, 'oz', 'veg'), I('water', '水', 4, 'cup', 'other', 'x')])],
    [('猪肩肉用蒜、糖、鱼露和姜腌 15 分钟。', 'Marinate the shoulder in the garlic, sugar, fish sauce and ginger for 15 minutes.'), ('肉、泡菜、泡菜汁和水不放油，大火煮 30 分钟。', 'Boil the pork, kimchi, brine and water without oil for 30 minutes.'),
     ('小火炖 1 小时，最后 10 分钟加豆腐；撇掉浮油，淋 1 小匙麻油。', 'Simmer an hour, adding the tofu for the last 10 minutes; skim the fat and finish with 1 tsp sesame oil.')],
    {'div': 4, 'items': [['garlic', 9], ['sugar', 4], ['sesame_oil', 4.5], ['fish_sauce', 6], ['pork_shoulder', 340], ['kimchi', 600], ['tofu', 400]]},
    changes=[(('肉', 'Meat'), ('1 lb 五花 → 12 oz 修过肥的猪肩', '1 lb pork belly → 12 oz trimmed shoulder'), None), (('加豆腐', 'Add tofu'), ('+ 14 oz 老豆腐', '+ 14 oz firm tofu'), (('蛋白质更多', 'More protein'))),
             (('油和糖', 'Oil and sugar'), ('不放植物油；麻油 4 小匙 → 1 小匙；糖 1 汤匙 → 1 小匙', 'No neutral oil; sesame oil 4 tsp → 1 tsp; sugar 1 tbsp → 1 tsp'), None)]))

# ---------- Soybean sprout soup ----------
K('sm-soybean-sprout-soup', '黄豆芽汤', 'Soybean sprout soup', '콩나물국', 4, ('15–20 分钟', '15–20 min'),
  ('鳀鱼高汤加黄豆芽、洋葱、蒜和盐大火煮，鱼露和胡椒调味，豆芽软了就好，撒葱花。', 'Anchovy broth boiled with soybean sprouts, onion, garlic and salt, seasoned with fish sauce and pepper, done when the sprouts soften, topped with green onions.'),
  bn('316–317', '4 人份。清汤，适合配饭配菜。', 'Serves 4. A clear soup to go with rice and other dishes.'), ['sprouts', 'broth', 'green-onion'],
  V([G('', [AB(8), I('soybean-sprouts', ('黄豆芽，洗净', 'Soybean sprouts, rinsed'), 2, 'cup', 'veg'), I('onion', '黄洋葱丝', 1, 'cup', 'veg'), GARLIC(2), I('salt', ('海盐（按口味加）', 'Sea salt (more to taste)'), 1, 'tsp'),
          I('fish-sauce', '鱼露', 1, 'tsp'), I('black-pepper', '黑胡椒', 0.25, 'tsp'), I('jalapeno', ('墨西哥辣椒片（可选）', 'Jalapeño slices (optional)'), 2, '片', 'veg'), I('green-onion', '葱花', 2, '根', 'veg')])],
    [('高汤、豆芽、洋葱、蒜和盐大火煮开，加鱼露、胡椒和辣椒。5 分钟后试一根豆芽，还脆就再煮 1 分钟。', 'Bring the broth, sprouts, onion, garlic and salt to a boil on high; add the fish sauce, pepper and jalapeño. After 5 minutes test a sprout and give it another minute if it’s still crisp.'),
     ('尝汤调盐，盛碗撒葱花。', 'Taste, adjust the salt, ladle into bowls and top with green onions.')],
    {'div': 4, 'items': [['anchovy_broth', 1920], ['bean_sprouts', 140], ['onion', 115], ['garlic', 18], ['fish_sauce', 6], ['green_onion', 20]]},
    ('清汤，建议配一份蛋白质。', 'A light soup; pair it with some protein.')))

# ---------- Birthday seaweed soup ----------
K('sm-birthday-seaweed-soup', '牛肉海带汤（生日汤）', 'Birthday seaweed soup', '미역국', 7, ('45–55 分钟 + 泡发', '45–55 min + soaking'),
  ('盐渍海带泡软冲洗，和牛肉末、蒜、鱼露、麻油先煮到水快收干，再分两次加水煮到海带软。', 'Salted seaweed soaked and rinsed, cooked down with ground beef, garlic, fish sauce and sesame oil until nearly dry, then simmered in two more additions of water until tender.'),
  bn('321–322', '原书 6–8 人份，按 7 人算。', 'The book serves 6–8; counted as 7.', RICE_NOTE), ['seaweed', 'beef', 'broth'],
  V([G('', [I('wakame', ('盐渍海带（两包各 10 oz）', 'Salted seaweed (two 10-oz packs)'), 20, 'oz', 'veg'), I('ground-beef', '牛肉末', 0.5, 'lb', 'meat'), GARLIC(2.5), I('fish-sauce', '鱼露', 2, 'tbsp'),
          I('sesame-oil', '麻油', 1, 'tsp'), I('salt', ('海盐（按口味加）', 'Sea salt (more to taste)'), 2.25, 'tsp'), I('black-pepper', '黑胡椒', 0.25, 'tsp'),
          I('water', ('水：1 杯 + 8 杯 + 7 杯（另备泡海带的水）', 'Water: 1 cup + 8 cups + 7 cups (plus water for soaking)'), 16, 'cup', 'other', 'x')])],
    [('盐渍海带用大碗水泡约 1 小时，冲洗。', 'Cover the salted seaweed with water in a big bowl, soak about an hour and rinse.'),
     ('海带、牛肉末、蒜、鱼露、麻油、盐、胡椒和第一份 1 杯水下锅大火煮约 10 分钟，到水差不多收干。', 'Put the seaweed, beef, garlic, fish sauce, sesame oil, salt, pepper and the first cup of water in a pot on high and boil about 10 minutes until most of it evaporates.'),
     ('加 8 杯水煮 10 分钟，再加 7 杯水煮 20–30 分钟到海带软；尝味调盐，配饭。', 'Add 8 cups water and boil 10 minutes, then the last 7 cups and boil 20–30 minutes until the seaweed is tender; adjust the salt and serve with rice.')],
    {'div': 7, 'items': [['wakame_salted', 567], ['ground_beef_85', 227], ['garlic', 23], ['fish_sauce', 36], ['sesame_oil', 4.5]]}))

# ---------- Red pepper paste stew with tofu ----------
K('sm-gochujang-tofu-stew', '辣酱豆腐锅（gochujang jjigae）', 'Red pepper paste stew with tofu', '고추장 찌개', 5, ('30–40 分钟', '30–40 min'),
  ('牛小排边角肉和土豆先用辣椒酱、辣椒调味酱和辣椒粉炒香，加水煮软土豆，放洋葱、西葫芦、蘑菇，最后加豆腐。', 'Short rib trimmings and potato sautéed in gochujang, dadaegi and gochugaru, boiled until the potato is tender, then onion, zucchini and mushrooms, and tofu at the end.'),
  bn('314–315', '原书 4–6 人份，按 5 人算。', 'The book serves 4–6; counted as 5.', RICE_NOTE), ['tofu', 'zucchini', 'chili'],
  V([G('', [I('short-rib', ('牛小排边角肉或其他带肥牛肉', 'Short rib trimmings or another fatty beef'), 4, 'oz', 'meat'), I('potato', '土豆丁', 0.5, 'cup', 'veg'), I('gochujang', '韩式辣酱', 3, 'tbsp'), DAD(2), GARLIC(1),
          I('gochugaru', '粗韩式辣椒粉', 1, 'tbsp'), I('sesame-oil', '麻油', 0.5, 'tsp'), I('black-pepper', '黑胡椒', 0.25, 'tsp'), I('onion', '黄洋葱丁', 0.5, 'cup', 'veg'), I('zucchini', '西葫芦丁', 0.5, 'cup', 'veg'),
          I('mushroom', ('杏鲍菇或平菇，切块', 'Trumpet or oyster mushrooms, chopped'), 0.5, 'cup', 'veg'), I('tofu', ('嫩或老豆腐，切 1 寸块', 'Medium or firm tofu, 1-inch cubes'), 19, 'oz', 'veg'), I('fish-sauce', '鱼露', 1, 'tbsp'),
          I('jalapeno', '墨西哥辣椒片', 3, '片', 'veg'), I('green-onion', '葱花', 4, '根', 'veg'), I('water', ('水（或牛肉高汤），分次加', 'Water (or beef broth), divided'), 4.5, 'cup', 'other', 'x')])],
    [('大火把牛肉和土豆跟辣椒酱、辣椒调味酱、蒜、辣椒粉、麻油和胡椒炒几分钟，加 ½ 杯水搅匀煮开。', 'Sauté the beef and potato over high heat with the gochujang, dadaegi, garlic, gochugaru, sesame oil and pepper for a few minutes; add ½ cup water and stir as it boils.'),
     ('煮到土豆软，加洋葱、西葫芦和蘑菇，倒 4 杯水滚 8–10 分钟到西葫芦软。', 'Boil until the potato is tender, stir in the onion, zucchini and mushrooms, add 4 cups water and boil 8–10 minutes until the zucchini is tender.'),
     ('加豆腐、鱼露和辣椒，滚起来后放葱花再煮 2–3 分钟；用鱼露调味。', 'Add the tofu, fish sauce and jalapeño, return to a boil, add the green onions and boil 2–3 minutes more; season with fish sauce.')],
    {'div': 5, 'items': [['beef_trim', 113], ['potato_raw', 75], ['gochujang', 55], ['dadaegi', 34], ['garlic', 9], ['gochugaru', 7], ['sesame_oil', 2], ['onion', 80], ['zucchini', 65], ['mushroom', 40], ['tofu', 540], ['fish_sauce', 18], ['green_onion', 40]]}))

# ---------- Kimchi soup ----------
K('sm-kimchi-soup', '泡菜清汤（kimchi guk）', 'Kimchi soup', '김치국', 4, ('25–35 分钟', '25–35 min'),
  ('老泡菜切细加泡菜汁和鳀鱼高汤大滚到泡菜透明，加洋葱和鱼露，比泡菜锅清淡。', 'Thinly sliced overripe kimchi and its brine boiled hard in anchovy broth until translucent, with onion and fish sauce; lighter than kimchi stew.'),
  bn('318', '4 人份。', 'Serves 4.', RICE_NOTE), ['kimchi', 'broth', 'onion'],
  V([G('', [I('kimchi', ('老白菜泡菜，切细', 'Overripe napa kimchi, thinly sliced'), 1.5, 'cup', 'veg'), I('kimchi-brine', ('泡菜汁（汤色淡可再加 1 汤匙）', 'Kimchi brine (plus 1 tbsp if pale)'), 3, 'tbsp', 'veg'), AB(6), GARLIC(1),
          I('onion', '黄洋葱丝', 1, 'cup', 'veg'), I('fish-sauce', '鱼露', 4.5, 'tsp'), I('green-onion', '葱花', 2, '根', 'veg')])],
    [('泡菜和泡菜汁先下锅，再加高汤和蒜；汤色太淡就再加 1 汤匙泡菜汁。', 'Put the kimchi and brine in the pot, then the broth and garlic; add another tablespoon of brine if it looks pale.'),
     ('大滚 15–20 分钟到泡菜软而透明，加洋葱和鱼露再滚 5–10 分钟，边煮边撇沫；放葱花关火。', 'Boil hard 15–20 minutes until the kimchi is tender and translucent, add the onion and fish sauce and boil 5–10 minutes more, skimming; stir in the green onions and turn off the heat.')],
    {'div': 4, 'items': [['kimchi', 225], ['anchovy_broth', 1440], ['garlic', 9], ['onion', 115], ['fish_sauce', 27], ['green_onion', 20]]},
    ('清汤，建议配一份蛋白质。', 'A light soup; pair it with some protein.')))

# ---------- Soybean soup with cabbage ----------
K('sm-doenjang-cabbage-soup', '白菜大酱汤', 'Soybean soup with cabbage', '배추국', 4, ('25–35 分钟', '25–35 min'),
  ('鳀鱼高汤化开大酱和蒜，加白菜煮软，再放洋葱、鱼露，可加豆芽、辣椒粉和辣椒。', 'Doenjang and garlic dissolved in anchovy broth, napa cabbage simmered tender with onion and fish sauce, optional sprouts, gochugaru and jalapeño.'),
  bn('319–320', '4 人份。', 'Serves 4.', RICE_NOTE), ['cabbage', 'doenjang', 'broth'],
  V([G('', [AB(6), I('doenjang', '韩式大酱', 2, 'tbsp'), GARLIC(4.5, 'tsp'), I('napa', ('白菜，切 1 寸片', 'Napa cabbage, 1-inch pieces'), 2, 'cup', 'veg'), I('soybean-sprouts', ('黄豆芽（可选）', 'Soybean sprouts (optional)'), 1, 'cup', 'veg'),
          I('onion', '黄洋葱丁', 0.5, 'cup', 'veg'), I('fish-sauce', '鱼露', 4.5, 'tsp'), I('gochugaru', ('粗辣椒粉（可选）', 'Coarse gochugaru (optional)'), 1.5, 'tsp'), I('jalapeno', ('墨西哥辣椒片（可选）', 'Jalapeño slices (optional)'), 3, '片', 'veg'),
          I('green-onion', '葱花', 0.5, 'cup', 'veg')])],
    [('高汤大火煮开，拌入大酱和蒜滚 7–8 分钟。', 'Bring the broth to a boil, stir in the doenjang and garlic and boil 7–8 minutes.'),
     ('放白菜滚 5 分钟，加洋葱、鱼露和可选的豆芽、辣椒粉、辣椒，再煮约 10 分钟到白菜软；放葱花上桌。', 'Add the cabbage and boil 5 minutes, then the onion, fish sauce and any sprouts, gochugaru and jalapeño; cook about 10 more minutes until tender and finish with green onions.')],
    {'div': 4, 'items': [['anchovy_broth', 1440], ['doenjang', 36], ['garlic', 14], ['napa', 150], ['bean_sprouts', 70], ['onion', 80], ['fish_sauce', 27], ['green_onion', 25]]},
    ('清汤，建议配一份蛋白质。', 'A light soup; pair it with some protein.')))

# ---------- Rice cake soup with dumplings ----------
K('sm-rice-cake-dumpling-soup', '年糕饺子汤（tteok mandu guk）', 'Rice cake soup with dumplings', '떡만두국', 4, ('35–45 分钟 + 高汤', '35–45 min + broth'),
  ('牛肉高汤煮年糕片和韩式饺子，加用蒜、鱼露和麻油拌过的熬汤牛肉，撒葱花、芝麻、海苔碎和蛋丝。', 'Beef broth with sliced rice cakes and mandu, plus the broth’s beef tossed with garlic, fish sauce and sesame oil, topped with green onions, sesame, crushed seaweed and egg ribbons.'),
  bn('323–324, 64', '4 人份。牛肉来自书里的快手牛肉高汤，这里按 8 oz 熟牛肉算。', 'Serves 4. The beef is the meat left from the book’s fast beef broth; counted as 8 oz cooked beef.'), ['rice-cake', 'dumpling', 'egg'],
  V([G(('汤', 'Soup'), [I('rice-cake', ('韩式年糕片', 'Sliced Korean rice cakes'), 24, 'oz', 'grain'), I('egg', '大鸡蛋', 2, '个', 'meat'), I('oil', ('植物油（煎蛋皮）', 'Neutral oil (for the egg)'), None, ''), I('beef-broth', '快手牛肉高汤', 8, 'cup'),
       I('mandu', ('韩式饺子（任意馅）', 'Korean dumplings (any filling)'), 20, '个', 'frozen'), I('green-onion', '葱花', 1, '把', 'veg'), I('sesame-seeds', '熟芝麻', 0.5, 'tsp'), I('black-pepper', '黑胡椒', 0.25, 'tsp'),
       I('nori', ('烤海苔，压碎（或拌饭料）', 'Roasted seaweed, crushed (or furikake)'), 1, '张')]),
     G(('牛肉', 'Beef'), [I('beef-shank', ('熬高汤剩下的熟牛肉', 'Cooked beef left from the broth'), 8, 'oz', 'meat', 'a'), GARLIC(2), I('fish-sauce', '鱼露', 1, 'tbsp'), I('sesame-oil', '麻油', 1, 'tsp'), I('salt', '海盐', 2, 'tsp'), I('black-pepper', '黑胡椒', 0.5, 'tsp')])],
    [('年糕泡水 15–20 分钟。另一碗把熟牛肉和蒜、鱼露、麻油、盐、胡椒拌匀腌 15–20 分钟。', 'Soak the rice cakes 15–20 minutes. In another bowl toss the cooked beef with the garlic, fish sauce, sesame oil, salt and pepper and leave 15–20 minutes.'),
     ('鸡蛋打散，小锅抹油中火摊成薄蛋皮，凝固后滑出切细丝。', 'Whisk the eggs, spread thinly in a lightly oiled small pan over medium, slide out when set and cut into thin strips.'),
     ('高汤大火煮开，放年糕煮 5–7 分钟到软，下饺子；饺子浮起来就放牛肉，再滚一两分钟，确认饺子熟透（按包装需要可再久一点）。', 'Bring the broth to a boil, add the rice cakes for 5–7 minutes until tender, then the dumplings; when they float add the beef and boil another minute or two until the dumplings are cooked through (longer if the package says).'),
     ('盛碗，撒葱花、芝麻、胡椒、海苔碎和蛋丝。', 'Ladle into bowls and top with green onions, sesame, pepper, crushed seaweed and egg ribbons.')],
    {'div': 4, 'items': [['rice_cake_tteok', 680], ['egg', 100], ['oil', 3], ['beef_broth', 1920], ['mandu', 500], ['green_onion', 40], ['nori', 3], ['beef_shank', 227], ['garlic', 18], ['fish_sauce', 18], ['sesame_oil', 4.5]]}),
  V([G(('汤', 'Soup'), [I('rice-cake', '韩式年糕片', 10, 'oz', 'grain'), I('egg', '大鸡蛋', 4, '个', 'meat'), I('beef-broth', '牛肉高汤', 8, 'cup'), I('mandu', '韩式饺子', 12, '个', 'frozen'),
       I('napa', ('白菜或小白菜', 'Napa cabbage or bok choy'), 3, 'cup', 'veg'), I('green-onion', '葱花', 1, '把', 'veg'), I('nori', '海苔碎', 1, '张')]),
     G(('牛肉', 'Beef'), [I('beef-shank', '熟牛腱或瘦牛肉', 10, 'oz', 'meat'), GARLIC(2), I('fish-sauce', '鱼露', 1, 'tbsp'), I('sesame-oil', '麻油', 1, 'tsp')])],
    [('年糕泡软；牛肉拌蒜、鱼露和麻油。', 'Soak the rice cakes; season the beef with garlic, fish sauce and sesame oil.'), ('蛋摊成蛋皮切丝（用不粘锅，不加油）。', 'Make the egg ribbons in a nonstick pan without oil.'),
     ('高汤煮年糕 5 分钟，加饺子和白菜，饺子浮起放牛肉。', 'Simmer the rice cakes 5 minutes, add the dumplings and cabbage, and add the beef when the dumplings float.'), ('撒葱花、海苔和蛋丝。', 'Top with green onions, seaweed and egg ribbons.')],
    {'div': 4, 'items': [['rice_cake_tteok', 283], ['egg', 200], ['beef_broth', 1920], ['mandu', 300], ['napa', 225], ['green_onion', 40], ['nori', 3], ['beef_shank', 283], ['garlic', 18], ['fish_sauce', 18], ['sesame_oil', 4.5]]},
    changes=[(('年糕', 'Rice cakes'), ('24 → 10 oz', '24 → 10 oz'), None), (('饺子', 'Dumplings'), ('20 → 12 个', '20 → 12'), None), (('加量', 'More'), ('牛肉 8 → 10 oz，蛋 2 → 4，+ 3 杯白菜', 'Beef 8 → 10 oz, eggs 2 → 4, + 3 cups cabbage'), (('蛋白质和菜补回饱腹感', 'Protein and greens keep it filling')))]))

# ---------- Spicy squid soup ----------
K('sm-spicy-squid-soup', '辣鱿鱼萝卜汤', 'Spicy squid soup', '오징어국', 4, ('30–40 分钟', '30–40 min'),
  ('白萝卜块和辣椒调味酱、辣椒酱、蒜在水里煮开，加洋葱、鱿鱼和豆芽煮 8–10 分钟，鱼露和葱收尾。', 'Korean radish boiled with dadaegi, gochujang and garlic, then onion, squid and sprouts for 8–10 minutes, finished with fish sauce and green onions.'),
  bn('325–326', '4 人份。', 'Serves 4.', RICE_NOTE), ['squid', 'radish', 'chili'],
  V([G('', [I('squid', ('整只鱿鱼，洗净', 'Whole squid, cleaned'), 2, 'lb', 'meat'), I('daikon', ('韩国白萝卜（约 1 个）', 'Korean radish (about 1 medium)'), 1, 'lb', 'veg'), DAD(5), GARLIC(2), I('gochujang', '韩式辣酱', 1, 'tbsp'),
          I('onion', ('黄洋葱，切 1 寸片', 'Yellow onion, 1-inch slices'), 1, 'cup', 'veg'), I('soybean-sprouts', ('黄豆芽（可选）', 'Soybean sprouts (optional)'), 1, 'cup', 'veg'), I('fish-sauce', '鱼露', 1, 'tbsp'),
          I('green-onion', '葱花', 3, '根', 'veg'), I('water', '水', 2.5, 'qt', 'other', 'x')])],
    [('鱿鱼划几刀切 1 寸块，萝卜也切 1 寸块。', 'Score the squid and cut it into 1-inch pieces; cut the radish into 1-inch pieces.'),
     ('水、萝卜、辣椒调味酱、蒜和辣椒酱大火煮开，加洋葱、鱿鱼和豆芽，滚 8–10 分钟到鱿鱼变白熟透。', 'Bring the water, radish, dadaegi, garlic and gochujang to a boil on high; add the onion, squid and sprouts and boil 8–10 minutes until the squid is opaque and cooked.'),
     ('加鱼露和葱花再滚 5–10 分钟到葱软，盛碗。', 'Add the fish sauce and green onions and boil 5–10 minutes more until the scallions soften; ladle into bowls.')],
    {'div': 4, 'items': [['squid', 907], ['daikon', 454], ['dadaegi', 85], ['garlic', 18], ['gochujang', 18], ['onion', 115], ['bean_sprouts', 70], ['fish_sauce', 18], ['green_onion', 30]]}))

# ---------- Soybean soup with spinach and clams ----------
K('sm-spinach-clam-doenjang-soup', '菠菜花蛤大酱汤', 'Soybean soup with spinach and clams', '시금치국', 4, ('40–50 分钟', '40–50 min'),
  ('花蛤泡盐水吐沙，鳀鱼高汤化开大酱、味噌、蒜和鱼露，放花蛤煮到开口，再放菠菜和葱。', 'Clams purged in salt water; anchovy broth seasoned with doenjang, miso, garlic and fish sauce; clams boiled until open, then spinach and green onions.'),
  bn('328–329', '4 人份。花蛤按带壳 2 磅、可食约 15% 算。', 'Serves 4. Clams counted at 2 lb in the shell, about 15% edible.', RICE_NOTE), ['clam', 'spinach', 'doenjang'],
  V([G('', [I('salt', ('海盐（泡花蛤）', 'Sea salt (for soaking the clams)'), 2, 'tsp'), I('water', ('泡花蛤用水', 'Water for soaking the clams'), 4, 'cup', 'other', 'x'), I('clams', ('带壳小花蛤', 'Shell-on baby clams'), 2, 'lb', 'meat'), AB(6),
          I('doenjang', '韩式大酱', 2, 'tbsp'), GARLIC(4.5, 'tsp'), I('fish-sauce', '鱼露', 4.5, 'tsp'), I('miso', ('味噌（红、白、黄都可以）', 'Miso (red, white or yellow)'), 1, 'tbsp'), I('onion', '黄洋葱丝', 0.5, 'cup', 'veg'),
          I('gochugaru', ('粗辣椒粉（可选）', 'Coarse gochugaru (optional)'), 1.5, 'tsp'), I('spinach', ('菠菜，洗净沥干', 'Spinach, washed and drained'), 6, 'cup', 'veg'), I('green-onion', ('葱，切 2 寸段', 'Green onions, 2-inch lengths'), 0.5, '把', 'veg')])],
    [('盐溶进泡花蛤的水里，花蛤泡 20 分钟，沥干刷洗冲净。', 'Dissolve the salt in the soaking water and soak the clams 20 minutes; drain, scrub and rinse.'),
     ('高汤大火煮开，拌入大酱、蒜、鱼露和味噌，滚 7–8 分钟。', 'Bring the stock to a boil on high, stir in the doenjang, garlic, fish sauce and miso and boil 7–8 minutes.'),
     ('放花蛤、洋葱和可选的辣椒粉，滚 7–8 分钟到花蛤开口，不开的扔掉；放菠菜和葱段再滚几分钟到菠菜软。', 'Add the clams, onion and optional gochugaru and boil 7–8 minutes until the clams open, discarding any that stay shut; add the spinach and green onions and boil a few minutes until tender.')],
    {'div': 4, 'items': [['clams', 140], ['anchovy_broth', 1440], ['doenjang', 36], ['garlic', 14], ['fish_sauce', 27], ['miso', 17], ['onion', 80], ['spinach', 180], ['green_onion', 30]]},
    ('清汤，建议配一份蛋白质。', 'A light soup; pair it with some protein.')))

# ---------- Beef and radish soup ----------
K('sm-beef-radish-soup', '牛肉萝卜汤（mu guk）', 'Beef and radish soup', '무우국', 4, ('35–45 分钟', '35–45 min'),
  ('牛小排薄片泡水去血，和萝卜片、洋葱、蒜、鱼露、盐和麻油先炒到变色，加水煮 15–20 分钟到萝卜软。', 'Thin slices of short rib soaked, sautéed with radish, onion, garlic, fish sauce, salt and sesame oil until they lose their pink, then boiled 15–20 minutes until the radish is tender.'),
  bn('331–332', '4 人份。', 'Serves 4.', RICE_NOTE), ['beef', 'radish', 'broth'],
  V([G('', [I('short-rib', ('牛小排边角肉，切 0.5 cm 薄片', 'Short rib trimmings, ¼-inch slices'), 0.5, 'lb', 'meat'), I('daikon', ('韩国白萝卜，去皮', 'Korean radish, peeled'), 0.75, 'lb', 'veg'), I('onion', '黄洋葱丝', 1, '个', 'veg'),
          GARLIC(1), I('fish-sauce', '鱼露', 1.5, 'tsp'), I('salt', '海盐', 1.5, 'tsp'), I('sesame-oil', '麻油', 1.5, 'tsp'), I('black-pepper', '黑胡椒', 0.5, 'tsp'), I('green-onion', ('葱，切 1 寸段', 'Green onions, 1-inch pieces'), 3, '根', 'veg'),
          I('water', ('水：泡肉 1 杯 + 煮汤 5 杯', 'Water: 1 cup to soak + 5 cups for the soup'), 6, 'cup', 'other', 'x')])],
    [('牛肉泡冷水 10–15 分钟，冲洗擦干。萝卜切 1 寸见方、约 0.5 cm 厚的片放进锅里。', 'Soak the beef in the cold water 10–15 minutes, rinse and pat dry. Cut the radish into 1-inch squares about ¼ inch thick and put them in the pot.'),
     ('萝卜上加洋葱、牛肉、蒜、鱼露、盐、麻油和胡椒，大火炒到牛肉不再粉红；加 5 杯水煮 15–20 分钟到萝卜软，撇掉浮油。', 'Add the onion, beef, garlic, fish sauce, salt, sesame oil and pepper and sauté on high until the beef loses its pink; add the 5 cups water and boil 15–20 minutes until the radish is tender, skimming fat.'),
     ('盛碗，撒葱段。', 'Ladle into bowls and scatter the green onions.')],
    {'div': 4, 'items': [['beef_trim', 227], ['daikon', 340], ['onion', 150], ['garlic', 9], ['fish_sauce', 9], ['sesame_oil', 7], ['green_onion', 30]]}))

done()
print('ok')
