import json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def I(key, name, q, u, aisle, f=''): return [key, name, q, u, aisle, f]
def save(r): json.dump(r, open(f"recipes/{r['id']}.json", 'w'), ensure_ascii=False, indent=1)
IG = 'https://www.instagram.com'

# 40 Honey chipotle chicken quesadillas
save({'id': 'honey-chipotle-quesadillas', 'zh': '蜂蜜烟熏辣椒鸡肉芝士饼', 'en': 'Honey chipotle chicken quesadillas', 'cuisine': '墨西哥', 'type': 'M',
 'creator': '@fairfiteats', 'url': IG + '/fairfiteats/reel/C82RVDsghAZ/', 'src': 'C82RVDsghAZ', 'base': 6, 'time': '约 35 分钟',
 'blurb': '茅屋芝士和恩奇拉达酱、烟熏辣椒、蜂蜜打成酱拌鸡肉，夹脱脂马苏里拉，高蛋白版芝士饼。',
 'basenote': '做 6 个，每人 1 个。原文食材表漏了鸡肉，我按作者标的每个 60 g 蛋白质反推，约 1½ lb 鸡胸。原文只有食材，步骤是我按常规做法整理的。',
 'hero': ['chicken-breast', 'chipotle', 'tortilla'],
 'orig': {'groups': [['鸡肉', [I('chicken-breast', '鸡胸肉', 1.5, 'lb', 'meat', 'a'), I('garlic-salt', '蒜盐', None, '', 'pantry'), I('onion-powder', '洋葱粉', None, '', 'pantry'),
     I('smoked-paprika', '烟熏红椒粉', None, '', 'pantry')]],
   ['酱', [I('cottage-cheese', '茅屋芝士', 1.5, 'cup', 'dairy'), I('enchilada-sauce', '红色恩奇拉达酱', 0.5, 'cup', 'pantry'), I('chipotle', '罐头烟熏辣椒 chipotle in adobo', 1, '罐', 'pantry', '|约 7 oz，怕辣先放一半'),
     I('honey', '蜂蜜', 2, 'tbsp', 'pantry')]],
   ['组装', [I('mozzarella', '脱脂马苏里拉碎', 4, 'cup', 'dairy'), I('tortilla', '低卡墨西哥饼', 6, '张', 'grain'), I('cilantro', '香菜（可选）', None, '', 'veg')]]],
  'steps': ['鸡胸撒蒜盐、洋葱粉和烟熏红椒粉，烤或空气炸熟，撕成丝。', '茅屋芝士、恩奇拉达酱、烟熏辣椒和蜂蜜用料理机打成顺滑的酱。', '鸡丝拌入酱里。',
   '饼皮一半铺马苏里拉，放鸡肉和香菜，再撒一层芝士，对折。', '平底锅中火每面煎 2–3 分钟到金黄、芝士化开（或空气炸 400°F 约 6 分钟），切块。'],
  'nnote': '作者标的是每个 375 kcal / 60 g 蛋白。我加上补的鸡胸算出来略高一点。',
  'calc': {'div': 6, 'items': [['chicken_breast', 680], ['cottage_cheese', 340], ['enchilada_sauce', 120], ['chipotle_adobo', 198], ['honey', 42], ['mozzarella_ff', 448], ['tortilla_lowcal', 270]]}}})

