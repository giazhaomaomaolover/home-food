import json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def I(key, name, q, u, aisle, f=''): return [key, name, q, u, aisle, f]
def save(r): json.dump(r, open(f"recipes/{r['id']}.json", 'w'), ensure_ascii=False, indent=1)
IG = 'https://www.instagram.com'

# 50 Avocado sushi boats
save({'id': 'avocado-sushi-boats', 'zh': '牛油果寿司船', 'en': 'Avocado sushi boats', 'cuisine': '日式', 'type': 'M',
 'creator': '@alexawhatsfordinner', 'url': IG + '/alexawhatsfordinner/reel/C9Tcf6lvG9X/', 'src': 'C9Tcf6lvG9X', 'base': 2, 'time': '约 30 分钟',
 'blurb': '半个牛油果当船，填寿司饭淋酱油，再铺辣蛋黄酱拌金枪鱼丁，挤鳗鱼酱。', 'basenote': '2 个牛油果做 4 艘船，按 2 人份、每人 2 艘算。', 'hero': ['tuna', 'avocado', 'rice'],
 'orig': {'groups': [['', [I('tuna', '刺身级金枪鱼，切 1 cm 丁', 6, 'oz', 'meat'), I('kewpie', '丘比蛋黄酱', 1, 'tbsp', 'pantry'), I('sriracha', '是拉差', 1, 'tbsp', 'pantry'),
     I('scallion', '葱花', 2, '根', 'veg'), I('cucumber', '黄瓜小丁', 0.25, 'cup', 'veg'), I('avocado', '熟牛油果，对半去核', 2, '个', 'veg'),
     I('rice', '寿司米（生）', 0.5, 'cup', 'grain'), I('light-soy', '酱油', 2, 'tbsp', 'pantry'), I('sesame-seeds', '芝麻', None, '', 'pantry'), I('eel-sauce', '鳗鱼酱', None, '', 'pantry', 'a|按 1 tbsp 算')]]],
  'steps': ['寿司米按包装煮好。', '金枪鱼丁加蛋黄酱和是拉差拌匀，再加约四分之三的葱花和黄瓜丁拌匀。', '牛油果去核的凹洞里填寿司饭，淋酱油。',
   '铺上金枪鱼，撒剩下的葱花和芝麻，挤鳗鱼酱。'],
  'calc': {'div': 2, 'items': [['tuna_raw', 170], ['kewpie', 14], ['gochujang', 17], ['green_onion', 20], ['cucumber', 35], ['avocado', 300], ['rice_dry', 100],
    ['light_soy', 32], ['sesame_seeds', 3], ['eel_sauce', 20]]}}})

