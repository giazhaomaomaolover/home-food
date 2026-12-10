import json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def I(key, name, q, u, aisle, f=''): return [key, name, q, u, aisle, f]
def save(r): json.dump(r, open(f"recipes/{r['id']}.json", 'w'), ensure_ascii=False, indent=1)
IG = 'https://www.instagram.com'
INFER = '原文只有食材（或只写了一半），步骤是我按常规做法整理的。'

# 60 One-pan lemon chicken
save({'id': 'one-pan-lemon-chicken', 'zh': '一锅柠檬番茄烤鸡腿', 'en': 'One-pan lemon chicken', 'cuisine': '地中海', 'type': 'M',
 'creator': '@shredhappens', 'url': IG + '/shredhappens/reel/C74nJ3uum7N/', 'src': 'C74nJ3uum7N', 'base': 4, 'time': '约 50 分钟',
 'blurb': '带皮鸡腿刷柠檬汁、番茄膏和漆树粉调的酱，铺在紫洋葱上烤，出炉前再刷一次，配黄瓜牛油果沙拉。',
 'basenote': '原文 4 块鸡腿，没写人数，按每人 1 块；不含主食，想加米饭或藜麦另算。', 'hero': ['chicken-thigh', 'lemon', 'sumac'],
 'orig': {'groups': [['鸡肉', [I('red-onion', '紫洋葱，切薄片', 1, '个', 'veg'), I('chicken-thigh', '带骨带皮鸡腿', 4, '块', 'meat')]],
   ['酱', [I('lemon', '大柠檬，取汁', 1, '个', 'veg'), I('tomato-paste', '番茄膏', 2, 'tbsp', 'pantry'), I('olive-oil', '橄榄油', 2, 'tbsp', 'pantry'), I('paprika', '甜红椒粉', 1, 'tbsp', 'pantry'),
     I('garlic-powder', '蒜粉', 1, 'tbsp', 'pantry'), I('oregano', '牛至或百里香', 0.5, 'tbsp', 'pantry'), I('sumac', '漆树粉', 1, 'tbsp', 'pantry'), I('salt', '盐、黑胡椒', None, '', 'pantry')]],
   ['黄瓜牛油果沙拉', [I('cucumber', '迷你黄瓜，切细丁', 2, '根', 'veg'), I('avocado', '小牛油果，切块', 1, '个', 'veg'), I('red-onion', '紫洋葱碎', 3, 'tbsp', 'veg'),
     I('cilantro', '香菜碎', 2, 'tbsp', 'veg'), I('oregano', '干牛至', 0.5, 'tsp', 'pantry'), I('olive-oil', '橄榄油', 1, 'tbsp', 'pantry')]]],
  'steps': ['烤箱预热 425°F（220°C）。', '紫洋葱切薄片铺在烤盘底部。鸡腿用厨房纸吸干，放在洋葱上回温。', '大碗里把柠檬汁、番茄膏、橄榄油、盐、胡椒、红椒粉、蒜粉、牛至和漆树粉拌匀。',
   '把酱刷满鸡腿各面，留一些等会儿再刷。', '先烤 35 分钟，取出再刷一层酱，放回去烤 5 分钟。', '黄瓜、牛油果、紫洋葱、香菜、牛至、橄榄油、盐和胡椒拌成沙拉。', '鸡腿配沙拉上桌。'],
  'calc': {'div': 4, 'items': [['red_onion', 180], ['thigh_skin', 520], ['lemon_juice', 45], ['tomato_paste', 32], ['olive_oil', 27], ['spices', 25], ['cucumber', 200],
    ['avocado', 120], ['coriander', 8], ['olive_oil', 13.5]]}}})

# 61 Spicy butter prawns
save({'id': 'spicy-butter-prawns', 'zh': '喀拉拉辣黄油大虾', 'en': 'Spicy butter prawns', 'cuisine': '印度', 'type': 'M',
 'creator': '@chef_yazee', 'url': IG + '/chef_yazee/reel/C7l1sWJPOBv/', 'src': 'C7l1sWJPOBv', 'base': 2, 'time': '约 30 分钟',
 'blurb': '大虾用克什米尔辣椒粉、姜黄和柠檬腌过，黄油煎，再用孜然、咖喱叶和姜蒜炒成辣黄油酱裹上。',
 'basenote': '原文 500 g 带壳虾，没写黄油量和份数：按 3 tbsp 黄油、2 人份，每人配一碗饭。', 'hero': ['shrimp', 'butter', 'curry-leaves'],
 'orig': {'groups': [['腌虾', [I('shrimp', '大虾（带壳重）', 500, 'g', 'meat'), I('chili-powder', '克什米尔辣椒粉', 2, 'tsp', 'pantry'), I('turmeric', '姜黄粉', 0.5, 'tsp', 'pantry'),
     I('black-pepper', '黑胡椒粉', 1, 'tsp', 'pantry'), I('salt', '盐', None, '', 'pantry'), I('lemon', '柠檬汁', 0.5, '个', 'veg')]],
   ['辣黄油酱', [I('butter', '黄油（分两次用）', 3, 'tbsp', 'dairy', 'a'), I('cumin-seeds', '孜然籽', 0.5, 'tsp', 'pantry'), I('ginger-garlic', '姜蒜泥', 1, 'tbsp', 'veg'),
     I('chili-flakes', '辣椒碎', 1, 'tsp', 'pantry'), I('curry-leaves', '咖喱叶', 1, '把', 'veg'), I('chili-powder', '克什米尔辣椒粉', 2, 'tsp', 'pantry'), I('turmeric', '姜黄粉', 0.5, 'tsp', 'pantry'),
     I('black-pepper', '黑胡椒', 1, 'tsp', 'pantry'), I('water', '水', None, '', 'other', 'x')]],
   ['配餐', [I('rice', '白米（生）', 120, 'g', 'grain', 'a|每人 60 g ≈ 熟饭 1 碗')]]],
  'steps': ['虾去壳去肠，加克什米尔辣椒粉、姜黄、黑胡椒、盐和半个柠檬汁拌匀，腌 10–15 分钟。', '平底锅放黄油，分批把虾煎 3–4 分钟，不要挤在一起，盛出。',
   '锅里剩的黄油再加一点，放孜然籽、姜蒜泥、辣椒碎和咖喱叶，炒到没有生味。', '加盐、克什米尔辣椒粉、姜黄和黑胡椒炒 10 秒，加一点水做成酱汁。',
   '放回虾翻匀裹上酱，尝咸淡，挤几滴柠檬。'],
  'calc': {'div': 2, 'items': [['shrimp_raw', 340], ['spices', 12], ['lemon_juice', 20], ['butter', 42], ['garlic', 8], ['ginger', 8]], 'plate': [['rice_cooked', 158]]}}})

