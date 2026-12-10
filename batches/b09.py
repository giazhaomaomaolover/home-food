import json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def I(key, name, q, u, aisle, f=''): return [key, name, q, u, aisle, f]
def save(r): json.dump(r, open(f"recipes/{r['id']}.json", 'w'), ensure_ascii=False, indent=1)
IG = 'https://www.instagram.com'

# 106 Pistachio milk cold-whisked matcha
save({'id': 'pistachio-cold-matcha', 'zh': '开心果奶冷打抹茶', 'en': 'Pistachio milk cold-whisked matcha', 'cuisine': '饮品', 'type': 'K',
 'creator': '@1998.homecafe', 'url': IG + '/1998.homecafe/reel/C_QRGADuKgo/', 'src': 'C_QRGADuKgo', 'base': 1, 'time': '约 5 分钟',
 'blurb': '盐焗开心果、炼乳和冰牛奶打成开心果奶，过滤后直接和抹茶粉一起打，不用热水。', 'hero': ['pistachio', 'matcha', 'milk'],
 'orig': {'groups': [['', [I('pistachio', '盐焗开心果（去壳）', 2, 'tbsp', 'pantry'), I('condensed-milk', '炼乳', 1, 'tbsp', 'pantry', 'a|原文没写量'), I('milk', '冰牛奶', 200, 'ml', 'dairy'),
     I('matcha', '抹茶粉', 2.5, 'tsp', 'pantry'), I('ice', '冰块', None, '', 'other', 'x')]]],
  'steps': ['开心果、炼乳和冰牛奶一起用搅拌机打匀。', '用细筛过滤成开心果奶。', '抹茶粉倒进开心果奶里，用茶筅或电动打泡器直接打匀（冷打）。', '倒进加了冰的杯子。'],
  'nnote': '饮品，不套 650 规则。',
  'calc': {'div': 1, 'items': [['pistachios', 12], ['condensed_milk', 20], ['whole_milk', 200], ['matcha', 5]]}}})

# 107 Figs in a blanket
save({'id': 'figs-in-a-blanket', 'zh': '生火腿裹无花果羊奶酪', 'en': 'Figs in a blanket', 'cuisine': '地中海', 'type': 'S',
 'creator': '@crowded_kitchen', 'url': IG + '/crowded_kitchen/reel/C_Bjw03y4MP/', 'src': 'C_Bjw03y4MP', 'base': 4, 'time': '约 25 分钟',
 'blurb': '无花果对半挖一点心，填香草羊奶酪，用生火腿裹紧烤到底部酥脆，淋蜂蜜和意大利黑醋膏。',
 'basenote': '做 12 个，4 人分。', 'hero': ['fig', 'prosciutto', 'goat-cheese'],
 'orig': {'groups': [['', [I('fig', '大无花果，对半切', 6, '个', 'veg'), I('prosciutto', '生火腿，纵向对半切', 6, '片', 'meat'), I('goat-cheese', '香草羊奶酪', 0.25, 'cup', 'dairy'),
     I('honey', '蜂蜜', 1, 'tbsp', 'pantry', 'a'), I('balsamic-glaze', '意大利黑醋膏', 1, 'tbsp', 'pantry', 'a'), I('black-pepper', '黑胡椒', None, '', 'pantry')]]],
  'steps': ['烤箱预热 375°F（190°C）。', '无花果对半切，用小勺挖掉一点果肉（留着拌酸奶）。', '每个凹洞填约 1 tsp 羊奶酪。', '用半片生火腿紧紧裹住无花果，裹松了奶酪会流出来。',
   '切面朝下放在不粘烤盘上，烤 15–18 分钟到底部火腿酥脆、无花果变软。', '稍凉后装盘，淋蜂蜜和黑醋膏，磨黑胡椒，趁热吃。'],
  'nnote': '小吃，不套 650 规则。',
  'calc': {'div': 4, 'items': [['fig', 300], ['prosciutto', 90], ['goat_cheese', 60], ['honey', 21], ['balsamic_glaze', 15]]}}})

