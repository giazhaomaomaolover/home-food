import sys; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib2 import *

CR = 'Monica Lee《Sohn-mat》'
def bn(pages, serves_zh, serves_en, extra=('', '')):
    return (f'出自 Monica Lee《Sohn-mat》第 {pages} 页（从 Sohn-mat 网站整理）。{serves_zh}{extra[0]}',
            f'From Monica Lee’s Sohn-mat, pp. {pages} (via the Sohn-mat site). {serves_en}{(" " + extra[1]) if extra[1] else ""}')
def K(id, zh, en, ko, base, time, blurb, note, hero, orig, light=None):
    R(id, zh, f'{en} ({ko})', ('韩式', 'Korean'), 'M', CR, SM, 'sohnmat-' + id, base, time, blurb, note, hero, orig, light)

GARLIC = lambda q, u='tbsp': I('garlic', ('蒜泥', 'Blended garlic'), q, u, 'veg')
GINGER = lambda q, u='tsp': I('ginger', ('姜泥', 'Blended ginger'), q, u, 'veg')
SOJ = lambda q, u='cup': I('seasoned-soy', ('调味酱油（书里的基础酱油，可用酱油 + 少许糖和水代替）', 'Seasoned soy sauce (the book’s base; soy sauce with a little sugar and water works)'), q, u)
RPM = lambda q, u='cup': I('red-pepper-marinade', ('辣味腌酱（书里的基础酱：辣椒调味酱 + 糖浆 + 辣椒酱等）', 'Spicy red pepper marinade (the book’s base of dadaegi, syrup and gochujang)'), q, u)
DAD = lambda q, u='tbsp': I('dadaegi', ('辣椒调味酱（dadaegi）', 'Dadaegi seasoned red pepper paste'), q, u)
GOCHU_SAUCE = G(('拌饭辣酱', 'Bibimbap gochujang sauce'), [I('gochujang', '韩式辣酱', 1, 'cup'), I('sugar', '白糖', 0.5, 'cup'), I('rice-wine', '料理米酒', 0.25, 'cup'), I('water', '水', 0.25, 'cup', 'other', 'x')])

