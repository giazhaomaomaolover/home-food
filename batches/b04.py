import json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def I(key, name, q, u, aisle, f=''): return [key, name, q, u, aisle, f]
def save(r): json.dump(r, open(f"recipes/{r['id']}.json", 'w'), ensure_ascii=False, indent=1)
IG = 'https://www.instagram.com'

# 30 Mango coconut smoothie
save({'id': 'mango-coconut-smoothie', 'zh': '芒果椰子高蛋白奶昔', 'en': 'Mango & coconut smoothie', 'cuisine': '饮品', 'type': 'K',
 'creator': '@nourishwithrosa_', 'url': IG + '/nourishwithrosa_/reel/C_8WxVuClWI/', 'src': 'C_8WxVuClWI', 'base': 1, 'time': '5 分钟',
 'blurb': '冷冻芒果加 0% 希腊酸奶和半根香蕉打匀，一杯约 24 g 蛋白质，适合当早餐。', 'hero': ['mango', 'greek-yogurt', 'banana'],
 'orig': {'groups': [['', [I('mango', '冷冻芒果', 1, '把', 'other', 'a|按约 100 g 算'), I('greek-yogurt', '0% 希腊酸奶', 200, 'g', 'dairy'), I('banana', '香蕉', 0.5, '根', 'veg'),
     I('chia', '奇亚籽', 1, 'tsp', 'pantry'), I('turmeric', '姜黄粉（可不放）', 0.5, 'tsp', 'pantry'), I('coconut-water', '椰子水', 60, 'ml', 'other', 'a|原文写“一点”')]]],
  'steps': ['所有材料放进料理机。', '打匀就可以喝。太稠就多加一点椰子水。'],
  'nnote': '饮品，不套 650 规则。',
  'calc': {'div': 1, 'items': [['mango', 100], ['greek_yogurt_0', 200], ['banana', 60], ['chia', 4], ['coconut_water', 60]]}}})

# 31 Tres leches tiramisu
save({'id': 'tres-leches-tiramisu', 'zh': '三奶提拉米苏蛋糕', 'en': 'Tres leches tiramisu', 'cuisine': '烘焙', 'type': 'D', 'bakery': True,
 'creator': '@celia_oeg', 'url': IG + '/celia_oeg/reel/C_DlTPFIk_p/', 'src': 'C_DlTPFIk_p', 'base': 10, 'time': '约 45 分钟 + 冷藏 4 小时',
 'blurb': '海绵蛋糕出炉就浇上加了咖啡的三奶，再盖一层马斯卡彭奶油，冷藏后切块。', 'basenote': '20 cm 模具，按 10 块算。', 'hero': ['mascarpone', 'instant-coffee', 'condensed-milk'],
 'orig': {'groups': [['蛋糕', [I('egg', '鸡蛋', 3, '个', 'meat'), I('sugar', '白砂糖', 50, 'g', 'pantry'), I('flour', '面粉', 90, 'g', 'pantry'), I('vanilla', '香草精', 1, 'tsp', 'pantry', 'a')]],
   ['浸泡奶液', [I('condensed-milk', '甜炼乳', 1, '罐', 'pantry', '|约 397 g'), I('evaporated-milk', '淡炼乳（无糖）', 1, '罐', 'pantry', '|约 354 ml'),
     I('cream', '淡奶油', 200, 'ml', 'dairy'), I('instant-coffee', '速溶咖啡粉', 2, 'tbsp', 'pantry')]],
   ['马斯卡彭奶油', [I('mascarpone', '马斯卡彭', 250, 'g', 'dairy'), I('cream', '冰淡奶油', 300, 'g', 'dairy'), I('sugar', '白砂糖', 25, 'g', 'pantry')]]],
  'steps': ['鸡蛋、糖和香草精打发到发白、体积变成三倍。', '筛入面粉，轻轻拌匀。', '倒进 20 cm 模具，160°C 烤约 25 分钟。',
   '甜炼乳、淡炼乳、淡奶油和速溶咖啡混匀，蛋糕一出炉就整个浇上去。', '马斯卡彭、冰淡奶油和糖一起打发到能挺立，铺在蛋糕上。', '冷藏至少 4 小时再脱模切块。'],
  'nnote': '烘焙甜点，不套 650 规则。',
  'calc': {'div': 10, 'items': [['egg', 150], ['sugar', 50], ['flour', 90], ['condensed_milk', 397], ['evaporated_milk', 370], ['heavy_cream', 200],
    ['instant_coffee', 4], ['mascarpone', 250], ['heavy_cream', 300], ['sugar', 25]]}}})