# 113 Japanese egg & beef donburi
save({'id': 'egg-beef-donburi', 'zh': '日式滑蛋牛丼', 'en': 'Japanese silky egg & beef donburi', 'cuisine': '日式', 'type': 'M',
 'creator': '@e.g.kitchen', 'url': IG + '/e.g.kitchen/reel/C-bq2AVSv95/', 'src': 'C-bq2AVSv95', 'base': 1, 'time': '约 20 分钟',
 'blurb': '亲子丼的做法换成牛肉：洋葱和牛肉片用酱油、米酒、味醂煮，分两次下蛋液煮成半熟滑蛋，盖在饭上。',
 'basenote': '原文 1 人份，不含米饭量，按一碗饭算。', 'hero': ['beef', 'egg', 'onion'],
 'orig': {'groups': [['', [I('beef', '牛肉薄片（原文用牛培根）', 4, '片', 'meat', '|约 100 g'), I('onion', '洋葱，切丝', 0.25, '个', 'veg'), I('egg', '鸡蛋', 3, '个', 'meat'), I('salt', '盐（腌肉）', 0.25, 'tsp', 'pantry'),
     I('oil', '油', 1, 'tsp', 'pantry', 'a')]], ['调味', [I('soy-sauce', '酱油', 30, 'ml', 'pantry'), I('rice-wine', '米酒', 30, 'ml', 'pantry'), I('mirin', '味醂', 30, 'ml', 'pantry'), I('water', '水', 15, 'ml', 'other', 'x'),
     I('dashi', '日式高汤粉（或鲣鱼粉）', 0.25, 'tsp', 'pantry')]], ['', [I('rice', '白饭', 1, '碗', 'grain', 'a')]]],
  'steps': ['洋葱切丝；牛肉片对半切，加 ¼ 小匙盐抓腌 5–10 分钟。', '锅里放油炒香洋葱，下牛肉炒到半熟，加调味料煮滚（汤汁刚好盖过食材就好，太多蛋会散）。',
   '倒入一半蛋液，煮到 7 分熟再倒剩下的一半。', '煮到半熟马上关火，滑到饭上。'],
  'calc': {'div': 1, 'items': [['beef_rolls', 100], ['onion', 40], ['egg', 150], ['oil', 4.5], ['light_soy', 30], ['rice_wine', 15], ['mirin', 30], ['rice_cooked', 200]]}},
 'light': {'changes': [['牛肉', '牛培根 → 瘦牛肉片', '一样用酱汁煮，汁更清'], ['蛋', '3 个 → 2 个 + 1 个蛋白', ''], ['米饭', '1 碗 → ¾ 碗', ''], ['加蔬菜', '+ 一把菠菜或洋葱加到 ½ 个', '菠菜在下蛋前放进汤汁']],
  'groups': [['', [I('beef', '瘦牛肉薄片', 100, 'g', 'meat'), I('onion', '洋葱，切丝', 0.5, '个', 'veg'), I('spinach', '菠菜', 1, '把', 'veg'), I('egg', '鸡蛋', 2, '个', 'meat'), I('egg-white', '蛋白', 1, '个', 'meat')]],
   ['调味', [I('soy-sauce', '酱油', 30, 'ml', 'pantry'), I('rice-wine', '米酒', 30, 'ml', 'pantry'), I('mirin', '味醂', 20, 'ml', 'pantry'), I('water', '水', 15, 'ml', 'other', 'x'), I('dashi', '日式高汤粉', 0.25, 'tsp', 'pantry')]],
   ['', [I('rice', '白饭', 0.75, '碗', 'grain')]]],
  'steps': ['洋葱切丝，牛肉片用一点盐抓腌。', '不放油直接把洋葱和牛肉下锅炒到半熟，加调味料煮滚，放菠菜。', '分两次倒入蛋液，煮到半熟关火。', '盖在 ¾ 碗饭上。'],
  'calc': {'div': 1, 'items': [['lean_steak', 100], ['onion', 80], ['spinach', 60], ['egg', 100], ['egg_white', 33], ['light_soy', 30], ['rice_wine', 15], ['mirin', 20], ['rice_cooked', 150]]}}})