# 62 Chicken tikka masala burritos
save({'id': 'tikka-masala-burritos', 'zh': '咖喱鸡肉卷饼（冷冻备餐）', 'en': 'Chicken tikka masala burritos', 'cuisine': '印度墨西哥融合', 'type': 'M',
 'creator': '@stealth_health_life', 'url': IG + '/stealth_health_life/reel/C7ul8ZhJjbZ/', 'src': 'C7ul8ZhJjbZ', 'base': 11, 'time': '约 1.5 小时',
 'blurb': '一次做 11 个冷冻卷饼：烤到微焦的酸奶腌鸡胸，泡在酸奶版 tikka masala 酱里，加骨汤米饭卷起来。',
 'basenote': '原文做 11 个，作者标每个 480 kcal / 40 g 蛋白。', 'hero': ['chicken-breast', 'garam-masala', 'flour-tortilla'],
 'orig': {'groups': [['香料（一半腌肉、一半做酱）', [I('smoked-paprika', '烟熏红椒粉', 3, 'tbsp', 'pantry'), I('cumin', '孜然粉', 2, 'tbsp', 'pantry'), I('garam-masala', 'garam masala', 1, 'tbsp', 'pantry'),
     I('coriander-ground', '芫荽籽粉', 1, 'tbsp', 'pantry'), I('turmeric', '姜黄粉', 1, 'tsp', 'pantry'), I('cayenne', '卡宴辣椒粉', 1, 'tsp', 'pantry')]],
   ['腌鸡', [I('chicken-breast', '鸡胸肉', 48, 'oz', 'meat'), I('yogurt', '原味酸奶', 240, 'g', 'dairy'), I('garlic', '蒜末', 2, 'tbsp', 'veg'), I('ginger', '姜泥', 2, 'tbsp', 'veg'),
     I('lemon', '柠檬汁', 2, '个', 'veg'), I('salt', '盐', 2, 'tbsp', 'pantry')]],
   ['Masala 酱', [I('butter', '黄油', 30, 'g', 'dairy'), I('onion', '洋葱，切碎', 2, '个', 'veg'), I('garlic', '蒜末', 2, 'tbsp', 'veg'), I('ginger', '姜泥', 2, 'tbsp', 'veg'),
     I('tomato-paste', '番茄膏', 4, 'tbsp', 'pantry'), I('canned-tomato', '番茄罐头', 14.5, 'oz', 'pantry'), I('water', '水', 150, 'ml', 'other', 'x'), I('cilantro', '香菜', 1, '把', 'veg'),
     I('greek-yogurt', '低脂希腊酸奶', 200, 'g', 'dairy'), I('butter', '黄油', 15, 'g', 'dairy')]],
   ['米饭和饼皮', [I('rice', '巴斯马蒂米（生）', 200, 'g', 'grain'), I('bone-broth', '鸡骨汤', 350, 'g', 'pantry'), I('flour-tortilla', '大号卷饼皮', 11, '张', 'grain')]],
   ['香草酸奶蘸酱', [I('greek-yogurt', '低脂希腊酸奶', 600, 'g', 'dairy'), I('lemon', '柠檬汁', 1, '个', 'veg'), I('milk', '牛奶', 80, 'ml', 'dairy'), I('honey', '蜂蜜', 15, 'g', 'pantry'),
     I('chives', '细香葱或香菜碎', None, '', 'veg')]]],
  'steps': ['香料混匀，分成两半。', '鸡胸和酸奶、蒜、姜、柠檬汁、盐和一半香料拌匀腌。', '黄油大火炒洋葱到透明微焦，加蒜姜炒 3–4 分钟。',
   '加番茄膏和另一半香料煮 1 分钟；加番茄罐头、水和香菜梗，煮 10–15 分钟，打到完全顺滑。', '拌入希腊酸奶、黄油和香菜，小火保温，加盐调味。',
   '鸡胸烤到表面焦、里面稍微没熟（约 10 分钟），切丁放进酱里，盖盖小火煮 15–20 分钟。', '米用鸡骨汤煮熟，和咖喱鸡拌在一起，冷藏 20 分钟变稠更好卷。',
   '分到 11 张饼皮上卷好，冷冻。吃的时候用湿厨房纸包着微波 2 分钟，再空气炸 375°F 6–8 分钟。', '蘸酱材料拌匀配着吃。'],
  'nnote': '作者标每个 480 kcal；我按普通大号面粉饼皮算略高。',
  'calc': {'div': 11, 'items': [['spices', 40], ['chicken_breast', 1360], ['plain_yogurt', 240], ['garlic', 36], ['ginger', 36], ['lemon_juice', 90], ['butter', 45], ['onion', 300],
    ['tomato_paste', 64], ['canned_tomato', 411], ['coriander', 20], ['greek_yogurt_2', 200], ['rice_dry', 200], ['bone_broth', 350], ['flour_tortilla', 770],
    ['greek_yogurt_2', 600], ['lemon_juice', 45], ['skim_milk', 80], ['honey', 15]]}}})

# 63 Arayes skewers
save({'id': 'arayes-skewers', 'zh': '牛肉卷饼烤串（Arayes）', 'en': 'Arayes skewers', 'cuisine': '中东', 'type': 'M',
 'creator': '@rachellikatz', 'url': IG + '/rachellikatz/reel/C7U8b83Pq91/', 'src': 'C7U8b83Pq91', 'base': 4, 'time': '约 30 分钟',
 'blurb': '薄薄一层调味牛肉末抹在卷饼上卷起，穿成串切段，烤到外脆里多汁。', 'basenote': '原文 4 张卷饼，按 4 人份；蘸酱不计。', 'hero': ['ground-beef', 'tortilla', 'parsley'],
 'orig': {'groups': [['', [I('tortilla', '10 寸卷饼', 4, '张', 'grain'), I('ground-beef', '牛肉末', 1, 'lb', 'meat', 'a|按 85/15 算'), I('onion', '洋葱，切很碎', 0.5, '个', 'veg'),
     I('parsley', '新鲜欧芹碎', 0.25, 'cup', 'veg'), I('salt', '盐', 1, 'tsp', 'pantry'), I('garlic-powder', '蒜粉', 1, 'tsp', 'pantry'), I('black-pepper', '黑胡椒', 0.5, 'tsp', 'pantry'),
     I('ketchup', '番茄酱', 1, 'tbsp', 'pantry')]]],
  'steps': ['牛肉末、洋葱、欧芹、香料和番茄酱拌匀。', '卷饼摊平，均匀抹一薄层肉馅。', '卷成长条，其余卷饼一样做完。', '几条并排放好，用 4–5 根签子穿起来，签子之间留宽一点。',
   '用快刀在签子之间切开，变成一串串肉卷。', '放烤架上每面烤到喜欢的熟度，配喜欢的蘸酱。'],
  'calc': {'div': 4, 'items': [['flour_tortilla', 280], ['ground_beef_85', 454], ['onion', 75], ['parsley', 15], ['ketchup', 17]]}}})

# 64 Beef pad see ew
bp_mar = lambda so: [I('garlic', '蒜末', 1, '瓣', 'veg'), I('light-soy', '酱油', 1, 'tbsp', 'pantry'), I('oyster-sauce', '蚝油', 1, 'tbsp', 'pantry'), I('sesame-oil', '香油', so, 'tsp', 'pantry'),
  I('black-pepper', '黑胡椒', 0.25, 'tsp', 'pantry')]