# 32 Chicken masala burgers
mb_patty = [I('ground-chicken', '鸡肉末', 2, 'lb', 'meat'), I('scallion', '葱花', 0.5, 'cup', 'veg'), I('cilantro', '香菜碎', 0.5, 'cup', 'veg'),
  I('cumin', '孜然粉', 1, 'tbsp', 'pantry'), I('coriander-ground', '芫荽籽粉', 1, 'tbsp', 'pantry'), I('garam-masala', '印度综合香料 garam masala', 1, 'tbsp', 'pantry'),
  I('sumac', '漆树粉 sumac', 1, 'tbsp', 'pantry'), I('garlic-powder', '蒜粉', 1, 'tbsp', 'pantry'), I('onion-powder', '洋葱粉', 1, 'tbsp', 'pantry'),
  I('chili-garlic-sauce', '蒜蓉辣酱', 1, 'tbsp', 'pantry'), I('turmeric', '姜黄粉', 1, 'tsp', 'pantry'), I('black-pepper', '黑胡椒', 1, 'tsp', 'pantry'), I('salt', '盐', 1.5, 'tsp', 'pantry')]
save({'id': 'chicken-masala-burgers', 'zh': '印度香料鸡肉汉堡', 'en': 'Chicken masala burgers', 'cuisine': '印度', 'type': 'M',
 'creator': '@maryamzekria', 'url': IG + '/maryamzekria/reel/C-K_48cpc42/', 'src': 'C-K_48cpc42', 'base': 6, 'time': '约 30 分钟',
 'blurb': '鸡肉末拌孜然、garam masala、漆树粉和大把香菜，煎出金黄外皮再进烤箱。', 'basenote': '原文没写几个：2 lb 按 6 个汉堡；面包和配料是我补的常见搭配。',
 'hero': ['ground-chicken', 'garam-masala', 'cilantro'],
 'orig': {'groups': [['肉饼', mb_patty + [I('oil', '油（煎肉饼）', 1, 'tbsp', 'pantry', 'a')]],
   ['组装', [I('burger-bun', '汉堡面包', 6, '个', 'grain', 'a'), I('lettuce', '生菜', 6, '片', 'veg', 'a'), I('tomato', '番茄片', 1, '个', 'veg', 'a'),
     I('red-onion', '紫洋葱片', 0.5, '个', 'veg', 'a'), I('mayo', '蛋黄酱', 6, 'tbsp', 'pantry', 'a|每个 1 tbsp')]]],
  'steps': ['鸡肉末里加葱花、香菜、所有香料、蒜蓉辣酱和盐，抓匀。', '分成大小一样的肉饼。', '平底锅烧热放油，肉饼下锅时按扁，每面煎约 4 分钟到金黄。',
   '移进 375°F（190°C）烤箱再烤 8 分钟（肉饼大就 10 分钟）。', '面包夹生菜、番茄、洋葱、蛋黄酱和肉饼。'],
  'calc': {'div': 6, 'items': [['ground_chicken', 907], ['green_onion', 50], ['coriander', 15], ['spices', 50], ['sambal', 15], ['oil', 13.5],
    ['burger_bun', 360], ['salad_greens', 60], ['tomato', 120], ['red_onion', 60], ['mayo', 84]]}}})

# 33 Teriyaki salmon + chili crunch broccolini
ts_sauce = [I('light-soy', '酱油', 0.33, 'cup', 'pantry'), I('sesame-oil', '香油', 1, 'tbsp', 'pantry'), I('rice-vinegar', '米醋', 1, 'tbsp', 'pantry'),
  I('sweet-chili', '泰式甜辣酱', 2, 'tbsp', 'pantry'), I('ginger', '姜泥', 1, 'tbsp', 'veg'), I('garlic', '蒜泥', 1, 'tbsp', 'veg')]
ts_season = [I('paprika', '红椒粉', 2, 'tsp', 'pantry'), I('onion-powder', '洋葱粉', 2, 'tsp', 'pantry'), I('garlic-powder', '蒜粉', 2, 'tsp', 'pantry'),
  I('salt', '盐', 1, 'tsp', 'pantry'), I('black-pepper', '黑胡椒', 0.5, 'tsp', 'pantry')]
