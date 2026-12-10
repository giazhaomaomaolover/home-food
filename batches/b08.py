import json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def I(key, name, q, u, aisle, f=''): return [key, name, q, u, aisle, f]
def save(r): json.dump(r, open(f"recipes/{r['id']}.json", 'w'), ensure_ascii=False, indent=1)
IG = 'https://www.instagram.com'
INFER = '原文只有食材（或只写了一半），步骤是我按常规做法整理的。'

# 6 Turkey dip sandwich (Erewhon cafe item: ingredient list only)
save({'id': 'turkey-dip-sandwich', 'zh': '火鸡蘸汁三明治', 'en': 'Turkey dip sandwich', 'cuisine': '美式', 'type': 'M',
 'creator': '@erewhon', 'url': IG + '/erewhon/reel/DfVCMMhtiJK/', 'src': 'DfVCMMhtiJK', 'base': 2, 'time': '约 25 分钟',
 'blurb': '法棍夹烤火鸡胸、陈年白切达、焦糖洋葱、面包馅碎和煎鼠尾草，抹芥末籽蛋黄酱，旁边一碗火鸡肉汁蘸着吃。',
 'basenote': '这是 Erewhon 咖啡店的菜单介绍，没有用量和做法：按每人一个 6 寸面包、120 g 火鸡整理，步骤是我按常规做法写的。',
 'hero': ['turkey', 'cheddar', 'baguette'],
 'orig': {'groups': [['三明治', [I('french-roll', '法式面包卷（6 寸）', 2, '个', 'grain'), I('turkey', '烤火鸡胸，切薄片', 240, 'g', 'meat'),
     I('cheddar', '陈年白切达，切片', 2, '片', 'dairy', 'a'), I('onion', '洋葱，切丝焦糖化', 1, '个', 'veg'), I('stuffing', '面包馅（stuffing），压碎', 0.5, 'cup', 'grain', 'a'),
     I('sage', '鼠尾草叶', 8, '片', 'veg'), I('oil', '油', 1, 'tbsp', 'pantry')]],
   ['芥末籽蛋黄酱', [I('mayo', '蛋黄酱', 2, 'tbsp', 'pantry'), I('mustard', '芥末籽酱', 1, 'tbsp', 'pantry')]],
   ['蘸汁', [I('gravy', '火鸡肉汁（gravy）', 1, 'cup', 'pantry', 'a')]]],
  'steps': ['洋葱丝用一半的油小火炒 15 分钟，炒到焦糖色。', '剩下的油把鼠尾草叶煎 30 秒到酥脆，捞出。', '蛋黄酱和芥末籽酱拌匀。',
   '面包剖开抹酱，铺火鸡片、切达、焦糖洋葱、面包馅碎和鼠尾草，合上烤 3–4 分钟到奶酪化开。', '火鸡肉汁加热，盛小碗，三明治蘸着吃。'],
  'nnote': '面包、蛋黄酱和面包馅是热量大头。',
  'calc': {'div': 2, 'items': [['french_roll', 170], ['turkey_breast_roast', 240], ['cheddar', 40], ['onion', 150], ['stuffing', 50], ['oil', 13.5], ['mayo', 28], ['mustard', 15], ['chicken_stock', 240], ['flour', 8], ['butter', 8]]}},
 'light': {'changes': [['蛋黄酱', '2 tbsp → 2 tsp，加 2 tbsp 希腊酸奶', '芥末籽的冲劲还在'], ['面包馅碎', '½ cup → 2 tbsp', '只撒一点，保留那口香'],
     ['切达', '2 片 → 1 片', ''], ['加蔬菜', '+ 一把芝麻菜', '夹在火鸡和洋葱之间']],
  'groups': [['三明治', [I('french-roll', '法式面包卷（6 寸）', 2, '个', 'grain'), I('turkey', '烤火鸡胸，切薄片', 240, 'g', 'meat'),
     I('cheddar', '陈年白切达', 1, '片', 'dairy'), I('onion', '洋葱，切丝焦糖化', 1, '个', 'veg'), I('stuffing', '面包馅碎', 2, 'tbsp', 'grain'),
     I('sage', '鼠尾草叶', 8, '片', 'veg'), I('arugula', '芝麻菜', 1, '把', 'veg'), I('oil', '油', 2, 'tsp', 'pantry')]],
   ['芥末籽酱', [I('mayo', '蛋黄酱', 2, 'tsp', 'pantry'), I('greek-yogurt', '希腊酸奶', 2, 'tbsp', 'dairy'), I('mustard', '芥末籽酱', 1, 'tbsp', 'pantry')]],
   ['蘸汁', [I('gravy', '火鸡肉汁', 1, 'cup', 'pantry')]]],
  'steps': ['洋葱丝用一半的油小火炒到焦糖色。', '剩下的油把鼠尾草煎脆。', '蛋黄酱、希腊酸奶和芥末籽酱拌匀。',
   '面包抹酱，铺火鸡、切达、芝麻菜、焦糖洋葱、少量面包馅碎和鼠尾草，烤 3 分钟。', '配热肉汁蘸着吃。'],
  'calc': {'div': 2, 'items': [['french_roll', 170], ['turkey_breast_roast', 240], ['cheddar', 20], ['onion', 150], ['stuffing', 15], ['oil', 9], ['mayo', 9], ['greek_yogurt_0', 30], ['mustard', 15], ['arugula', 30], ['chicken_stock', 240], ['flour', 8], ['butter', 8]]}}})