# 126 Salmon bowl
save({'id': 'salmon-bowl-feri', 'zh': '香煎三文鱼饭碗', 'en': 'Pan-seared salmon bowl', 'cuisine': '美式日料', 'type': 'M',
 'creator': '@studiobyferi', 'url': IG + '/studiobyferi/reel/C7uf6kFSV3D/', 'src': 'C7uf6kFSV3D', 'base': 1, 'time': '约 20 分钟',
 'blurb': '白饭铺香煎三文鱼、黄瓜、毛豆、牛油果和发酵姜丝胡萝卜，挤是拉差，撒芝麻。',
 'basenote': '原文只列了配料：按 1 人份、三文鱼 150 g 整理，做法是常规煎法。', 'hero': ['salmon', 'avocado', 'edamame'],
 'orig': {'groups': [['', [I('rice', '白饭', 1, '碗', 'grain', 'a'), I('salmon', '三文鱼', 150, 'g', 'meat', 'a'), I('oil', '油', 1, 'tsp', 'pantry', 'a'), I('cucumber', '黄瓜', 0.5, '根', 'veg'),
     I('edamame', '毛豆仁', 0.33, 'cup', 'veg', 'a'), I('avocado', '牛油果', 0.5, '个', 'veg', 'a'), I('carrot', '发酵姜丝胡萝卜（或腌胡萝卜）', 0.25, 'cup', 'veg'), I('sriracha', '是拉差辣酱', 1, 'tbsp', 'pantry', 'a'),
     I('sesame-seeds', '芝麻', 1, 'tsp', 'pantry')]]],
  'steps': ['三文鱼吸干水，撒盐，皮面朝下用一点油中大火煎 4 分钟，翻面再煎 2–3 分钟。', '黄瓜切片、牛油果切片，毛豆煮熟。', '碗里盛饭，铺三文鱼和所有配菜，挤是拉差，撒芝麻。'],
  'calc': {'div': 1, 'items': [['rice_cooked', 200], ['salmon', 150], ['oil', 4.5], ['cucumber', 100], ['edamame', 50], ['avocado', 70], ['carrot', 30], ['sriracha', 15], ['sesame_seeds', 3]]}},
 'light': {'changes': [['米饭', '1 碗 → ½ 碗', '多一根黄瓜补上分量'], ['牛油果', '½ 个 → ¼ 个', '是拉差和姜丝胡萝卜的味道够足'], ['煎鱼', '1 tsp 油 → 不粘锅不放油', '三文鱼本身的油就够']],
  'groups': [['', [I('rice', '白饭', 0.5, '碗', 'grain'), I('salmon', '三文鱼', 150, 'g', 'meat'), I('cucumber', '黄瓜', 1, '根', 'veg'), I('edamame', '毛豆仁', 0.33, 'cup', 'veg'),
     I('avocado', '牛油果', 0.25, '个', 'veg'), I('carrot', '发酵姜丝胡萝卜', 0.25, 'cup', 'veg'), I('sriracha', '是拉差辣酱', 1, 'tbsp', 'pantry'), I('sesame-seeds', '芝麻', 1, 'tsp', 'pantry')]]],
  'steps': ['三文鱼撒盐，不粘锅不放油，皮面朝下煎 4 分钟，翻面 2–3 分钟。', '黄瓜和牛油果切片，毛豆煮熟。', '½ 碗饭铺三文鱼和配菜，挤是拉差，撒芝麻。'],
  'calc': {'div': 1, 'items': [['rice_cooked', 100], ['salmon', 150], ['cucumber', 200], ['edamame', 50], ['avocado', 35], ['carrot', 30], ['sriracha', 15], ['sesame_seeds', 3]]}}})