# ---------- Kimchi fried rice ----------
K('sm-kimchi-fried-rice', '泡菜炒饭', 'Kimchi fried rice', '김치 볶음밥', 4, ('25–35 分钟', '25–35 min'),
  ('先煎蛋，培根和蒜煎脆，用培根油炒葱和老泡菜，再拌进米饭、麻油和鱼露，每碗盖一个蛋。', 'Eggs fried first, bacon and garlic crisped, then green onions and overripe kimchi fried in the bacon fat with rice, sesame oil and fish sauce; an egg on every bowl.'),
  bn('248–249', '4 人份。', 'Serves 4.'), ['kimchi', 'rice', 'egg'],
  V([G('', [I('oil', '植物油', 2, 'tbsp'), I('egg', '大鸡蛋', 4, '个', 'meat'), I('bacon', '烟熏培根', 4, '片', 'meat'), I('kimchi', ('泡菜（最好是老泡菜）', 'Kimchi, preferably overripe'), 1.5, 'cup', 'veg'),
          I('garlic', '蒜泥', 1, 'tsp', 'veg'), I('green-onion', ('葱，切碎', 'Green onions, chopped'), 1, '把', 'veg'), I('rice', '熟短粒米饭', 4, 'cup', 'grain'), I('sesame-oil', '麻油', 1, 'tbsp'),
          I('fish-sauce', '鱼露', 0.5, 'tsp'), I('sesame-seeds', '熟芝麻', 1, 'tbsp')])],
    [('平底锅中火热油，煎蛋到蛋白凝固、蛋黄按喜好，盛出。', 'Heat the oil over medium and fry the eggs until the whites set and the yolks are how you like them; set aside.'),
     ('培根和泡菜切小块。大火煎培根 1–2 分钟，加蒜煎到培根脆，培根和蒜盛到厨房纸上，锅里留油。', 'Cut the bacon and kimchi small. Render the bacon over high heat 1–2 minutes, add the garlic and fry until crisp; move both to a paper towel and keep the fat in the pan.'),
     ('用培根油炒大部分葱花，加泡菜炒 3–5 分钟，拌入米饭、麻油和鱼露。', 'Sauté most of the green onions in the fat, add the kimchi for 3–5 minutes, then fold in the rice, sesame oil and fish sauce.'),
     ('培根和蒜倒回去拌匀，分碗，撒剩下的葱花和芝麻，每碗放一个煎蛋。', 'Toss the bacon and garlic back in, divide into bowls and top with the rest of the green onions, sesame seeds and an egg each.')],
    {'div': 4, 'items': [['oil', 20], ['egg', 200], ['bacon_raw', 110], ['kimchi', 225], ['garlic', 5], ['green_onion', 60], ['rice_cooked', 640], ['sesame_oil', 13], ['fish_sauce', 3], ['sesame_seeds', 9]]},
    ('煎蛋的油按一半吸进去算；培根按生重 110 g、出油后约一半。', 'Half the frying oil counted; bacon counted at 110 g raw.')),
  V([G('', [I('oil', '植物油', 2, 'tsp'), I('egg', '大鸡蛋', 4, '个', 'meat'), I('turkey-bacon', ('火鸡培根', 'Turkey bacon'), 4, '片', 'meat'), I('kimchi', '老泡菜', 2, 'cup', 'veg'),
          I('garlic', '蒜泥', 1, 'tsp', 'veg'), I('green-onion', '葱花', 1, '把', 'veg'), I('rice', '熟短粒米饭', 3, 'cup', 'grain'), I('edamame', ('毛豆或豌豆', 'Edamame or peas'), 1, 'cup', 'frozen'),
          I('sesame-oil', '麻油', 2, 'tsp'), I('fish-sauce', '鱼露', 0.5, 'tsp'), I('sesame-seeds', '熟芝麻', 1, 'tsp')])],
    [('不粘锅用 1 小匙油煎蛋，盛出。', 'Fry the eggs in a nonstick pan with 1 tsp oil; set aside.'), ('火鸡培根切小块煎香，加蒜，盛出。', 'Crisp the chopped turkey bacon with the garlic; set aside.'),
     ('剩下 1 小匙油炒葱和泡菜 3–5 分钟，加毛豆、米饭、麻油和鱼露炒匀。', 'In the remaining 1 tsp oil fry the green onions and kimchi 3–5 minutes, then add the edamame, rice, sesame oil and fish sauce.'),
     ('培根倒回，分碗，每碗一个蛋。', 'Return the bacon, divide and top each bowl with an egg.')],
    {'div': 4, 'items': [['oil', 9], ['egg', 200], ['turkey_bacon', 60], ['kimchi', 300], ['garlic', 5], ['green_onion', 60], ['rice_cooked', 480], ['edamame', 150], ['sesame_oil', 9], ['fish_sauce', 3], ['sesame_seeds', 3]]},
    changes=[(('培根', 'Bacon'), ('烟熏培根 → 火鸡培根', 'Smoked bacon → turkey bacon'), None), (('米饭', 'Rice'), ('4 杯 → 3 杯 + 1 杯毛豆', '4 cups → 3 cups + 1 cup edamame'), None),
             (('油', 'Oil'), ('2 汤匙 → 2 小匙，麻油减到 2 小匙', '2 tbsp → 2 tsp; sesame oil 2 tsp'), None), (('泡菜', 'Kimchi'), ('1½ → 2 杯', '1½ → 2 cups'), (('更多体积，味道更足', 'More volume and flavor')))]))