# 10 Grilled chicken, dahl & veggies
save({'id': 'chicken-dahl', 'zh': '烤鸡胸配椰香扁豆糊', 'en': 'Grilled chicken with dahl & veggies', 'cuisine': '印度', 'type': 'M',
 'creator': '@wernou', 'url': IG + '/wernou/p/BtZHf7VlVMB/', 'src': 'BtZHf7VlVMB', 'base': 2, 'time': '约 35 分钟',
 'blurb': '红扁豆和番茄、咖喱粉、姜黄煮成浓稠的 dahl，加一点椰奶，配烤鸡胸和蔬菜。',
 'basenote': '原文只写了 dahl 的做法、没有用量：按 2 人份、红扁豆 120 g、鸡胸 300 g 整理；鸡肉和蔬菜的做法是我补的。',
 'hero': ['red-lentils', 'chicken-breast', 'coconut-milk'],
 'orig': {'groups': [['Dahl', [I('olive-oil', '橄榄油', 1, 'tbsp', 'pantry'), I('onion', '洋葱，切丁', 1, '个', 'veg'), I('garlic', '蒜，切末', 2, '瓣', 'veg'),
     I('turmeric', '姜黄粉', 0.5, 'tsp', 'pantry'), I('curry-powder', '咖喱粉', 1, 'tsp', 'pantry'), I('chili-powder', '辣椒粉', None, '', 'pantry', '|一点'),
     I('tomato', '番茄，去皮切丁', 2, '个', 'veg'), I('red-lentils', '红扁豆（干）', 120, 'g', 'grain', 'a'), I('coconut-milk', '椰奶', 3, 'tbsp', 'pantry', 'a'), I('salt', '盐、黑胡椒', None, '', 'pantry')]],
   ['鸡肉和蔬菜', [I('chicken-breast', '鸡胸肉', 300, 'g', 'meat', 'a'), I('broccoli', '西兰花或其他蔬菜', 300, 'g', 'veg', 'a'), I('olive-oil', '橄榄油', 1, 'tsp', 'pantry')]]],
  'steps': ['红扁豆洗净，加 2½ 倍水煮 15 分钟到软烂（原文用的是提前煮好的）。', '锅里放橄榄油，洋葱丁和蒜炒到微焦，加姜黄、咖喱粉和一点辣椒粉炒香。',
   '加番茄丁煮 15 分钟到软。', '倒入煮好的扁豆、椰奶、盐和胡椒，再煮 5 分钟让味道融合。', '鸡胸撒盐胡椒，平底锅或烤架每面 5–6 分钟到熟；蔬菜烤或焯熟，和 dahl 一起装盘。'],
  'calc': {'div': 2, 'items': [['olive_oil', 18], ['onion', 150], ['garlic', 6], ['spices', 4], ['tomato', 240], ['red_lentils_dry', 120], ['coconut_milk_full', 45], ['chicken_breast', 300], ['broccoli', 300]]}}})

# 28 Cottage cheese avocado egg toast
save({'id': 'cottage-avo-egg-toast', 'zh': '茅屋奶酪牛油果鸡蛋吐司', 'en': 'Cottage cheese, avocado & egg toast', 'cuisine': '西式', 'type': 'B',
 'creator': '@shutthekaleup', 'url': IG + '/shutthekaleup/reel/DFn1DdMSZB7/', 'src': 'DFn1DdMSZB7', 'base': 1, 'time': '约 10 分钟',
 'blurb': '酸面包抹茅屋奶酪，铺牛油果和鸡蛋，撒柠檬皮、盐和黑胡椒。',
 'basenote': '原文只写了食材：按 1 人份、2 片面包、2 个蛋整理；蛋的做法原文没说，按煎蛋算。', 'hero': ['sourdough', 'cottage-cheese', 'avocado'],
 'orig': {'groups': [['', [I('sourdough', '酸面包', 2, '片', 'grain'), I('cottage-cheese', '茅屋奶酪', 0.5, 'cup', 'dairy', 'a'), I('avocado', '牛油果', 0.5, '个', 'veg'),
     I('egg', '鸡蛋', 2, '个', 'meat'), I('lemon', '柠檬皮屑', None, '', 'veg'), I('salt', '盐、黑胡椒', None, '', 'pantry'), I('oil', '油（煎蛋）', 1, 'tsp', 'pantry', 'a')]]],
  'steps': ['酸面包烤到脆。', '鸡蛋煎到你喜欢的熟度（或做成炒蛋、水波蛋）。', '面包抹厚厚一层茅屋奶酪，铺牛油果片和蛋。', '撒柠檬皮屑、盐和黑胡椒。'],
  'calc': {'div': 1, 'items': [['sourdough', 100], ['cottage_cheese', 110], ['avocado', 70], ['egg', 100], ['oil', 4.5]]}},
 'light': {'changes': [['面包', '2 片 → 1 片厚切', '茅屋奶酪铺厚一点，一样饱'], ['鸡蛋', '煎蛋 → 水波蛋或不放油的炒蛋', ''], ['牛油果', '½ 个 → ¼ 个', ''], ['加蔬菜', '+ 一把小番茄或芝麻菜', '']],
  'groups': [['', [I('sourdough', '酸面包（厚切）', 1, '片', 'grain'), I('cottage-cheese', '茅屋奶酪', 0.5, 'cup', 'dairy'), I('avocado', '牛油果', 0.25, '个', 'veg'),
     I('egg', '鸡蛋', 2, '个', 'meat'), I('tomato', '小番茄', 6, '个', 'veg'), I('lemon', '柠檬皮屑', None, '', 'veg'), I('salt', '盐、黑胡椒', None, '', 'pantry')]]],
  'steps': ['面包烤脆。', '鸡蛋做成水波蛋或用不粘锅不放油炒。', '面包抹茅屋奶酪，铺牛油果、蛋和小番茄。', '撒柠檬皮、盐和黑胡椒。'],
  'calc': {'div': 1, 'items': [['sourdough', 60], ['cottage_cheese', 110], ['avocado', 35], ['egg', 100], ['tomato', 90]]}}})