save({'id': 'teriyaki-salmon', 'zh': '照烧三文鱼配辣脆西兰苔', 'en': 'Teriyaki salmon with chili crunch broccolini', 'cuisine': '日式', 'type': 'M',
 'creator': '@maryamzekria', 'url': IG + '/maryamzekria/reel/C_CBLSTSRBQ/', 'src': 'C_CBLSTSRBQ', 'base': 4, 'time': '约 30 分钟',
 'blurb': '三文鱼抹红椒粉煎到金黄，倒入甜辣照烧汁收浓，配茉莉香米、甜辣蛋黄酱和辣脆西兰苔。',
 'basenote': '原文没写三文鱼和西兰苔的量：按 4 块 6 oz 三文鱼、4 人份算。', 'hero': ['salmon', 'broccolini', 'sweet-chili'],
 'orig': {'groups': [['三文鱼', [I('salmon', '三文鱼排（6 oz）', 4, '块', 'meat', 'a'), I('oil', '油', 1, 'tbsp', 'pantry', 'a')] + ts_season],
   ['照烧汁', ts_sauce + [I('sugar', '白糖', 2, 'tbsp', 'pantry'), I('black-pepper', '黑胡椒', 0.25, 'tsp', 'pantry')]],
   ['甜辣蛋黄酱（可选）', [I('mayo', '蛋黄酱', 3, 'tbsp', 'pantry', 'a'), I('sriracha', '是拉差', 1, 'tbsp', 'pantry', 'a'), I('sweet-chili', '甜辣酱', 1, 'tbsp', 'pantry', 'a'), I('light-soy', '酱油', 1, 'tsp', 'pantry', 'a')]],
   ['配菜', [I('rice', '茉莉香米（生）', 240, 'g', 'grain', 'a|每人 60 g ≈ 熟饭 1 碗'), I('broccolini', '西兰苔', 400, 'g', 'veg', 'a'), I('chili-crisp', '辣椒脆', 2, 'tbsp', 'pantry', 'a')]]],
  'steps': ['照烧汁材料混匀备用。', '三文鱼两面抹上调味粉，淋一点油。', '热锅加一点油，三文鱼两面煎到金黄。', '转小火倒入照烧汁，翻面让两面都裹上汁，汁变稠就关火。',
   '蛋黄酱、是拉差、甜辣酱和一点酱油拌成甜辣蛋黄酱。', '西兰苔焯水或炒熟，拌辣椒脆。配米饭上桌。'],
  'nnote': '原文只写了照烧汁和调味，西兰苔做法是我按标题补的。',
  'calc': {'div': 4, 'items': [['salmon', 680], ['oil', 13.5], ['spices', 12], ['light_soy', 85], ['sesame_oil', 13.5], ['vinegar', 15], ['sweet_chili_sauce', 50],
    ['ginger', 15], ['garlic', 15], ['sugar', 25], ['mayo', 42], ['gochujang', 17], ['sweet_chili_sauce', 25], ['broccolini', 400], ['chili_oil', 26]], 'plate': [['rice_cooked', 158]]}},
 'light': {'changes': [['三文鱼', '每块 6 oz → 5 oz', ''], ['照烧汁的糖', '2 tbsp → 1 tbsp', '甜辣酱本身就带甜'],
    ['甜辣蛋黄酱', '3 tbsp 蛋黄酱 → 1 tbsp 蛋黄酱 + 3 tbsp 0% 希腊酸奶', '甜辣味不变，更清爽'], ['辣椒脆', '2 tbsp → 1 tbsp', ''], ['照烧汁', '香油 1 tbsp → 1 tsp，甜辣酱 2 → 1 tbsp', '酱油、姜蒜不变'], ['米饭', '每人 1 碗 → ¾ 碗', '']],
  'groups': [['三文鱼', [I('salmon', '三文鱼排（5 oz）', 4, '块', 'meat'), I('oil', '油', 1, 'tsp', 'pantry')] + ts_season],
    ['照烧汁', [I('light-soy', '酱油', 0.33, 'cup', 'pantry'), I('sesame-oil', '香油', 1, 'tsp', 'pantry'), I('rice-vinegar', '米醋', 1, 'tbsp', 'pantry'),
      I('sweet-chili', '泰式甜辣酱', 1, 'tbsp', 'pantry'), I('ginger', '姜泥', 1, 'tbsp', 'veg'), I('garlic', '蒜泥', 1, 'tbsp', 'veg'), I('sugar', '白糖', 1, 'tbsp', 'pantry')]],
    ['甜辣酸奶酱', [I('mayo', '蛋黄酱', 1, 'tbsp', 'pantry'), I('greek-yogurt', '0% 希腊酸奶', 3, 'tbsp', 'dairy'), I('sriracha', '是拉差', 1, 'tbsp', 'pantry'), I('sweet-chili', '甜辣酱', 1, 'tbsp', 'pantry')]],
    ['配菜', [I('rice', '茉莉香米（生）', 180, 'g', 'grain', '|每人 45 g ≈ 熟饭 ¾ 碗'), I('broccolini', '西兰苔', 400, 'g', 'veg'), I('chili-crisp', '辣椒脆', 1, 'tbsp', 'pantry')]]],
  'steps': ['照烧汁混匀。三文鱼抹调味粉。', '不粘锅 1 tsp 油把三文鱼两面煎金黄，小火倒照烧汁收浓。', '蛋黄酱、酸奶、是拉差和甜辣酱拌匀。', '西兰苔焯熟拌 1 tbsp 辣椒脆，配 ¾ 碗饭。'],
  'calc': {'div': 4, 'items': [['salmon', 567], ['oil', 4.5], ['spices', 12], ['light_soy', 85], ['sesame_oil', 4.5], ['vinegar', 15], ['sweet_chili_sauce', 25],
    ['ginger', 15], ['garlic', 15], ['sugar', 12], ['mayo', 14], ['greek_yogurt_0', 45], ['gochujang', 17], ['sweet_chili_sauce', 25], ['broccolini', 400], ['chili_oil', 13]],
    'plate': [['rice_cooked', 120]]}}})