# ---------- Rice noodle japchae ----------
K('sm-rice-noodle-japchae', '米粉版杂菜', 'Rice noodle japchae', '잡채', 4, ('25–35 分钟 + 泡粉', '25–35 min + soaking'),
  ('书里用扁米粉代替红薯粉：洋葱、胡萝卜、两种卷心菜、西兰花和花菜依次炒，米粉拌调味酱油、蒜和糖，最后加蘑菇、韭菜和彩椒。',
   'The book swaps sweet potato noodles for flat rice noodles: onion, carrot, two cabbages, broccoli and cauliflower stir-fried in turn, the noodles tossed with seasoned soy, garlic and sugar, then mushrooms, chives and bell pepper.'),
  bn('265–267', '4 人份。', 'Serves 4.'), ['noodles', 'cabbage', 'carrot'],
  V([G('', [I('oil', '植物油', 2, 'tbsp'), I('onion', ('黄洋葱丝', 'Yellow onion, sliced'), 1, 'cup', 'veg'), I('carrot', ('胡萝卜，切薄片', 'Carrot, thinly sliced'), 1, 'cup', 'veg'), I('salt', '海盐', None, ''),
          I('cabbage', ('绿卷心菜丝', 'Green cabbage, shredded'), 1, 'cup', 'veg'), I('red-cabbage', ('紫甘蓝丝', 'Red cabbage, shredded'), 1, 'cup', 'veg'), I('broccoli', '西兰花小朵', 0.5, 'cup', 'veg'),
          I('cauliflower', '花菜小朵', 0.5, 'cup', 'veg'), I('rice-noodles', ('扁米粉（干）', 'Thin flat rice noodles (dry)'), 16, 'oz', 'grain'), SOJ(0.5), GARLIC(4.5, 'tsp'), I('sugar', '白糖', 1, 'tbsp'),
          I('mushroom', ('蘑菇片', 'Mushrooms, sliced'), 1, 'cup', 'veg'), I('chives', ('韭菜', 'Korean or Chinese chives'), 0.5, 'cup', 'veg'), I('bell-pepper', ('彩椒丝', 'Bell pepper, sliced'), 0.5, 'cup', 'veg'),
          I('sesame-oil', '麻油', 3, 'tbsp'), I('rice-wine', '料理米酒', 2, 'tbsp'), I('black-pepper', '黑胡椒', 1, 'tsp'), I('sesame-seeds', '熟芝麻', 2, 'tbsp')])],
    [('米粉泡水约 2 小时（或按包装），沥干。', 'Soak the noodles about 2 hours (or as the packet says) and drain well.'),
     ('大锅大火，一半油炒洋葱、胡萝卜加一撮盐 2–3 分钟；加两种卷心菜、剩下的油和一撮盐炒 1 分钟；再加西兰花、花菜和一点盐炒 2–3 分钟。', 'Over high heat, cook the onion and carrot in half the oil with a pinch of salt for 2–3 minutes; add both cabbages, the rest of the oil and more salt for a minute; then broccoli, cauliflower and a little salt for 2–3 minutes.'),
     ('锅中间腾出空位，放米粉，拌调味酱油、蒜泥和糖，和蔬菜拌匀，再加蘑菇、韭菜和彩椒。', 'Clear the center, add the noodles and toss with the seasoned soy, garlic and sugar; mix in the vegetables, then the mushrooms, chives and pepper.'),
     ('翻炒约 30 秒后加麻油、料理米酒和黑胡椒，炒到汤汁收干裹住米粉，撒芝麻趁热吃。', 'After about 30 seconds add the sesame oil, rice wine and pepper and stir-fry until the liquid is gone and the sauce coats the noodles; scatter sesame seeds and serve hot.')],
    {'div': 4, 'items': [['oil', 27], ['onion', 115], ['carrot', 110], ['cabbage', 140], ['broccoli', 45], ['cauliflower', 50], ['rice_noodles_dry', 454], ['seasoned_soy', 125], ['garlic', 22], ['sugar', 12],
                         ['mushroom', 70], ['chives', 25], ['bell_pepper', 45], ['sesame_oil', 40], ['rice_wine', 30], ['sesame_seeds', 18]]}),
  V([G('', [I('oil', '植物油', 1, 'tbsp'), I('onion', '黄洋葱丝', 1, 'cup', 'veg'), I('carrot', '胡萝卜薄片', 1, 'cup', 'veg'), I('cabbage', ('绿卷心菜和紫甘蓝丝', 'Green and red cabbage, shredded'), 3, 'cup', 'veg'),
          I('broccoli', ('西兰花和花菜', 'Broccoli and cauliflower'), 1.5, 'cup', 'veg'), I('rice-noodles', ('扁米粉（干）', 'Flat rice noodles (dry)'), 8, 'oz', 'grain'), I('chicken-breast', ('鸡胸或瘦牛肉丝', 'Chicken breast or lean beef strips'), 12, 'oz', 'meat'),
          SOJ(0.5), GARLIC(4.5, 'tsp'), I('sugar', '白糖', 1, 'tsp'), I('mushroom', '蘑菇片', 2, 'cup', 'veg'), I('chives', '韭菜', 0.5, 'cup', 'veg'), I('bell-pepper', '彩椒丝', 0.5, 'cup', 'veg'),
          I('sesame-oil', '麻油', 1, 'tbsp'), I('rice-wine', '料理米酒', 2, 'tbsp'), I('sesame-seeds', '熟芝麻', 1, 'tbsp')])],
    [('米粉泡软沥干。', 'Soak and drain the noodles.'), ('肉丝用 1 汤匙调味酱油抓一下，用一半的油大火炒熟盛出。', 'Toss the meat with 1 tbsp of the seasoned soy and stir-fry in half the oil until cooked; set aside.'),
     ('剩下的油依次炒洋葱胡萝卜、卷心菜、西兰花花菜（菜量加倍）。', 'In the rest of the oil cook the onion and carrot, cabbages, then broccoli and cauliflower (twice the vegetables).'),
     ('加米粉、剩下的酱油、蒜和糖拌匀，再加蘑菇、韭菜、彩椒和肉。', 'Add the noodles with the remaining soy, garlic and sugar, then the mushrooms, chives, pepper and meat.'),
     ('加麻油和米酒炒到收汁，撒芝麻。', 'Add the sesame oil and rice wine and toss until glossy; finish with sesame seeds.')],
    {'div': 4, 'items': [['oil', 14], ['onion', 115], ['carrot', 110], ['cabbage', 210], ['broccoli', 70], ['cauliflower', 70], ['rice_noodles_dry', 227], ['chicken_breast', 340], ['seasoned_soy', 125], ['garlic', 22], ['sugar', 4],
                         ['mushroom', 140], ['chives', 25], ['bell_pepper', 45], ['sesame_oil', 13], ['rice_wine', 30], ['sesame_seeds', 9]]},
    changes=[(('米粉', 'Noodles'), ('16 oz → 8 oz', '16 → 8 oz'), None), (('加蛋白质', 'Add protein'), ('+ 12 oz 鸡胸或瘦牛肉丝', '+ 12 oz chicken or lean beef'), (('原版没有肉', 'The original has no meat'))),
             (('蔬菜', 'Vegetables'), ('卷心菜、西兰花花菜和蘑菇加倍', 'Double the cabbage, broccoli, cauliflower and mushrooms'), None), (('油和糖', 'Oil and sugar'), ('植物油 2 → 1 汤匙，麻油 3 → 1 汤匙，糖 1 汤匙 → 1 小匙', 'Oil 2 → 1 tbsp, sesame oil 3 → 1 tbsp, sugar 1 tbsp → 1 tsp'), None)]))