# 35 Iced jasmine matcha americano
save({'id': 'jasmine-matcha-americano', 'zh': '冰茉莉抹茶美式', 'en': 'Iced jasmine matcha americano', 'cuisine': '饮品', 'type': 'K',
 'creator': '@enjoyanyamatcha', 'url': IG + '/enjoyanyamatcha/reel/DEqpAiiyfMM/', 'src': 'DEqpAiiyfMM', 'base': 1, 'time': '约 5 分钟',
 'blurb': '冲淡的茉莉花茶加冰，上面倒一层现打的抹茶，不加奶不加糖，清爽带花香。',
 'basenote': '原文只写了 4 g 抹茶，茶量和水量是我按常规比例补的。', 'hero': ['matcha', 'jasmine-tea', 'ice'],
 'orig': {'groups': [['', [I('jasmine-tea', '茉莉花茶（冲淡）', 150, 'ml', 'pantry', 'a'), I('matcha', '抹茶粉', 4, 'g', 'pantry'), I('water', '热水（打抹茶）', 60, 'ml', 'other', 'x'), I('ice', '冰块', None, '', 'other', 'x')]]],
  'steps': ['茉莉花茶泡好后兑水冲淡，放凉。', '杯里放满冰，倒入茉莉花茶。', '抹茶粉加 60 ml 热水打到起沫。', '慢慢把抹茶倒在最上层。'],
  'nnote': '几乎没有热量。',
  'calc': {'div': 1, 'items': [['jasmine_tea', 150], ['matcha', 4]]}}})

# 46 Smoked salmon tart
save({'id': 'salmon-tart', 'zh': '烟熏三文鱼酥皮挞', 'en': 'Smoked salmon tart', 'cuisine': '西式', 'type': 'B',
 'creator': '@emmapetersen', 'url': IG + '/emmapetersen/reel/DD1y1dEoOsv/', 'src': 'DD1y1dEoOsv', 'base': 4, 'time': '约 30 分钟',
 'blurb': '现成酥皮划边烤到蓬松金黄，中间压平抹奶油奶酪，铺烟熏三文鱼、紫洋葱、酸豆、莳萝和柠檬皮。',
 'hero': ['puff-pastry', 'smoked-salmon', 'cream-cheese'],
 'orig': {'groups': [['酥皮', [I('puff-pastry', '现成酥皮（320 g 一张）', 1, '张', 'grain'), I('egg', '鸡蛋（刷面）', 1, '个', 'meat'),
     I('sesame-seeds', '芝麻、辣椒碎、盐、干香葱（撒边）', None, '', 'pantry')]],
   ['馅', [I('cream-cheese', '奶油奶酪', 200, 'g', 'dairy'), I('smoked-salmon', '烟熏三文鱼', 200, 'g', 'meat'), I('red-onion', '紫洋葱，切薄片', None, '', 'veg'),
     I('capers', '酸豆', None, '', 'pantry'), I('dill', '新鲜莳萝', None, '', 'veg'), I('lemon', '柠檬（皮屑 + 角）', 1, '个', 'veg'), I('black-pepper', '黑胡椒', None, '', 'pantry')]]],
  'steps': ['烤箱预热 200°C。', '酥皮铺在垫了烘焙纸的烤盘上，离边 2.5 cm 划一圈长方形，划深但不要切穿。', '边框刷蛋液，撒芝麻、辣椒碎、盐和干香葱，烤 20 分钟到蓬松金黄、底部酥脆。',
   '出炉后用勺背把中间压平，形成凸起的边。中间抹奶油奶酪，铺三文鱼、紫洋葱、酸豆、莳萝和柠檬皮，磨黑胡椒。', '切块，配柠檬角。'],
  'nnote': '一人一份约 550：酥皮和奶油奶酪占大头。',
  'calc': {'div': 4, 'items': [['puff_pastry', 320], ['egg', 25], ['sesame_seeds', 5], ['cream_cheese', 200], ['smoked_salmon', 200], ['red_onion', 40], ['capers', 10], ['herbs_dried', 3]]}},
 'light': {'changes': [['份数', '4 人 → 6 人，每人配一份芝麻菜沙拉', '一整张酥皮切 6 块也很大方'], ['奶油奶酪', '200 g 普通 → 150 g 低脂，拌 2 tbsp 希腊酸奶', '加柠檬皮一起拌，更清爽'],
     ['三文鱼', '200 g → 250 g', '蛋白质多一点']],
  'groups': [['酥皮', [I('puff-pastry', '现成酥皮（320 g 一张）', 1, '张', 'grain'), I('egg', '鸡蛋（刷面）', 1, '个', 'meat'), I('sesame-seeds', '芝麻、辣椒碎、盐、干香葱', None, '', 'pantry')]],
   ['馅', [I('cream-cheese', '低脂奶油奶酪', 150, 'g', 'dairy'), I('greek-yogurt', '希腊酸奶', 2, 'tbsp', 'dairy'), I('smoked-salmon', '烟熏三文鱼', 250, 'g', 'meat'), I('red-onion', '紫洋葱', None, '', 'veg'),
     I('capers', '酸豆', None, '', 'pantry'), I('dill', '莳萝', None, '', 'veg'), I('lemon', '柠檬', 1, '个', 'veg')]],
   ['配菜', [I('arugula', '芝麻菜', 120, 'g', 'veg'), I('olive-oil', '橄榄油', 1, 'tbsp', 'pantry')]]],
  'steps': ['烤箱 200°C，酥皮离边 2.5 cm 划框，边刷蛋液撒调料，烤 20 分钟。', '低脂奶油奶酪、希腊酸奶和一半柠檬皮拌匀。', '中间压平抹酱，铺三文鱼、紫洋葱、酸豆、莳萝和剩下的柠檬皮。',
   '切 6 块，每人配一份淋了橄榄油和柠檬汁的芝麻菜。'],
  'calc': {'div': 6, 'items': [['puff_pastry', 320], ['egg', 25], ['sesame_seeds', 5], ['cream_cheese_light', 150], ['greek_yogurt_0', 30], ['smoked_salmon', 250], ['red_onion', 40], ['capers', 10], ['arugula', 120], ['olive_oil', 13.5]]}}})