bp_sauce = [I('oyster-sauce', '蚝油', 2, 'tbsp', 'pantry'), I('light-soy', '酱油', 1, 'tbsp', 'pantry'), I('sugar', '白糖', 1, 'tbsp', 'pantry'), I('fish-sauce', '鱼露', 1, 'tsp', 'pantry')]
save({'id': 'beef-pad-see-ew', 'zh': '牛肉酱油炒河粉', 'en': 'Beef pad see ew', 'cuisine': '泰式', 'type': 'M',
 'creator': '@maxiskitchen', 'url': IG + '/maxiskitchen/reel/C7cdUbWyOyL/', 'src': 'C7cdUbWyOyL', 'base': 3, 'time': '35 分钟',
 'blurb': '腌过的牛腩片、炒蛋和芥蓝，河粉先单层煎出焦边再下酱，起锅前加一点醋。', 'basenote': '原文 2–3 人份，按 3 人份算。', 'hero': ['flank-steak', 'rice-noodles', 'gai-lan'],
 'orig': {'groups': [['牛肉', [I('flank-steak', '牛腹肉 flank，切薄片', 8, 'oz', 'meat')] + bp_mar(3)],
   ['酱汁', bp_sauce],
   ['炒', [I('rice-noodles', '新鲜宽河粉（或 8 oz 干河粉）', 16, 'oz', 'grain'), I('oil', '牛油果油（分三次）', 3, 'tbsp', 'pantry'), I('egg', '鸡蛋', 2, '个', 'meat'),
     I('garlic', '蒜末', 3, '瓣', 'veg'), I('gai-lan', '芥蓝，斜切薄片', 4, '棵', 'veg', '|约 150 g'), I('vinegar', '白醋或米醋', 1, 'tbsp', 'pantry')]]],
  'steps': ['牛肉片加腌料拌匀，冷藏至少 15 分钟。', '酱汁混匀。', '新鲜河粉用手在砧板上搓开、一片片分开（干河粉就先煮好拌油）。',
   '炒锅中大火 1 tbsp 油，牛肉炒 3–4 分钟刚熟，盛出。', '打蛋炒散，再加 1 tbsp 油、芥蓝和蒜炒 1–2 分钟到芥蓝翠绿，全部盛出。',
   '加最后 1 tbsp 油，河粉单层铺开煎 2–3 分钟到有焦边，加酱汁炒 1–2 分钟。', '放回牛肉、蛋和菜再炒 1–2 分钟，关火拌入醋。'],
  'calc': {'div': 3, 'items': [['flank_steak', 227], ['garlic', 3], ['light_soy', 16], ['oyster_sauce', 18], ['sesame_oil', 13.5], ['oyster_sauce', 36], ['light_soy', 16], ['sugar', 12.5],
    ['fish_sauce', 6], ['rice_noodles_fresh', 454], ['oil', 40.5], ['egg', 100], ['garlic', 9], ['gai_lan', 150], ['vinegar', 15]]}},
 'light': {'changes': [['油', '3 tbsp → 1½ tbsp', '不粘锅照样能煎出焦边'], ['腌料香油', '1 tbsp → 1 tsp', ''], ['河粉', '16 oz → 12 oz', ''], ['牛肉', '8 oz → 10 oz', '蛋白质更多'],
    ['芥蓝', '4 棵 → 约 300 g', '']],
  'groups': [['牛肉', [I('flank-steak', '牛腹肉 flank，切薄片', 10, 'oz', 'meat')] + bp_mar(1)],
    ['酱汁', bp_sauce],
    ['炒', [I('rice-noodles', '新鲜宽河粉', 12, 'oz', 'grain'), I('oil', '牛油果油', 1.5, 'tbsp', 'pantry'), I('egg', '鸡蛋', 2, '个', 'meat'), I('garlic', '蒜末', 3, '瓣', 'veg'),
      I('gai-lan', '芥蓝', 300, 'g', 'veg'), I('vinegar', '白醋', 1, 'tbsp', 'pantry')]]],
  'steps': ['同原版腌牛肉、调酱、分开河粉。', '每一步只用 ½ tbsp 油：炒牛肉、炒蛋和芥蓝、煎河粉。', '合在一起炒匀，关火加醋。'],
  'calc': {'div': 3, 'items': [['flank_steak', 283], ['garlic', 3], ['light_soy', 16], ['oyster_sauce', 18], ['sesame_oil', 4.5], ['oyster_sauce', 36], ['light_soy', 16], ['sugar', 12.5],
    ['fish_sauce', 6], ['rice_noodles_fresh', 340], ['oil', 20], ['egg', 100], ['garlic', 9], ['gai_lan', 300], ['vinegar', 15]]}}})

# 65 Slow cooker chicken parm pasta
save({'id': 'chicken-parm-pasta', 'zh': '慢炖锅高蛋白鸡肉帕尔玛意面', 'en': 'High-protein chicken parmesan pasta', 'cuisine': '意大利', 'type': 'M',
 'creator': '@stealth_health_life', 'url': IG + '/stealth_health_life/reel/C639jWMrLIx/', 'src': 'C639jWMrLIx', 'base': 10, 'time': '慢炖 2–4 小时',
 'blurb': '鸡胸和番茄罐头慢炖后撕开，拌半熟意面和打顺的茅屋芝士奶油酱，一次做 10 份冷冻。', 'basenote': '原文做 10 份，作者标每份 475 kcal / 43 g 蛋白。',
 'hero': ['chicken-breast', 'parmesan', 'cottage-cheese'],
 'orig': {'groups': [['慢炖', [I('chicken-breast', '鸡胸肉', 1120, 'g', 'meat'), I('canned-tomato', '整颗或碎番茄罐头（28 oz）', 1, '罐', 'pantry'), I('tomato-paste', '番茄膏', 2, 'tbsp', 'pantry'),
     I('garlic', '蒜末', 2, 'tbsp', 'veg'), I('salt', '粗盐', 1.5, 'tbsp', 'pantry'), I('herbs', '意式综合香草', 1, 'tbsp', 'pantry'), I('spice', '黑胡椒、洋葱粉、辣椒碎各 1 tsp', None, '', 'pantry'),
     I('parmesan', '帕尔玛干酪', 15, 'g', 'dairy')]],
   ['意面和奶油酱', [I('pasta', '意面（煮到一半熟）', 672, 'g', 'grain'), I('cottage-cheese', '2% 茅屋芝士', 300, 'g', 'dairy'), I('milk', '脱脂牛奶', 240, 'ml', 'dairy'),
     I('cream-cheese', '低脂奶油奶酪', 100, 'g', 'dairy'), I('parmesan', '帕尔玛干酪', 150, 'g', 'dairy'), I('miso', '白味噌（可选）', 1, 'tbsp', 'pantry'), I('basil', '罗勒碎', None, '', 'veg')]]],
  'steps': ['鸡胸、番茄罐头、番茄膏、蒜、盐和所有香料、15 g 帕尔玛放进慢炖锅。', '高温 2–3 小时或低温 3–4 小时。', '意面只煮包装时间的一半。',
   '茅屋芝士、牛奶、奶油奶酪、帕尔玛和味噌打 2–3 分钟到完全顺滑（稍微加热更好打）。', '鸡肉在锅里撕开，倒入奶油酱和半熟意面拌匀，加盐和胡椒，撒罗勒。',
   '分装冷冻。吃时加 2–3 tbsp 牛奶或水，盖纸巾微波 3–5 分钟。'],
  'nnote': '作者标每份 475 kcal；我按干意面重量算略高。',
  'calc': {'div': 10, 'items': [['chicken_breast', 1120], ['canned_tomato', 784], ['tomato_paste', 32], ['garlic', 18], ['spices', 10], ['parmesan', 165], ['pasta_dry', 672],
    ['cottage_cheese', 300], ['skim_milk', 240], ['cream_cheese_light', 100], ['miso', 17]]}}})

