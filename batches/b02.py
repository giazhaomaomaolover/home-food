import json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def I(key, name, q, u, aisle, f=''): return [key, name, q, u, aisle, f]
def save(r): json.dump(r, open(f"recipes/{r['id']}.json", 'w'), ensure_ascii=False, indent=1)
IG = 'https://www.instagram.com'
INFER = '原文只列了食材，步骤是按食材整理的常规做法。'

save({'id': 'kimchi-shrimp-kelp-noodles', 'zh': '泡菜辣酱虾仁海带面', 'en': 'Kimchi gochujang shrimp kelp noodles', 'cuisine': '韩式', 'type': 'M',
 'creator': '@careeseeats', 'url': IG + '/careeseeats/reel/DFIQRHeuguq/', 'src': 'DFIQRHeuguq', 'base': 1, 'time': '约 10 分钟',
 'blurb': '低卡海带面拌韩式辣酱和泡菜，铺虾仁和黄瓜。', 'basenote': INFER, 'hero': ['kelp-noodles', 'kimchi', 'shrimp'],
 'orig': {'groups': [['', [I('kelp-noodles', '海带面', 150, 'g', 'grain'), I('shrimp', '冷冻虾仁', 8, 'oz', 'meat'), I('kimchi', '发酵泡菜', 4, 'oz', 'pantry'),
     I('gochujang', '韩式辣酱', 1.5, 'tbsp', 'pantry'), I('sesame-oil', '香油', 0.5, 'tsp', 'pantry'), I('cucumber', '黄瓜（小），切丝', 2, 'oz', 'veg'),
     I('sesame-seeds', '熟芝麻', 1, 'tsp', 'pantry')]]],
  'steps': ['海带面冲洗沥干，用温水泡几分钟变软。', '虾仁解冻，下锅煎或焯熟。', '海带面拌辣酱、香油和切碎的泡菜。', '铺上虾仁和黄瓜丝，撒芝麻。'],
  'nnote': '作者标的是 326 kcal、蛋白质 40 g，和我的估算接近。',
  'calc': {'div': 1, 'items': [['kelp_noodles', 150], ['shrimp_raw', 227], ['kimchi', 113], ['gochujang', 30], ['sesame_oil', 2.3], ['cucumber', 57], ['sesame_seeds', 3]]}}})

save({'id': 'meatball-glass-noodle-soup', 'zh': '猪肉丸粉丝白菜汤', 'en': 'Meatball & glass noodle soup', 'cuisine': '中式', 'type': 'M',
 'creator': '@eatswithjamie', 'url': IG + '/eatswithjamie/reel/DFHFx5guO39/', 'src': 'DFHFx5guO39', 'base': 2, 'time': '约 25 分钟',
 'blurb': '日式鸡肉丸锅和狮子头汤的混合版：清汤煮猪肉丸、白菜、胡萝卜和粉丝，口味偏清淡。',
 'basenote': '原文没写份数和步骤：按 2 人份，步骤按食材整理。', 'hero': ['ground-pork', 'napa-cabbage', 'glass-noodles'],
 'orig': {'groups': [['汤', [I('stock', '鸡高汤', 4, 'cup', 'pantry'), I('light-soy', '酱油', 1, 'tsp', 'pantry'), I('napa-cabbage', '大白菜叶，切段', 3, '片', 'veg'),
     I('carrot', '胡萝卜，切小块', 1, '根', 'veg'), I('glass-noodles', '粉丝（泡软）', 0.5, '把', 'grain', '|约 50 g')]],
   ['肉丸', [I('ground-pork', '猪肉碎', 150, 'g', 'meat'), I('light-soy', '酱油', 2, 'tsp', 'pantry'), I('bouillon', '鸡精/高汤粉', 0.5, 'tsp', 'pantry'),
     I('ginger', '姜粉', 1, 'tsp', 'pantry'), I('salt', '盐', None, '', 'pantry'), I('cornstarch', '玉米淀粉', 1.5, 'tbsp', 'pantry')]]],
  'steps': ['猪肉碎加酱油、高汤粉、姜粉、盐和玉米淀粉，顺一个方向搅到起胶，团成小丸子。', '高汤加酱油烧开，放胡萝卜煮 5 分钟。',
   '转小火，下肉丸煮 6–8 分钟到浮起熟透。', '放白菜和泡软的粉丝，再煮 3 分钟。尝味，按口味加盐。'],
  'nnote': '作者说偏清淡，可以按口味加调味。',
  'calc': {'div': 2, 'items': [['chicken_stock', 946], ['light_soy', 15], ['napa', 120], ['carrot', 70], ['glass_noodles_dry', 50], ['ground_pork', 150], ['ginger', 2], ['cornstarch', 12]]}}})