# 51 Dumpling salad
ds_top = lambda tom: [I('tomato', '混色番茄，切块', tom, 'g', 'veg'), I('scallion', '葱绿，纵向切丝', 1, '把', 'veg'), I('cilantro', '香菜碎', 1, '小把', 'veg')]
save({'id': 'dumpling-salad', 'zh': '煎饺凉拌沙拉', 'en': 'Dumpling salad', 'cuisine': '中式', 'type': 'M',
 'creator': '@sebscrispyclub', 'url': IG + '/sebscrispyclub/reel/C7joPVCMG7H/', 'src': 'C7joPVCMG7H', 'base': 3, 'time': '15 分钟',
 'blurb': '冷冻煎饺煎到金黄再焖熟，拌番茄、葱丝、香菜和红油酱汁，热的冷的都好吃。', 'basenote': '原文“一袋”冷冻饺子，按 600 g、3 人份当主食算。', 'hero': ['dumplings', 'chili-oil', 'tomato'],
 'orig': {'groups': [['', [I('dumplings', '冷冻煎饺（原文用豆腐蔬菜馅）', 1, '袋', 'other', 'a|约 600 g'), I('oil', '煎饺用油', 1, 'tbsp', 'pantry', 'a')] + ds_top(250) +
     [I('sesame-seeds', '芝麻', 2, 'tbsp', 'pantry')]],
   ['酱汁', [I('light-soy', '酱油', 4, 'tbsp', 'pantry'), I('vinegar', '苹果醋或米醋', 4, 'tbsp', 'pantry'), I('chili-oil', '红油', 4, 'tbsp', 'pantry'), I('sesame-oil', '香油', 2, 'tbsp', 'pantry'),
     I('sugar', '白糖', 2, 'tbsp', 'pantry'), I('garlic', '蒜末', 1, 'tbsp', 'veg'), I('ginger', '姜末', 1, 'tbsp', 'veg')]]],
  'steps': ['酱油、醋、红油、香油、糖、蒜和姜在小碗里拌匀。', '葱绿纵向切丝，和香菜一起泡冷水里，会卷起来。', '平底锅放一点油把饺子煎到底部金黄，加 ¼ cup 水盖盖焖 5 分钟。',
   '大碗里放番茄、饺子、沥干的葱丝香菜和芝麻，倒入酱汁拌匀。'],
  'calc': {'div': 3, 'items': [['gyoza_veg', 600], ['oil', 13.5], ['tomato', 250], ['green_onion', 40], ['coriander', 15], ['sesame_seeds', 18], ['light_soy', 64], ['vinegar', 60],
    ['chili_oil', 54], ['sesame_oil', 27], ['sugar', 25], ['garlic', 9], ['ginger', 9]]}},
 'light': {'changes': [['红油', '4 tbsp → 2 tbsp', '辣味和香味够，只是少一些油'], ['香油', '2 tbsp → 1 tbsp', ''], ['糖', '2 tbsp → 1 tbsp', ''],
    ['煎饺用油', '1 tbsp → 1 tsp（不粘锅）', ''], ['蔬菜', '番茄 250 → 400 g，加 1 根黄瓜', '分量更大'], ['芝麻', '2 → 1 tbsp', '']],
  'groups': [['', [I('dumplings', '冷冻煎饺', 1, '袋', 'other', '|约 600 g'), I('oil', '油', 1, 'tsp', 'pantry')] + ds_top(400) +
      [I('cucumber', '黄瓜，拍块', 1, '根', 'veg'), I('sesame-seeds', '芝麻', 1, 'tbsp', 'pantry')]],
    ['酱汁', [I('light-soy', '酱油', 4, 'tbsp', 'pantry'), I('vinegar', '醋', 4, 'tbsp', 'pantry'), I('chili-oil', '红油', 2, 'tbsp', 'pantry'), I('sesame-oil', '香油', 1, 'tbsp', 'pantry'),
      I('sugar', '白糖', 1, 'tbsp', 'pantry'), I('garlic', '蒜末', 1, 'tbsp', 'veg'), I('ginger', '姜末', 1, 'tbsp', 'veg')]]],
  'steps': ['调好减油版酱汁。', '葱丝香菜泡冷水。', '不粘锅 1 tsp 油煎饺子，加水焖 5 分钟。', '和番茄、黄瓜、葱丝香菜、芝麻一起拌酱汁。'],
  'calc': {'div': 3, 'items': [['gyoza_veg', 600], ['oil', 4.5], ['tomato', 400], ['cucumber', 200], ['green_onion', 40], ['coriander', 15], ['sesame_seeds', 9], ['light_soy', 64],
    ['vinegar', 60], ['chili_oil', 27], ['sesame_oil', 13.5], ['sugar', 12.5], ['garlic', 9], ['ginger', 9]]}}})