# ---------- Bulgogi ----------
BULG_MAR = [I('water', ('腌汁用水', 'Water for the marinade'), 1, 'cup', 'other', 'x'), I('onion', ('黄洋葱丝', 'Yellow onion, thinly sliced'), 0.5, '个', 'veg'), I('soy-sauce', '酱油', 1, 'cup'), I('sugar', '白糖', 1, 'cup'),
            GARLIC(0.25, 'cup'), I('corn-syrup', '玉米糖浆', 0.25, 'cup'), I('kiwi', ('小奇异果，去皮压泥过滤', 'Small kiwi, peeled, mashed and strained'), 1, '个', 'veg'), I('sesame-oil', '麻油', 2, 'tbsp'),
            I('black-pepper', '黑胡椒', 1.5, 'tsp'), GINGER(0.5)]
K('sm-bulgogi', '烤牛肉（bulgogi）', 'Bulgogi', '불고기', 6, ('15–25 分钟 + 泡水和腌制', '15–25 min + soaking and marinating'),
  ('薄切牛肉先泡两轮冷水去血水，再用酱油、糖、蒜、奇异果泥和麻油腌至少 3 小时，大火烤。', 'Thin-sliced beef soaked twice in cold water, marinated at least 3 hours in soy, sugar, garlic, kiwi and sesame oil, then grilled hot.'),
  bn('284–285', '原书 4–6 人份（4 磅牛肉），按 6 人算。腌汁只算吸进去的约三成。', 'The book serves 4–6 with 4 lb beef; counted as 6. Only about a third of the marinade is counted as absorbed.'), ['beef', 'onion', 'sesame'],
  V([G(('牛肉', 'Beef'), [I('ribeye', ('薄切牛肉（肋眼、上脑或去骨牛小排）', 'Thin-sliced beef (rib eye, chuck roll or boneless short rib)'), 4, 'lb', 'meat'), I('water', ('浸泡用冷水', 'Cold water for soaking'), None, '', 'other', 'x')]),
     G(('腌汁', 'Marinade'), BULG_MAR), G('', [I('green-onion', '葱花', 2, '根', 'veg'), I('sesame-seeds', '熟芝麻', 0.5, 'tsp')])],
    [('牛肉泡冷水冷藏至少 2 小时，沥干冲洗，换新冷水再泡 2 小时，再冲洗沥干。', 'Cover the beef with cold water and refrigerate at least 2 hours; drain, rinse, and repeat with fresh water for 2 more hours. Rinse and drain.'),
     ('腌汁材料全部拌匀，牛肉平铺进去，冷藏至少 3 小时或过夜。', 'Stir the marinade together, lay the beef flat in it and refrigerate at least 3 hours or overnight.'),
     ('烤架大火预热，分批每面烤几分钟到熟，撒葱花和芝麻。', 'Heat the grill on high and cook in batches a few minutes a side; scatter green onions and sesame seeds.')],
    {'div': 6, 'items': [['ribeye', 1814], ['onion', 25], ['light_soy', 85], ['sugar', 65], ['garlic', 20], ['corn_syrup', 26], ['kiwi', 25], ['sesame_oil', 9], ['green_onion', 20]]}),
  V([G(('牛肉', 'Beef'), [I('sirloin', ('薄切瘦牛肉（西冷或牛霖）', 'Thin-sliced lean beef (sirloin or round)'), 2, 'lb', 'meat')]),
     G(('腌汁（减半，糖减量）', 'Marinade (halved, less sugar)'), [I('water', '水', 0.5, 'cup', 'other', 'x'), I('onion', '黄洋葱丝', 0.5, '个', 'veg'), I('soy-sauce', '低钠酱油', 0.5, 'cup'), I('sugar', '白糖', 3, 'tbsp'),
       GARLIC(2), I('kiwi', ('奇异果泥（嫩肉）', 'Kiwi, mashed (tenderizes)'), 1, '个', 'veg'), I('sesame-oil', '麻油', 1, 'tbsp'), I('black-pepper', '黑胡椒', 1, 'tsp'), GINGER(0.5)]),
     G('', [I('lettuce', ('生菜叶（包着吃）', 'Lettuce leaves for wrapping'), 1, '颗', 'veg'), I('green-onion', '葱花', 2, '根', 'veg')])],
    [('牛肉泡水两轮（同原版）。', 'Soak the beef twice as in the original.'), ('减量腌汁拌匀，牛肉腌 3 小时到过夜；奇异果帮瘦肉变嫩。', 'Marinate in the reduced marinade 3 hours to overnight; the kiwi keeps the lean beef tender.'),
     ('大火分批快烤，别烤老；用生菜包着吃。', 'Grill hot and fast in batches so it doesn’t toughen; eat wrapped in lettuce.')],
    {'div': 6, 'items': [['sirloin', 907], ['onion', 25], ['light_soy', 45], ['sugar', 12], ['garlic', 10], ['kiwi', 25], ['sesame_oil', 5], ['salad_greens', 200], ['green_onion', 20]]},
    changes=[(('牛肉', 'Beef'), ('4 lb 肋眼 → 2 lb 瘦西冷，6 人分', '4 lb rib eye → 2 lb lean sirloin for 6'), (('每人约 150 g 熟肉', 'About 150 g cooked per person'))), (('腌汁', 'Marinade'), ('减半；去掉玉米糖浆，糖 1 杯 → 3 汤匙', 'Halved; no corn syrup, sugar 1 cup → 3 tbsp'), None),
             (('配菜', 'To serve'), ('+ 生菜包肉', '+ lettuce wraps'), None)]))