# 41 Air fryer honey soy garlic chicken
save({'id': 'honey-soy-chicken-bowl', 'zh': '空气炸锅蜂蜜酱油蒜香鸡饭', 'en': 'Air fryer honey & soy garlic chicken', 'cuisine': '英式中餐', 'type': 'M',
 'creator': '@boredoflunch', 'url': IG + '/boredoflunch/reel/C9sMf1rIePA/', 'src': 'C9sMf1rIePA', 'base': 2, 'time': '约 20 分钟',
 'blurb': '鸡腿抹五香粉、老抽和蜂蜜空气炸，最后刷一层蜂蜜酱油再炸脆，铺在米饭、毛豆和腌紫洋葱上。',
 'basenote': '原文写 2–3 人份、每份 559 kcal，我按 2 人份、5 块去皮鸡腿算。', 'hero': ['chicken-thigh', 'edamame', 'honey'],
 'orig': {'groups': [['鸡肉', [I('chicken-thigh', '去皮去骨鸡腿', 5, '块', 'meat', '|原文 4–6 块，约 600 g'), I('sesame-oil', '香油', 1, 'tbsp', 'pantry'), I('five-spice', '五香粉', 1, 'tsp', 'pantry'),
     I('dark-soy', '老抽', 1, 'tsp', 'pantry'), I('garlic-puree', '蒜泥', 1, 'tsp', 'veg'), I('honey', '蜂蜜', 1, 'tsp', 'pantry')]],
   ['刷酱', [I('honey', '蜂蜜', 1, 'tsp', 'pantry'), I('light-soy', '酱油', 1, 'tsp', 'pantry')]],
   ['配碗', [I('rice', '微波巴斯马蒂米饭', 1, '包', 'grain', '|约 250 g 熟饭'), I('edamame', '毛豆', 1, '把', 'veg', '|约 60 g'), I('red-onion', '腌紫洋葱', 1, '把', 'veg'),
     I('crispy-onion', '炸洋葱酥', 1, '把', 'pantry', '|约 15 g')]]],
  'steps': ['鸡腿放碗里，加香油、五香粉、老抽、蒜泥和蜂蜜抓匀。', '空气炸锅 180°C 炸 12 分钟。', '刷上蜂蜜酱油，再炸 2 分钟到表面脆。',
   '碗里放米饭、腌紫洋葱和毛豆，鸡腿切小块铺上，撒炸洋葱酥，再淋一点酱油。'],
  'nnote': '作者标的是每份 559 kcal。',
  'calc': {'div': 2, 'items': [['thigh_skinless', 600], ['sesame_oil', 13.5], ['dark_soy', 6], ['garlic', 5], ['honey', 14], ['light_soy', 5], ['rice_cooked', 250],
    ['edamame', 60], ['red_onion', 40], ['fried_shallots', 15]]}},
 'light': {'changes': [['鸡腿', '5 块 → 4 块', '每人还有 2 块'], ['香油', '1 tbsp → 1 tsp', '五香粉和蜂蜜酱油的味道不变'], ['毛豆', '一把 → 两把', '多一些蛋白和纤维'],
    ['炸洋葱酥', '一把 → 一小撮', '只当点缀']],
  'groups': [['鸡肉', [I('chicken-thigh', '去皮去骨鸡腿', 4, '块', 'meat', '|约 480 g'), I('sesame-oil', '香油', 1, 'tsp', 'pantry'), I('five-spice', '五香粉', 1, 'tsp', 'pantry'),
      I('dark-soy', '老抽', 1, 'tsp', 'pantry'), I('garlic-puree', '蒜泥', 1, 'tsp', 'veg'), I('honey', '蜂蜜', 1, 'tsp', 'pantry')]],
    ['刷酱', [I('honey', '蜂蜜', 1, 'tsp', 'pantry'), I('light-soy', '酱油', 1, 'tsp', 'pantry')]],
    ['配碗', [I('rice', '微波巴斯马蒂米饭', 1, '包', 'grain', '|约 250 g 熟饭'), I('edamame', '毛豆', 120, 'g', 'veg'), I('red-onion', '腌紫洋葱', 1, '把', 'veg'),
      I('crispy-onion', '炸洋葱酥', 5, 'g', 'pantry')]]],
  'steps': ['鸡腿抹香油、五香粉、老抽、蒜泥和蜂蜜。', '180°C 空气炸 12 分钟，刷蜂蜜酱油再炸 2 分钟。', '米饭、毛豆、腌紫洋葱装碗，铺切块鸡腿，撒一小撮洋葱酥。'],
  'calc': {'div': 2, 'items': [['thigh_skinless', 480], ['sesame_oil', 4.5], ['dark_soy', 6], ['garlic', 5], ['honey', 14], ['light_soy', 5], ['rice_cooked', 250],
    ['edamame', 120], ['red_onion', 40], ['fried_shallots', 5]]}}})