# 52 Thai basil chicken
save({'id': 'thai-basil-chicken', 'zh': '泰式打抛鸡饭', 'en': 'Thai basil chicken', 'cuisine': '泰式', 'type': 'M',
 'creator': '@maxiskitchen', 'url': IG + '/maxiskitchen/reel/C8XSNvmxjKP/', 'src': 'C8XSNvmxjKP', 'base': 4, 'time': '30 分钟',
 'blurb': '低脂鸡肉末和红葱头、辣椒大火炒，淋蚝油鱼露酱，拌一大把罗勒，盖在米饭上加溏心煎蛋。', 'hero': ['ground-chicken', 'thai-basil', 'egg'],
 'orig': {'groups': [['酱汁', [I('light-soy', '酱油', 1, 'tbsp', 'pantry'), I('dark-soy', '老抽', 1, 'tbsp', 'pantry'), I('oyster-sauce', '蚝油', 3, 'tbsp', 'pantry'),
     I('fish-sauce', '鱼露', 1, 'tbsp', 'pantry'), I('sugar', '白糖', 2, 'tsp', 'pantry'), I('water', '水', 0.25, 'cup', 'other', 'x')]],
   ['炒鸡', [I('oil', '牛油果油', 2, 'tbsp', 'pantry'), I('shallot', '大红葱头，切薄片', 2, '个', 'veg'), I('garlic', '蒜末', 4, '瓣', 'veg'), I('red-chili', 'Fresno 辣椒（不太辣），切丝', 1, '个', 'veg'),
     I('thai-chili', '泰国小辣椒，切圈', 1, '个', 'veg'), I('ground-chicken', '96/4 低脂鸡肉末', 1, 'lb', 'meat'), I('scallion', '葱花', 2, '根', 'veg'), I('thai-basil', '罗勒或泰国罗勒叶', 2, 'cup', 'veg')]],
   ['上桌', [I('rice', '熟白米饭', 4, 'cup', 'grain'), I('oil', '煎蛋用油', 1, 'tbsp', 'pantry'), I('egg', '鸡蛋', 4, '个', 'meat')]]],
  'steps': ['酱汁材料混匀备用。', '炒锅中大火热油，下红葱头炒 2–3 分钟到软，加蒜和两种辣椒再炒 1 分钟。', '下鸡肉末炒 3–4 分钟到熟，边炒边弄成大小不一的碎块。',
   '倒入酱汁、加葱花，炒 2–3 分钟让酱汁裹匀。关火拌入罗勒，盖上保温。', '另一个锅中火放油，煎太阳蛋，撒一点盐；用勺子舀热油浇在蛋白上帮助凝固，蛋黄保持流心。',
   '米饭盛碗，铺打抛鸡和煎蛋。'],
  'calc': {'div': 4, 'items': [['light_soy', 16], ['dark_soy', 18], ['oyster_sauce', 54], ['fish_sauce', 18], ['sugar', 8], ['oil', 27], ['shallot', 100], ['garlic', 12],
    ['red_chili', 15], ['ground_chicken_lean', 454], ['green_onion', 20], ['coriander', 30], ['rice_cooked', 632], ['oil', 13.5], ['egg', 200]]}}})

# 53 Anatolian roast chicken, bulgur & shepherd's salad
an_salad = [I('cucumber', '黄瓜，切丁', 1, '根', 'veg'), I('tomato', '番茄，切丁', 3, '个', 'veg'), I('red-onion', '紫洋葱，切丁', 1, '个', 'veg'), I('mint', '新鲜薄荷碎', None, '', 'veg'),
  I('lemon', '柠檬汁', 1, '个', 'veg')]
an_veg = [I('potato', '小土豆，对半切', 350, 'g', 'veg'), I('stock', '鸡高汤', 150, 'ml', 'pantry'), I('onion', '洋葱，切瓣', 2, '个', 'veg'), I('herbs', '干香草（百里香、牛至）', None, '', 'pantry'),
  I('honey', '蜂蜜', 2, 'tbsp', 'pantry'), I('mustard', '芥末酱', 2, 'tbsp', 'pantry')]