# 54 Sesame oil chicken
save({'id': 'sesame-oil-chicken', 'zh': '麻油鸡', 'en': 'Taiwanese sesame oil chicken', 'cuisine': '台湾', 'type': 'M',
 'creator': '@yuyuan_hsu', 'url': IG + '/yuyuan_hsu/reel/DB_VygiyRWv/', 'src': 'DB_VygiyRWv', 'base': 4, 'time': '约 35 分钟',
 'blurb': '老姜片用黑麻油煸到卷边，下煎过的鸡腿肉、杏鲍菇，米酒煮滚再加高丽菜木耳焖，起锅放泡酒枸杞。',
 'basenote': '原文没写人数：去骨鸡腿 800 g 按 4 人份；匙＝15 ml。不含米饭。',
 'hero': ['chicken-thigh', 'ginger', 'sesame-oil'],
 'orig': {'groups': [['主料', [I('chicken-thigh', '去骨鸡腿', 800, 'g', 'meat', '|约 4 片'), I('cabbage', '高丽菜', 0.17, '颗', 'veg', '|1/6 颗'), I('king-oyster', '杏鲍菇，切滚刀块', 4, '根', 'veg'),
     I('wood-ear', '木耳', 7, '朵', 'veg'), I('tofu-skin', '腐皮', None, '', 'other', '|适量'), I('goji', '枸杞（泡米酒）', 25, 'g', 'pantry'), I('ginger', '老姜，切片', 100, 'g', 'veg'),
     I('garlic', '蒜头', 6, '瓣', 'veg'), I('scallion', '葱花', None, '', 'veg')]],
   ['调味', [I('oil', '沙拉油', 1, 'tbsp', 'pantry'), I('sesame-oil', '黑麻油', 1, 'tbsp', 'pantry'), I('rice-wine', '米酒', 300, 'ml', 'pantry'), I('water', '水', 650, 'ml', 'other', 'x|600–700 ml'),
     I('sesame-oil', '黑麻油（起锅）', 1.5, 'tbsp', 'pantry')]]],
  'steps': ['姜切片，杏鲍菇切滚刀块，枸杞洗净泡米酒备用。', '鸡腿吸干水分，锅烧热不放油，皮面朝下煎出油，取出切大块。', '原锅加沙拉油和黑麻油，小火煸姜片和蒜头到上色出香，加杏鲍菇和鸡块翻炒。',
   '倒米酒煮滚让酒精挥发，加水、高丽菜、木耳和腐皮，盖上焖 10–15 分钟。', '起锅前加泡酒的枸杞，撒葱花，淋黑麻油。'],
  'nnote': '米酒煮滚后大部分酒精挥发，按 3 成热量算；腐皮按 50 g 算。',
  'calc': {'div': 4, 'items': [['thigh_skin', 800], ['cabbage', 200], ['king_oyster', 300], ['wood_ear', 60], ['tofu_skin_fresh', 50], ['goji', 25], ['ginger', 100], ['garlic', 18],
    ['oil', 13.5], ['sesame_oil', 34], ['rice_wine', 90]]}},
 'light': {'changes': [['鸡腿', '带皮 → 去皮去骨鸡腿', '煎的那步改成直接炒，姜和麻油的香不变'], ['黑麻油', '1 + 1½ 匙 → 1 匙', '起锅前那点留着，香气主要靠它'],
     ['沙拉油', '1 匙 → 1 tsp', ''], ['加蔬菜', '高丽菜加到 1/4 颗', '']],
  'groups': [['主料', [I('chicken-thigh', '去皮去骨鸡腿', 800, 'g', 'meat'), I('cabbage', '高丽菜', 0.25, '颗', 'veg', '|1/4 颗'), I('king-oyster', '杏鲍菇', 4, '根', 'veg'),
     I('wood-ear', '木耳', 7, '朵', 'veg'), I('tofu-skin', '腐皮', None, '', 'other', '|适量'), I('goji', '枸杞（泡米酒）', 25, 'g', 'pantry'), I('ginger', '老姜，切片', 100, 'g', 'veg'),
     I('garlic', '蒜头', 6, '瓣', 'veg'), I('scallion', '葱花', None, '', 'veg')]],
   ['调味', [I('oil', '沙拉油', 1, 'tsp', 'pantry'), I('sesame-oil', '黑麻油（煸姜 ½ + 起锅 ½）', 1, 'tbsp', 'pantry'), I('rice-wine', '米酒', 300, 'ml', 'pantry'), I('water', '水', 650, 'ml', 'other', 'x')]]],
  'steps': ['姜切片，杏鲍菇切块，枸杞泡米酒。', '鸡腿去皮切大块。锅里放沙拉油和半匙黑麻油，小火煸姜片和蒜到上色。', '加鸡块和杏鲍菇炒到表面变白。',
   '倒米酒煮滚，加水、高丽菜、木耳和腐皮，盖上焖 10–15 分钟。', '加枸杞和葱花，淋剩下的半匙黑麻油。'],
  'calc': {'div': 4, 'items': [['thigh_skinless', 800], ['cabbage', 300], ['king_oyster', 300], ['wood_ear', 60], ['tofu_skin_fresh', 50], ['goji', 25], ['ginger', 100], ['garlic', 18],
    ['oil', 4.5], ['sesame_oil', 13.5], ['rice_wine', 90]]}}})