# 42 Mango sago
save({'id': 'mango-sago', 'zh': '芒果西米露', 'en': 'Mango sago', 'cuisine': '港式甜品', 'type': 'D',
 'creator': '@butter_and_julia', 'url': IG + '/butter_and_julia/reel/C79MTgnvPaq/', 'src': 'C79MTgnvPaq', 'base': 4, 'time': '约 40 分钟 + 冷藏 1 小时',
 'blurb': '煮到透明的西米加芒果泥、芒果丁、椰奶和炼乳，冰镇后加冰块。', 'hero': ['sago', 'mango', 'coconut-milk'],
 'orig': {'groups': [['', [I('sago', '西米（生）', 100, 'g', 'pantry'), I('water', '水', 1000, 'g', 'other', 'x'), I('coconut-milk', '椰奶', 250, 'ml', 'pantry'),
     I('condensed-milk', '炼乳', 150, 'ml', 'pantry'), I('mango', '芒果', 3, '个', 'veg'), I('nata-de-coco', '椰果（可选）', None, '', 'pantry'), I('jelly', '水果果冻（可选）', None, '', 'pantry'),
     I('ice', '冰块', None, '', 'other', 'x')]]],
  'steps': ['水烧开放西米煮约 15 分钟，盖盖再焖 15 分钟，西米变透明就好。捞出用冷水冲洗。', '一个芒果打成泥，另外两个切丁。',
   '大碗里放芒果丁、果冻和西米，倒入芒果泥、椰奶和炼乳拌匀。', '冷藏至少 1 小时，加冰块吃。炼乳按口味增减。'],
  'nnote': '甜点，不套 650 规则。',
  'calc': {'div': 4, 'items': [['sago_dry', 100], ['coconut_milk_full', 250], ['condensed_milk', 190], ['mango', 600]]}}})

# 43 Crispy roasted potatoes
save({'id': 'crispy-roast-potatoes', 'zh': '超脆烤土豆', 'en': 'Super crispy roasted potatoes', 'cuisine': '西式', 'type': 'S',
 'creator': '@maxiskitchen', 'url': IG + '/maxiskitchen/reel/C90O23OS4d9/', 'src': 'C90O23OS4d9', 'base': 4, 'time': '约 1 小时',
 'blurb': '水里加一点小苏打煮土豆，表面变得毛糙，拌油后烤出很厚的脆壳。', 'basenote': '原文没写份数，按 4 人份配菜算。', 'hero': ['potato', 'olive-oil', 'parsley'],
 'orig': {'groups': [['', [I('potato', '黄心或褐皮土豆，去皮切 1 寸块', 2, 'lb', 'veg'), I('baking-soda', '小苏打', 0.5, 'tsp', 'pantry'), I('olive-oil', '橄榄油', 3, 'tbsp', 'pantry'),
     I('garlic-powder', '蒜粉', 0.5, 'tsp', 'pantry'), I('salt', '粗盐', 1, 'tsp', 'pantry'), I('black-pepper', '黑胡椒', 0.5, 'tsp', 'pantry'), I('parsley', '新鲜欧芹碎', 3, 'tbsp', 'veg')]]],
  'steps': ['烤箱预热 450°F（230°C）。', '一大锅盐水烧开，加小苏打和土豆，开盖煮 10 分钟到叉子能轻松插进去，沥干。',
   '土豆放碗里，加橄榄油、蒜粉、盐和胡椒翻拌，拌到表面变得像土豆泥一样毛糙（这层会烤脆）。', '铺在大烤盘上，彼此不要碰到。第一面烤 20 分钟别动，到深金黄色。',
   '翻面再烤 15–25 分钟到另一面也金黄酥脆。撒欧芹。'],
  'nnote': '配菜，不套 650 规则。',
  'calc': {'div': 4, 'items': [['potato', 907], ['olive_oil', 40.5], ['parsley', 10]]}}})