# 34 Panzanella with crispy prosciutto & burrata
pz_dress = [I('shallot', '红葱头，切碎', 0.5, '个', 'veg'), I('chives', '细香葱碎', 2, 'tbsp', 'veg'), I('oregano', '干牛至', 1, 'tbsp', 'pantry'),
  I('red-wine-vinegar', '红酒醋', 0.25, 'cup', 'pantry'), I('honey', '蜂蜜', 1, 'tbsp', 'pantry')]
save({'id': 'panzanella-burrata', 'zh': '面包番茄沙拉配脆火腿和布拉塔', 'en': 'Panzanella with crispy prosciutto & burrata', 'cuisine': '意大利', 'type': 'M',
 'creator': '@recipesbyvictoria', 'url': IG + '/recipesbyvictoria/reel/C8WhtRfyeyM/', 'src': 'C8WhtRfyeyM', 'base': 4, 'time': '约 45 分钟',
 'blurb': '番茄撒盐滤出番茄水做油醋汁，拌烤脆的面包块，撒烤脆的帕尔玛火腿，最后撕开布拉塔。',
 'basenote': '原文用 Bakers Delight 海盐土耳其面包；任何有嚼劲的面包都行。布拉塔没写量，按 2 球（250 g）。', 'hero': ['cherry-tomato', 'burrata', 'prosciutto'],
 'orig': {'groups': [['', [I('turkish-bread', '土耳其面包卷（或恰巴塔）', 2, '个', 'grain', '|约 240 g'), I('cherry-tomato', '樱桃番茄', 400, 'g', 'veg'), I('salt', '盐', 1, 'tbsp', 'pantry'),
     I('lemon', '柠檬（取皮）', 1, '个', 'veg'), I('prosciutto', '帕尔玛火腿，薄片', 8, '片', 'meat', '|约 100 g'), I('olive-oil', '橄榄油（烤面包）', 1, 'tbsp', 'pantry', 'a')]],
   ['油醋汁', pz_dress + [I('olive-oil', '橄榄油', 0.25, 'cup', 'pantry')]],
   ['上桌', [I('basil', '罗勒叶', 1, '把', 'veg'), I('burrata', '布拉塔奶酪', 2, '球', 'dairy', 'a|约 250 g'), I('black-pepper', '黑胡椒', None, '', 'pantry')]]],
  'steps': ['樱桃番茄对半切，放在架在碗上的滤网里，撒盐拌匀，静置 30 分钟让番茄水滴到碗里。', '面包撕成 2 cm 小块铺烤盘，淋橄榄油、刨柠檬皮；火腿也放上烤盘，180°C 烤 10 分钟。',
   '用滤出来的番茄水加红葱头、细香葱、牛至、红酒醋和蜂蜜，边搅边加橄榄油做成油醋汁。', '番茄、面包、油醋汁和罗勒拌匀，把脆火腿捏碎撒上，布拉塔撕开铺匀。', '撒黑胡椒就可以吃。'],
  'calc': {'div': 4, 'items': [['turkish_bread', 240], ['tomato', 400], ['prosciutto', 100], ['olive_oil', 13.5], ['shallot', 20], ['red_wine_vinegar', 60], ['honey', 21],
    ['olive_oil', 54], ['burrata', 250]]}}})