# 65 (+79) Chef Ahn's roasted garlic ramyeon
save({'id': 'roasted-garlic-ramyeon', 'zh': '安成宰烤大蒜拉面', 'en': "Chef Ahn's roasted garlic ramyeon", 'cuisine': '韩式', 'type': 'M',
 'creator': '@esyfilms', 'url': IG + '/esyfilms/reel/DAf4KcoSnkX/', 'src': 'DAf4KcoSnkX', 'base': 1, 'time': '约 25 分钟',
 'blurb': '整头大蒜淋橄榄油用气炸锅烤软，捣进煮拉面的水里，汤变得浓郁顺滑、蒜香柔和。',
 'basenote': '一包速食拉面 1 人份。你还收藏了 @mythjw 的同一道菜（她用了三头蒜）。', 'hero': ['ramen', 'garlic', 'scallion'],
 'orig': {'groups': [['', [I('ramen', '韩式速食拉面（辛拉面、Neoguri 等）', 1, '包', 'grain'), I('garlic', '整头大蒜', 2, '头', 'veg'), I('olive-oil', '橄榄油', 1, 'tsp', 'pantry', 'a'),
     I('salt', '盐、黑胡椒', None, '', 'pantry'), I('scallion', '葱花', None, '', 'veg'), I('water', '水', 550, 'ml', 'other', 'x')]]],
  'steps': ['大蒜头切掉顶部，淋橄榄油，撒盐和胡椒，用锡纸包好，气炸锅 200°C 烤 15 分钟。', '烤蒜的同时烧开 550 ml 水。', '把烤软的蒜挤进开水里继续煮，用勺子轻轻压碎出味。',
   '加拉面的调味粉和菜包煮一会儿，再下面饼和葱花。', '最后把包装里剩的面碎捏进汤里。'],
  'calc': {'div': 1, 'items': [['instant_ramen_dry', 120], ['garlic_head_roasted', 80], ['olive_oil', 4.5], ['green_onion', 10]]}},
 'light': {'changes': [['面饼', '整块 → 半块', '烤蒜让汤够浓，半块面配豆腐鸡蛋一样饱'], ['加蛋白质', '+ 1 个鸡蛋、100 g 豆腐', '在下面饼时一起放'], ['加蔬菜', '+ 一把菠菜或小白菜', ''], ['调味粉', '整包 → ⅔ 包', '']],
  'groups': [['', [I('ramen', '韩式速食拉面（用半块面饼）', 1, '包', 'grain'), I('garlic', '整头大蒜', 2, '头', 'veg'), I('olive-oil', '橄榄油', 1, 'tsp', 'pantry'),
     I('egg', '鸡蛋', 1, '个', 'meat'), I('tofu', '嫩豆腐', 100, 'g', 'other'), I('spinach', '菠菜或小白菜', 1, '把', 'veg'), I('scallion', '葱花', None, '', 'veg'), I('water', '水', 550, 'ml', 'other', 'x')]]],
  'steps': ['大蒜淋橄榄油、包锡纸，气炸锅 200°C 烤 15 分钟。', '水烧开，挤进烤蒜压碎。', '加 ⅔ 包调味粉和菜包，下半块面饼、豆腐和青菜。', '最后打一个蛋，盖上焖 1 分钟，撒葱花。'],
  'calc': {'div': 1, 'items': [['instant_ramen_dry', 60], ['garlic_head_roasted', 80], ['olive_oil', 4.5], ['egg', 50], ['tofu', 100], ['spinach', 60], ['green_onion', 10]]}}})