# 44 Rice cooker bibimbap
save({'id': 'rice-cooker-bibimbap', 'zh': '电饭锅拌饭', 'en': 'Rice cooker bibimbap', 'cuisine': '韩式', 'type': 'M',
 'creator': '@carmenlyyy', 'url': IG + '/carmenlyyy/reel/C-QE6Y_PZff/', 'src': 'C-QE6Y_PZff', 'base': 3, 'time': '约 40 分钟',
 'blurb': '米、香菇和胡萝卜一起进电饭锅，煮好铺上菠菜、豆芽、黄瓜焖两分钟，加煎蛋和拌饭酱。',
 'basenote': '原文 3–4 人份，按 3 人份算；原文写 1 个煎蛋，我按每人 1 个。', 'hero': ['rice', 'gochujang', 'egg'],
 'orig': {'groups': [['', [I('rice', '短粒白米（泡过水）', 1.5, 'cup', 'grain'), I('water', '水', 1.5, 'cup', 'other', 'x'), I('shiitake', '香菇，切片（提前泡 1 小时）', 5, '朵', 'veg'),
     I('carrot', '胡萝卜，切丝', 1, '根', 'veg'), I('cucumber', '黄瓜，切片', 0.5, '根', 'veg'), I('spinach', '菠菜', 1, '把', 'veg'), I('bean-sprouts', '豆芽', 1, '把', 'veg'),
     I('okra', '秋葵，切片（可选）', 2, '根', 'veg'), I('sesame-oil', '香油', 1, 'tbsp', 'pantry'), I('egg', '煎蛋', 3, '个', 'meat', 'a'), I('oil', '煎蛋用油', 1, 'tbsp', 'pantry', 'a')]],
   ['拌饭酱', [I('gochujang', '韩式辣酱', 2, 'tbsp', 'pantry'), I('garlic', '蒜末', 1, 'tbsp', 'veg'), I('water', '水', 1, 'tbsp', 'other', 'x'), I('sugar', '白糖', 1, 'tsp', 'pantry'),
     I('rice-vinegar', '米醋', 1, 'tsp', 'pantry'), I('sesame-oil', '香油', 1, 'tsp', 'pantry')]]],
  'steps': ['米放进电饭锅洗干净，加水，水面比米稍高一点。', '加 1 tbsp 香油拌匀，把胡萝卜丝和香菇片铺在米上，按煮饭键。',
   '饭煮好后把菠菜、黄瓜、秋葵和豆芽铺在上面，保温状态盖盖焖 2 分钟。', '每碗放一个煎蛋，淋拌饭酱，趁热拌着吃。'],
  'calc': {'div': 3, 'items': [['rice_dry', 280], ['shiitake', 75], ['carrot', 80], ['cucumber', 100], ['spinach', 60], ['bean_sprouts', 60], ['okra', 30], ['sesame_oil', 13.5],
    ['egg', 150], ['oil', 13.5], ['gochujang', 34], ['garlic', 9], ['sugar', 4], ['sesame_oil', 4.5]]}}})