def bi(id_, zh, en, blurb, groups, steps, calc, light=None, nnote=''):
    r = {'id': id_, 'zh': zh, 'en': en, 'cuisine': '墨西哥' if 'taco' in id_ or 'fajita' in id_ else '西式', 'type': 'M', 'creator': '@bodyinnovator',
         'url': IG + '/bodyinnovator/reel/DEVTYWpsWEb/', 'src': 'DEVTYWpsWEb', 'base': 1, 'time': '约 25 分钟', 'blurb': blurb,
         'basenote': '原文是 4 款碗的食材清单，没写步骤，下面按食材整理。',
         'hero': [g for g in [groups[0][1][0][0], groups[0][1][1][0], groups[0][1][2][0]]],
         'orig': {'groups': groups, 'steps': steps, 'nnote': nnote, 'calc': calc}}
    if light: r['light'] = light
    save(r)

bi('taco-bowl', '塔可牛肉碗', 'Taco bowl', '瘦牛肉碎加塔可调料，配糙米、牛油果、生菜番茄和奶酪。',
   [['', [I('ground-beef', '瘦牛肉碎', 200, 'g', 'meat'), I('brown-rice', '糙米（生）', 50, 'g', 'grain'), I('avocado', '牛油果', 0.5, '个', 'veg'),
     I('taco-seasoning', '塔可调料', None, '', 'pantry'), I('lettuce', '生菜丝', 1, '把', 'veg'), I('tomato', '番茄，切丁', 0.5, '个', 'veg'),
     I('onion', '洋葱，切丁', 0.25, '个', 'veg', 'a'), I('cheddar', '奶酪丝', 1, '把', 'dairy', 'a|按 30 g 算'), I('greek-yogurt-2', '希腊酸奶', 1, 'tbsp', 'dairy')]]],
   ['糙米煮熟。', '不粘锅炒牛肉碎和洋葱，撒塔可调料炒匀。', '碗里放糙米、牛肉，摆生菜、番茄、牛油果，撒奶酪，加一勺希腊酸奶。'],
   {'div': 1, 'items': [['ground_beef_93', 200], ['brown_rice_dry', 50], ['avocado', 100], ['spices', 5], ['salad_greens', 30], ['tomato', 60], ['onion', 30], ['cheddar', 30], ['greek_yogurt_2', 15]]},
   {'changes': [['牛油果', '½ 个 → ¼ 个', ''], ['奶酪', '一把（30 g）→ 15 g', '塔可调料和莎莎酱撑起味道'], ['牛肉', '200 g → 150 g', '蛋白质仍有约 45 g'], ['糙米', '50 g → 35 g', ''],
     ['加料', '+ 莎莎酱 3 tbsp、生菜番茄加量', '']],
    'groups': [['', [I('ground-beef', '瘦牛肉碎', 150, 'g', 'meat'), I('brown-rice', '糙米（生）', 35, 'g', 'grain'), I('avocado', '牛油果', 0.25, '个', 'veg'),
      I('taco-seasoning', '塔可调料', None, '', 'pantry'), I('lettuce', '生菜丝', 2, '把', 'veg'), I('tomato', '番茄，切丁', 1, '个', 'veg'), I('onion', '洋葱，切丁', 0.25, '个', 'veg'),
      I('cheddar', '奶酪丝', 15, 'g', 'dairy'), I('salsa', '莎莎酱', 3, 'tbsp', 'pantry'), I('greek-yogurt-2', '希腊酸奶', 1, 'tbsp', 'dairy')]]],
    'steps': ['糙米煮熟。', '不粘锅炒牛肉碎和洋葱，撒塔可调料。', '装碗，多放生菜番茄，加牛油果、奶酪、莎莎酱和希腊酸奶。'],
    'calc': {'div': 1, 'items': [['ground_beef_93', 150], ['brown_rice_dry', 35], ['avocado', 50], ['spices', 5], ['salad_greens', 60], ['tomato', 120], ['onion', 30], ['cheddar', 15], ['salsa', 45], ['greek_yogurt_2', 15]]}},
   '奶酪"一把"按 30 g 算。')