# 138 Chili oil eggs on avocado toast
save({'id': 'chili-oil-egg-toast', 'zh': '辣油炒蛋牛油果吐司', 'en': 'Chili oil eggs on avocado toast', 'cuisine': '中日融合', 'type': 'B',
 'creator': '@cookwithchay', 'url': IG + '/cookwithchay/reel/C74J5p-MVE-/', 'src': 'C74J5p-MVE-', 'base': 1, 'time': '约 15 分钟',
 'blurb': '酸面包煎脆抹牛油果泥，鸡蛋拌奶酪倒进热辣椒油里，关火用余温推成软嫩炒蛋，铺上面。',
 'basenote': '按 1 人份、2 片面包整理。', 'hero': ['egg', 'chili-oil', 'avocado'],
 'orig': {'groups': [['', [I('sourdough', '酸面包', 2, '片', 'grain', 'a'), I('oil', '油（煎面包）', 1, 'tsp', 'pantry', 'a'), I('egg', '鸡蛋', 2, '个', 'meat'), I('cheese', '奶酪碎', 2, 'tbsp', 'dairy'),
     I('avocado', '熟牛油果', 1, '个', 'veg'), I('chili-oil', '辣椒油或辣椒脆', 2, 'tbsp', 'pantry'), I('salt', '盐、黑胡椒', None, '', 'pantry'), I('scallion', '葱花、墨西哥辣椒片（装饰）', None, '', 'veg')]]],
  'steps': ['面包淋一点油，小火煎到两面酥脆，架在筷子上放凉保持脆。', '牛油果压泥抹在面包上，撒盐和黑胡椒（可加辣椒碎）。', '鸡蛋加盐、胡椒和奶酪碎打匀。',
   '锅烧热，放 2 tbsp 辣椒油，把蛋液倒在中间推几下就关火，用余温边推边熟，用筷子保持蓬松软嫩。', '炒蛋铺在吐司上，撒葱花和辣椒片，再淋一点辣椒油。'],
  'calc': {'div': 1, 'items': [['sourdough', 100], ['oil', 4.5], ['egg', 100], ['cheddar_grated', 14], ['avocado', 140], ['chili_oil', 26], ['green_onion', 5]]}},
 'light': {'changes': [['面包', '2 片 → 1 片，不放油直接烤', '炒蛋堆高一点，一片也够吃'], ['牛油果', '1 个 → ½ 个', ''], ['辣椒油', '2 tbsp → 1 tbsp', '辣椒脆里的料留着，香味够'], ['加蔬菜', '+ 番茄片', '']],
  'groups': [['', [I('sourdough', '酸面包', 1, '片', 'grain'), I('tomato', '番茄，切片', 1, '个', 'veg'), I('egg', '鸡蛋', 2, '个', 'meat'), I('cheese', '奶酪碎', 2, 'tbsp', 'dairy'), I('avocado', '熟牛油果', 0.5, '个', 'veg'),
     I('chili-oil', '辣椒油或辣椒脆', 1, 'tbsp', 'pantry'), I('salt', '盐、黑胡椒', None, '', 'pantry'), I('scallion', '葱花、墨西哥辣椒片', None, '', 'veg')]]],
  'steps': ['面包烤脆。', '牛油果压泥抹上，铺番茄片，撒盐和胡椒。', '鸡蛋加奶酪打匀。', '1 tbsp 辣椒油烧热，倒蛋液推几下关火，用余温推熟。', '铺在吐司上，撒葱花和辣椒片。'],
  'calc': {'div': 1, 'items': [['sourdough', 50], ['tomato', 120], ['egg', 100], ['cheddar_grated', 14], ['avocado', 70], ['chili_oil', 13], ['green_onion', 5]]}}})