# 66 Bossam (ricezhangg)
bs_pork = lambda name, w=600: [I('pork', name, w, 'g', 'meat', 'a'), I('coffee', '咖啡', 0.5, 'cup', 'other'), I('shaoxing', '绍兴酒或烧酒', 0.25, 'cup', 'pantry'),
  I('onion', '洋葱', 0.5, '个', 'veg'), I('garlic', '蒜', 5, '瓣', 'veg'), I('ginger', '姜，切片', 1, '块', 'veg'), I('miso', '韩式大酱', 1, 'tbsp', 'pantry')]
bs_wrap = [I('napa', '大白菜叶（蒸软）', 300, 'g', 'veg', 'a'), I('kimchi', '泡菜', 150, 'g', 'veg', 'a'), I('garlic', '生蒜片', None, '', 'veg'), I('pickled-radish', '粉色萝卜片 ssam mu', 1, '包', 'other', 'a|约 100 g'),
  I('rice-paper', '米纸', 6, '张', 'grain', 'a'), I('salad-greens', '豌豆苗、彩椒、薄荷、香菜', 150, 'g', 'veg', 'a')]
save({'id': 'bossam-wraps', 'zh': '韩式白切五花肉包饭（菠萨姆）', 'en': 'Easy bossam with cabbage & rice paper wraps', 'cuisine': '韩式', 'type': 'M',
 'creator': '@ricezhangg', 'url': IG + '/ricezhangg/reel/C67KtDTvNHk/', 'src': 'C67KtDTvNHk', 'base': 3, 'time': '约 1.5 小时',
 'blurb': '五花肉加咖啡、米酒和大酱小火煮软，切片包白菜、泡菜和萝卜片，或卷成米纸卷蘸花生酱。',
 'basenote': '原文没写肉和配菜的量：按 600 g 五花肉、3 人份；花生酱按每人吃掉约四分之一算。', 'hero': ['pork', 'kimchi', 'napa'],
 'orig': {'groups': [['煮肉', bs_pork('五花肉（整块）')],
   ['包着吃', bs_wrap],
   ['花生酱', [I('peanut-butter', '花生酱', 0.5, 'cup', 'pantry'), I('sunflower-butter', '葵花籽酱（或再用花生酱）', 0.5, 'cup', 'pantry'), I('hoisin', '海鲜酱', 2, 'tbsp', 'pantry'),
     I('sesame-oil', '香油', 2, 'tbsp', 'pantry'), I('mirin', '味醂', 2, 'tbsp', 'pantry')]]],
  'steps': ['五花肉、咖啡、米酒、洋葱、蒜、姜和大酱放锅里，加水没过，小火中火煮 45 分钟–1 小时。', '放在汤里凉下来，肉会保持多汁。', '切片（可以蘸香油加盐）。',
   '白菜叶蒸软，配泡菜、生蒜片和萝卜片包着吃。', '米纸卷：米纸过温水，放肉片和蔬菜，两边折进去卷紧。', '花生酱材料放玻璃罐里拌匀，蘸米纸卷。'],
  'nnote': '五花肉一块就有约 3,100 kcal，是热量大头。',
  'calc': {'div': 3, 'items': [['pork_belly', 600], ['shaoxing', 15], ['onion', 30], ['miso', 6], ['napa', 300], ['kimchi', 150], ['pickled_radish', 100], ['rice_paper', 54],
    ['salad_greens', 150], ['peanut_butter', 32], ['sunflower_butter', 32], ['hoisin', 9], ['sesame_oil', 7], ['mirin', 9]]}},
 'light': {'changes': [['猪肉', '五花肉 → 梅花肉（猪颈肩肉）', '韩国白切肉也常用梅花肉，一样嫩，肥肉少很多'], ['分量', '每人约 200 g → 150 g 熟肉，白菜和生菜多一些', ''],
    ['花生酱', '花生酱 + 葵花籽酱 → 只用 2 tbsp 花生酱加青柠汁和水调稀', '每人约 1 tbsp']],
  'groups': [['煮肉', bs_pork('梅花肉（整块）', 450)],
    ['包着吃', [I('napa', '大白菜叶（蒸软）', 450, 'g', 'veg'), I('kimchi', '泡菜', 150, 'g', 'veg'), I('garlic', '生蒜片', None, '', 'veg'), I('pickled-radish', '萝卜片 ssam mu', 1, '包', 'other'),
      I('rice-paper', '米纸', 6, '张', 'grain'), I('salad-greens', '豌豆苗、彩椒、薄荷、香菜', 250, 'g', 'veg')]],
    ['淡花生酱', [I('peanut-butter', '花生酱', 3, 'tbsp', 'pantry'), I('hoisin', '海鲜酱', 1, 'tbsp', 'pantry'), I('lime', '青柠汁', 1, '个', 'veg'), I('water', '温水', 2, 'tbsp', 'other', 'x')]]],
  'steps': ['梅花肉同原版加咖啡、米酒、大酱煮 45 分钟–1 小时，泡汤里放凉。', '切薄片，配大量白菜、生菜和泡菜包着吃。', '花生酱用海鲜酱、青柠汁和温水调稀，蘸米纸卷。'],
  'calc': {'div': 3, 'items': [['pork_shoulder', 450], ['shaoxing', 15], ['onion', 30], ['miso', 6], ['napa', 450], ['kimchi', 150], ['pickled_radish', 100], ['rice_paper', 54],
    ['salad_greens', 250], ['peanut_butter', 48], ['hoisin', 18], ['lime_juice', 30]]}}})

# 67 Budae jjigae
bj_sauce = [I('gochujang', '韩式辣酱', 2, 'tbsp', 'pantry'), I('gochugaru', '韩国辣椒粉', 1, 'tbsp', 'pantry'), I('light-soy', '酱油', 1, 'tbsp', 'pantry'), I('mirin', '味醂', 1, 'tbsp', 'pantry'),
  I('sugar', '白糖', 2, 'tsp', 'pantry'), I('garlic', '蒜末', 5, '瓣', 'veg')]