bi('chicken-potato-bowl', '鸡肉土豆碗', 'Chicken potato bowl', '烤鸡肉配烤土豆、生菜黄瓜和调味希腊酸奶。',
   [['', [I('chicken-breast', '鸡肉（生）', 120, 'g', 'meat'), I('potato', '土豆', 500, 'g', 'veg'), I('lettuce', '生菜', 1, '把', 'veg'),
     I('cucumber', '黄瓜', 0.25, '根', 'veg'), I('greek-yogurt-2', '希腊酸奶（加调料）', 2, 'tbsp', 'dairy')]]],
   ['土豆切块，空气炸锅或烤箱 200°C 烤 25 分钟到金黄。', '鸡肉调味，煎或烤熟后切块。', '希腊酸奶加盐、蒜粉、香草调成酱。', '装碗：土豆、鸡肉、生菜和黄瓜，淋酸奶酱。'],
   {'div': 1, 'items': [['chicken_breast', 120], ['potato', 500], ['salad_greens', 30], ['cucumber', 75], ['greek_yogurt_2', 30]]}, None, '土豆按不加油烤算；加油的话每 1 tsp 约多 40 kcal。')

bi('burger-bowl', '汉堡碗', 'Burger bowl', '去掉面包的汉堡：瘦牛肉、烤土豆、番茄黄瓜和自制汉堡酱。',
   [['', [I('ground-beef', '瘦牛肉碎', 250, 'g', 'meat'), I('potato', '土豆', 300, 'g', 'veg'), I('cherry-tomatoes', '番茄', 1, '把', 'veg'),
     I('cucumber', '黄瓜', 1, '把', 'veg'), I('burger-sauce', '自制汉堡酱', 2, 'tbsp', 'pantry', 'a|原文没写配方，按蛋黄酱+番茄酱+酸黄瓜算')]]],
   ['土豆切块烤 25 分钟到金黄。', '牛肉碎煎成肉饼或炒散，盐和胡椒调味。', '装碗：土豆、牛肉、番茄和黄瓜，淋汉堡酱。'],
   {'div': 1, 'items': [['ground_beef_93', 250], ['potato', 300], ['tomato', 80], ['cucumber', 80], ['burger_sauce', 30]]},
   {'changes': [['牛肉', '250 g → 180 g', '蛋白质仍有约 40 g'], ['土豆', '300 g → 250 g', ''], ['汉堡酱', '蛋黄酱底 → 希腊酸奶底（加芥末、番茄酱、酸黄瓜碎）', '汉堡酱的酸甜还在'],
     ['加蔬菜', '+ 生菜一把', '']],
    'groups': [['', [I('ground-beef', '瘦牛肉碎', 180, 'g', 'meat'), I('potato', '土豆', 250, 'g', 'veg'), I('cherry-tomatoes', '番茄', 1, '把', 'veg'),
      I('cucumber', '黄瓜', 1, '把', 'veg'), I('lettuce', '生菜', 1, '把', 'veg'), I('burger-sauce', '酸奶汉堡酱', 2, 'tbsp', 'pantry')]]],
    'steps': ['土豆切块烤 25 分钟。', '牛肉煎熟调味。', '希腊酸奶加芥末、少许番茄酱和酸黄瓜碎调成酱。', '装碗淋酱。'],
    'calc': {'div': 1, 'items': [['ground_beef_93', 180], ['potato', 250], ['tomato', 80], ['cucumber', 80], ['salad_greens', 30], ['light_burger_sauce', 30]]}})