# 85 Meal-prep English muffin breakfast sandwiches
save({'id': 'muffin-breakfast-sandwiches', 'zh': '英式松饼早餐三明治（冷冻备餐）', 'en': 'Meal-prep English muffin breakfast sandwiches', 'cuisine': '美式', 'type': 'B',
 'creator': '@nutritionbykylie', 'url': IG + '/nutritionbykylie/reel/DACYLd9o_92/', 'src': 'DACYLd9o_92', 'base': 12, 'time': '约 35 分钟',
 'blurb': '12 个蛋加蔬菜一整盘烤，用杯口压成圆片，夹香肠和奶酪进英式松饼，冷冻一个月，早上微波 1 分钟。',
 'basenote': '一次做 12 个，按每人 1 个算。', 'hero': ['english-muffin', 'egg', 'sausage'],
 'orig': {'groups': [['', [I('egg', '鸡蛋', 12, '个', 'meat'), I('milk', '牛奶', 2, 'tbsp', 'dairy', 'a|一点'), I('bell-pepper', '切碎的蔬菜（彩椒、菠菜等）', 2, 'cup', 'veg', 'a'),
     I('sausage', '早餐香肠饼（原文用 Beyond 植物肉）', 12, '个', 'meat'), I('english-muffin', '英式松饼', 12, '个', 'grain'), I('cheddar', '切达或美式奶酪片', 12, '片', 'dairy'), I('salt', '盐、黑胡椒', None, '', 'pantry')]]],
  'steps': ['鸡蛋、牛奶、盐和胡椒打匀，倒进铺了烘焙纸的半张烤盘，撒上蔬菜。', '香肠排在另一个烤盘上，两盘一起放进 350°F（175°C）烤箱烤约 17 分钟，到蛋液凝固。', '放凉后用杯口压出 12 片圆蛋饼。',
   '每个松饼依次放蛋、香肠、奶酪，合上，用烘焙纸包好。', '马上吃：350°F 烤 6 分钟到奶酪化。冷藏 5 天、冷冻 1 个月。冷冻的前一晚放冷藏解冻，去纸包厨房纸，微波高火 60 秒，静置 2 分钟。'],
  'calc': {'div': 12, 'items': [['egg', 600], ['whole_milk', 30], ['bell_pepper', 200], ['plant_sausage', 600], ['english_muffin', 684], ['cheddar', 240]]}}})

# 86 One-pot enoki beef roll rice
save({'id': 'enoki-beef-rice', 'zh': '一锅金针菇肥牛卷焖饭', 'en': 'One-pot enoki beef roll rice', 'cuisine': '中式', 'type': 'M',
 'creator': '@ricezhangg', 'url': IG + '/ricezhangg/reel/C-6Ek9LShSk/', 'src': 'C-6Ek9LShSk', 'base': 2, 'time': '约 40 分钟',
 'blurb': '肥牛片卷金针菇铺在米上用电饭锅煮，趁热打两个蛋焖熟，拌辣椒油、生抽和香油。',
 'basenote': '原文没有用量：按 2 人份、1 杯米、200 g 肥牛片整理。', 'hero': ['beef', 'enoki', 'rice'],
 'orig': {'groups': [['', [I('rice', '白米', 1, 'cup', 'grain', 'a'), I('beef', '肥牛片', 200, 'g', 'meat', 'a'), I('enoki', '金针菇', 1, '包', 'veg', 'a|约 200 g'),
     I('edamame', '毛豆仁（可选）', 0.5, 'cup', 'veg', 'a'), I('egg', '鸡蛋', 2, '个', 'meat'), I('chili-oil', '辣椒油', 1, 'tbsp', 'pantry', 'a'), I('light-soy', '生抽', 1, 'tbsp', 'pantry', 'a'),
     I('sesame-oil', '香油', 1, 'tsp', 'pantry', 'a')]]],
  'steps': ['金针菇洗净切段，用肥牛片卷起来（可以先卷好冷冻）。', '米照常洗好加水，上面铺牛肉卷，想加毛豆一起铺。', '电饭锅按普通煮饭键煮（高压锅：高压 5 分钟、自然泄压 10 分钟）。',
   '煮好趁热打 2 个蛋，马上盖盖焖 10 分钟到蛋熟。', '拌匀，加辣椒油、生抽和香油。'],
  'nnote': '肥牛片脂肪高，这一锅蛋白质大约每人 30 g。',
  'calc': {'div': 2, 'items': [['rice_dry', 185], ['beef_rolls', 200], ['enoki', 200], ['edamame', 75], ['egg', 100], ['chili_oil', 13], ['light_soy', 18], ['sesame_oil', 4.5]]}},
 'light': {'changes': [['米', '1 cup → ½ cup', '毛豆和菠菜补上分量'], ['牛肉', '肥牛片 → 瘦牛肉片（上脑或牛里脊）', '同样卷金针菇，口感更紧实'], ['加蔬菜', '毛豆加到 1 cup，+ 一把菠菜', '菠菜在打蛋时一起放'],
     ['辣椒油', '1 tbsp → 2 tsp', '']],
  'groups': [['', [I('rice', '白米', 0.5, 'cup', 'grain'), I('beef', '瘦牛肉片', 200, 'g', 'meat'), I('enoki', '金针菇', 1, '包', 'veg'), I('edamame', '毛豆仁', 1, 'cup', 'veg'),
     I('spinach', '菠菜', 1, '把', 'veg'), I('egg', '鸡蛋', 2, '个', 'meat'), I('chili-oil', '辣椒油', 2, 'tsp', 'pantry'), I('light-soy', '生抽', 1, 'tbsp', 'pantry'), I('sesame-oil', '香油', 1, 'tsp', 'pantry')]]],
  'steps': ['金针菇切段，用瘦牛肉片卷起来。', '米洗好加水，铺牛肉卷和毛豆。', '电饭锅普通煮饭键煮好。', '趁热铺菠菜、打 2 个蛋，盖盖焖 10 分钟。', '拌匀，加辣椒油、生抽和香油。'],
  'calc': {'div': 2, 'items': [['rice_dry', 93], ['lean_steak', 200], ['enoki', 200], ['edamame', 150], ['spinach', 60], ['egg', 100], ['chili_oil', 9], ['light_soy', 18], ['sesame_oil', 4.5]]}}})