save({'id': 'budae-jjigae', 'zh': '部队锅', 'en': 'Budae jjigae (Korean army stew)', 'cuisine': '韩式', 'type': 'M',
 'creator': '@derekkchen', 'url': IG + '/derekkchen/reel/C6ZDR-XxMFj/', 'src': 'C6ZDR-XxMFj', 'base': 3, 'time': '约 30 分钟',
 'blurb': '午餐肉、小香肠、泡菜、年糕和豆腐码在锅里，浇辣酱和高汤，煮开放泡面和芝士片。', 'basenote': '原文没写份数，按 3 人份算。', 'hero': ['spam', 'kimchi', 'ramen'],
 'orig': {'groups': [['', [I('onion', '洋葱丝', 1, 'cup', 'veg'), I('scallion', '葱白段', 0.25, 'cup', 'veg'), I('spam', '午餐肉，切片', 1, '罐', 'meat'), I('sausage', '韩式小香肠（切花刀）', 7, '根', 'meat', '|6–8 根'),
     I('mushroom', '蟹味菇', 0.75, 'cup', 'veg'), I('enoki', '金针菇', 1, '小把', 'veg'), I('tofu', '豆腐，切片', 0.5, '盒', 'other'), I('ricecake', '韩国年糕', 0.67, 'cup', 'grain'),
     I('kimchi', '发酵够的泡菜', 1, 'cup', 'veg'), I('baked-beans', '焗豆', 0.5, 'cup', 'pantry'), I('ramen', '方便面面饼', 1, '个', 'grain'), I('cheese', '美式芝士片', 2, '片', 'dairy'),
     I('stock', '昆布、鸡或牛高汤', 4, 'cup', 'pantry'), I('scallion', '葱绿（装饰）', None, '', 'veg')]],
   ['酱料', bj_sauce]],
  'steps': ['所有材料切好：洋葱、葱、蒜、午餐肉、香肠和豆腐。', '辣酱、辣椒粉、酱油、味醂、糖和蒜混匀。', '洋葱和葱白铺锅底，午餐肉、香肠、菇、豆腐和年糕围着摆好，中间放泡菜、焗豆和酱料。',
   '倒入热高汤煮到微滚，放方便面和芝士片。', '煮到面熟，撒葱绿。'],
  'calc': {'div': 3, 'items': [['onion', 160], ['green_onion', 25], ['spam', 340], ['mini_sausage', 105], ['mushroom', 150], ['tofu', 200], ['rice_cake_tteok', 100], ['kimchi', 150],
    ['baked_beans', 130], ['instant_ramen_dry', 85], ['american_cheese', 42], ['chicken_stock', 960], ['gochujang', 34], ['gochugaru', 7], ['light_soy', 16], ['mirin', 15], ['sugar', 8], ['garlic', 15]]}},
 'light': {'changes': [['午餐肉', '原味 1 罐 → 减脂版 Spam Lite ¾ 罐', '味道几乎一样'], ['小香肠', '7 根 → 3 根', ''], ['方便面', '1 个 → 半个', ''], ['年糕', '⅔ cup → ⅓ cup', ''],
    ['豆腐', '半盒 → 一整盒', '多一些蛋白质'], ['芝士片', '2 片 → 1 片', '还是会化在汤里'], ['焗豆', '½ cup → ¼ cup', '']],
  'groups': [['', [I('onion', '洋葱丝', 1, 'cup', 'veg'), I('scallion', '葱白段', 0.25, 'cup', 'veg'), I('spam', '减脂午餐肉 Spam Lite', 0.75, '罐', 'meat'), I('sausage', '韩式小香肠', 3, '根', 'meat'),
      I('mushroom', '蟹味菇', 0.75, 'cup', 'veg'), I('enoki', '金针菇', 1, '小把', 'veg'), I('tofu', '豆腐', 1, '盒', 'other'), I('ricecake', '年糕', 0.33, 'cup', 'grain'),
      I('kimchi', '泡菜', 1, 'cup', 'veg'), I('baked-beans', '焗豆', 0.25, 'cup', 'pantry'), I('ramen', '方便面面饼', 0.5, '个', 'grain'), I('cheese', '美式芝士片', 1, '片', 'dairy'),
      I('stock', '高汤', 4, 'cup', 'pantry')]],
    ['酱料', bj_sauce]],
  'steps': ['同原版摆锅：洋葱垫底，¾ 罐减脂午餐肉、3 根香肠、菇、整盒豆腐和少量年糕围好。', '放泡菜、焗豆和酱料，浇热高汤。', '煮开后放半个面饼和 1 片芝士，面熟就好。'],
  'calc': {'div': 3, 'items': [['onion', 160], ['green_onion', 25], ['spam_lite', 255], ['mini_sausage', 45], ['mushroom', 150], ['tofu', 400], ['rice_cake_tteok', 50], ['kimchi', 150],
    ['baked_beans', 65], ['instant_ramen_dry', 42], ['american_cheese', 21], ['chicken_stock', 960], ['gochujang', 34], ['gochugaru', 7], ['light_soy', 16], ['mirin', 15], ['sugar', 8], ['garlic', 15]]}}})

# 68 Garlic butter fried rice with steak
gb_sauce = [I('oyster-sauce', '蚝油', 1, 'tbsp', 'pantry'), I('light-soy', '酱油', 1, 'tbsp', 'pantry'), I('honey', '蜂蜜', 1, 'tbsp', 'pantry'), I('water', '水', 1.5, 'tbsp', 'other', 'x'),
  I('black-pepper', '黑胡椒', None, '', 'pantry')]