save({'id': 'anatolian-roast-chicken', 'zh': '安纳托利亚烤鸡配布格麦和牧羊人沙拉', 'en': "Anatolian roast chicken with bulgur & shepherd's salad", 'cuisine': '土耳其', 'type': 'M',
 'creator': '@tanerxaydin', 'url': IG + '/tanerxaydin/reel/C8MnFWDtluH/', 'src': 'C8MnFWDtluH', 'base': 4, 'time': '约 45 分钟',
 'blurb': '鸡腿皮朝下煎脆，和土豆、洋葱一起淋蜂蜜芥末高汤进烤箱，配布格麦和番茄黄瓜薄荷沙拉。',
 'basenote': '原文没写份数，4 块鸡腿按 4 人份；橄榄油写的是“适量”，按共 3 tbsp 算。', 'hero': ['chicken-thigh', 'bulgur', 'mint'],
 'orig': {'groups': [['烤鸡', [I('chicken-thigh', '去骨带皮鸡腿', 4, '块', 'meat', '|约 520 g')] + an_veg + [I('olive-oil', '橄榄油', 2, 'tbsp', 'pantry', 'a')]],
   ['布格麦', [I('bulgur', '布格麦（干）', 200, 'g', 'grain')]],
   ['牧羊人沙拉', an_salad + [I('olive-oil', '橄榄油', 1, 'tbsp', 'pantry', 'a')]]],
  'steps': ['鸡腿皮面撒盐和胡椒，静置约 15 分钟。', '同时把对半切的小土豆中火煮 10 分钟。', '铸铁锅中大火放一点橄榄油，鸡腿皮朝下煎到皮脆，关火翻面。',
   '把煮好的土豆和洋葱瓣放进锅里。', '高汤和蜂蜜、芥末拌匀，浇在鸡肉和蔬菜上，撒盐、胡椒和干香草，再淋一点橄榄油。', '整锅进烤箱 200°C 烤约 15 分钟到鸡皮脆、土豆金黄，别烤过头。',
   '按包装煮布格麦。', '黄瓜、番茄、紫洋葱和薄荷拌在一起，挤柠檬汁、淋一点橄榄油，冷藏，吃之前再加盐。', '烤鸡、土豆、洋葱装盘，旁边放布格麦和冰凉的沙拉。'],
  'calc': {'div': 4, 'items': [['thigh_skin', 520], ['potato', 350], ['chicken_stock', 150], ['onion', 300], ['honey', 42], ['mustard', 30], ['olive_oil', 27], ['bulgur_dry', 200],
    ['cucumber', 250], ['tomato', 360], ['red_onion', 120], ['lemon_juice', 45], ['olive_oil', 13.5]]}},
 'light': {'changes': [['鸡腿', '带皮 → 去皮', '蜂蜜芥末汁照样会烤出焦香'], ['橄榄油', '共约 3 tbsp → 1½ tbsp', ''], ['布格麦', '200 g → 140 g', ''], ['沙拉', '黄瓜和番茄各加一些', '']],
  'groups': [['烤鸡', [I('chicken-thigh', '去骨去皮鸡腿', 4, '块', 'meat', '|约 480 g')] + an_veg + [I('olive-oil', '橄榄油', 1, 'tbsp', 'pantry')]],
    ['布格麦', [I('bulgur', '布格麦（干）', 140, 'g', 'grain')]],
    ['牧羊人沙拉', [I('cucumber', '黄瓜，切丁', 2, '根', 'veg'), I('tomato', '番茄，切丁', 4, '个', 'veg'), I('red-onion', '紫洋葱，切丁', 1, '个', 'veg'), I('mint', '薄荷碎', None, '', 'veg'),
      I('lemon', '柠檬汁', 1, '个', 'veg'), I('olive-oil', '橄榄油', 0.5, 'tbsp', 'pantry')]]],
  'steps': ['去皮鸡腿撒盐和胡椒。土豆煮 10 分钟。', '铸铁锅少许油把鸡腿两面煎上色，放土豆和洋葱。', '浇蜂蜜芥末高汤，撒香草，200°C 烤 15–18 分钟。',
   '煮 140 g 布格麦；拌沙拉，只用 ½ tbsp 橄榄油。'],
  'calc': {'div': 4, 'items': [['thigh_skinless', 480], ['potato', 350], ['chicken_stock', 150], ['onion', 300], ['honey', 42], ['mustard', 30], ['olive_oil', 13.5], ['bulgur_dry', 140],
    ['cucumber', 500], ['tomato', 480], ['red_onion', 120], ['lemon_juice', 45], ['olive_oil', 7]]}}})