# 142 Rice cooker lap cheong rice
save({'id': 'lap-cheong-rice', 'zh': '电饭锅腊肠饭配辣油煎蛋', 'en': 'Rice cooker lap cheong rice', 'cuisine': '粤菜', 'type': 'M',
 'creator': '@jamesyworld', 'url': IG + '/jamesyworld/reel/C90DlilPKHL/', 'src': 'C90DlilPKHL', 'base': 2, 'time': '约 40 分钟',
 'blurb': '腊肠切粒和米、葱、一点酱油一起放进电饭锅，腊肠的油香全被米饭吸走，上面盖辣椒脆煎蛋。',
 'basenote': '原文没有用量：按 2 人份、1 杯米、2 根腊肠、每人 1 个蛋整理。', 'hero': ['lap-cheong', 'rice', 'egg'],
 'orig': {'groups': [['', [I('rice', '白米', 1, 'cup', 'grain', 'a'), I('lap-cheong', '腊肠', 2, '根', 'meat', 'a'), I('scallion', '葱花', 2, '根', 'veg'), I('light-soy', '生抽', 1, 'tbsp', 'pantry', 'a'),
     I('egg', '鸡蛋', 2, '个', 'meat'), I('chili-oil', '辣椒脆', 1, 'tbsp', 'pantry', 'a')]]],
  'steps': ['米洗好照常加水，腊肠切粒铺在米上。', '按普通煮饭键煮，腊肠会变饱满，油香渗进米里。', '煮好加葱花和一点生抽拌匀。', '辣椒脆下锅烧热，把蛋煎到边缘焦脆，盖在饭上。'],
  'nnote': '腊肠脂肪高，2 根就有约 450 kcal。',
  'calc': {'div': 2, 'items': [['rice_dry', 185], ['lap_cheong', 90], ['green_onion', 20], ['light_soy', 18], ['egg', 100], ['chili_oil', 13]]}},
 'light': {'changes': [['腊肠', '2 根 → 1 根', '切小粒散在饭里，每口都有香味'], ['米', '1 cup → ¾ cup', ''], ['加蔬菜', '+ 1 cup 毛豆、一把菜心或小白菜', '毛豆和米一起煮，青菜最后焯一下铺上']],
  'groups': [['', [I('rice', '白米', 0.75, 'cup', 'grain'), I('lap-cheong', '腊肠', 1, '根', 'meat'), I('edamame', '毛豆仁', 1, 'cup', 'veg'), I('gai-lan', '菜心或小白菜', 1, '把', 'veg'),
     I('scallion', '葱花', 2, '根', 'veg'), I('light-soy', '生抽', 1, 'tbsp', 'pantry'), I('egg', '鸡蛋', 2, '个', 'meat'), I('chili-oil', '辣椒脆', 2, 'tsp', 'pantry')]]],
  'steps': ['米洗好加水，铺切小粒的腊肠和毛豆。', '普通煮饭键煮好，加葱花和生抽拌匀。', '青菜焯 1 分钟铺上。', '2 tsp 辣椒脆煎蛋，盖在饭上。'],
  'calc': {'div': 2, 'items': [['rice_dry', 140], ['lap_cheong', 45], ['edamame', 150], ['gai_lan', 150], ['green_onion', 20], ['light_soy', 18], ['egg', 100], ['chili_oil', 9]]}}})

# 145 Pistachio frozen yogurt cups
save({'id': 'pistachio-froyo-cups', 'zh': '开心果冻酸奶杯', 'en': 'Pistachio frozen yogurt cups', 'cuisine': '甜点', 'type': 'D',
 'creator': '@dietitianrose', 'url': IG + '/dietitianrose/reel/C9c-iJZIx0s/', 'src': 'C9c-iJZIx0s', 'base': 8, 'time': '10 分钟 + 冷冻 3 小时',
 'blurb': '希腊酸奶、开心果和蜂蜜打到顺滑，倒进纸杯模冷冻，吃的时候淋一点黑巧克力、撒开心果碎。',
 'basenote': '做 6–8 个，按 8 个、每人 1 个算。做法在原文置顶评论里，这里按常规整理。', 'hero': ['pistachio', 'greek-yogurt', 'honey'],
 'orig': {'groups': [['', [I('greek-yogurt', '希腊酸奶', 500, 'g', 'dairy'), I('pistachio', '开心果（去壳）', 100, 'g', 'pantry'), I('honey', '蜂蜜或枫糖浆', 1.5, 'tbsp', 'pantry', '|1–2 tbsp')]],
   ['可选', [I('chocolate', '黑巧克力，融化', 30, 'g', 'pantry', 'a'), I('pistachio', '开心果碎', None, '', 'pantry')]]],
  'steps': ['开心果（泡不泡都行）和希腊酸奶、蜂蜜用强力搅拌机打到顺滑。', '分装进 6–8 个松饼纸杯，放在松饼模里。', '冷冻至少 3 小时到变硬。', '吃之前室温放 5 分钟，淋一点融化的黑巧克力，撒开心果碎。'],
  'nnote': '甜点，不套 650 规则。用 2% 希腊酸奶计算。',
  'calc': {'div': 8, 'items': [['greek_yogurt_2', 500], ['pistachios', 100], ['honey', 32], ['dark_chocolate', 30]]}}})