save({'id': 'garlic-butter-steak-rice', 'zh': '蒜香黄油炒饭配牛排', 'en': 'Garlic butter fried rice with steak', 'cuisine': '日式', 'type': 'M',
 'creator': '@verorocherr', 'url': IG + '/verorocherr/reel/C6tG4Wbhyih/', 'src': 'C6tG4Wbhyih', 'base': 2, 'time': '约 25 分钟',
 'blurb': '冷饭先拌丘比蛋黄酱再用黄油和蛋炒，扣成圆顶铺上肉眼牛排条，淋蚝油蜂蜜黑椒汁。', 'basenote': '原文 2 人份；松露酱和蛋黄、鱼子是可选装饰，不计。', 'hero': ['ribeye', 'rice', 'garlic'],
 'orig': {'groups': [['炒饭', [I('rice', '隔夜冷饭', 750, 'g', 'grain'), I('kewpie', '丘比蛋黄酱', 1, 'tbsp', 'pantry'), I('butter', '黄油', 1, 'tbsp', 'dairy'), I('garlic', '蒜', 5, '瓣', 'veg'),
     I('egg', '鸡蛋', 2, '个', 'meat'), I('scallion', '葱', 1, '根', 'veg'), I('light-soy', '酱油', 1, 'tbsp', 'pantry', 'a'), I('salt', '盐、黑胡椒、糖', None, '', 'pantry')]],
   ['牛排', [I('ribeye', '肉眼牛排 scotch fillet', 350, 'g', 'meat'), I('butter', '黄油（淋油用）', 1, 'tbsp', 'dairy', 'a')]],
   ['黑椒汁', gb_sauce]],
  'steps': ['冷饭先拌丘比蛋黄酱，会更香更润。', '热锅融化黄油，下蛋炒散，加饭、酱油、盐、黑胡椒和一点糖炒匀，撒葱花。', '牛排撒盐和胡椒煎到喜欢的熟度，用黄油淋油，取出静置。',
   '同一锅加蚝油、酱油、蜂蜜和水加热成黑椒汁。', '饭装进碗压实扣在盘上，牛排切条铺上，淋汁。'],
  'nnote': '750 g 米饭配 350 g 肉眼，两人分一份超过 1,100 kcal。',
  'calc': {'div': 2, 'items': [['rice_cooked', 750], ['kewpie', 14], ['butter', 14], ['garlic', 15], ['egg', 100], ['green_onion', 15], ['light_soy', 16], ['ribeye', 350], ['butter', 14],
    ['oyster_sauce', 18], ['light_soy', 16], ['honey', 21]]}},
 'light': {'changes': [['米饭', '750 g → 250 g 米饭 + 250 g 花椰菜米', '一起炒，蒜香黄油味还在，分量看起来一样'], ['牛排', '肉眼 350 g → 西冷 250 g', '西冷瘦一些'],
    ['黄油', '2 tbsp → 1 tbsp', '只用来炒饭，牛排不淋黄油']],
  'groups': [['炒饭', [I('rice', '隔夜冷饭', 250, 'g', 'grain'), I('cauli-rice', '花椰菜米', 250, 'g', 'veg'), I('kewpie', '丘比蛋黄酱', 1, 'tbsp', 'pantry'), I('butter', '黄油', 1, 'tbsp', 'dairy'),
      I('garlic', '蒜', 5, '瓣', 'veg'), I('egg', '鸡蛋', 2, '个', 'meat'), I('scallion', '葱', 1, '根', 'veg'), I('light-soy', '酱油', 1, 'tbsp', 'pantry')]],
    ['牛排', [I('sirloin', '西冷牛排', 250, 'g', 'meat')]],
    ['黑椒汁', gb_sauce]],
  'steps': ['冷饭拌蛋黄酱。花椰菜米先单独炒干水分。', '黄油炒蛋，加饭和花椰菜米炒匀调味。', '西冷用不粘锅煎，不淋黄油，静置后切条。', '做黑椒汁，扣饭铺牛排淋汁。'],
  'calc': {'div': 2, 'items': [['rice_cooked', 250], ['cauli_rice', 250], ['kewpie', 14], ['butter', 14], ['garlic', 15], ['egg', 100], ['green_onion', 15], ['light_soy', 16], ['sirloin', 250],
    ['oyster_sauce', 18], ['light_soy', 16], ['honey', 21]]}}})

# 69 Wonton noodle soup
wn_soup = lambda n: [I('olive-oil', '橄榄油', 1, 'tsp', 'pantry'), I('ginger', '姜末', 1, 'tbsp', 'veg'), I('garlic', '蒜末', 2, '瓣', 'veg'), I('scallion', '葱花', 3, '根', 'veg'),
  I('stock', '鸡高汤', 8, 'cup', 'pantry'), I('shiitake', '香菇，切片', 5, '朵', 'veg'), I('water-chestnut', '马蹄片罐头（8 oz）', 1, '罐', 'pantry'), I('light-soy', '酱油', 2, 'tbsp', 'pantry'),
  I('sesame-oil', '香油', 1, 'tbsp', 'pantry'), I('salt', '盐', 1.5, 'tsp', 'pantry'), I('bok-choy', '小油菜，切大块', 3, '棵', 'veg'), I('cornstarch', '玉米淀粉（加 ¼ cup 水）', 2, 'tbsp', 'pantry'),
  I('shrimp', '虾仁，对半切', 8, 'oz', 'meat'), I('noodles', '细云吞面或拉面', n, 'oz', 'grain')]
save({'id': 'wonton-noodle-soup', 'zh': '鲜虾云吞面', 'en': 'Wonton noodle soup', 'cuisine': '粤菜', 'type': 'M',
 'creator': '@maxiskitchen', 'url': IG + '/maxiskitchen/reel/C6mb9UNyn3g/', 'src': 'C6mb9UNyn3g', 'base': 4, 'time': '约 1 小时',
 'blurb': '鸡肉马蹄香菇馅云吞，配加了香菇、马蹄、虾仁和小油菜的姜蒜鸡汤，下细面。',
 'basenote': '馅料够包 3 倍的量，汤里只用约 20 个，其余冷冻。原帖后半段步骤写在评论里我看不到，第 4 步之后是按食材整理的。按 4 人份算。', 'hero': ['wonton-wrapper', 'shrimp', 'bok-choy'],
 'orig': {'groups': [['云吞（用其中约 20 个）', [I('ground-chicken', '96/4 鸡肉末或猪肉末', 1, 'lb', 'meat'), I('shiitake', '干香菇（泡软切小丁）', 4, '朵', 'pantry'), I('ginger', '姜末', 2, 'tbsp', 'veg'),
     I('water-chestnut', '马蹄罐头（8 oz），切小丁', 1, '罐', 'pantry'), I('scallion', '葱花', 3, '根', 'veg'), I('egg', '鸡蛋', 1, '个', 'meat'), I('light-soy', '酱油', 1, 'tbsp', 'pantry'),
     I('sesame-oil', '香油', 1, 'tbsp', 'pantry'), I('salt', '盐', 1, 'tsp', 'pantry'), I('sugar', '糖', 0.5, 'tsp', 'pantry'), I('black-pepper', '黑胡椒', 0.5, 'tsp', 'pantry'),
     I('cornstarch', '玉米淀粉（加 ¼ cup 水）', 2, 'tbsp', 'pantry'), I('wonton-wrapper', '云吞皮', 2, '包', 'grain')]],
   ['汤面', wn_soup(8)]],
  'steps': ['除云吞皮外，馅料全部拌匀。', '云吞皮菱形放在手心，下角放约 1 tsp 馅，往上卷一半，右侧沾水，两手捏住两边把左角折到右角压紧。包约 20 个，其余冷冻。',
   '另一锅水烧开备用，用来煮云吞和面。', '汤锅放橄榄油炒香姜、蒜和葱花。', '加鸡高汤、香菇片、马蹄、酱油、香油、盐和胡椒，煮开后小火 5 分钟。',
   '放小油菜，倒入淀粉水勾薄芡，再放虾仁煮 2 分钟到变红。', '另一锅水分别煮云吞（浮起再 1–2 分钟）和面，捞进碗里，浇上汤。'],
  'calc': {'div': 4, 'items': [['wonton_wrapper', 160], ['ground_chicken_lean', 151], ['shiitake', 10], ['water_chestnut', 76], ['egg', 17], ['sesame_oil', 4.5], ['cornstarch', 5],
    ['olive_oil', 4.5], ['ginger', 6], ['garlic', 6], ['green_onion', 30], ['chicken_stock', 1920], ['shiitake', 75], ['water_chestnut', 227], ['light_soy', 32], ['sesame_oil', 13.5],
    ['bok_choy', 300], ['cornstarch', 16], ['shrimp_raw', 227], ['wheat_noodles_dry', 227]]}}})