# 45 Tandoori chicken sliders
save({'id': 'tandoori-sliders', 'zh': '坦都里鸡肉小汉堡', 'en': 'Tandoori chicken sliders', 'cuisine': '印度', 'type': 'M',
 'creator': '@maryamzekria', 'url': IG + '/maryamzekria/reel/C9SaqnYpZWu/', 'src': 'C9SaqnYpZWu', 'base': 4, 'time': '约 30 分钟',
 'blurb': '鸡胸切小丁用酸奶和坦都里香料腌，煎到微焦，夹进刷了香菜黄油的小面包烤一下，配黄瓜、紫洋葱和青酱。',
 'basenote': '原文没写面包数量和份数：按一盘 12 个小面包、4 人份（每人 3 个）。', 'hero': ['chicken-breast', 'garam-masala', 'slider-bun'],
 'orig': {'groups': [['腌鸡', [I('chicken-breast', '鸡胸肉，切很小的丁', 2, '块', 'meat', '|约 500 g'), I('garam-masala', 'garam masala', 1, 'tbsp', 'pantry'), I('chili-powder', '辣椒粉', 1, 'tbsp', 'pantry'),
     I('cumin', '孜然粉', 1, 'tsp', 'pantry'), I('spice', '盐、姜粉、蒜粉、洋葱粉、咖喱粉（可选）、姜黄各 1 tsp', None, '', 'pantry'), I('black-pepper', '黑胡椒', 0.5, 'tsp', 'pantry'),
     I('yogurt', '原味酸奶', 0.33, 'cup', 'dairy'), I('oil', '油', 1, 'tbsp', 'pantry', 'a|原文写“一点”'), I('lemon', '柠檬汁', 0.5, '个', 'veg'), I('paprika', '红椒粉（代替红色素）', 1, 'tsp', 'pantry')]],
   ['组装', [I('slider-bun', '小餐包', 12, '个', 'grain', 'a'), I('butter', '黄油（融化）', 2, 'tbsp', 'dairy', 'a'), I('cilantro', '香菜碎', None, '', 'veg'),
     I('cucumber', '黄瓜', 0.5, '根', 'veg'), I('red-onion', '紫洋葱', 0.5, '个', 'veg'), I('green-chutney', '印度青酱 green chutney', 3, 'tbsp', 'pantry', 'a')]]],
  'steps': ['烤箱预热 375°F（190°C）。', '鸡丁加所有香料、酸奶、油、柠檬汁和红椒粉拌匀。', '热锅把鸡肉炒到表面微焦，盛出。', '融化黄油里加香菜，刷在小面包切面上。',
   '每个面包放一勺鸡肉（想加芝士就现在放），盖上顶，表面再刷黄油。', '烤 5–10 分钟到表面金黄。', '掀开顶加黄瓜、紫洋葱和青酱。'],
  'calc': {'div': 4, 'items': [['chicken_breast', 500], ['spices', 25], ['plain_yogurt', 80], ['oil', 13.5], ['lemon_juice', 20], ['slider_bun', 336], ['butter', 28],
    ['cucumber', 100], ['red_onion', 60], ['green_chutney', 45]]}}})

# 46 Air fryer Vietnamese lemongrass chicken
save({'id': 'lemongrass-chicken-airfryer', 'zh': '空气炸锅香茅鸡米粉', 'en': 'Air fryer Vietnamese lemongrass chicken', 'cuisine': '越南', 'type': 'M',
 'creator': '@hermanathome', 'url': IG + '/hermanathome/reel/C9iOx_by-DB/', 'src': 'C9iOx_by-DB', 'base': 4, 'time': '20 分钟 + 腌一夜',
 'blurb': '鸡腿用香茅、鱼露、红糖和青柠腌一夜再空气炸，配米粉、生菜、煎蛋和越式蘸汁。',
 'basenote': '原文没写份数：1.5 lb 鸡腿按 4 人份，每人配 60 g 干米粉和一个煎蛋。', 'hero': ['lemongrass', 'chicken-thigh', 'fish-sauce'],
 'orig': {'groups': [['腌鸡', [I('chicken-thigh', '去皮去骨鸡腿', 1.5, 'lb', 'meat'), I('garlic', '蒜', 6, '瓣', 'veg'), I('lemongrass', '香茅末', 3, 'tbsp', 'veg', '|冷冻的香茅末最省事'),
     I('fish-sauce', '鱼露', 4, 'tbsp', 'pantry'), I('light-soy', '生抽', 1, 'tbsp', 'pantry'), I('dark-soy', '老抽', 1, 'tbsp', 'pantry'), I('brown-sugar', '红糖', 2, 'tbsp', 'pantry'),
     I('lime', '青柠汁', 1, '个', 'veg')]],
   ['越式蘸汁 nuoc cham', [I('fish-sauce', '鱼露', 0.25, 'cup', 'pantry'), I('water', '水', 0.33, 'cup', 'other', 'x'), I('sugar', '白糖', 3, 'tbsp', 'pantry'),
     I('lime', '青柠汁', 2, 'tbsp', 'veg'), I('rice-vinegar', '米醋', 2, 'tsp', 'pantry'), I('thai-chili', '泰国小辣椒', 1, '个', 'veg'), I('garlic', '蒜', 1, '瓣', 'veg'),
     I('chili-garlic-sauce', '蒜蓉辣酱', 1, 'tsp', 'pantry')]],
   ['配餐', [I('vermicelli', '米粉（干）', 240, 'g', 'grain', 'a'), I('salad-greens', '生菜沙拉', 200, 'g', 'veg', 'a'), I('egg', '煎蛋', 4, '个', 'meat', 'a'), I('oil', '煎蛋用油', 1, 'tbsp', 'pantry', 'a')]]],
  'steps': ['鸡腿放碗里，加蒜、香茅、鱼露、生抽、老抽、红糖和青柠汁，腌一夜。', '空气炸锅先预热几分钟，放鸡腿 380°F（195°C）炸 14–16 分钟到上色熟透。',
   '蘸汁材料搅到糖化开。', '米粉煮好过冷水，配生菜、切块的鸡腿和煎蛋，淋蘸汁。'],
  'nnote': '蘸汁按全部吃掉算，实际会剩一些。',
  'calc': {'div': 4, 'items': [['thigh_skinless', 680], ['garlic', 21], ['lemongrass', 20], ['fish_sauce', 72], ['light_soy', 16], ['dark_soy', 18], ['brown_sugar', 25], ['lime_juice', 30],
    ['fish_sauce', 72], ['sugar', 37], ['lime_juice', 30], ['rice_vermicelli_dry', 240], ['salad_greens', 200], ['egg', 200], ['oil', 13.5]]}}})