bi('fajita-bowl', '法士达鸡肉碗', 'Fajita bowl', '鸡肉和炒彩椒，配糙米、斑豆、小番茄和牛油果酱。',
   [['', [I('chicken-breast', '鸡肉', 150, 'g', 'meat'), I('brown-rice', '糙米（生）', 50, 'g', 'grain'), I('bell-pepper', '彩椒（炒）', 1, '把', 'veg'),
     I('lettuce', '生菜', 1, '把', 'veg'), I('cherry-tomatoes', '小番茄', 1, '把', 'veg'), I('pinto-beans', '斑豆', 30, 'g', 'pantry'),
     I('guacamole', '牛油果酱', 2, 'tbsp', 'veg', 'a'), I('oil', '炒菜油', 1, 'tsp', 'pantry', 'a')]]],
   ['糙米煮熟。', '鸡肉切条，加法士达调料，和彩椒一起用少许油炒熟。', '装碗：糙米、鸡肉彩椒、生菜、小番茄、斑豆，加一勺牛油果酱。'],
   {'div': 1, 'items': [['chicken_breast', 150], ['brown_rice_dry', 50], ['bell_pepper', 100], ['oil', 4.5], ['salad_greens', 30], ['tomato', 80], ['pinto_cooked', 30], ['guacamole', 30]]})

save({'id': 'ube-matcha-freddo', 'zh': '紫薯抹茶冰拿铁', 'en': 'Ube matcha freddo', 'cuisine': '饮品', 'type': 'K',
 'creator': '@chi.homecafe', 'url': IG + '/chi.homecafe/reel/C_TcOSfyb-C/', 'src': 'C_TcOSfyb-C', 'base': 1, 'time': '约 5 分钟',
 'blurb': '紫薯炼乳垫底，加奶和奶油，上面倒一层抹茶。', 'basenote': INFER, 'hero': ['ube-condensed', 'matcha', 'milk'],
 'orig': {'groups': [['', [I('ube-condensed', '紫薯炼乳', 1, 'tbsp', 'pantry', 'a|原文没写量'), I('milk', '牛奶', 1, 'oz', 'dairy'), I('cream', '淡奶油', 1, 'oz', 'dairy'),
     I('matcha', '抹茶粉', 1.5, 'tsp', 'pantry'), I('water', '水', 3.5, 'oz', 'other', 'x|3–4 oz')]]],
  'steps': ['杯底放紫薯炼乳，加冰。', '牛奶和淡奶油混匀倒入。', '抹茶粉加水打到起沫，慢慢倒在最上层。'],
  'nnote': '饮品，不套 650 规则。',
  'calc': {'div': 1, 'items': [['condensed_milk', 20], ['whole_milk', 30], ['heavy_cream', 30], ['matcha', 3]]}}})

save({'id': 'longan-date-milk', 'zh': '桂圆红枣热牛奶', 'en': 'Longan & red date hot milk', 'cuisine': '饮品', 'type': 'K',
 'creator': '@yuyuan_hsu', 'url': IG + '/yuyuan_hsu/reel/DEHwtbSy8nG/', 'src': 'DEHwtbSy8nG', 'base': 2, 'time': '约 15 分钟',
 'blurb': '红枣桂圆干先煮出甜香，加黑糖，再兑牛奶小火温热。', 'basenote': '300 g 牛奶按 2 杯算。', 'hero': ['red-dates', 'longan', 'milk'],
 'orig': {'groups': [['', [I('red-dates', '红枣', 4, '个', 'pantry', '|4–5 个，约 15 g'), I('longan', '桂圆干', 15, 'g', 'pantry'), I('brown-sugar', '黑糖', 1, 'tbsp', 'pantry', '|约 15 g'),
     I('water', '水', 150, 'g', 'other', 'x'), I('milk', '牛奶', 300, 'g', 'dairy')]]],
  'steps': ['红枣洗净，用剪刀去籽，和桂圆干、水一起小火煮约 10 分钟。', '加黑糖搅到完全融化，红枣煮软后倒入牛奶，最小火加热 1 分钟即可。别开大火，也别久煮。'],
  'nnote': '饮品，不套 650 规则。',
  'calc': {'div': 2, 'items': [['jujube_dried', 15], ['longan_dried', 15], ['brown_sugar', 15], ['whole_milk', 300]]}}})