# 35 Mayak eggs (onehappybite)
save({'id': 'mayak-eggs', 'zh': '韩式麻药鸡蛋（糖浆版）', 'en': 'Mayak eggs (Korean marinated eggs)', 'cuisine': '韩式', 'type': 'S',
 'creator': '@onehappybite', 'url': IG + '/onehappybite/reel/C_gCzasvgU0/', 'src': 'C_gCzasvgU0', 'base': 3, 'time': '20 分钟 + 腌一夜',
 'blurb': '溏心蛋泡在酱油、米糖浆、葱蒜和辣椒调的汁里过夜，配一碗白饭。', 'basenote': '6 个蛋按每人 2 个，3 人份。', 'hero': ['egg', 'light-soy', 'scallion'],
 'orig': {'groups': [['', [I('egg', '大鸡蛋', 6, '个', 'meat')]],
   ['腌汁', [I('onion', '洋葱，切碎', 0.25, '个', 'veg'), I('garlic', '蒜末', 4, '瓣', 'veg'), I('scallion', '葱花', 3, '根', 'veg'), I('red-chili', '红辣椒，切碎', 4, '个', 'veg'),
     I('korean-chili', '韩国青辣椒，切碎', 1, '个', 'veg'), I('water', '水', 0.5, 'cup', 'other', 'x'), I('light-soy', '酱油', 0.5, 'cup', 'pantry'),
     I('rice-syrup', '米糖浆或蜂蜜', 0.33, 'cup', 'pantry'), I('sesame-oil', '香油', 0.5, 'tbsp', 'pantry'), I('sesame-seeds', '白芝麻', 1, 'tbsp', 'pantry')]]],
  'steps': ['一锅水烧开，用漏勺把鸡蛋放进去，盖盖煮 6 分钟就是溏心。', '捞进冰水里泡至少 15 分钟再剥壳。', '碗里放洋葱、蒜、葱、酱油、水、米糖浆、两种辣椒、香油和芝麻，搅到糖浆化开。',
   '剥好的蛋放进腌汁，确保都泡到，盖好冷藏过夜。', '配白饭，多淋一点腌汁。'],
  'nnote': '小菜，不套 650 规则。热量按每人吃掉约四分之一的腌汁算，不含米饭。',
  'calc': {'div': 3, 'items': [['egg', 300], ['light_soy', 32], ['rice_syrup', 27], ['sesame_oil', 1.7], ['sesame_seeds', 2.3], ['onion', 10], ['garlic', 3], ['green_onion', 8]]}}})

# 36 Quick-fold spicy wontons
save({'id': 'spicy-wontons', 'zh': '快手红油抄手', 'en': 'Quick-fold spicy wontons', 'cuisine': '中式', 'type': 'S',
 'creator': '@onehappybite', 'url': IG + '/onehappybite/reel/C-213IDvOxJ/', 'src': 'C-213IDvOxJ', 'base': 4, 'time': '约 40 分钟',
 'blurb': '用一根压舌板挑馅、一握就包好，煮到浮起来淋自制红油。', 'basenote': '一份馅约 40–50 个，按 4 人份、每人约 11 个算。剩下的可以冷冻。',
 'hero': ['wonton-wrapper', 'ground-pork', 'chili-oil'],
 'orig': {'groups': [['馅', [I('wonton-wrapper', '馄饨皮', 1, '包', 'grain', '|约 45 张'), I('ground-pork', '猪肉末', 200, 'g', 'meat'), I('light-soy', '酱油', 1, 'tbsp', 'pantry'),
     I('sesame-oil', '香油', 1, 'tbsp', 'pantry'), I('ginger', '姜末', 2, 'tsp', 'veg'), I('garlic', '蒜末', 3, '瓣', 'veg'), I('scallion', '葱花', 1, '根', 'veg'),
     I('salt', '盐', 0.25, 'tsp', 'pantry'), I('white-pepper', '白胡椒粉', 0.25, 'tsp', 'pantry'), I('egg', '大鸡蛋', 1, '个', 'meat')]],
   ['自制红油', [I('light-soy', '酱油', 2, 'tbsp', 'pantry'), I('black-vinegar', '黑醋', 1, 'tbsp', 'pantry'), I('chili-flakes', '辣椒碎', 0.5, 'tbsp', 'pantry'),
     I('chili-powder', '辣椒粉', 0.5, 'tsp', 'pantry'), I('garlic', '蒜末', 3, '瓣', 'veg'), I('scallion', '葱花', 1, '根', 'veg'), I('oil', '热油', 2, 'tbsp', 'pantry')]]],
  'steps': ['猪肉末加酱油、香油、姜、蒜、葱、盐和白胡椒，用手抓匀，再加鸡蛋拌到馅变得细滑有黏性。',
   '用压舌板或小木片挑 1 tsp 馅放在馄饨皮中间，另一只手把皮往馅收拢、握拳封口，抽出木片。没有木片就用小勺。',
   '红油：辣椒碎、辣椒粉、蒜和葱放碗里，浇上热油，再加酱油和黑醋。', '一大锅水烧开，下抄手轻轻搅，浮起来就熟了。', '盛碗淋红油，趁热吃。'],
  'nnote': '小吃，不套 650 规则。',
  'calc': {'div': 4, 'items': [['wonton_wrapper', 340], ['ground_pork', 200], ['light_soy', 16], ['sesame_oil', 13.5], ['ginger', 6], ['garlic', 18], ['green_onion', 20],
    ['egg', 50], ['light_soy', 32], ['vinegar', 15], ['gochugaru', 5], ['oil', 27]]}}})