# 101 Cheesy potato crust sandwich
save({'id': 'potato-cheese-sandwich', 'zh': '芝士土豆片“面包”三明治', 'en': 'Cheesy potato crust sandwich', 'cuisine': '西式', 'type': 'M',
 'creator': '@stephifashion', 'url': IG + '/stephifashion/reel/C_fegmGtHhK/', 'src': 'C_fegmGtHhK', 'base': 3, 'time': '约 45 分钟',
 'blurb': '土豆切 2 mm 薄片叠成一片，撒奶酪烤到金黄当“面包”，夹牛油果酱、茅屋奶酪、番茄、黄瓜和水煮蛋。',
 'basenote': '原文做 3 个三明治，按每人 1 个。', 'hero': ['potato', 'cheese', 'avocado'],
 'orig': {'groups': [['土豆“面包”', [I('potato', '中等蜡质土豆', 2, '个', 'veg'), I('oil', '油（刷面）', 1, 'tbsp', 'pantry', 'a'), I('cheese', '奶酪碎', 100, 'g', 'dairy')]],
   ['馅', [I('avocado', '牛油果', 1, '个', 'veg'), I('lemon', '柠檬汁', 2, 'tbsp', 'veg'), I('salt', '盐、黑胡椒', None, '', 'pantry'), I('cottage-cheese', '茅屋奶酪', 1, '盒', 'dairy', '|约 200 g'),
     I('tomato', '大番茄', 1, '个', 'veg'), I('cucumber', '黄瓜', 0.5, '根', 'veg'), I('egg', '水煮蛋', 2, '个', 'meat')]]],
  'steps': ['土豆洗净切 2 mm 薄片（用刨片器最快）。', '烤盘铺烘焙纸，土豆片每片重叠约 1/3 排成长方形，刷油，撒奶酪盖住所有接缝。', '烤箱先 160°C 热风烤 10 分钟，再调到 180°C 烤到金黄。',
   '稍放凉，翻面让奶酪面朝下，用厨房纸吸掉油，切成 6 片。', '牛油果加柠檬汁、盐和胡椒压成泥。', '一片土豆抹牛油果，铺茅屋奶酪、番茄、黄瓜和鸡蛋片，盖另一片。'],
  'calc': {'div': 3, 'items': [['potato', 340], ['oil', 13.5], ['cheddar_grated', 100], ['avocado', 140], ['lemon_juice', 30], ['cottage_cheese', 200], ['tomato', 250], ['cucumber', 150], ['egg', 100]]}}})

# 103 Strawberry soju cocktail
save({'id': 'strawberry-soju', 'zh': '草莓烧酒气泡鸡尾酒', 'en': 'Strawberry soju cocktail', 'cuisine': '饮品', 'type': 'K',
 'creator': '@amandamaehome', 'url': IG + '/amandamaehome/reel/C_HIoxLSFYI/', 'src': 'C_HIoxLSFYI', 'base': 1, 'time': '约 5 分钟',
 'blurb': '杯口沾冻干草莓糖，加冰倒草莓烧酒，用莓果气泡柠檬水补满，放新鲜草莓。',
 'basenote': '气泡柠檬水原文没写量，按 4 oz 算。含酒精。', 'hero': ['soju', 'strawberry', 'lemonade'],
 'orig': {'groups': [['', [I('soju', '草莓味烧酒', 4, 'oz', 'pantry'), I('lemonade', '莓果气泡柠檬水', 4, 'oz', 'pantry', 'a'), I('freeze-dried-strawberry', '冻干草莓，压碎', 1, 'tbsp', 'pantry', 'a'),
     I('sugar', '白糖', 1, 'tsp', 'pantry', 'a'), I('syrup', '糖浆（沾杯口）', None, '', 'pantry'), I('strawberry', '新鲜草莓（装饰）', 2, '个', 'veg'), I('ice', '冰块', None, '', 'other', 'x')]]],
  'steps': ['冻干草莓压碎和糖拌匀。', '杯口抹一圈糖浆，在草莓糖里滚一下。', '杯里加冰，倒 4 oz 烧酒。', '用气泡柠檬水补满，放新鲜草莓装饰。'],
  'nnote': '饮品，不套 650 规则。',
  'calc': {'div': 1, 'items': [['flavored_soju', 120], ['sparkling_lemonade', 120], ['freeze_dried_strawberry', 4], ['sugar', 6], ['strawberry', 25]]}}})