save({'id': 'shrimp-kelp-japchae', 'zh': '低卡虾仁杂菜（海带面版）', 'en': 'Shrimp japchae with kelp noodles', 'cuisine': '韩式', 'type': 'M',
 'creator': '@careeseeats', 'url': IG + '/careeseeats/reel/DEkOXxuuKLv/', 'src': 'DEkOXxuuKLv', 'base': 1, 'time': '约 15 分钟',
 'blurb': '韩式杂菜的低卡做法：海带面代替红薯粉，和虾仁、彩椒、香菇、菠菜一起炒。', 'basenote': INFER, 'hero': ['kelp-noodles', 'shrimp', 'spinach'],
 'orig': {'groups': [['', [I('avocado-oil', '牛油果油', 1, 'tsp', 'pantry'), I('kelp-noodles', '海带面', 150, 'g', 'grain'), I('bell-pepper', '彩椒，切丝', 2, 'oz', 'veg'),
     I('shiitake', '香菇，切片', 1, '朵', 'veg'), I('onion', '白洋葱，切丝', 1, 'oz', 'veg'), I('carrot', '胡萝卜，切丝', 1, 'oz', 'veg'), I('spinach', '菠菜', 1, '把', 'veg'),
     I('shrimp', '虾仁', 8, 'oz', 'meat'), I('light-soy', '酱油', 2, 'tbsp', 'pantry'), I('garlic-powder', '蒜粉、黑胡椒', None, '', 'pantry'), I('sesame-oil', '香油', 0.25, 'tsp', 'pantry')]]],
  'steps': ['海带面冲洗，温水泡软。', '锅里放油，炒洋葱、胡萝卜、彩椒和香菇 2–3 分钟。', '加虾仁炒到变色，放菠菜炒软。', '下海带面，加酱油、蒜粉、黑胡椒翻炒均匀，最后淋香油。'],
  'nnote': '作者标的是 326 kcal、蛋白质 43 g，和我的估算接近。',
  'calc': {'div': 1, 'items': [['oil', 4.5], ['kelp_noodles', 150], ['bell_pepper', 57], ['shiitake', 20], ['onion', 28], ['carrot', 28], ['spinach', 30], ['shrimp_raw', 227], ['light_soy', 32], ['sesame_oil', 1.1]]}}})