# 70 Salmon bowl, coconut rice & mango salsa
sb_salsa = [I('mango', '芒果，切丁', 2, '个', 'veg'), I('red-cabbage', '紫甘蓝丝', 1.5, 'cup', 'veg'), I('cabbage', '圆白菜丝', 1.5, 'cup', 'veg'), I('carrot', '大胡萝卜，切丝', 1, '根', 'veg'),
  I('red-onion', '紫洋葱，切薄片', 0.25, '个', 'veg'), I('cilantro', '香菜碎', 0.25, 'cup', 'veg'), I('lime', '青柠汁', 0.5, '个', 'veg'), I('honey', '蜂蜜', 1, 'tbsp', 'pantry')]
sb_season = [I('smoked-paprika', '烟熏红椒粉', None, '', 'pantry'), I('chipotle', '烟熏辣椒粉', None, '', 'pantry'), I('garlic-powder', '蒜粉、洋葱粉', None, '', 'pantry'), I('salt', '盐、黑胡椒', None, '', 'pantry')]
save({'id': 'salmon-coconut-rice-bowl', 'zh': '三文鱼椰香饭配芒果莎莎', 'en': 'Salmon bowl with coconut rice & mango salsa', 'cuisine': '加勒比', 'type': 'M',
 'creator': '@emmanuel.duverneau', 'url': IG + '/emmanuel.duverneau/reel/C6UBEYYxtdN/', 'src': 'C6UBEYYxtdN', 'base': 4, 'time': '约 40 分钟',
 'blurb': '烟熏辣椒调味的三文鱼块烤 10 分钟，配椰奶煮的茉莉香米、芒果甘蓝莎莎、牛油果和甜辣蛋黄酱。',
 'basenote': '原文没写三文鱼的量和份数：2 cup 米按 4 人份，三文鱼 1.5 lb；甜辣酱按 ¼ cup 蛋黄酱算。', 'hero': ['salmon', 'mango', 'coconut-milk'],
 'orig': {'groups': [['三文鱼', [I('salmon', '三文鱼，切块', 1.5, 'lb', 'meat', 'a'), I('olive-oil', '橄榄油', 1, 'tbsp', 'pantry')] + sb_season],
   ['芒果莎莎', sb_salsa],
   ['甜辣酱', [I('mayo', '蛋黄酱', 0.25, 'cup', 'pantry', 'a'), I('sriracha', '是拉差', 2, 'tbsp', 'pantry', 'a'), I('honey', '蜂蜜', 1, 'tbsp', 'pantry', 'a')]],
   ['椰香饭', [I('rice', '茉莉香米（洗净）', 2, 'cup', 'grain'), I('coconut-milk', '椰奶', 14, 'oz', 'pantry'), I('water', '水', 0.5, 'cup', 'other', 'x'), I('salt', '盐', 0.5, 'tsp', 'pantry'),
     I('bay-leaf', '月桂叶（可选）', 1, '片', 'pantry'), I('olive-oil', '橄榄油', 1, 'tbsp', 'pantry')]],
   ['上桌', [I('avocado', '牛油果', 1, '个', 'veg', 'a'), I('cilantro', '香菜', None, '', 'veg')]]],
  'steps': ['三文鱼块拌橄榄油和所有调味粉，铺在垫烘焙纸的烤盘上，400°F（200°C）热风烤 9–12 分钟。', '芒果莎莎材料全部拌匀，冷藏备用。', '蛋黄酱、是拉差和蜂蜜按口味调成甜辣酱。',
   '米洗到水变清，和椰奶、水、盐一起放锅里中大火，加月桂叶和 1 tbsp 橄榄油防粘。', '搅到大部分水被吸收，盖盖小火焖 15–20 分钟。', '碗里放椰香饭、三文鱼、莎莎和牛油果，淋甜辣酱，撒香菜。'],
  'nnote': '椰奶饭（2 cup 米 + 一罐全脂椰奶）和蛋黄酱是热量大头。',
  'calc': {'div': 4, 'items': [['salmon', 680], ['olive_oil', 13.5], ['spices', 8], ['mango', 400], ['napa', 210], ['carrot', 70], ['red_onion', 30], ['coriander', 10], ['lime_juice', 15],
    ['honey', 21], ['mayo', 56], ['gochujang', 34], ['honey', 21], ['rice_dry', 370], ['coconut_milk_full', 400], ['olive_oil', 13.5], ['avocado', 150]]}},
 'light': {'changes': [['椰香饭', '2 cup 米 + 全脂椰奶 → ¾ cup 米 + 淡椰奶加水', '椰香还在，每人约半碗多'], ['煮饭的油', '1 tbsp → 不放', '不粘锅不需要'],
    ['三文鱼', '1.5 lb → 1 lb', '每人约 115 g'], ['莎莎里的蜂蜜', '1 tbsp → 1 tsp', '芒果本身够甜'], ['甜辣酱', '¼ cup 蛋黄酱 → 1 tbsp 蛋黄酱 + 3 tbsp 0% 希腊酸奶', ''], ['牛油果', '1 个 → 半个', ''], ['莎莎', '甘蓝多一些', '']],
  'groups': [['三文鱼', [I('salmon', '三文鱼，切块', 1, 'lb', 'meat'), I('olive-oil', '橄榄油', 1, 'tsp', 'pantry')] + sb_season],
    ['芒果莎莎', sb_salsa[:-1] + [I('honey', '蜂蜜', 1, 'tsp', 'pantry')]],
    ['甜辣酸奶酱', [I('mayo', '蛋黄酱', 1, 'tbsp', 'pantry'), I('greek-yogurt', '0% 希腊酸奶', 3, 'tbsp', 'dairy'), I('sriracha', '是拉差', 2, 'tbsp', 'pantry'), I('honey', '蜂蜜', 0.5, 'tbsp', 'pantry')]],
    ['椰香饭', [I('rice', '茉莉香米', 0.75, 'cup', 'grain'), I('coconut-milk', '淡椰奶', 160, 'ml', 'pantry'), I('water', '水', 0.5, 'cup', 'other', 'x'), I('salt', '盐', 0.5, 'tsp', 'pantry')]],
    ['上桌', [I('avocado', '牛油果', 0.5, '个', 'veg')]]],
  'steps': ['三文鱼 1 tsp 油加调味粉烤 9–12 分钟。', '拌莎莎，调酸奶版甜辣酱。', '¾ cup 米加淡椰奶和水煮饭。', '装碗，牛油果每人两三片。'],
  'calc': {'div': 4, 'items': [['salmon', 454], ['olive_oil', 4.5], ['spices', 8], ['mango', 400], ['napa', 300], ['carrot', 70], ['red_onion', 30], ['coriander', 10], ['lime_juice', 15],
    ['honey', 7], ['mayo', 14], ['greek_yogurt_0', 45], ['gochujang', 34], ['honey', 10], ['rice_dry', 140], ['light_coconut_milk', 160], ['avocado', 75]]}}})