# 54 Blackened salmon
save({'id': 'blackened-salmon', 'zh': '黑椒香料三文鱼配烤生菜和牛油果酱', 'en': 'Blackened salmon with grilled lettuce & avocado cream', 'cuisine': '美式', 'type': 'M',
 'creator': '@thegoodbite', 'url': IG + '/thegoodbite/reel/C9SngDqojDP/', 'src': 'C9SngDqojDP', 'base': 2, 'time': '约 25 分钟',
 'blurb': '三文鱼裹烟熏红椒和牛至煎出焦香外壳，配烤过的罗马生菜、少量米饭和牛油果酸奶酱。',
 'basenote': '原文只列了购物清单，步骤是我按常规做法整理的。原文煮 100 g 米但只用 100 g 熟饭，两人分。', 'hero': ['salmon', 'avocado', 'lettuce'],
 'orig': {'groups': [['香料', [I('smoked-paprika', '烟熏红椒粉', 1, 'tsp', 'pantry'), I('garlic-powder', '蒜粉', 1, 'tsp', 'pantry'), I('oregano', '干牛至', 0.5, 'tsp', 'pantry'),
     I('chili-powder', '温和辣椒粉', 0.5, 'tsp', 'pantry'), I('salt', '盐', 0.5, 'tsp', 'pantry'), I('black-pepper', '黑胡椒', 0.5, 'tsp', 'pantry')]],
   ['主料', [I('rice', '茉莉香米（生）', 100, 'g', 'grain', '|只用 100 g 熟饭'), I('salmon', '三文鱼排（110 g）', 2, '块', 'meat'), I('olive-oil', '特级初榨橄榄油', 0.5, 'tbsp', 'pantry'),
     I('lettuce', '罗马生菜', 1, '颗', 'veg'), I('lemon', '柠檬角', 2, '块', 'veg')]],
   ['牛油果酱', [I('avocado', '熟牛油果', 1, '个', 'veg'), I('greek-yogurt', '0% 希腊酸奶', 100, 'g', 'dairy'), I('lemon', '柠檬汁', 0.5, '个', 'veg'),
     I('cilantro', '香菜碎', 1, '把', 'veg'), I('garlic', '蒜', 1, '瓣', 'veg'), I('water', '冷水', 1, 'tbsp', 'other', 'x'), I('salt', '盐', None, '', 'pantry')]]],
  'steps': ['煮米饭。', '香料混匀，均匀抹在三文鱼上。', '平底锅中大火放橄榄油，三文鱼每面煎 3–4 分钟，外壳焦黑、里面刚熟。', '生菜纵向对半切，切面朝下在热锅或烤盘上烤 1–2 分钟到有焦痕。',
   '牛油果、酸奶、柠檬汁、香菜、蒜和一点盐打成顺滑的酱，太稠就加冷水。', '盘里放生菜、三文鱼、一小份米饭，淋牛油果酱，配柠檬角。'],
  'calc': {'div': 2, 'items': [['spices', 6], ['rice_cooked', 100], ['salmon', 220], ['olive_oil', 7], ['salad_greens', 300], ['avocado', 150], ['greek_yogurt_0', 100], ['lemon_juice', 20],
    ['coriander', 10], ['garlic', 3]]}}})

# 55 Soup dumplings in spicy miso sauce
save({'id': 'soup-dumplings-miso', 'zh': '辣味噌汤包', 'en': 'Soup dumplings in spicy miso sauce', 'cuisine': '中日融合', 'type': 'M',
 'creator': '@onehappybite', 'url': IG + '/onehappybite/reel/C9VJBQgv4Vl/', 'src': 'C9VJBQgv4Vl', 'base': 2, 'time': '15 分钟',
 'blurb': '冷冻小笼包直接放进味噌豆瓣高汤里盖盖焖熟，像在吃担担拉面。', 'basenote': '原文 8–12 个，按 12 个、2 人份算。', 'hero': ['soup-dumplings', 'miso', 'doubanjiang'],
 'orig': {'groups': [['', [I('soup-dumplings', '冷冻小笼包', 12, '个', 'other', '|按锅大小 8–12 个'), I('oil', '油', 1, 'tbsp', 'pantry'), I('garlic', '蒜末', 3, '瓣', 'veg'),
     I('ginger', '姜末', 1, 'tsp', 'veg'), I('scallion', '葱，葱白葱绿分开', 2, '根', 'veg'), I('stock', '鸡高汤', 1, 'cup', 'pantry'), I('miso', '味噌', 1, 'tbsp', 'pantry'),
     I('doubanjiang', '豆瓣酱', 0.5, 'tbsp', 'pantry'), I('light-soy', '酱油', 1, 'tsp', 'pantry'), I('sesame-oil', '香油', 0.5, 'tsp', 'pantry'), I('chili-oil', '红油（可选）', None, '', 'pantry', 'a|按 1 tsp 算')]]],
  'steps': ['小锅放 1 tbsp 油，炒香蒜、姜和葱白。', '加鸡高汤、味噌、豆瓣酱、酱油和香油搅匀，煮到微滚。', '放冷冻小笼包，盖盖煮约 10 分钟到熟透。', '开盖撒葱绿，淋几滴红油。'],
  'calc': {'div': 2, 'items': [['soup_dumplings', 300], ['oil', 13.5], ['garlic', 9], ['ginger', 3], ['green_onion', 20], ['chicken_stock', 240], ['miso', 17], ['doubanjiang', 9],
    ['light_soy', 5], ['sesame_oil', 2.3], ['chili_oil', 4.5]]}}})