save({'id': 'crispy-chilli-beef', 'zh': '脆皮甜辣牛肉', 'en': 'Crispy chilli beef', 'cuisine': '中式', 'type': 'M',
 'creator': '@carolineomcoaching', 'url': IG + '/carolineomcoaching/reel/DExknkKOpS0/', 'src': 'DExknkKOpS0', 'base': 1, 'time': '约 25 分钟',
 'blurb': '英式中餐外卖味：牛肉条裹粉炸脆，和彩椒洋葱一起裹酱油蜂蜜甜辣酱。', 'basenote': '原文按 1 人份写，没写详细步骤，下面按食材整理。',
 'hero': ['steak-strips', 'sweet-chili', 'bell-pepper'],
 'orig': {'groups': [['牛肉', [I('steak-strips', '瘦牛排条', 100, 'g', 'meat'), I('cornstarch', '玉米淀粉', 30, 'g', 'pantry'), I('egg', '鸡蛋', 1, '个', 'meat'),
     I('paprika', '红椒粉、卡宴辣椒粉、盐、胡椒、辣椒碎', None, '', 'pantry'), I('cooking-spray', '喷油', None, '', 'pantry', 'a|按 1 tsp 算')]],
   ['酱汁', [I('light-soy', '低盐酱油', 4.5, 'tbsp', 'pantry', '|4–5 tbsp'), I('honey', '蜂蜜', 0.5, 'tbsp', 'pantry'), I('sweet-chili', '泰式甜辣酱', 15, 'g', 'pantry'),
     I('ketchup', '番茄酱', 15, 'g', 'pantry'), I('bell-pepper', '彩椒', 1, '个', 'veg', 'a'), I('onion', '洋葱', 0.5, '个', 'veg', 'a')]],
   ['配餐', [I('rice', '印度香米（生）', 60, 'g', 'grain', 'a|原文说配饭；60 g ≈ 熟饭 1 碗')]]],
  'steps': ['牛肉条用红椒粉、卡宴、盐和胡椒调味，先裹蛋液，再裹玉米淀粉。', '空气炸锅 200°C 喷少许油，炸 10–12 分钟到酥脆（或少油煎）。',
   '锅里炒彩椒和洋葱 2 分钟，加酱油、蜂蜜、甜辣酱和番茄酱煮到冒泡。', '倒入牛肉翻匀，撒辣椒碎，配米饭。'],
  'nnote': '作者标的是 550 kcal（蛋白质 38 g），可能没算米饭。我含一碗饭算约 740。',
  'calc': {'div': 1, 'items': [['lean_steak', 100], ['cornstarch', 30], ['egg', 50], ['oil', 4.5], ['light_soy', 70], ['honey', 10], ['sweet_chili_sauce', 15], ['ketchup', 15], ['bell_pepper', 120], ['onion', 55]],
   'plate': [['rice_cooked', 158]]}},
 'light': {'changes': [['裹粉', '玉米淀粉 30 g → 15 g，只用蛋清', '薄薄一层照样炸脆'], ['米饭', '1 碗 → ¾ 碗', ''], ['加蔬菜', '+ 西兰花 100 g', '和彩椒一起炒'],
    ['牛肉', '100 g → 130 g', '蛋白质补到约 45 g']],
  'groups': [['牛肉', [I('steak-strips', '瘦牛排条', 130, 'g', 'meat'), I('cornstarch', '玉米淀粉', 15, 'g', 'pantry'), I('egg', '鸡蛋（只用蛋清）', 1, '个', 'meat'),
      I('paprika', '红椒粉等调料', None, '', 'pantry'), I('cooking-spray', '喷油', None, '', 'pantry')]],
    ['酱汁', [I('light-soy', '低盐酱油', 4, 'tbsp', 'pantry'), I('honey', '蜂蜜', 0.5, 'tbsp', 'pantry'), I('sweet-chili', '泰式甜辣酱', 15, 'g', 'pantry'),
      I('ketchup', '番茄酱', 15, 'g', 'pantry'), I('bell-pepper', '彩椒', 1, '个', 'veg'), I('onion', '洋葱', 0.5, '个', 'veg'), I('broccoli', '西兰花', 100, 'g', 'veg')]],
    ['配餐', [I('rice', '印度香米（生）', 45, 'g', 'grain', '|≈ 熟饭 ¾ 碗')]]],
  'steps': ['牛肉条调味，裹蛋清再薄裹一层玉米淀粉。', '空气炸锅 200°C 炸 10–12 分钟。', '锅里炒彩椒、洋葱和西兰花 3 分钟，加酱汁煮到冒泡。', '倒入牛肉翻匀，配 ¾ 碗饭。'],
  'calc': {'div': 1, 'items': [['lean_steak', 130], ['cornstarch', 15], ['egg_white', 33], ['oil', 2], ['light_soy', 60], ['honey', 10], ['sweet_chili_sauce', 15], ['ketchup', 15],
     ['bell_pepper', 120], ['onion', 55], ['broccoli', 100]], 'plate': [['rice_cooked', 120]]}}})