# 47 Shrimp hand rolls
save({'id': 'shrimp-hand-rolls', 'zh': '虾仁手卷寿司', 'en': 'Shrimp hand rolls', 'cuisine': '日式', 'type': 'M',
 'creator': '@taylorjackzen', 'url': IG + '/taylorjackzen/reel/C9ND7weRf_k/', 'src': 'C9ND7weRf_k', 'base': 4, 'time': '约 40 分钟',
 'blurb': '半张海苔放寿司饭、黄瓜、牛油果和蛋黄酱拌虾仁，卷成甜筒形，挤是拉差蛋黄酱。',
 'basenote': '原文写 1 cup 寿司米，按生米算（够卷 20 个）；1 lb 虾按 4 人份，每人约 5 个。', 'hero': ['shrimp', 'nori', 'avocado'],
 'orig': {'groups': [['手卷', [I('nori', '海苔，对半切', 1, '包', 'pantry', '|约 10 张'), I('rice', '寿司米（生）', 1, 'cup', 'grain', 'a'), I('rice-vinegar', '寿司醋', 2, 'tbsp', 'pantry', 'a'),
     I('shrimp', '虾仁（去壳去肠）', 1, 'lb', 'meat'), I('sesame-oil', '香油', 1, 'tbsp', 'pantry'), I('kewpie', '丘比蛋黄酱', 1.5, 'tbsp', 'pantry'), I('rice-vinegar', '米醋', 1, 'tsp', 'pantry'),
     I('scallion', '葱末', 1, '根', 'veg'), I('sesame-seeds', '芝麻', 1, 'tsp', 'pantry'), I('cucumber', '黄瓜，切丝', 1, '根', 'veg'), I('avocado', '牛油果，切片', 1, '个', 'veg'),
     I('sprouts', '芽菜', 1, '把', 'veg')]],
   ['是拉差蛋黄酱', [I('kewpie', '丘比蛋黄酱', 3, 'tbsp', 'pantry'), I('sriracha', '是拉差', 1, 'tbsp', 'pantry')]]],
  'steps': ['寿司米煮好拌寿司醋放凉。冷冻虾先解冻。', '平底锅中大火热香油，虾撒盐每面煎 2–3 分钟到变红，切小块。', '虾加蛋黄酱、米醋、葱末和芝麻拌匀。',
   '海苔对半切，黄瓜切丝，牛油果切片。', '海苔亮面朝下、长边对着自己，在下半部铺一点米饭，留边。', '放黄瓜、牛油果和一勺虾，加芽菜。',
   '从左下角开始卷成甜筒形，边缘用几粒米饭粘住。', '蛋黄酱和是拉差拌匀挤在手卷上，撒芝麻。'],
  'calc': {'div': 4, 'items': [['rice_dry', 200], ['sugar', 8], ['shrimp_raw', 454], ['sesame_oil', 13.5], ['kewpie', 63], ['green_onion', 15], ['sesame_seeds', 5],
    ['cucumber', 250], ['avocado', 150], ['bean_sprouts', 40], ['nori', 25], ['gochujang', 17]]}}})