# 158 Matcha mango chia pudding
save({'id': 'matcha-mango-chia', 'zh': '抹茶芒果奇亚籽布丁', 'en': 'Matcha mango chia pudding', 'cuisine': '甜点', 'type': 'B',
 'creator': '@kt.nutrition.pilates', 'url': IG + '/kt.nutrition.pilates/reel/C8ts4n7tw0l/', 'src': 'C8ts4n7tw0l', 'base': 1, 'time': '10 分钟 + 冷藏 3 小时',
 'blurb': '抹茶用热水化开，拌奇亚籽和抹茶蛋白粉冷藏凝固，铺压碎的芒果，再倒一点酸奶或豆浆。',
 'basenote': '原文写全部约 312 大卡、蛋白 26 g，按 1 人份；牛奶或优格“少许”按 60 ml 算。', 'hero': ['matcha', 'chia', 'mango'],
 'orig': {'groups': [['', [I('matcha', '抹茶粉', 3, 'g', 'pantry'), I('water', '热水', 120, 'ml', 'other', 'x|原文没写量'), I('chia', '奇亚籽', 30, 'g', 'pantry'), I('protein-powder', '抹茶蛋白粉', 20, 'g', 'pantry'),
     I('mango', '芒果', 0.33, '个', 'veg'), I('milk', '牛奶、豆浆或优格', 60, 'ml', 'dairy', 'a|少许')]]],
  'steps': ['抹茶粉用热水化开。', '加入奇亚籽拌匀。', '稍凉后加入蛋白粉搅拌均匀。', '冷藏 3 小时到凝固。', '芒果压碎（用剪刀剪最快），铺在上面，再倒一点优格、牛奶或豆浆。'],
  'nnote': '原文写 312 大卡，和我的估算接近。',
  'calc': {'div': 1, 'items': [['matcha', 3], ['chia', 30], ['protein_powder', 20], ['mango', 110], ['soy_milk', 60]]}}})

# 161 Pistachio milk matcha latte
save({'id': 'pistachio-matcha-latte', 'zh': '自制开心果奶抹茶拿铁', 'en': 'Pistachio milk matcha latte', 'cuisine': '饮品', 'type': 'K',
 'creator': '@nekohama', 'url': IG + '/nekohama/reel/C9FL5lUsvKM/', 'src': 'C9FL5lUsvKM', 'base': 2, 'time': '约 10 分钟',
 'blurb': '开心果加水打 3 分钟过滤成植物奶，倒在冰上，再淋一层打好的抹茶。',
 'basenote': '½ 杯开心果打出约 2 杯奶，按 2 杯饮料算；抹茶每杯 2 g。', 'hero': ['pistachio', 'matcha', 'ice'],
 'orig': {'groups': [['', [I('pistachio', '去壳开心果', 0.5, 'cup', 'pantry'), I('water', '水', 2, 'cup', 'other', 'x'), I('matcha', '抹茶粉（每杯 2 g，用 60 ml 热水打）', 4, 'g', 'pantry', 'a'),
     I('ice', '冰块', None, '', 'other', 'x')]]],
  'steps': ['开心果和水放进强力搅拌机，高速打 3 分钟。', '过滤成开心果奶，冷藏一周内喝完。', '杯里放冰，倒开心果奶。', '抹茶打好倒在上面，放几颗开心果装饰。'],
  'nnote': '饮品，不套 650 规则。过滤掉的渣按带走一半热量算。',
  'calc': {'div': 2, 'items': [['pistachios', 31], ['matcha', 4]]}}})