# ---------- Stone pot bibimbap with mixed vegetables ----------
K('sm-stone-pot-bibimbap', '石锅拌饭（什锦蔬菜）', 'Stone pot bibimbap with mixed vegetables', '돌판 비빔밥', 4, ('60–75 分钟', '60–75 min'),
  ('腌牛肉、焯黄豆芽和紫甘蓝、分别炒胡萝卜萝卜西葫芦、生黄瓜、煎豆腐，围着米饭在热石锅里烘出锅巴，打蛋，配拌饭辣酱。',
   'Marinated beef, blanched sprouts and red cabbage, separately sautéed carrot, radish and zucchini, raw cucumber and seared tofu around rice crisped in hot stone pots, with eggs and gochujang sauce.'),
  bn('252–256', '4 人份（两个石锅）。辣酱按每人 2 汤匙算。', 'Serves 4 (two stone pots). Sauce counted at 2 tbsp per person.'), ['rice', 'beef', 'egg'],
  V([G(('牛肉', 'Beef'), [I('ribeye', ('薄切肋眼，切 1 cm 块', 'Thin rib eye, ½-inch pieces'), 7, 'oz', 'meat'), I('soy-sauce', '酱油', 1, 'tsp'), GARLIC(1, 'tsp'), I('sesame-oil', '麻油', 1, 'tsp'),
       I('sugar', '白糖', 1, 'tsp'), I('rice-wine', '料理米酒', 1, 'tsp'), I('black-pepper', '黑胡椒', 0.25, 'tsp')]),
     G(('蔬菜、豆腐和饭', 'Vegetables, tofu and rice'), [I('tofu', ('嫩或老豆腐', 'Medium or firm tofu'), 9.5, 'oz', 'veg'), I('soybean-sprouts', ('黄豆芽，洗净', 'Soybean sprouts, rinsed'), 1, 'cup', 'veg'),
       I('red-cabbage', ('小紫甘蓝', 'Small red cabbage'), 0.25, '颗', 'veg'), I('carrot', '中等胡萝卜', 1, '根', 'veg'), I('daikon', ('小韩国白萝卜', 'Small Korean radish'), 1, '个', 'veg'), I('zucchini', '大西葫芦', 0.5, '个', 'veg'),
       I('cucumber', '小黄瓜', 3, '根', 'veg'), GARLIC(1, 'tsp'), I('oil', ('植物油（炒菜和煎）', 'Neutral oil (sautéing and frying)'), 5.5, 'tsp'), I('salt', '海盐', 0.5, 'tsp'), I('egg', '鸡蛋', 2, '个', 'meat'),
       I('sesame-oil', ('麻油（石锅用）', 'Toasted sesame oil (for the pots)'), 2, 'tbsp'), I('rice', '熟短粒米饭', 4, 'cup', 'grain'), I('kelp', ('炸海带（twigak）', 'Fried sea kelp (twigak)'), 1, 'cup', 'pantry'),
       I('lettuce', ('绿叶生菜，切细丝', 'Green leaf lettuce, in ribbons'), 2, '颗', 'veg'), I('seasoned-seaweed', ('调味海苔丝或拌饭料', 'Seasoned shredded seaweed or furikake'), 0.5, 'cup')]), GOCHU_SAUCE],
    [('牛肉用酱油、蒜、麻油、糖、米酒和胡椒腌 15–20 分钟，同时备菜；豆腐擦干。', 'Coat the beef in soy, garlic, sesame oil, sugar, rice wine and pepper for 15–20 minutes while you prep; pat the tofu dry.'),
     ('1 杯水煮豆芽 3 分钟（还有生味就多煮 2–4 分钟），冲凉沥干。另烧一锅加了盐和油的水，紫甘蓝丝焯 30 秒，冲凉沥干。', 'Boil the sprouts in 1 cup water 3 minutes (2–4 more if they still smell raw), cool and drain. In fresh salted, oiled boiling water, blanch the cabbage 30 seconds, rinse cold and drain.'),
     ('胡萝卜、萝卜、西葫芦和黄瓜切火柴丝。胡萝卜大火加 ½ 小匙油和一撮盐炒 20–30 秒；萝卜和西葫芦分别用 1 小匙油、½ 小匙蒜和 ¼ 小匙盐炒；黄瓜生用，各样分开放。', 'Cut the carrot, radish, zucchini and cucumber into matchsticks. Sauté the carrot over high heat with ½ tsp oil and a pinch of salt 20–30 seconds; do the radish and zucchini separately with 1 tsp oil, ½ tsp garlic and ¼ tsp salt each. Keep the cucumber raw and everything separate.'),
     ('1 汤匙油把豆腐两面煎黄，放凉切 1 cm 片。擦锅，大火炒牛肉。再擦锅，几滴油煎两个太阳蛋。', 'Brown the tofu on both sides in 1 tbsp oil, cool and cut into ½-inch slices. Wipe the pan and sear the beef over high heat; wipe again and fry the eggs sunny side up in a few drops of oil.'),
     ('辣酱、糖、米酒和水拌匀放旁边。', 'Stir the gochujang, sugar, rice wine and water together and keep it by the stove.'),
     ('石锅大火烧 5–7 分钟，每锅转一圈 1 汤匙麻油。米饭压进碗里倒扣进石锅，周围摆豆芽、紫甘蓝、胡萝卜、萝卜、西葫芦、黄瓜、豆腐、牛肉和海带，烘 10–15 分钟到底部起锅巴。', 'Heat the pots on high 5–7 minutes and swirl in 1 tbsp sesame oil each. Pack the rice into two bowls and turn a mound into each pot; arrange the sprouts, cabbage, carrot, radish, zucchini, cucumber, tofu, beef and kelp around it and cook 10–15 minutes until crisp underneath.'),
     ('小心把石锅移到垫子上，放生菜丝、蛋、海苔丝和一点麻油，配辣酱上桌自己拌。用普通碗的话不用烘锅巴，每碗一个煎蛋。', 'Move the pots to trivets, add the lettuce, an egg, seaweed and a little sesame oil, and serve with the sauce to mix at the table. For ordinary bowls skip the crisping and give each bowl a fried egg.')],
    {'div': 4, 'items': [['ribeye', 200], ['light_soy', 5], ['garlic', 8], ['sesame_oil', 31], ['sugar', 4], ['tofu', 270], ['bean_sprouts', 100], ['cabbage', 150], ['carrot', 60], ['daikon', 150], ['zucchini', 100],
                         ['cucumber', 200], ['oil', 25], ['egg', 100], ['rice_cooked', 640], ['salad_greens', 120], ['nori', 10], ['gochujang', 75], ['sugar', 25]]},
    ('炸海带未计入。', 'Fried kelp not counted.')),
  V([G(('牛肉', 'Beef'), [I('sirloin', ('瘦牛肉（西冷），切小块', 'Lean beef (sirloin), small pieces'), 7, 'oz', 'meat'), I('soy-sauce', '酱油', 1, 'tsp'), GARLIC(1, 'tsp'), I('sesame-oil', '麻油', 1, 'tsp'), I('rice-wine', '料理米酒', 1, 'tsp')]),
     G(('蔬菜、豆腐和饭', 'Vegetables, tofu and rice'), [I('tofu', '老豆腐', 9.5, 'oz', 'veg'), I('soybean-sprouts', '黄豆芽', 1.5, 'cup', 'veg'), I('red-cabbage', '紫甘蓝丝', 1, 'cup', 'veg'), I('carrot', '胡萝卜', 1, '根', 'veg'),
       I('daikon', '韩国白萝卜', 1, '个', 'veg'), I('zucchini', '西葫芦', 1, '个', 'veg'), I('cucumber', '小黄瓜', 3, '根', 'veg'), I('oil', '植物油', 2, 'tsp'), I('egg', '鸡蛋', 4, '个', 'meat'),
       I('sesame-oil', '麻油', 2, 'tsp'), I('rice', '熟短粒米饭', 2.5, 'cup', 'grain'), I('lettuce', '生菜丝', 2, '颗', 'veg')]),
     G(('辣酱（少糖）', 'Sauce (less sugar)'), [I('gochujang', '韩式辣酱', 0.5, 'cup'), I('rice-vinegar', '米醋', 2, 'tbsp'), I('water', '水', 2, 'tbsp', 'other', 'x'), I('sesame-oil', '麻油', 1, 'tsp')])],
    [('瘦牛肉腌 15 分钟。', 'Marinate the lean beef 15 minutes.'), ('豆芽和紫甘蓝焯水；胡萝卜、萝卜、西葫芦用不粘锅少油快炒（菜量加大）。', 'Blanch the sprouts and cabbage; quick-sauté the carrot, radish and zucchini in a nonstick pan with very little oil (more vegetables).'),
     ('豆腐用不粘锅干煎，牛肉大火快炒，每人煎一个蛋。', 'Dry-sear the tofu, sear the beef and fry an egg per person.'), ('辣酱换成辣酱 + 米醋 + 水，不放糖。', 'Make the sauce with gochujang, vinegar and water, no sugar.'),
     ('普通碗装：较少米饭打底，蔬菜铺满，蛋放上，自己加酱拌。', 'Serve in regular bowls: less rice underneath, plenty of vegetables, an egg on top and sauce to taste.')],
    {'div': 4, 'items': [['sirloin', 200], ['light_soy', 5], ['garlic', 5], ['sesame_oil', 18], ['tofu', 270], ['bean_sprouts', 150], ['cabbage', 90], ['carrot', 60], ['daikon', 150], ['zucchini', 200], ['cucumber', 200],
                         ['oil', 9], ['egg', 200], ['rice_cooked', 400], ['salad_greens', 120], ['gochujang', 60]]},
    changes=[(('米饭', 'Rice'), ('4 杯 → 2½ 杯', '4 → 2½ cups'), None), (('锅巴', 'Crisp rice'), ('不用石锅烘，省 2 汤匙麻油', 'Skip the stone-pot crisping, saving 2 tbsp sesame oil'), None), (('牛肉', 'Beef'), ('肋眼 → 西冷', 'Rib eye → sirloin'), None),
             (('辣酱', 'Sauce'), ('去掉糖，用米醋提味', 'No sugar; rice vinegar instead'), None), (('蛋', 'Eggs'), ('2 → 4（每人一个）', '2 → 4 (one each)'), None)]))