# 37 Surf & turf fried rice
st_season = lambda m: [I('light-soy', '酱油', 2 * m, 'tbsp', 'pantry'), I('oyster-sauce', '蚝油', 2 * m, 'tbsp', 'pantry'), I('sesame-oil', '香油', 2, 'tsp', 'pantry'),
  I('honey', '蜂蜜', 2 * m, 'tbsp', 'pantry'), I('white-pepper', '白胡椒粉', 2, 'tsp', 'pantry'), I('garlic', '蒜泥', 4, '瓣', 'veg'), I('ginger', '姜泥', 2, 'tsp', 'veg'),
  I('black-pepper', '黑胡椒', 1, 'tsp', 'pantry')]
st_rice = lambda cups: [I('onion', '洋葱丁', 0.5, '个', 'veg'), I('garlic', '蒜末', 3, '瓣', 'veg'), I('ginger', '姜末', 0.5, 'tsp', 'veg'),
  I('rice', '隔夜冷米饭（熟）', cups, 'cup', 'grain'), I('light-soy', '酱油', 1, 'tbsp', 'pantry'), I('oyster-sauce', '蚝油', 1, 'tbsp', 'pantry'), I('sesame-oil', '香油', 1, 'tsp', 'pantry'),
  I('scallion', '葱花', 0.33, 'cup', 'veg')]