# 191 Lemon butter branzino
save({'id': 'lemon-butter-branzino', 'zh': '柠檬黄油煎鲈鱼配烤土豆', 'en': 'Lemon butter branzino with country potatoes', 'cuisine': '地中海', 'type': 'M',
 'creator': '@traderjoes5itemsorless', 'url': IG + '/traderjoes5itemsorless/reel/C4JYKUWy2NG/', 'src': 'C4JYKUWy2NG', 'base': 2, 'time': '约 25 分钟',
 'blurb': 'Trader Joe’s 5 样食材：冷冻欧洲鲈鱼用黄油煎，乡村土豆干锅煎到焦脆，配柠檬芝麻菜罗勒沙拉包。',
 'basenote': '原文没写份数：按 2 人份、鱼 2 片、土豆 1 袋的一半整理。', 'hero': ['sea-bass', 'potato', 'lemon'],
 'orig': {'groups': [['', [I('sea-bass', '冷冻欧洲鲈鱼片（branzino）', 2, '片', 'meat', '|约 300 g'), I('butter', '黄油', 2.5, 'tbsp', 'dairy', '|煎鱼 2 tbsp + 拌土豆一点'),
     I('potato', '乡村土豆块（Country Potatoes）', 300, 'g', 'veg', 'a'), I('arugula', '柠檬芝麻菜罗勒沙拉包', 1, '袋', 'veg'), I('lemon', '柠檬', 1, '个', 'veg'),
     I('spices', '盐、胡椒、蒜粉、红椒粉', None, '', 'pantry'), I('parsley', '欧芹（可选）', None, '', 'veg')]]],
  'steps': ['鲈鱼前一晚放冷藏解冻，或装密封袋泡冷水 30 分钟。吸干水，撒盐、胡椒、蒜粉和红椒粉。', '锅里放 2 tbsp 黄油，鱼每面煎 3–4 分钟。',
   '土豆另起一锅，大火不放油煎 7–10 分钟，出锅前拌一点黄油。', '沙拉包拌好，鱼和土豆装盘，挤柠檬汁，放柠檬片，撒欧芹。'],
  'calc': {'div': 2, 'items': [['sea_bass', 300], ['butter', 35], ['potato', 300], ['arugula_kit', 150], ['lemon_juice', 15]]}}})