# 56 Steamed lobster / prawn noodles
save({'id': 'steamed-garlic-prawn-noodles', 'zh': '蒜蓉粉丝蒸龙虾（或大虾）', 'en': 'Steamed lobster noodles', 'cuisine': '粤菜', 'type': 'M',
 'creator': '@verorocherr', 'url': IG + '/verorocherr/reel/C9R4dR8yQPD/', 'src': 'C9R4dR8yQPD', 'base': 1, 'time': '20 分钟',
 'blurb': '粉丝垫底，铺大虾或龙虾尾和青菜，淋热油激过的蒜蓉酱，蒸 7–8 分钟。', 'hero': ['shrimp', 'vermicelli', 'garlic'],
 'orig': {'groups': [['', [I('vermicelli', '粉丝（干），泡软沥干', 30, 'g', 'grain'), I('shrimp', '大虾', 6, '只', 'meat', '|或 1 条龙虾尾，约 120 g'), I('bok-choy', '小白菜或喜欢的青菜', 150, 'g', 'veg', 'a')]],
   ['蒜蓉酱', [I('garlic', '蒜，切细末', 4, '瓣', 'veg'), I('garlic-stem', '蒜苗，切细', 1, '根', 'veg'), I('ginger', '姜，切细丝', 1, 'tbsp', 'veg'), I('oil', '油（微波 20 秒）', 2, 'tsp', 'pantry'),
     I('oyster-sauce', '蚝油', 0.75, 'tbsp', 'pantry'), I('light-soy', '酱油', 2, 'tbsp', 'pantry'), I('sugar', '白糖', 1, 'tsp', 'pantry'), I('sesame-oil', '香油', 1, 'tsp', 'pantry')]],
   ['上桌', [I('cilantro', '香菜', None, '', 'veg')]]],
  'steps': ['油放微波炉加热 20 秒，浇在蒜、蒜苗和姜上激出香味，再加蚝油、酱油、糖和香油拌匀。', '盘里铺泡软的粉丝，放大虾或龙虾尾，青菜放旁边，淋上蒜蓉酱。',
   '上锅蒸 7–8 分钟。', '撒香菜就可以吃。'],
  'calc': {'div': 1, 'items': [['glass_noodles_dry', 30], ['shrimp_raw', 120], ['bok_choy', 150], ['garlic', 15], ['ginger', 8], ['oil', 9], ['oyster_sauce', 13], ['light_soy', 32],
    ['sugar', 4], ['sesame_oil', 4.5]]}}})

# 57 Pad see ew
pse_sauce = lambda s: [I('light-soy', '生抽', 2, 'tbsp', 'pantry'), I('dark-soy', '老抽', 1.5, 'tbsp', 'pantry'), I('oyster-sauce', '蚝油', 2, 'tbsp', 'pantry'),
  I('palm-sugar', '椰糖或红糖', s, 'tbsp', 'pantry'), I('white-pepper', '白胡椒粉', 0.5, 'tsp', 'pantry')]