save({'id': 'surf-turf-fried-rice', 'zh': '牛排虾仁炒饭', 'en': 'Surf & turf fried rice', 'cuisine': '美式日料', 'type': 'M',
 'creator': '@alexrioscooks', 'url': IG + '/alexrioscooks/reel/C9xvUQMPWcA/', 'src': 'C9xvUQMPWcA', 'base': 4, 'time': '约 30 分钟',
 'blurb': '铁板烧风：牛排丁和虾分别用蒜香黄油煎，再炒隔夜饭，配 yum yum 酱。',
 'basenote': '原文没写份数：2 lb 蛋白质加 4–5 cup 饭，按 4 人份。炒饭步骤原文只列了食材，是我按常规做法整理的。', 'hero': ['sirloin', 'shrimp', 'rice'],
 'orig': {'groups': [['牛排和虾', [I('shrimp', '生虾仁（去壳去肠）', 1, 'lb', 'meat'), I('sirloin', '上等西冷牛排，切丁', 1, 'lb', 'meat')]],
   ['腌料（两种各一份，合计）', st_season(1)],
   ['蒜香黄油', [I('butter', '无盐黄油（软化）', 0.33, 'cup', 'dairy'), I('garlic', '蒜泥', 2, '瓣', 'veg'), I('light-soy', '酱油', 1, 'tsp', 'pantry')]],
   ['Yum yum 酱', [I('mayo', '蛋黄酱', 0.5, 'cup', 'pantry'), I('butter', '融化黄油', 2, 'tbsp', 'dairy'), I('ketchup', '番茄酱', 0.5, 'tbsp', 'pantry'),
     I('rice-vinegar', '米醋', 0.5, 'tbsp', 'pantry'), I('paprika', '红椒粉', 0.5, 'tbsp', 'pantry'), I('sugar', '白糖', 1, 'tsp', 'pantry'), I('ginger', '姜粉', 0.5, 'tsp', 'pantry')]],
   ['炒饭', [I('peas-carrots', '冷冻豌豆胡萝卜', 0.33, 'cup', 'other'), I('oil', '油', 1, 'tbsp', 'pantry', 'a')] + st_rice(4.5)]],
  'steps': ['牛排丁和虾分开放，各自拌一份腌料。', '蒜香黄油材料拌匀；yum yum 酱材料拌匀备用。', '中大火先煎牛排 2–3 分钟，加 1 tsp 蒜香黄油，盛出。',
   '同一锅煎虾到变色，加蒜香黄油，盛出。', '锅里加油和剩下的蒜香黄油，炒洋葱、蒜和姜到软，加豌豆胡萝卜。', '下冷饭炒散，加酱油、蚝油和香油炒匀，放回牛排和虾，撒葱花。', '配 yum yum 酱。'],
  'nnote': '黄油（约 ½ cup）和 yum yum 酱是热量大头。',
  'calc': {'div': 4, 'items': [['shrimp_raw', 454], ['sirloin', 454], ['light_soy', 32], ['oyster_sauce', 36], ['sesame_oil', 9], ['honey', 42], ['garlic', 24], ['ginger', 6],
    ['butter', 75], ['mayo', 112], ['butter', 28], ['ketchup', 8], ['sugar', 4], ['peas_carrots', 45], ['oil', 13.5], ['onion', 55], ['rice_cooked', 711],
    ['light_soy', 16], ['oyster_sauce', 18], ['sesame_oil', 4.5], ['green_onion', 30]]}},
 'light': {'changes': [['蒜香黄油', '⅓ cup → 1 tbsp', '只在牛排和虾起锅前各加一点，蒜香还在'], ['炒饭用油', '1 tbsp 油 → 1 tsp', ''],
    ['Yum yum 酱', '½ cup 蛋黄酱 + 2 tbsp 黄油 → 3 tbsp 蛋黄酱 + ¼ cup 0% 希腊酸奶', '番茄酱、红椒粉、糖和醋不变，味道很接近'], ['蜂蜜', '2 tbsp → 1 tbsp', ''],
    ['米饭', '4½ cup → 2½ cup，豌豆胡萝卜 ⅓ cup → 1½ cup', '分量看起来差不多']],
  'groups': [['牛排和虾', [I('shrimp', '生虾仁', 1, 'lb', 'meat'), I('sirloin', '西冷牛排丁', 1, 'lb', 'meat')]],
    ['腌料（合计）', st_season(0.5)],
    ['蒜香黄油', [I('butter', '无盐黄油', 1, 'tbsp', 'dairy'), I('garlic', '蒜泥', 2, '瓣', 'veg'), I('light-soy', '酱油', 1, 'tsp', 'pantry')]],
    ['Yum yum 酱', [I('mayo', '蛋黄酱', 3, 'tbsp', 'pantry'), I('greek-yogurt', '0% 希腊酸奶', 0.25, 'cup', 'dairy'), I('ketchup', '番茄酱', 0.5, 'tbsp', 'pantry'),
      I('rice-vinegar', '米醋', 0.5, 'tbsp', 'pantry'), I('paprika', '红椒粉', 0.5, 'tbsp', 'pantry'), I('sugar', '白糖', 1, 'tsp', 'pantry')]],
    ['炒饭', [I('peas-carrots', '冷冻豌豆胡萝卜', 1.5, 'cup', 'other'), I('oil', '油', 1, 'tsp', 'pantry')] + st_rice(2.5)]],
  'steps': ['牛排和虾分别腌。', '牛排煎 2–3 分钟、虾煎到变色，起锅前各加 ½ tbsp 蒜香黄油。', '1 tsp 油炒洋葱蒜姜和豌豆胡萝卜，下 2½ cup 冷饭炒散调味。', '放回牛排和虾，配酸奶版 yum yum 酱。'],
  'calc': {'div': 4, 'items': [['shrimp_raw', 454], ['sirloin', 454], ['light_soy', 16], ['oyster_sauce', 18], ['sesame_oil', 9], ['honey', 21], ['garlic', 24], ['ginger', 6],
    ['butter', 14], ['mayo', 42], ['greek_yogurt_0', 60], ['ketchup', 8], ['sugar', 4], ['peas_carrots', 200], ['oil', 4.5], ['onion', 55], ['rice_cooked', 395],
    ['light_soy', 16], ['oyster_sauce', 18], ['sesame_oil', 4.5], ['green_onion', 30]]}}})