# 198 Sushi bake
save({'id': 'sushi-bake', 'zh': '三文鱼蟹柳寿司烤盘', 'en': 'Salmon sushi bake', 'cuisine': '美式日料', 'type': 'M',
 'creator': '@victoriatschoppp', 'url': IG + '/victoriatschoppp/reel/C5HilxGPpzG/', 'src': 'C5HilxGPpzG', 'base': 4, 'time': '约 50 分钟',
 'blurb': '寿司饭铺满烤盘撒拌饭料，上面盖三文鱼、蟹柳、奶油奶酪和日式蛋黄酱拌的料，挤蛋黄酱和是拉差烤 20 分钟，用海苔包着吃。',
 'basenote': '原文没写份数和大部分用量：1 lb 三文鱼、1 杯米按 4 人份，其他用量是我按常规补的。', 'hero': ['salmon', 'rice', 'nori'],
 'orig': {'groups': [['三文鱼料', [I('salmon', '三文鱼（Old Bay 调味）', 1, 'lb', 'meat'), I('imitation-crab', '蟹柳，切碎', 4, 'oz', 'meat', 'a'), I('cream-cheese', '奶油奶酪', 2, 'oz', 'dairy', 'a'),
     I('kewpie', '日式蛋黄酱', 3, 'tbsp', 'pantry', 'a'), I('furikake', '拌饭料', 2, 'tbsp', 'pantry', 'a'), I('scallion', '葱花', 2, '根', 'veg')]],
   ['寿司饭', [I('rice', '寿司米', 1, 'cup', 'grain'), I('rice-vinegar', '米醋', 2, 'tbsp', 'pantry', 'a'), I('olive-oil', '橄榄油', 1, 'tsp', 'pantry', 'a'), I('sugar', '糖', 1, 'tsp', 'pantry', 'a'), I('salt', '盐', None, '', 'pantry')]],
   ['顶部和上桌', [I('kewpie', '日式蛋黄酱（挤面）', 1, 'tbsp', 'pantry', 'a'), I('sriracha', '是拉差', 1, 'tbsp', 'pantry', 'a'), I('avocado', '牛油果', 1, '个', 'veg', 'a'),
     I('eel-sauce', '鳗鱼酱', 1, 'tbsp', 'pantry', 'a'), I('nori', '烤海苔片', 1, '包', 'pantry', 'a')]]],
  'steps': ['三文鱼撒 Old Bay，气炸锅 400°F（200°C）烤 12 分钟，拆碎。', '蟹柳、奶油奶酪、日式蛋黄酱、拌饭料和葱花拌匀，加入三文鱼。',
   '寿司米洗净加 1 杯水（高压锅高压 10 分钟、自然泄压 10 分钟，电饭锅也行），拌入米醋、橄榄油、糖和盐。',
   '烤盘铺寿司饭，撒拌饭料，盖上三文鱼料，挤日式蛋黄酱和是拉差。', '350°F（175°C）烤 20 分钟。', '上面铺牛油果、葱花，淋鳗鱼酱，用海苔包着吃。'],
  'calc': {'div': 4, 'items': [['salmon', 454], ['imitation_crab', 113], ['cream_cheese', 57], ['kewpie', 56], ['furikake', 14], ['green_onion', 20], ['rice_dry', 200],
    ['vinegar', 30], ['olive_oil', 4.5], ['sugar', 4], ['sriracha', 15], ['avocado', 140], ['eel_sauce', 18], ['nori', 10]]}},
 'light': {'changes': [['蛋黄酱', '拌料 3 tbsp + 挤面 1 tbsp → 拌料用 2 tbsp 希腊酸奶 + 1 tbsp 蛋黄酱，挤面不变', '奶油奶酪和拌饭料的味道还在'],
     ['寿司饭', '1 cup → ¾ cup，下面铺一层切丝的黄瓜', '黄瓜让每口都更清爽'], ['牛油果', '1 个 → ½ 个', '']],
  'groups': [['三文鱼料', [I('salmon', '三文鱼（Old Bay 调味）', 1, 'lb', 'meat'), I('imitation-crab', '蟹柳，切碎', 4, 'oz', 'meat'), I('cream-cheese', '奶油奶酪', 2, 'oz', 'dairy'),
     I('greek-yogurt', '希腊酸奶', 2, 'tbsp', 'dairy'), I('kewpie', '日式蛋黄酱', 1, 'tbsp', 'pantry'), I('furikake', '拌饭料', 2, 'tbsp', 'pantry'), I('scallion', '葱花', 2, '根', 'veg')]],
   ['寿司饭', [I('rice', '寿司米', 0.75, 'cup', 'grain'), I('cucumber', '黄瓜，切丝', 2, '根', 'veg'), I('rice-vinegar', '米醋', 2, 'tbsp', 'pantry'), I('sugar', '糖', 1, 'tsp', 'pantry'), I('salt', '盐', None, '', 'pantry')]],
   ['顶部和上桌', [I('kewpie', '日式蛋黄酱（挤面）', 1, 'tbsp', 'pantry'), I('sriracha', '是拉差', 1, 'tbsp', 'pantry'), I('avocado', '牛油果', 0.5, '个', 'veg'), I('eel-sauce', '鳗鱼酱', 1, 'tbsp', 'pantry'),
     I('nori', '烤海苔片', 1, '包', 'pantry')]]],
  'steps': ['三文鱼撒 Old Bay，气炸 400°F 12 分钟，拆碎。', '蟹柳、奶油奶酪、希腊酸奶、蛋黄酱、拌饭料和葱花拌匀，加入三文鱼。', '¾ 杯寿司米煮好，拌米醋、糖和盐。',
   '烤盘铺黄瓜丝，再铺寿司饭、撒拌饭料，盖三文鱼料，挤蛋黄酱和是拉差。', '350°F 烤 20 分钟，铺牛油果、淋鳗鱼酱，用海苔包着吃。'],
  'calc': {'div': 4, 'items': [['salmon', 454], ['imitation_crab', 113], ['cream_cheese', 57], ['greek_yogurt_0', 30], ['kewpie', 28], ['furikake', 14], ['green_onion', 20], ['rice_dry', 150],
    ['cucumber', 300], ['vinegar', 30], ['sugar', 4], ['sriracha', 15], ['avocado', 70], ['eel_sauce', 18], ['nori', 10]]}}})
print('batch B written')