pse_mar = [I('light-soy', '生抽', 1, 'tsp', 'pantry'), I('oyster-sauce', '蚝油', 1, 'tsp', 'pantry'), I('cornstarch', '玉米淀粉', 1, 'tsp', 'pantry')]
save({'id': 'pad-see-ew', 'zh': '泰式酱油炒河粉', 'en': 'Pad see ew (chicken)', 'cuisine': '泰式', 'type': 'M',
 'creator': '@derekkchen', 'url': IG + '/derekkchen/reel/C8fEE3Epp7u/', 'src': 'C8fEE3Epp7u', 'base': 2, 'time': '约 25 分钟',
 'blurb': '宽河粉用老抽和椰糖炒出焦香，配鸡腿肉、芥蓝和炒蛋，吃的时候加辣椒醋。', 'basenote': '原文没写份数，1 lb 鲜河粉按 2 人份。', 'hero': ['rice-noodles', 'gai-lan', 'chicken-thigh'],
 'orig': {'groups': [['鸡肉', [I('chicken-thigh', '去皮鸡腿肉，切片', 0.5, 'lb', 'meat')] + pse_mar + [I('oil', '油', 1, 'tsp', 'pantry')]],
   ['主料', [I('rice-noodles', '新鲜宽河粉', 1, 'lb', 'grain'), I('garlic', '蒜末', 4, '瓣', 'veg'), I('gai-lan', '芥蓝', 3, '棵', 'veg', '|约 200 g'), I('egg', '鸡蛋', 2, '个', 'meat'),
     I('oil', '油（分几次用）', 6, 'tbsp', 'pantry')]],
   ['酱汁', pse_sauce(2)]],
  'steps': ['鸡腿肉切小块，加生抽、蚝油、淀粉和 1 tsp 油抓匀腌。', '酱汁材料混匀。', '蒜切末；芥蓝梗和叶分开，各切成小段。',
   '炒锅烧到冒烟，下 2 tbsp 油，鸡肉炒 4–5 分钟到上色、约八分熟，盛出。', '加 1 tbsp 油，炒蒜和芥蓝梗 1–2 分钟，再放叶子。',
   '叶子软了就推到一边，加 1 tbsp 油打 2 个蛋，炒散后和菜一起盛出。', '锅里加 2 tbsp 油，下河粉和酱汁拌匀，再放回鸡肉和蔬菜轻轻翻 1–2 分钟。', '配泰国辣椒醋吃。'],
  'nnote': '原文一共约 6 tbsp 油，加上 1 lb 河粉，一份超过 1,000 kcal。',
  'calc': {'div': 2, 'items': [['thigh_skinless', 227], ['light_soy', 5], ['oyster_sauce', 6], ['cornstarch', 3], ['oil', 4.5], ['rice_noodles_fresh', 454], ['garlic', 12],
    ['gai_lan', 200], ['egg', 100], ['oil', 81], ['light_soy', 32], ['dark_soy', 27], ['oyster_sauce', 36], ['brown_sugar', 25]]}},
 'light': {'changes': [['油', '约 6 tbsp → 1 tbsp + 1 tsp', '用不粘锅或铸铁锅，河粉照样能炒出焦边'], ['河粉', '1 lb → 7 oz', ''], ['鸡肉', '½ lb → 300 g', '蛋白质更多'],
    ['芥蓝', '约 200 g → 350 g', ''], ['椰糖', '2 tbsp → 1 tbsp', '老抽的焦糖色还在']],
  'groups': [['鸡肉', [I('chicken-thigh', '去皮鸡腿肉，切片', 300, 'g', 'meat')] + pse_mar],
    ['主料', [I('rice-noodles', '新鲜宽河粉', 7, 'oz', 'grain'), I('garlic', '蒜末', 4, '瓣', 'veg'), I('gai-lan', '芥蓝', 350, 'g', 'veg'), I('egg', '鸡蛋', 2, '个', 'meat'),
      I('oil', '油', 1, 'tbsp', 'pantry'), I('oil', '油（腌鸡）', 1, 'tsp', 'pantry')]],
    ['酱汁', pse_sauce(1)]],
  'steps': ['鸡肉腌好，酱汁调好。', '不粘锅大火 1 tsp 油煎鸡肉到上色盛出。', '再加 1 tsp 油炒蒜和芥蓝，推到一边炒蛋。', '最后 1 tsp 油下河粉和酱汁，大火让河粉贴锅出焦边，放回鸡肉翻匀。'],
  'calc': {'div': 2, 'items': [['thigh_skinless', 300], ['light_soy', 5], ['oyster_sauce', 6], ['cornstarch', 3], ['rice_noodles_fresh', 200], ['garlic', 12], ['gai_lan', 350],
    ['egg', 100], ['oil', 18], ['light_soy', 32], ['dark_soy', 27], ['oyster_sauce', 36], ['brown_sugar', 12.5]]}}})