# 71 Shrimp linguine
sl_season = [I('spice', '蒜粉、红椒粉、烟熏红椒粉、牛至各 1 tsp', None, '', 'pantry'), I('salt', '盐、黑胡椒', None, '', 'pantry')]
save({'id': 'creamy-shrimp-linguine', 'zh': '番茄奶油大虾扁意面', 'en': 'Shrimp linguine', 'cuisine': '意大利', 'type': 'M',
 'creator': '@fooduice.pasta', 'url': IG + '/fooduice.pasta/p/C6BvjZ4I4Uu/', 'src': 'C6BvjZ4I4Uu', 'base': 4, 'time': '约 30 分钟',
 'blurb': '阿根廷红虾裹香料煎一下，蒜香黄油里加番茄酱和淡奶油煮成粉色酱汁，拌扁意面。', 'basenote': '原文没写份数，300 g 意面按 4 人份。', 'hero': ['shrimp', 'cream', 'pasta'],
 'orig': {'groups': [['', [I('shrimp', '阿根廷红虾', 400, 'g', 'meat'), I('olive-oil', '橄榄油', 1, 'tbsp', 'pantry', 'a'), I('butter', '黄油', 3, 'tbsp', 'dairy'), I('garlic', '蒜', 4, '瓣', 'veg'),
     I('tomato-sauce', '番茄酱汁', 200, 'ml', 'pantry'), I('cream', '淡奶油', 500, 'ml', 'dairy'), I('parsley', '欧芹', None, '', 'veg'), I('pasta', '扁意面 linguine', 300, 'g', 'grain')] + sl_season]],
  'steps': ['虾去壳吸干，加各 1 tsp 香料拌匀。', '锅里放橄榄油，虾每面煎 1–2 分钟，盛出。', '加黄油和蒜末，小火煎到蒜金黄。', '加番茄酱汁和淡奶油，放回虾，中火一起煮 10 分钟，再补一点香料。',
   '拌入煮到弹牙的意面和欧芹碎。'],
  'nnote': '500 ml 淡奶油约 1,700 kcal，是热量大头。',
  'calc': {'div': 4, 'items': [['shrimp_raw', 400], ['spices', 12], ['olive_oil', 13.5], ['butter', 42], ['garlic', 12], ['tomato_sauce', 200], ['heavy_cream', 500], ['pasta_dry', 300]]}},
 'light': {'changes': [['淡奶油', '500 ml → 150 ml 淡奶油 + 200 ml 2% 牛奶', '番茄和奶油的粉色酱汁还在，稍稀一点'], ['黄油', '3 tbsp → 1 tbsp', ''], ['橄榄油', '1 tbsp → 1 tsp', ''],
    ['意面', '300 g → 240 g', ''], ['虾', '400 g → 500 g', ''], ['番茄酱汁', '200 → 300 ml', ''], ['加菜', '+ 菠菜 150 g', '']],
  'groups': [['', [I('shrimp', '阿根廷红虾', 500, 'g', 'meat'), I('olive-oil', '橄榄油', 1, 'tsp', 'pantry'), I('butter', '黄油', 1, 'tbsp', 'dairy'), I('garlic', '蒜', 4, '瓣', 'veg'),
      I('tomato-sauce', '番茄酱汁', 300, 'ml', 'pantry'), I('cream', '淡奶油', 150, 'ml', 'dairy'), I('milk', '2% 牛奶', 200, 'ml', 'dairy'), I('spinach', '菠菜', 150, 'g', 'veg'),
      I('parsley', '欧芹', None, '', 'veg'), I('pasta', '扁意面', 240, 'g', 'grain')] + sl_season]],
  'steps': ['虾裹香料，1 tsp 油煎一下盛出。', '1 tbsp 黄油炒蒜，加番茄酱汁、淡奶油和牛奶煮开，放回虾和菠菜煮 5 分钟。', '拌意面和欧芹，太稠就加一点煮面水。'],
  'calc': {'div': 4, 'items': [['shrimp_raw', 500], ['spices', 12], ['olive_oil', 4.5], ['butter', 14], ['garlic', 12], ['tomato_sauce', 300], ['heavy_cream', 150], ['milk_2pct', 200],
    ['spinach', 150], ['pasta_dry', 240]]}}})

# 72 High-protein breakfast muffins
save({'id': 'protein-breakfast-muffins', 'zh': '高蛋白早餐麦满分（备餐）', 'en': 'High-protein breakfast muffins', 'cuisine': '英式', 'type': 'B',
 'creator': '@panaceapalm', 'url': IG + '/panaceapalm/reel/C5n9FLItoOx/', 'src': 'C5n9FLItoOx', 'base': 6, 'time': '约 40 分钟',
 'blurb': '蜂蜜烟熏辣椒牛肉饼、烤蛋片、低脂芝士片和是拉差蛋黄酱夹进英式松饼，包锡纸冷藏一周。',
 'basenote': '做 6 个，作者标每个 381 kcal / 40 g 蛋白。原文只有食材和保存方法，做法是我按常规整理的。', 'hero': ['ground-beef', 'egg', 'english-muffin'],
 'orig': {'groups': [['蜂蜜烟熏辣椒牛肉饼', [I('ground-beef', '瘦牛肉末', 720, 'g', 'meat'), I('garlic-powder', '蒜粉', 1, 'tsp', 'pantry'), I('onion-powder', '洋葱粉', 1, 'tsp', 'pantry'),
     I('salt', '盐', 1, 'tsp', 'pantry'), I('parsley', '干欧芹', 1, 'tsp', 'pantry'), I('chipotle', '烟熏辣椒酱 chipotle paste', 20, 'g', 'pantry'), I('honey', '蜂蜜', 1, 'tbsp', 'pantry')]],
   ['蛋片', [I('egg', '大鸡蛋，打散', 6, '个', 'meat'), I('chives', '细香葱（可选）', None, '', 'veg')]],
   ['是拉差蛋黄酱', [I('mayo', '超低脂蛋黄酱', 45, 'g', 'pantry'), I('sriracha', '是拉差', 15, 'g', 'pantry')]],
   ['组装', [I('english-muffin', '英式松饼', 6, '个', 'grain'), I('cheese', '低脂芝士片', 6, '片', 'dairy')]]],
  'steps': ['牛肉末加所有调味料、烟熏辣椒酱和蜂蜜拌匀，分 6 个压成比松饼大一点的饼。', '喷一点油，每面煎 3–4 分钟到熟。', '蛋液加盐和葱花倒进喷油的烤盘，180°C 烤 12–15 分钟到凝固，切成 6 块。',
   '蛋黄酱和是拉差拌匀。', '松饼对半切，抹酱，放牛肉饼、芝士片和蛋片，盖上。', '用锡纸包好冷藏，最多 7 天。吃时拆掉锡纸，用湿厨房纸包着微波 2 分钟，中途翻面。'],
  'calc': {'div': 6, 'items': [['ground_beef_93', 720], ['chipotle_adobo', 20], ['honey', 21], ['egg', 300], ['light_mayo', 45], ['gochujang', 15], ['english_muffin', 342], ['light_cheese_single', 120]]}}})
print('batch 7 written')