save({'id': 'buffalo-chicken', 'zh': '脆皮水牛城辣鸡配快手酸黄瓜', 'en': 'Crispy buffalo chicken with quick pickles', 'cuisine': '美式', 'type': 'M',
 'creator': '@donaldo_cooks', 'url': IG + '/donaldo_cooks/reel/DEhqi96JwGe/', 'src': 'DEhqi96JwGe', 'base': 3, 'time': '约 30 分钟 + 腌 1 小时',
 'blurb': '鸡肉裹玉米片空气炸，淋黄油辣酱加蒜香蘸酱做的水牛城酱，配自己腌的酸黄瓜。',
 'basenote': '原文没写鸡肉用量：按 1½ lb 鸡腿或鸡胸、3 人份算。', 'hero': ['chicken-thigh', 'hot-sauce', 'cucumber'],
 'orig': {'groups': [['空气炸鸡', [I('chicken-thigh', '鸡腿肉或鸡胸', 1.5, 'lb', 'meat', 'a'), I('flour', '面粉', 0.33, 'cup', 'pantry', 'a'), I('egg', '鸡蛋', 1, '个', 'meat', 'a'),
     I('corn-flakes', '玉米片（压碎）', 3, 'cup', 'grain', 'a|约 90 g'), I('cooking-spray', '喷油', None, '', 'pantry')]],
   ['水牛城酱', [I('butter', '无盐黄油', 3, 'tbsp', 'dairy'), I('hot-sauce', '0 卡辣酱', 1, 'cup', 'pantry'), I('garlic-dip', 'Toom 蒜香蘸酱', 1, 'tbsp', 'pantry')]],
   ['快手酸黄瓜', [I('cucumber', '黄瓜，切片', 1, '根', 'veg'), I('vinegar', '醋', 1, 'cup', 'pantry', 'a'), I('water', '水', 1, 'cup', 'other', 'x'),
     I('sugar', '白糖', 1, 'cup', 'pantry', '|大部分留在腌汁里'), I('herbs', '喜欢的调料', None, '', 'pantry')]]],
  'steps': ['鸡肉先裹面粉，再裹蛋液，最后裹压碎的玉米片。', '放进空气炸锅喷一层油，385°F（约 195°C）炸 16 分钟，中心温度到 165°F（74°C）。',
   '锅里放黄油、辣酱和 1 tbsp 蒜香蘸酱，加热搅到顺滑浓稠，淋在鸡肉上。', '黄瓜切片配调料；水和醋 1:1 加糖加热到糖化开（别煮滚），倒在黄瓜上至少腌 1 小时。',
   '想更香可以再蘸一点蒜香蘸酱。'],
  'nnote': '酸黄瓜的糖按每人吃进约 10 g 算。',
  'calc': {'div': 3, 'items': [['thigh_skinless', 680], ['flour', 40], ['egg', 50], ['corn_flakes', 90], ['oil', 6], ['butter', 42], ['garlic_dip', 15], ['cucumber', 300], ['sugar', 30]]}},
 'light': {'changes': [['黄油', '3 tbsp → 1 tbsp', '辣酱本身 0 卡，酸辣味不变，只是没那么浓'], ['鸡肉', '每人约 225 g → 170 g，用鸡胸', ''],
    ['玉米片', '3 cup → 2 cup', '薄裹一层也够脆'], ['加蔬菜', '+ 西芹、胡萝卜条各一把', '水牛城鸡翅的经典配菜']],
  'groups': [['空气炸鸡', [I('chicken-breast', '鸡胸', 1.1, 'lb', 'meat'), I('flour', '面粉', 0.25, 'cup', 'pantry'), I('egg', '鸡蛋', 1, '个', 'meat'),
      I('corn-flakes', '玉米片（压碎）', 2, 'cup', 'grain'), I('cooking-spray', '喷油', None, '', 'pantry')]],
    ['水牛城酱', [I('butter', '无盐黄油', 1, 'tbsp', 'dairy'), I('hot-sauce', '0 卡辣酱', 1, 'cup', 'pantry'), I('garlic-dip', 'Toom 蒜香蘸酱', 1, 'tbsp', 'pantry')]],
    ['配菜', [I('cucumber', '快手酸黄瓜', 1, '根', 'veg'), I('carrot', '胡萝卜条', 2, '根', 'veg'), I('celery', '西芹条', 2, '根', 'veg')]]],
  'steps': ['鸡胸切条，依次裹面粉、蛋液和玉米片。', '空气炸锅喷油，195°C 炸 14–16 分钟。', '黄油、辣酱和蒜香蘸酱加热成酱，淋在鸡肉上。', '配酸黄瓜、胡萝卜和西芹条。'],
  'calc': {'div': 3, 'items': [['chicken_breast', 500], ['flour', 30], ['egg', 50], ['corn_flakes', 60], ['oil', 6], ['butter', 14], ['garlic_dip', 15], ['cucumber', 300], ['sugar', 30], ['carrot', 120], ['zucchini', 80]]}}})