# 105 Air-fried pork belly with green chili sauce
save({'id': 'airfryer-pork-belly', 'zh': '气炸脆皮五花肉配青辣椒蘸酱', 'en': 'Air-fried crispy pork belly', 'cuisine': '东南亚风味', 'type': 'M',
 'creator': '@charlescalvino', 'url': IG + '/charlescalvino/reel/C_Kx19SRMcc/', 'src': 'C_Kx19SRMcc', 'base': 3, 'time': '约 1 小时',
 'blurb': '五花肉加香茅、青柠叶先煮 15 分钟，皮上划刀抹醋和盐，气炸到外皮爆脆，蘸青辣椒鱼露酱包生菜吃。',
 'basenote': '原文没有用量：五花肉按 1 lb、3 人份整理，蘸酱用量是我补的。', 'hero': ['pork-belly', 'green-chili', 'lettuce'],
 'orig': {'groups': [['五花肉', [I('pork-belly', '整块带皮五花肉', 1, 'lb', 'meat', 'a'), I('salt', '盐', None, '', 'pantry'), I('black-pepper', '整粒黑胡椒', 1, 'tsp', 'pantry'),
     I('lemongrass', '香茅', 1, '根', 'veg'), I('lime-leaf', '青柠叶', 2, '片', 'veg'), I('vinegar', '醋（刷皮）', 1, 'tbsp', 'pantry')]],
   ['青辣椒蘸酱', [I('green-chili', '青辣椒', 3, '个', 'veg', 'a'), I('scallion', '葱', 2, '根', 'veg'), I('garlic', '蒜', 2, '瓣', 'veg'), I('coriander', '香菜梗', None, '', 'veg'),
     I('fish-sauce', '鱼露', 2, 'tbsp', 'pantry', 'a'), I('water', '水', 2, 'tbsp', 'other', 'x'), I('sugar', '糖', 1, 'tsp', 'pantry', 'a'), I('lime', '青柠汁', 1, '个', 'veg'), I('msg', '味精', None, '', 'pantry', '|一点')]],
   ['上桌', [I('lettuce', '生菜叶', 1, '颗', 'veg')]]],
  'steps': ['水烧开，放盐、整粒黑胡椒、香茅和青柠叶，五花肉洗净下锅煮 15 分钟。', '取出用刀在皮上轻轻划格，刷一点醋，全身撒盐，放 20 分钟，再用厨房纸吸干。',
   '气炸锅 350°F（175°C）低温先炸 15 分钟，再升到 445°F（230°C）炸 10 分钟到皮起泡酥脆。', '静置几分钟再切。', '青辣椒、葱、蒜、香菜梗切碎，加鱼露、水、糖、青柠汁和一点味精拌匀。', '生菜包肉，蘸酱吃。'],
  'nnote': '五花肉脂肪高，一人 150 g 生重就有约 760。',
  'calc': {'div': 3, 'items': [['pork_belly', 454], ['vinegar', 15], ['red_chili', 30], ['green_onion', 30], ['garlic', 6], ['fish_sauce', 36], ['sugar', 4], ['lime_juice', 30], ['salad_greens', 300]]}},
 'light': {'changes': [['肉', '五花肉 1 lb → ⅓ lb 五花 + ⅔ lb 猪里脊', '五花管脆皮，里脊管分量；里脊提前取出不会柴'], ['加蔬菜', '+ 黄瓜条、香草（薄荷、九层塔）', '包生菜时一起放，越南吃法'],
     ['加主食', '+ 每人 ½ 碗饭', '这样一盘更像正餐']],
  'groups': [['肉', [I('pork-belly', '带皮五花肉', 0.33, 'lb', 'meat', '|约 150 g'), I('pork-loin', '猪里脊', 0.67, 'lb', 'meat', '|约 300 g'), I('salt', '盐', None, '', 'pantry'),
     I('black-pepper', '整粒黑胡椒', 1, 'tsp', 'pantry'), I('lemongrass', '香茅', 1, '根', 'veg'), I('lime-leaf', '青柠叶', 2, '片', 'veg'), I('vinegar', '醋', 1, 'tbsp', 'pantry')]],
   ['青辣椒蘸酱', [I('green-chili', '青辣椒', 3, '个', 'veg'), I('scallion', '葱', 2, '根', 'veg'), I('garlic', '蒜', 2, '瓣', 'veg'), I('fish-sauce', '鱼露', 2, 'tbsp', 'pantry'),
     I('sugar', '糖', 1, 'tsp', 'pantry'), I('lime', '青柠汁', 1, '个', 'veg')]],
   ['上桌', [I('lettuce', '生菜叶', 1, '颗', 'veg'), I('cucumber', '黄瓜', 1, '根', 'veg'), I('mint', '薄荷、九层塔', None, '', 'veg'), I('rice', '白米（生）', 90, 'g', 'grain', '|每人 ½ 碗')]]],
  'steps': ['五花肉和里脊一起用香茅、青柠叶、胡椒和盐的水煮 15 分钟。', '五花肉皮划格刷醋撒盐，里脊撒盐，静置 20 分钟后吸干。', '气炸 350°F 15 分钟，再 445°F 10 分钟（里脊在升温前取出，切片前静置）。',
   '调好青辣椒蘸酱。', '切片，用生菜包肉、黄瓜和香草，配一点饭。'],
  'calc': {'div': 3, 'items': [['pork_belly', 150], ['pork_tenderloin', 300], ['vinegar', 15], ['red_chili', 30], ['green_onion', 30], ['garlic', 6], ['fish_sauce', 36], ['sugar', 4], ['lime_juice', 30],
    ['salad_greens', 300], ['cucumber', 200], ['rice_dry', 90]]}}})
print('batch A written')