# 58 Mango chia pudding
save({'id': 'mango-chia-pudding', 'zh': '芒果椰奶奇亚籽布丁', 'en': 'Mango chia pudding', 'cuisine': '甜点', 'type': 'D',
 'creator': '@choosingchia', 'url': IG + '/choosingchia/reel/C9SibWgxyeh/', 'src': 'C9SibWgxyeh', 'base': 2, 'time': '10 分钟 + 冷藏 3 小时',
 'blurb': '椰奶和芒果打成顺滑的芒果奶，拌奇亚籽冷藏一夜，早餐或甜点都行。', 'hero': ['chia', 'mango', 'coconut-milk'],
 'orig': {'groups': [['', [I('chia', '奇亚籽', 0.25, 'cup', 'pantry'), I('coconut-milk', '罐装椰奶（全脂或淡椰奶都行）', 1, 'cup', 'pantry'), I('mango', '大芒果，去皮切块', 1, '个', 'veg', '|约 1 cup'),
     I('maple', '枫糖浆、蜂蜜或龙舌兰糖浆（可选）', 1, 'tbsp', 'pantry'), I('vanilla', '香草精', 0.5, 'tsp', 'pantry')]]],
  'steps': ['椰奶、芒果、糖浆和香草精放进料理机打到顺滑。', '倒进装奇亚籽的碗里，搅 1–2 分钟到完全混匀。', '盖好冷藏至少 3 小时或过夜让它凝固。', '加新鲜芒果或喜欢的水果。'],
  'nnote': '甜点，不套 650 规则。按全脂椰奶算；换淡椰奶每份约少 150 kcal。',
  'calc': {'div': 2, 'items': [['chia', 40], ['coconut_milk_full', 240], ['mango', 165], ['maple_syrup', 20]]}}})

# 59 Greek yogurt "cheesecake"
save({'id': 'yogurt-cheesecake', 'zh': '希腊酸奶低卡“芝士蛋糕”', 'en': '80-calorie cheesecake dupe', 'cuisine': '烘焙', 'type': 'D', 'bakery': True,
 'creator': '@wholebody_pilates', 'url': IG + '/wholebody_pilates/reel/C7kCHQXPD3y/', 'src': 'C7kCHQXPD3y', 'base': 8, 'time': '约 55 分钟',
 'blurb': '只用希腊酸奶、鸡蛋、玉米淀粉和代糖，吐司模烤出像芝士蛋糕的口感，一块约 80 kcal。', 'basenote': '一个吐司模切 8 块。', 'hero': ['greek-yogurt', 'egg', 'cornstarch'],
 'orig': {'groups': [['', [I('greek-yogurt', '希腊酸奶', 1.5, 'cup', 'dairy', 'a|按 2% 算'), I('egg', '鸡蛋', 4, '个', 'meat'), I('cornstarch', '玉米淀粉', 5, 'tbsp', 'pantry'),
     I('vanilla', '纯香草精', 1, 'tsp', 'pantry'), I('monkfruit', '代糖（原文用罗汉果糖）', 0.25, 'cup', 'pantry'), I('berries', '新鲜莓果（装饰）', None, '', 'veg')]]],
  'steps': ['希腊酸奶和鸡蛋搅匀。', '加入玉米淀粉、香草精和代糖拌匀。', '倒进吐司模，325°F（165°C）烤 40–50 分钟；看烤箱，可能要 350°F。', '放凉，铺新鲜莓果。'],
  'nnote': '烘焙甜点，不套 650 规则。作者说每块 80 kcal，我按 2% 希腊酸奶算约 90；用 0% 的就是 80 左右。',
  'calc': {'div': 8, 'items': [['greek_yogurt_2', 340], ['egg', 200], ['cornstarch', 40]]}}})
print('batch 6 written')