# 48 Mom's summer pasta
sp_base = lambda tom, basil: [I('tomato', '熟透的藤番茄，切小丁', tom, 'lb', 'veg'), I('basil', '新鲜罗勒，切丝', basil, 'cup', 'veg'), I('garlic', '蒜末', 4, '瓣', 'veg'),
  I('salt', '粗盐', 0.5, 'tsp', 'pantry'), I('black-pepper', '黑胡椒', 0.25, 'tsp', 'pantry')]
save({'id': 'summer-pasta', 'zh': '夏日番茄罗勒意面', 'en': "Mom's summer pasta", 'cuisine': '意大利', 'type': 'M',
 'creator': '@maxiskitchen', 'url': IG + '/maxiskitchen/reel/C9-j3FDyv9D/', 'src': 'C9-j3FDyv9D', 'base': 4, 'time': '约 30 分钟',
 'blurb': '生番茄、罗勒、帕尔玛小方块、蒜和橄榄油拌成酱，热意面直接倒进去拌，不用开火煮酱。', 'hero': ['tomato', 'basil', 'parmesan'],
 'orig': {'groups': [['', [I('pine-nuts', '松子', 0.5, 'cup', 'pantry')] + sp_base(1, 2) + [I('parmesan', '帕尔玛干酪，切小方块', 6, 'oz', 'dairy'),
     I('olive-oil', '特级初榨橄榄油', 0.5, 'cup', 'pantry'), I('pasta', '扁意面 linguine', 1, 'lb', 'grain')]]],
  'steps': ['一锅水加足盐烧开。', '小锅中火干炒松子，一直翻动到金黄，马上倒进大碗（很容易焦）。', '大碗里加番茄、罗勒、帕尔玛、蒜、橄榄油、盐和胡椒拌匀。',
   '意面按包装煮到弹牙，沥干立刻倒进酱碗，用夹子拌到均匀。', '趁热上桌，再淋一点橄榄油。'],
  'nnote': '½ cup 橄榄油、6 oz 帕尔玛和 1 lb 意面是热量大头。',
  'calc': {'div': 4, 'items': [['pine_nuts', 68], ['tomato', 454], ['herbs_dried', 0], ['garlic', 12], ['parmesan', 170], ['olive_oil', 108], ['pasta_dry', 454]]}},
 'light': {'changes': [['意面', '1 lb → 10 oz', ''], ['番茄', '1 lb → 1½ lb，加一把芝麻菜', '酱更多，盘子看起来一样满'], ['橄榄油', '½ cup → ¼ cup', '番茄出的汁会补上湿润度'],
    ['帕尔玛', '6 oz → 3 oz', '还是切小方块，每口都吃得到'], ['松子', '½ cup → ¼ cup', '']],
  'groups': [['', [I('pine-nuts', '松子', 0.25, 'cup', 'pantry')] + sp_base(1.5, 2) + [I('arugula', '芝麻菜', 2, 'cup', 'veg'), I('parmesan', '帕尔玛干酪，切小方块', 3, 'oz', 'dairy'),
      I('olive-oil', '特级初榨橄榄油', 0.25, 'cup', 'pantry'), I('pasta', '扁意面 linguine', 10, 'oz', 'grain')]]],
  'steps': ['松子干炒到金黄。', '番茄、罗勒、芝麻菜、帕尔玛、蒜、¼ cup 橄榄油、盐和胡椒拌在大碗里，放 10 分钟让番茄出汁。', '意面煮到弹牙，直接倒进碗里拌匀。'],
  'calc': {'div': 4, 'items': [['pine_nuts', 34], ['tomato', 680], ['arugula', 40], ['garlic', 12], ['parmesan', 85], ['olive_oil', 54], ['pasta_dry', 283]]}}})