# ---------- Stone pot bibimbap with tofu and kimchi ----------
K('sm-tofu-kimchi-bibimbap', '豆腐泡菜石锅拌饭', 'Stone pot bibimbap with tofu and kimchi', '두부 김치 돌판 비빔밥', 4, ('40–50 分钟', '40–50 min'),
  ('白菜泡菜加麻油和糖炒软，豆腐四面煎黄切片，围着米饭在石锅里烘锅巴，加生菜丝、煎蛋和海苔，配拌饭辣酱。', 'Napa kimchi softened with sesame oil and sugar and seared tofu slices around rice crisped in stone pots, with lettuce, fried eggs, seaweed and gochujang sauce.'),
  bn('258–260', '4 人份（两个石锅）。辣酱按每人 2 汤匙算。', 'Serves 4 (two stone pots). Sauce counted at 2 tbsp per person.'), ['tofu', 'kimchi', 'rice'],
  V([G(('饭和配料', 'Rice and toppings'), [I('kimchi', ('白菜泡菜，切 1 cm', 'Napa kimchi, ½-inch pieces'), 2, 'cup', 'veg'), I('sesame-oil', '麻油（分次用）', 7, 'tsp'), I('sugar', '白糖', 1, 'tsp'),
       I('oil', '植物油', 1, 'tbsp'), I('tofu', ('嫩或老豆腐，沥干', 'Medium or firm tofu, drained'), 19, 'oz', 'veg'), I('rice', '熟短粒米饭', 4, 'cup', 'grain'), I('egg', '鸡蛋', 2, '个', 'meat'),
       I('lettuce', ('绿叶生菜，切细丝', 'Green leaf lettuce, in ribbons'), 2, '颗', 'veg'), I('seasoned-seaweed', ('调味海苔丝或拌饭料', 'Seasoned shredded seaweed or furikake'), 0.5, 'cup'), I('water', ('炒泡菜用水', 'Water for the kimchi'), 0.25, 'cup', 'other', 'x')]),
     GOCHU_SAUCE],
    [('泡菜、1 小匙麻油、糖和水下锅中火炒 6–8 分钟到软、半透明，盛出。', 'Cook the kimchi with 1 tsp sesame oil, the sugar and water over medium for 6–8 minutes until soft and translucent; set aside.'),
     ('擦锅，大火热油把豆腐每面煎黄，放凉切 1 cm 片。', 'Wipe the pan, heat the oil on high and brown the tofu on every side; cool and slice ½ inch thick.'),
     ('辣酱、糖、米酒和水拌匀。', 'Stir the gochujang, sugar, rice wine and water together.'),
     ('石锅大火烧 5–7 分钟，每锅抹 1 汤匙麻油，米饭倒扣进去，周围一圈豆腐、外圈泡菜，烘 10–15 分钟到底部脆。', 'Heat the pots 5–7 minutes, coat each with 1 tbsp sesame oil, turn in the rice and circle it with tofu and then kimchi; cook 10–15 minutes until crisp underneath.'),
     ('同时煎太阳蛋。石锅移到垫子上，放生菜、蛋、海苔和一点麻油，配辣酱。', 'Fry the eggs meanwhile. Move the pots to trivets and top with lettuce, an egg, seaweed and a little sesame oil; pass the sauce.')],
    {'div': 4, 'items': [['kimchi', 300], ['sesame_oil', 32], ['sugar', 4], ['oil', 14], ['tofu', 540], ['rice_cooked', 640], ['egg', 100], ['salad_greens', 120], ['nori', 10], ['gochujang', 75], ['sugar', 25]]}),
  V([G('', [I('kimchi', '白菜泡菜', 2, 'cup', 'veg'), I('sesame-oil', '麻油', 2, 'tsp'), I('tofu', '老豆腐', 19, 'oz', 'veg'), I('oil', '植物油', 1, 'tsp'), I('rice', '熟短粒米饭', 2.5, 'cup', 'grain'),
          I('egg', '鸡蛋', 4, '个', 'meat'), I('lettuce', '生菜丝', 2, '颗', 'veg'), I('soybean-sprouts', ('焯好的黄豆芽或菠菜', 'Blanched soybean sprouts or spinach'), 2, 'cup', 'veg')]),
     G(('辣酱（少糖）', 'Sauce (less sugar)'), [I('gochujang', '韩式辣酱', 0.5, 'cup'), I('rice-vinegar', '米醋', 2, 'tbsp'), I('water', '水', 2, 'tbsp', 'other', 'x')])],
    [('泡菜加少许水炒软，不放糖，最后淋 1 小匙麻油。', 'Soften the kimchi with a splash of water, no sugar, and finish with 1 tsp sesame oil.'), ('豆腐用不粘锅加 1 小匙油煎黄切片。', 'Sear the tofu in a nonstick pan with 1 tsp oil and slice.'),
     ('每人一个蛋；豆芽或菠菜焯水加进去。', 'Fry an egg per person; blanch the sprouts or spinach.'), ('普通碗装：较少米饭，铺泡菜、豆腐、蔬菜、生菜和蛋，加少糖辣酱。', 'Serve in bowls: less rice with kimchi, tofu, greens, lettuce and egg, and the low-sugar sauce.')],
    {'div': 4, 'items': [['kimchi', 300], ['sesame_oil', 9], ['tofu', 540], ['oil', 5], ['rice_cooked', 400], ['egg', 200], ['salad_greens', 120], ['bean_sprouts', 200], ['gochujang', 60]]},
    changes=[(('米饭', 'Rice'), ('4 → 2½ 杯', '4 → 2½ cups'), None), (('油', 'Oil'), ('麻油 7 小匙 + 石锅 → 2 小匙，不烘锅巴', '7 tsp sesame oil plus the pots → 2 tsp; no crisping'), None),
             (('辣酱', 'Sauce'), ('去糖，加米醋', 'No sugar; rice vinegar'), None), (('加菜加蛋', 'More veg and eggs'), ('+ 2 杯豆芽或菠菜，蛋 2 → 4', '+ 2 cups sprouts or spinach; eggs 2 → 4'), None)]))

done()
print('ok')