save({'id': 'egg-cottage-wraps', 'zh': '备餐蛋饼卷', 'en': 'Meal-prep egg wraps', 'cuisine': '美式', 'type': 'B',
 'creator': '@mad_about_food', 'url': IG + '/mad_about_food/reel/DEZ-dNDu_4Y/', 'src': 'DEZ-dNDu_4Y', 'base': 6, 'time': '约 35 分钟',
 'blurb': '鸡蛋和茅屋奶酪打匀烤成一大片，切块包进 lavash 薄饼加奶酪煎脆，可以冷冻备餐。', 'hero': ['egg', 'cottage-cheese', 'lavash'],
 'orig': {'groups': [['烤蛋', [I('egg', '鸡蛋', 9, '个', 'meat'), I('cottage-cheese', '茅屋奶酪', 2, 'cup', 'dairy'), I('salt', '盐、黑胡椒、蒜粉', None, '', 'pantry')]],
   ['卷饼', [I('lavash', 'lavash 薄饼', 6, '张', 'grain'), I('cheddar', '奶酪', 6, '片', 'dairy', 'a'), I('cooking-spray', '少许油', None, '', 'pantry')]]],
  'steps': ['烤箱预热 350°F（175°C），9×13 寸烤盘抹油。', '鸡蛋、茅屋奶酪、盐、黑胡椒和蒜粉用料理机打匀，倒进烤盘烤 20 分钟。', '切成 6 块长方形。',
   '每块放在 lavash 上加奶酪包好，封口朝下放进抹了少许油的锅里煎到奶酪融化，翻面煎上色。',
   '复热：微波炉盖湿厨房纸转 1 分 30 秒，再用空气炸锅 375°F（190°C）烤几分钟让外皮变脆。'],
  'nnote': '每卷约 380 kcal、蛋白质约 26 g。',
  'calc': {'div': 6, 'items': [['egg', 450], ['cottage_cheese', 452], ['lavash', 270], ['cheddar', 120], ['oil', 6]]}}})

save({'id': 'lemon-turmeric-bombs', 'zh': '柠檬姜黄冰块茶', 'en': 'Lemon turmeric tea bombs', 'cuisine': '饮品', 'type': 'K',
 'creator': '@caprililly', 'url': IG + '/caprililly/reel/DDiRCG2PxjS/', 'src': 'DDiRCG2PxjS', 'base': 12, 'time': '10 分钟 + 冷冻 3 小时',
 'blurb': '柠檬、鲜姜、鲜姜黄和香茅打碎冻成小冰块，每次取一块冲热水。', 'basenote': '原文做 10–12 块，按 12 杯算。', 'hero': ['lemon', 'turmeric', 'lemongrass'],
 'orig': {'groups': [['', [I('lemon', '柠檬，洗净切块', 3.5, '个', 'veg', '|3–4 个'), I('ginger', '鲜姜', 55, 'g', 'veg', '|约 6 英寸'), I('turmeric', '鲜姜黄', 55, 'g', 'veg', '|或姜黄粉 1½ tbsp'),
     I('lemongrass', '香茅', 3, '根', 'veg', '|约 60 g'), I('water', '水', 1.5, 'cup', 'other', 'x|需要时最多再加 ½ cup'), I('honey', '蜂蜜或龙舌兰糖浆（可选）', None, '', 'pantry'),
     I('black-pepper', '黑胡椒', None, '', 'pantry', '|一小撮')]]],
  'steps': ['所有材料放进料理机打碎，太稠就加一点水。', '倒进冰格（2 寸的格子可做 10–12 块），冷冻至少 3 小时或过夜。',
   '喝的时候取一块放进杯子，冲开水搅匀。想要就过滤，加一小撮黑胡椒，按口味加蜂蜜。'],
  'nnote': '饮品，不套 650 规则。每杯不加蜂蜜约 15 kcal。',
  'calc': {'div': 12, 'items': [['lemon_whole', 350], ['ginger', 55], ['ginger', 55], ['lemongrass', 60]]}}})
print('batch 2 written')