# 38 Mango tiramisu
save({'id': 'mango-tiramisu', 'zh': '芒果提拉米苏', 'en': 'Mango tiramisu', 'cuisine': '甜点', 'type': 'D',
 'creator': '@thefoodloverfromcapital', 'url': IG + '/thefoodloverfromcapital/reel/C7ZA0Q0opva/', 'src': 'C7ZA0Q0opva', 'base': 8, 'time': '约 30 分钟 + 冷藏 4–5 小时',
 'blurb': '手指饼干蘸牛奶，铺马斯卡彭芒果奶油，最上面一层芒果泥冻，免烤。',
 'basenote': '原文只列了材料，没写手指饼干和炼乳的量：按一盒约 24 根、炼乳 ½ 罐、8 人份算。步骤是按材料和视频整理的。', 'hero': ['mango', 'mascarpone', 'ladyfingers'],
 'orig': {'groups': [['', [I('ladyfingers', '手指饼干', 24, '根', 'grain', 'a'), I('milk', '牛奶（蘸饼干）', 1, 'cup', 'dairy'), I('cream', '淡奶油', 390, 'ml', 'dairy'),
     I('mascarpone', '马斯卡彭', 1, 'cup', 'dairy'), I('condensed-milk', '甜炼乳（按芒果甜度调）', 0.5, '罐', 'pantry', 'a|约 200 g'), I('mango', '芒果泥', 1, 'cup', 'veg')]],
   ['顶层', [I('mango', '芒果泥', 1, 'cup', 'veg', 'a'), I('gelatin', '吉利丁粉（可不放）', 1, 'tsp', 'pantry')]]],
  'steps': ['淡奶油打到六七分发，加入马斯卡彭和甜炼乳拌匀，再拌入 1 cup 芒果泥。', '手指饼干快速蘸一下牛奶，铺满容器底部。', '抹一半芒果奶油，再铺一层蘸了牛奶的饼干，抹上剩下的奶油。',
   '等这一层冷却定型后再做顶层：芒果泥加 1 tsp 吉利丁粉（用一点热水化开），铺在最上面。不加吉利丁也可以，口感更软滑。', '冷藏 4–5 小时再切。'],
  'nnote': '甜点，不套 650 规则。',
  'calc': {'div': 8, 'items': [['ladyfingers', 200], ['whole_milk', 240], ['heavy_cream', 390], ['mascarpone', 230], ['condensed_milk', 200], ['mango', 500], ['gelatin', 3]]}}})

# 39 Mayak eggs (yourfriendalanna)
save({'id': 'mayak-eggs-easy', 'zh': '韩式麻药鸡蛋（白糖简易版）', 'en': 'Korean mayak eggs (easy version)', 'cuisine': '韩式', 'type': 'S',
 'creator': '@yourfriendalanna', 'url': IG + '/yourfriendalanna/reel/C98B_dDy65t/', 'src': 'C98B_dDy65t', 'base': 3, 'time': '15 分钟 + 腌一夜',
 'blurb': '更简单的一版：酱油、水、白糖、蒜和葱，煮 7 分钟的溏心蛋泡一夜，适合一周早餐备餐。', 'basenote': '6 个蛋按每人 2 个，3 人份。', 'hero': ['egg', 'scallion', 'korean-chili'],
 'orig': {'groups': [['', [I('egg', '鸡蛋', 6, '个', 'meat')]],
   ['腌汁', [I('water', '水', 0.5, 'cup', 'other', 'x'), I('light-soy', '生抽', 0.5, 'cup', 'pantry'), I('sugar', '白糖', 0.25, 'cup', 'pantry'), I('sesame-seeds', '芝麻', 1, 'tbsp', 'pantry'),
     I('garlic', '蒜末', 2, '瓣', 'veg'), I('scallion', '葱花', 3, '根', 'veg'), I('korean-chili', '韩国辣椒，切片', 3, '个', 'veg')]]],
  'steps': ['腌汁材料全部混匀。', '鸡蛋煮约 7 分钟，蛋黄还是软的。', '剥壳后放进保鲜盒，倒入腌汁。', '冷藏过夜。'],
  'nnote': '小菜，不套 650 规则。热量按每人吃掉约四分之一的腌汁算。',
  'calc': {'div': 3, 'items': [['egg', 300], ['light_soy', 32], ['sugar', 13], ['sesame_seeds', 2.3], ['garlic', 2], ['green_onion', 8]]}}})
print('batch 4 written')