# 49 Mediterranean chicken & rice bowl
save({'id': 'mediterranean-chicken-bowl', 'zh': '地中海罗勒鸡腿饭', 'en': 'Mediterranean chicken & rice bowl', 'cuisine': '地中海', 'type': 'M',
 'creator': '@shredhappens', 'url': IG + '/shredhappens/reel/C9fnxjfuvE7/', 'src': 'C9fnxjfuvE7', 'base': 4, 'time': '约 50 分钟（+ 可选腌 2–6 小时）',
 'blurb': '鸡腿用罗勒、蒜、柠檬、番茄膏和第戎芥末打成的酱腌，和紫洋葱一起烤，配漆树粉黄瓜沙拉和浓酸奶。',
 'basenote': '作者用的是高蛋白低碳米（每份 480 kcal）；这里按普通巴斯马蒂米饭每人约 1 碗算。带皮烤，吃之前去皮。', 'hero': ['chicken-thigh', 'basil', 'feta'],
 'orig': {'groups': [['鸡肉', [I('chicken-thigh', '带骨带皮鸡腿', 4, '块', 'meat'), I('olive-oil', '橄榄油', 2, 'tsp', 'pantry'), I('basil', '罗勒', 1, '把', 'veg'),
     I('garlic', '蒜', 5, '瓣', 'veg'), I('lemon', '柠檬汁', 1, '个', 'veg'), I('tomato-paste', '番茄膏', 2, 'tbsp', 'pantry'), I('mustard', '第戎芥末', 1, 'tbsp', 'pantry'),
     I('red-onion', '紫洋葱，切丁', 0.5, '个', 'veg')]],
   ['沙拉', [I('red-onion', '紫洋葱，切碎', 0.5, '个', 'veg'), I('cucumber', '迷你黄瓜，切丁', 3, '根', 'veg'), I('bell-pepper', '青椒，切丁', 1, '个', 'veg'),
     I('parsley', '欧芹碎', 4, 'tbsp', 'veg'), I('feta', '菲达奶酪碎', 1, 'oz', 'dairy'), I('olive-oil', '橄榄油', 1, 'tbsp', 'pantry'), I('lemon', '柠檬汁', 0.5, '个', 'veg'),
     I('sumac', '漆树粉', 1.5, 'tsp', 'pantry')]],
   ['上桌', [I('rice', '巴斯马蒂米（生）', 200, 'g', 'grain', 'a|每人 50 g'), I('greek-yogurt', '浓希腊酸奶', 5, 'tbsp', 'dairy')]]],
  'steps': ['鸡腿放碗里，淋 2 tsp 橄榄油，撒盐和黑胡椒。', '罗勒、蒜、柠檬汁、番茄膏、第戎芥末、盐和胡椒用料理机打匀。', '酱倒在鸡腿上拌匀，最好冷藏腌 2–6 小时。',
   '烤箱预热 425°F（220°C）。鸡腿回温 30 分钟，铸铁锅喷油，放鸡腿和紫洋葱丁。', '烤 35–39 分钟。', '紫洋葱、黄瓜、青椒、欧芹、菲达、橄榄油、柠檬汁、漆树粉、盐和胡椒拌成沙拉。',
   '煮米饭。出炉后鸡腿去皮，铺上米饭和沙拉，加 4–5 tbsp 浓酸奶，撒漆树粉。'],
  'nnote': '鸡皮按吃前去掉算。',
  'calc': {'div': 4, 'items': [['thigh_skinless', 420], ['olive_oil', 9], ['garlic', 15], ['lemon_juice', 45], ['tomato_paste', 32], ['mustard', 15], ['red_onion', 120],
    ['cucumber', 250], ['bell_pepper', 120], ['parsley', 15], ['feta', 28], ['olive_oil', 13.5], ['rice_dry', 200], ['greek_yogurt_2', 75]]}}})
print('batch 5 written')
