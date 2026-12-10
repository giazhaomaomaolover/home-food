// Ingredient row: [key, zh name, qty|null, unit, aisle, flags]
// aisle: veg 蔬果 | meat 肉蛋海鲜 | dairy 乳制品 | grain 主食 | pantry 调味常备 | other 其他
// flags: 'a' = assumption (原文没写，我补的), 'x' = not bought (comes from another item), note after '|'
const RECIPES = [
{
  id: 'martini-pasta', cover: 'covers/martini-pasta.jpg', hero: ['castelvetrano','blue-cheese','mafaldine'], zh: '脏马天尼意面', en: 'Dirty martini pasta', cuisine: '意大利',
  creator: '@honeyibaked', url: 'https://www.instagram.com/honeyibaked/reel/DeflEmhJpCM/',
  base: 2, time: '约 25 分钟',
  blurb: '橄榄盐水的咸鲜，加蓝纹奶酪的冲味，配奶油酱。',
  versions: {
    orig: {
      n: { kcal: '610–770', P: '18–24', C: '57–90', F: '36', Fib: '4–6' }, status: 'maybe',
      nnote: '原文只写"2 份意面"：按包装标准每人 56 g 干面约 610 kcal，按常见家常量每人 100 g 约 770 kcal。',
      groups: [
        ['主料', [
          ['mafaldine', '意面 mafaldine（干）', 2, '份', 'grain', 'a|假设每份 56–100 g'],
          ['olive-oil', '橄榄油', 1, 'tbsp', 'pantry'],
          ['shallot', '红葱头 shallot，切薄片', 1, '个', 'veg'],
          ['garlic', '蒜，切薄片', 5, '瓣', 'veg'],
        ]],
        ['酱汁', [
          ['blue-cheese', '蓝纹奶酪或 Gorgonzola', 2, 'tbsp', 'dairy'],
          ['parmesan', '帕尔玛干酪（擦碎）', 0.25, 'cup', 'dairy', '|另加上桌用量'],
          ['honey', '蜂蜜', 1, 'tsp', 'pantry'],
          ['cream', '淡奶油 heavy cream', 0.25, 'cup', 'dairy'],
          ['lemon', '柠檬（取皮 ½ tsp、汁 1 tsp）', 1, '个', 'veg'],
          ['castelvetrano', 'Castelvetrano 绿橄榄', 1, 'cup', 'pantry'],
          ['olive-brine', '橄榄盐水（用罐里的）', 3, 'tbsp', 'pantry', 'x'],
          ['black-pepper', '黑胡椒', 1, 'tsp', 'pantry'],
          ['pasta-water', '煮面水', 1, 'cup', 'other', 'x|最多'],
        ]],
        ['上桌', [
          ['chives', '细香葱', null, '', 'veg'],
          ['chili-flakes', '红辣椒碎', null, '', 'pantry'],
          ['parmesan', '帕尔玛干酪（上桌）', 2, 'tbsp', 'dairy', 'a|每人 1 份按 2 tbsp 算'],
        ]],
      ],
      steps: [
        '煮意面，捞出前留 1 cup 煮面水。',
        '中小火，用橄榄油把红葱头和蒜片炒软。',
        '加 ¼ cup 面水，拌入蓝纹奶酪至融化。再加 ¼ cup 面水、淡奶油、蜂蜜和帕尔玛，搅到顺滑。',
        '下意面，加柠檬汁、柠檬皮、黑胡椒、橄榄和橄榄盐水，翻拌到酱汁发亮、裹住面。太稠就加面水。',
        '分碗，撒细香葱、辣椒碎和帕尔玛。',
      ],
    },
    light: {
      n: { kcal: '640', P: '44', C: '70', F: '21', Fib: '8' }, status: 'ok',
      changes: [
        ['意面', '2 份 → 每人 65 g 干面', '酱汁不变，只是面少一些'],
        ['加蛋白质', '+ 生虾仁，每人 100 g', '虾和橄榄盐水的咸鲜很搭'],
        ['加蔬菜', '+ 西兰花苗 broccolini，每人 150 g', '和意面一起煮最后 2 分钟'],
        ['奶油', '¼ cup → 1½ tbsp，另加无脂希腊酸奶 ¼ cup', '蓝纹奶酪一点不减，奶香和冲味还在'],
        ['橄榄', '1 cup → ⅔ cup', '盐水 3 tbsp 不减'],
        ['油、蜂蜜、上桌帕尔玛', '各减一半左右', ''],
      ],
      groups: [
        ['主料', [
          ['pasta-dry', '意面 mafaldine（干）', 130, 'g', 'grain'],
          ['shrimp', '生虾仁', 200, 'g', 'meat'],
          ['broccolini', '西兰花苗 broccolini', 300, 'g', 'veg'],
          ['olive-oil', '橄榄油', 0.5, 'tbsp', 'pantry'],
          ['shallot', '红葱头 shallot，切薄片', 1, '个', 'veg'],
          ['garlic', '蒜，切薄片', 5, '瓣', 'veg'],
        ]],
        ['酱汁', [
          ['blue-cheese', '蓝纹奶酪或 Gorgonzola', 2, 'tbsp', 'dairy'],
          ['parmesan', '帕尔玛干酪（擦碎）', 3, 'tbsp', 'dairy'],
          ['honey', '蜂蜜', 0.5, 'tsp', 'pantry'],
          ['cream', '淡奶油 heavy cream', 1.5, 'tbsp', 'dairy'],
          ['greek-yogurt', '无脂希腊酸奶', 0.25, 'cup', 'dairy'],
          ['lemon', '柠檬（取皮 ½ tsp、汁 1 tsp）', 1, '个', 'veg'],
          ['castelvetrano', 'Castelvetrano 绿橄榄', 0.67, 'cup', 'pantry'],
          ['olive-brine', '橄榄盐水（用罐里的）', 3, 'tbsp', 'pantry', 'x'],
          ['black-pepper', '黑胡椒', 1, 'tsp', 'pantry'],
          ['pasta-water', '煮面水', 1, 'cup', 'other', 'x|最多'],
        ]],
        ['上桌', [
          ['chives', '细香葱', null, '', 'veg'],
          ['chili-flakes', '红辣椒碎', null, '', 'pantry'],
          ['parmesan', '帕尔玛干酪（上桌）', 1, 'tbsp', 'dairy', '|每人约 ½ tbsp'],
        ]],
      ],
      steps: [
        '煮意面，最后 2 分钟放入西兰花苗一起煮。捞出前留 1 cup 煮面水。',
        '另起锅，用一半橄榄油把虾仁两面各煎 1 分钟到变色，盛出。',
        '同一锅加剩下的油，中小火把红葱头和蒜片炒软。',
        '加 ¼ cup 面水，拌入蓝纹奶酪至融化。再加 ¼ cup 面水、淡奶油、蜂蜜和帕尔玛，搅到顺滑。',
        '关火，先拌入希腊酸奶（关火再加，避免遇热分离）。下意面、西兰花苗和虾仁，加柠檬汁、柠檬皮、黑胡椒、橄榄和盐水翻拌，太稠就加面水。',
        '分碗，撒细香葱、辣椒碎和少量帕尔玛。',
      ],
    },
  },
},
{
  id: 'lemongrass-chicken', cover: 'covers/lemongrass-chicken.jpg', hero: ['lemongrass','thigh-skin','rice'], zh: '越南香茅鸡饭', en: 'Vietnamese lemongrass chicken', cuisine: '越南',
  creator: '@mishshellyy', url: 'https://www.instagram.com/mishshellyy/reel/DFnWv5YRQM2/',
  base: 4, time: '腌一夜 + 约 50 分钟',
  blurb: '香茅、鱼露腌一夜，烤到边缘焦脆，配饭、煎蛋、黄瓜和蘸汁。',
  basenote: '原文没写几人份：2 lb 鸡腿按 4 人份算。',
  versions: {
    orig: {
      n: { kcal: '960', P: '49', C: '72', F: '52', Fib: '2' }, status: 'over',
      nnote: '按整盘算：鸡肉约 620 + 一碗饭约 205 + 煎蛋约 110 + 黄瓜和蘸汁约 40。带皮鸡腿烤时会出一部分油，实际可能略低。',
      groups: [
        ['鸡肉与腌料', [
          ['thigh-skin', '鸡腿肉（去骨带皮）', 2, 'lb', 'meat', 'a|原文 skin-on，假设已去骨'],
          ['shallot', '红葱头，切碎', 2, '个', 'veg'],
          ['lemongrass', '香茅，切碎', 3, 'tbsp', 'veg'],
          ['garlic', '蒜，切碎', 3, '瓣', 'veg'],
          ['oyster-sauce', '蚝油', 2, 'tbsp', 'pantry'],
          ['dark-soy', '老抽', 1, 'tbsp', 'pantry'],
          ['light-soy', '生抽', 2, 'tbsp', 'pantry'],
          ['fish-sauce', '鱼露 nước mắm', 1, 'tbsp', 'pantry'],
          ['brown-sugar', '红糖', 1, 'tbsp', 'pantry'],
          ['oil', '食用油', 1, 'tbsp', 'pantry'],
          ['water', '水', 2, 'tbsp', 'other', 'x'],
          ['honey', '蜂蜜', 1, 'tbsp', 'pantry'],
        ]],
        ['刷酱（简化版）', [
          ['light-soy', '酱油', 2, 'tbsp', 'pantry'],
          ['honey', '蜂蜜', 1, 'tbsp', 'pantry'],
          ['sugar', '白糖', 1, 'tsp', 'pantry'],
        ]],
        ['配餐（原文有提到，分量是假设）', [
          ['rice', '白米（生）', 240, 'g', 'grain', 'a|每人 60 g ≈ 熟饭 1 碗'],
          ['egg', '鸡蛋（煎）', 4, '个', 'meat', 'a'],
          ['cucumber', '黄瓜', 2, '根', 'veg', 'a'],
          ['nuoc-cham', '越南蘸汁 nước chấm', 0.5, 'cup', 'pantry', 'a|原文没给配方'],
        ]],
      ],
      steps: [
        '鸡腿修掉多余的脂肪，需要的话去骨，放进大碗。',
        '把红葱头、蒜、香茅、蚝油、老抽、生抽、鱼露、红糖、油、水和蜂蜜混成腌料。先尝一下，按口味调整。',
        '鸡肉和腌料抓匀，冷藏腌一夜。',
        '烤箱预热到 190–220°C（375–425°F，看你的烤箱）。鸡腿放在铺了锡纸的烤盘上方的烤架上，烤 30–40 分钟到熟，期间刷几次刷酱。',
        '最后 5 分钟换成上火 broil，烤出金黄焦边。盯着点，别烤糊。',
        '配米饭、煎蛋、黄瓜片和 nước chấm 蘸汁。',
      ],
    },
    light: {
      n: { kcal: '580', P: '47', C: '63', F: '15', Fib: '3' }, status: 'ok',
      changes: [
        ['鸡肉', '去骨带皮 2 lb → 去皮去骨 1½ lb（每人约 170 g）', '香茅鱼露腌料一点不改，风味主要在这里'],
        ['腌料里的油', '1 tbsp → 1 tsp', ''],
        ['刷酱', '蜂蜜 1 tbsp → ½ tbsp，不加白糖', '最后 broil 照样能上色'],
        ['米饭', '每人 1 碗 → ¾ 碗', ''],
        ['配菜', '黄瓜加量，+ 越南腌萝卜胡萝卜 đồ chua', '酸脆解腻，也是越南吃法'],
        ['煎蛋', '不粘锅少油煎，或换溏心蛋', ''],
      ],
      groups: [
        ['鸡肉与腌料', [
          ['thigh-skinless', '鸡腿肉（去皮去骨）', 1.5, 'lb', 'meat'],
          ['shallot', '红葱头，切碎', 2, '个', 'veg'],
          ['lemongrass', '香茅，切碎', 3, 'tbsp', 'veg'],
          ['garlic', '蒜，切碎', 3, '瓣', 'veg'],
          ['oyster-sauce', '蚝油', 2, 'tbsp', 'pantry'],
          ['dark-soy', '老抽', 1, 'tbsp', 'pantry'],
          ['light-soy', '生抽', 2, 'tbsp', 'pantry'],
          ['fish-sauce', '鱼露 nước mắm', 1, 'tbsp', 'pantry'],
          ['brown-sugar', '红糖', 1, 'tbsp', 'pantry'],
          ['oil', '食用油', 1, 'tsp', 'pantry'],
          ['water', '水', 2, 'tbsp', 'other', 'x'],
          ['honey', '蜂蜜', 1, 'tbsp', 'pantry'],
        ]],
        ['刷酱', [
          ['light-soy', '酱油', 2, 'tbsp', 'pantry'],
          ['honey', '蜂蜜', 0.5, 'tbsp', 'pantry'],
        ]],
        ['配餐', [
          ['rice', '白米（生）', 180, 'g', 'grain', '|每人 45 g ≈ 熟饭 ¾ 碗'],
          ['egg', '鸡蛋', 4, '个', 'meat'],
          ['cucumber', '黄瓜', 3, '根', 'veg'],
          ['do-chua', '越南腌萝卜胡萝卜 đồ chua', 1, 'cup', 'veg', 'a|可买现成或自己腌'],
          ['nuoc-cham', '越南蘸汁 nước chấm', 0.5, 'cup', 'pantry', 'a'],
        ]],
      ],
      steps: [
        '鸡腿去皮去骨，修掉多余脂肪，放进大碗。',
        '把红葱头、蒜、香茅、蚝油、老抽、生抽、鱼露、红糖、1 tsp 油、水和蜂蜜混成腌料，尝一下再调整。',
        '鸡肉和腌料抓匀，冷藏腌一夜。',
        '烤箱预热到 190–220°C（375–425°F）。鸡腿放在烤架上，烤 25–35 分钟到熟（去皮的熟得快一点），期间刷几次刷酱。',
        '最后 2–3 分钟换上火 broil 上色。去皮鸡腿容易干，比原版早一点出炉。',
        '配 ¾ 碗饭、少油煎蛋、多一些黄瓜和腌萝卜，蘸 nước chấm。',
      ],
    },
  },
},
{
  id: 'gochujang-udon', cover: 'covers/gochujang-udon.jpg', hero: ['gochujang','cocktail-sausage','udon'], zh: '韩式奶油辣酱香肠乌冬', en: 'Creamy gochujang sausage udon', cuisine: '韩国',
  creator: '@carmenlyyy', url: 'https://www.instagram.com/carmenlyyy/reel/C_iW3poP_Zg/',
  base: 1, time: '约 15 分钟',
  blurb: '辣酱加牛奶和奶油做的"rosé"酱，裹着乌冬和迷你香肠。',
  versions: {
    orig: {
      n: { kcal: '1,070', P: '30', C: '77', F: '71', Fib: '4' }, status: 'over',
      nnote: '热量主要来自 ⅓ cup 淡奶油（约 270）和 10–12 根迷你香肠（约 310）。',
      groups: [
        ['主料', [
          ['cocktail-sausage', '迷你香肠 cocktail sausage', 11, '根', 'meat', '|原文 10–12 根'],
          ['onion', '洋葱，切丝', 0.5, '个', 'veg'],
          ['udon', '乌冬（真空包装）', 1, '包', 'grain', 'a|按 200 g 一包算'],
          ['oil', '食用油', 1, 'tsp', 'pantry', 'a'],
        ]],
        ['酱汁', [
          ['gochujang', '韩式辣酱 gochujang', 1, 'tbsp', 'pantry'],
          ['gochugaru', '韩式辣椒粉 gochugaru', 1, 'tsp', 'pantry'],
          ['light-soy', '酱油', 1, 'tbsp', 'pantry'],
          ['black-pepper', '黑胡椒', 1, 'tsp', 'pantry'],
          ['whole-milk', '全脂牛奶', 1, 'cup', 'dairy', '|也可换燕麦奶、豆奶'],
          ['cream', '淡奶油 heavy cream', 0.33, 'cup', 'dairy', '|也可换成更多牛奶'],
        ]],
        ['上桌', [
          ['scallion', '葱，切葱花', null, '', 'veg'],
        ]],
      ],
      steps: [
        '锅里放油，中火炒洋葱丝 2 分钟到出香味，加迷你香肠再炒 1 分钟。',
        '加辣酱、辣椒粉、酱油和黑胡椒，翻炒均匀。',
        '倒入牛奶和淡奶油，边搅边煮到微滚，约 2 分钟。滚了就下煮好的乌冬，翻拌到裹满酱汁。',
        '撒葱花。',
      ],
    },
    light: {
      n: { kcal: '630', P: '49', C: '64', F: '21', Fib: '6' }, status: 'ok',
      changes: [
        ['香肠', '11 根 → 3 根，+ 生虾仁 130 g', '留几根香肠保住烟熏咸香，虾补蛋白质'],
        ['淡奶油', '⅓ cup → 2 tsp', '靠辣酱和牛奶撑起 rosé 酱'],
        ['牛奶', '全脂 → 2% 低脂', '小火微滚，避免分离'],
        ['乌冬', '1 包 → 约 ⅔ 包（130 g）', ''],
        ['加蔬菜', '+ 蘑菇 100 g、小白菜 100 g', '蘑菇和洋葱一起炒，增加鲜味'],
      ],
      groups: [
        ['主料', [
          ['cocktail-sausage', '迷你香肠 cocktail sausage', 3, '根', 'meat'],
          ['shrimp', '生虾仁', 130, 'g', 'meat'],
          ['onion', '洋葱，切丝', 0.5, '个', 'veg'],
          ['mushroom', '蘑菇，切片', 100, 'g', 'veg'],
          ['bok-choy', '小白菜 bok choy', 100, 'g', 'veg'],
          ['udon', '乌冬（真空包装）', 130, 'g', 'grain', '|每人约 ⅔ 包'],
          ['oil', '食用油', 0.5, 'tsp', 'pantry'],
        ]],
        ['酱汁', [
          ['gochujang', '韩式辣酱 gochujang', 1, 'tbsp', 'pantry'],
          ['gochugaru', '韩式辣椒粉 gochugaru', 1, 'tsp', 'pantry'],
          ['light-soy', '酱油', 1, 'tbsp', 'pantry'],
          ['black-pepper', '黑胡椒', 1, 'tsp', 'pantry'],
          ['milk-2', '2% 低脂牛奶', 1, 'cup', 'dairy'],
          ['cream', '淡奶油 heavy cream', 2, 'tsp', 'dairy'],
        ]],
        ['上桌', [
          ['scallion', '葱，切葱花', null, '', 'veg'],
        ]],
      ],
      steps: [
        '锅里放少许油，中火炒洋葱丝和蘑菇 3 分钟。加香肠和虾仁，炒 2 分钟到虾变色。',
        '加辣酱、辣椒粉、酱油和黑胡椒，翻炒均匀。',
        '倒入低脂牛奶和淡奶油，小火边搅边煮到微滚（低脂奶大火容易分离）。放小白菜煮 1 分钟，再下乌冬翻拌。',
        '撒葱花。',
      ],
    },
  },
},
{
  id: 'steamed-fish', cover: 'covers/steamed-fish.jpg', hero: ['white-fish','ginger','scallion'], zh: '港式清蒸鱼', en: 'Cantonese steamed fish', cuisine: '粤菜',
  creator: '@derekkchen', url: 'https://www.instagram.com/derekkchen/reel/DD7lUPyS6cS/',
  base: 2, time: '约 20 分钟',
  blurb: '鱼蒸好后铺上姜葱丝，淋豉油，最后浇热油激香。',
  versions: {
    orig: {
      n: { kcal: '650–830', P: '33–43', C: '55', F: '27–51', Fib: '2' }, status: 'maybe',
      nnote: '含一碗饭。用普通鲈鱼约 650；用作者最喜欢的智利鲈鱼（油脂多）约 830。3 tbsp 热油按全部吃进去算。',
      groups: [
        ['鱼', [
          ['white-fish', '白肉鱼柳（作者首选智利鲈鱼）', 2, '块', 'meat', '|每块 7 oz'],
          ['salt', '盐', null, '', 'pantry'],
          ['shaoxing', '绍兴酒', null, '', 'pantry', '|少许'],
        ]],
        ['姜葱', [
          ['ginger', '姜', 1, '大块', 'veg'],
          ['scallion', '葱', 5, '根', 'veg'],
        ]],
        ['豉油汁', [
          ['light-soy', '生抽', 2, 'tbsp', 'pantry'],
          ['sugar', '白糖', 1.5, 'tsp', 'pantry'],
          ['sesame-oil', '香油', 1, 'tsp', 'pantry'],
          ['water', '温水', 3, 'tbsp', 'other', 'x'],
          ['oil', '食用油（浇热油）', 3, 'tbsp', 'pantry'],
        ]],
        ['配餐', [
          ['rice', '白米（生）', 120, 'g', 'grain', 'a|原文说配饭；每人 60 g ≈ 熟饭 1 碗'],
        ]],
      ],
      steps: [
        '鱼抹少许盐，淋一点绍兴酒。',
        '姜去皮，尽量切成细丝；另切几片垫盘底。',
        '葱切 3 寸长段，留 4–5 段垫盘底，其余顺长切细丝。',
        '盘底铺姜片和葱段，放上鱼。',
        '中火蒸 10–12 分钟。蒸的同时把生抽、糖、香油和温水调成豉油汁。',
        '取出鱼，倒掉盘里的汤汁，铺上姜丝和葱丝。',
        '淋上豉油汁。把油烧到快冒烟。',
        '热油浇在姜葱丝上激出香味，配饭吃。',
      ],
    },
    light: {
      n: { kcal: '530', P: '44', C: '49', F: '16', Fib: '6' }, status: 'ok',
      changes: [
        ['鱼', '智利鲈鱼 → 普通鲈鱼或鳕鱼', '清蒸鱼的味道主要来自姜葱、豉油和热油'],
        ['浇热油', '3 tbsp → 1 tbsp', '1 tbsp 烧热也足够激香姜葱'],
        ['米饭', '每人 1 碗 → ¾ 碗', ''],
        ['加蔬菜', '+ 芥兰 gai lan，每人 150 g', '一起蒸 4–5 分钟，淋一点豉油汁'],
        ['糖', '1½ tsp → 1 tsp', ''],
      ],
      groups: [
        ['鱼', [
          ['white-fish', '白肉鱼柳（鲈鱼或鳕鱼）', 2, '块', 'meat', '|每块 7 oz'],
          ['salt', '盐', null, '', 'pantry'],
          ['shaoxing', '绍兴酒', null, '', 'pantry', '|少许'],
        ]],
        ['姜葱', [
          ['ginger', '姜', 1, '大块', 'veg'],
          ['scallion', '葱', 5, '根', 'veg'],
        ]],
        ['豉油汁', [
          ['light-soy', '生抽', 2, 'tbsp', 'pantry'],
          ['sugar', '白糖', 1, 'tsp', 'pantry'],
          ['sesame-oil', '香油', 1, 'tsp', 'pantry'],
          ['water', '温水', 3, 'tbsp', 'other', 'x'],
          ['oil', '食用油（浇热油）', 1, 'tbsp', 'pantry'],
        ]],
        ['配餐', [
          ['rice', '白米（生）', 90, 'g', 'grain', '|每人 45 g ≈ 熟饭 ¾ 碗'],
          ['gai-lan', '芥兰 gai lan', 300, 'g', 'veg'],
        ]],
      ],
      steps: [
        '鱼抹少许盐，淋一点绍兴酒。',
        '姜切细丝，另切几片垫盘底；葱切段，一部分垫底，其余切细丝。',
        '盘底铺姜片和葱段，放上鱼。',
        '中火蒸 10–12 分钟。芥兰另放一盘，最后 4–5 分钟一起蒸。同时调好豉油汁。',
        '取出鱼，倒掉盘里的汤汁，铺上姜丝和葱丝，淋豉油汁，芥兰也淋一点。',
        '1 tbsp 油烧到快冒烟，浇在姜葱丝上。配 ¾ 碗饭。',
      ],
    },
  },
},
{
  id: 'chimichurri-wrap', cover: 'covers/chimichurri-wrap.jpg', hero: ['chicken-breast','avocado','tortilla'], zh: '青酱鸡肉卷饼', en: 'Chimichurri chicken wrap', cuisine: '南美风味',
  creator: '@tomjustcooks', url: 'https://www.instagram.com/tomjustcooks/reel/DFGM66TM6Y1/',
  base: 1, time: '约 25 分钟',
  blurb: '空气炸锅烤鸡胸，配新鲜香草青酱 chimichurri、牛油果和沙拉叶。',
  versions: {
    orig: {
      n: { kcal: '610', P: '41', C: '32', F: '35', Fib: '9' }, status: 'ok',
      nnote: '作者自己标的是约 580 kcal（蛋白质 42 g），和我的估算接近。两个数字都保留，差别主要在鸡胸和橄榄油的取值。',
      groups: [
        ['鸡肉', [
          ['chicken-breast', '鸡胸肉（中等）', 150, 'g', 'meat'],
          ['olive-oil', '橄榄油', 1, 'tsp', 'pantry'],
          ['smoked-paprika', '烟熏红椒粉', 0.25, 'tsp', 'pantry'],
          ['cumin', '孜然粉', 0.25, 'tsp', 'pantry'],
          ['onion-granules', '洋葱粉', 0.25, 'tsp', 'pantry'],
          ['mixed-herbs', '混合香草', 0.25, 'tsp', 'pantry'],
          ['salt', '盐和黑胡椒', null, '', 'pantry'],
        ]],
        ['Chimichurri 青酱', [
          ['parsley', '欧芹，切碎', 10, 'g', 'veg', '|约一小把'],
          ['coriander', '香菜，切碎', 10, 'g', 'veg', '|约一小把'],
          ['garlic', '蒜，擦泥', 2, '瓣', 'veg'],
          ['red-chili', '小红辣椒，切碎', 1, '个', 'veg'],
          ['olive-oil', '橄榄油', 1, 'tbsp', 'pantry'],
          ['red-wine-vinegar', '红酒醋', 1, 'tbsp', 'pantry'],
        ]],
        ['卷饼', [
          ['tortilla', '全麦卷饼皮', 1, '张', 'grain'],
          ['garlic-dip', '蒜香蘸酱', 1, 'tsp', 'pantry'],
          ['avocado', '牛油果', 0.25, '个', 'veg', '|约 50 g'],
          ['red-onion', '紫洋葱，切细丝', 0.25, '个', 'veg', '|小个'],
          ['salad-greens', '混合沙拉叶', 0.5, 'cup', 'veg'],
        ]],
      ],
      steps: [
        '鸡胸片开成蝴蝶片，抹橄榄油，撒红椒粉、孜然、洋葱粉、香草、盐和胡椒。',
        '空气炸锅 200°C（390°F）约 12 分钟，中心温度到 74°C（165°F）。静置几分钟再切片。',
        '欧芹、香菜、蒜泥、辣椒、橄榄油和红酒醋拌匀，加盐和胡椒，就是 chimichurri。',
        '卷饼皮抹蒜香蘸酱，加一勺青酱，铺沙拉叶、牛油果和紫洋葱，放鸡肉片，再淋一点青酱。',
        '两边往里折，卷紧，可以对半切，马上吃。',
      ],
    },
  },
},
];

const AISLES = { veg: '蔬果', meat: '肉蛋海鲜', dairy: '乳制品', grain: '主食', pantry: '调味与常备', other: '其他' };
const DAYS = ['周一', '周二', '周三', '周四', '周五', '周六', '周日'];

// ---- quantity helpers ----
const VOL = ['cup', 'tbsp', 'tsp', 'lb', 'oz'];
const COUNT = ['个', '瓣', '根', '块', '大块', '包', '份', '张'];
const GLYPH = { 0.25: '¼', 0.5: '½', 0.75: '¾', 0.33: '⅓', 0.67: '⅔' };
function fracStr(x, denoms) {
  let best = null;
  for (const d of denoms) {
    const r = Math.round(x * d) / d;
    const err = Math.abs(r - x);
    if (!best || err < best.err - 1e-9) best = { r, err };
  }
  const r = best.r, whole = Math.floor(r + 1e-9), frac = +(r - whole).toFixed(2);
  if (frac === 0) return String(whole || (x > 0 ? GLYPH[0.25] : 0));
  const g = GLYPH[frac] || frac.toString();
  return whole ? whole + g : g;
}
function fmtQty(q, u) {
  if (q == null) return '适量';
  if (u === 'tsp' && q >= 3) { q = q / 3; u = 'tbsp'; }
  if (u === 'tbsp' && q >= 4) { q = q / 16; u = 'cup'; }
  if (COUNT.includes(u) && q >= 3) return Math.round(q) + ' ' + u;
  if (VOL.includes(u)) return fracStr(q, [4, 3]) + ' ' + u;
  if (COUNT.includes(u)) return fracStr(q, [2]) + ' ' + u;
  if (u === 'g' || u === 'ml') return (q >= 20 ? Math.round(q / 5) * 5 : Math.round(q)) + ' ' + u;
  return (Math.round(q * 10) / 10) + (u ? ' ' + u : '');
}
function parseFlags(f) {
  const [flags, note] = (f || '').split('|');
  return { assume: (flags || '').includes('a'), skip: (flags || '').includes('x'), note: note || '' };
}
function scaled(recipe, verKey, servings) {
  const v = recipe.versions[verKey] || recipe.versions.orig;
  const k = servings / recipe.base;
  return v.groups.map(([g, rows]) => [g, rows.map(([key, name, q, u, aisle, f]) => ({
    key, name, q: q == null ? null : q * k, u, aisle, ...parseFlags(f),
  }))]);
}
// Merge plan entries into a shopping list: same key + same unit adds up; different units stay side by side.
function shoppingList(plan) {
  const map = new Map();
  for (const e of plan) {
    const r = RECIPES.find(x => x.id === e.id);
    for (const [, rows] of scaled(r, e.ver, e.servings)) {
      for (const it of rows) {
        if (it.skip) continue;
        const k = it.key;
        if (!map.has(k)) map.set(k, { key: k, name: it.name.split('，')[0].replace(/（[^）]*）$/, ''), aisle: it.aisle, parts: new Map(), uses: new Set() });
        const m = map.get(k);
        // tsp / tbsp / cup are one volume: add them up in tsp (no volume-to-weight conversion)
        const TSP = { tsp: 1, tbsp: 3, cup: 48 };
        const pk = TSP[it.u] ? 'vol' : (it.u || '_');
        const qq = it.q == null ? null : (TSP[it.u] ? it.q * TSP[it.u] : it.q);
        const prev = m.parts.get(pk);
        if (qq == null) { if (!prev) m.parts.set(pk, null); }
        else m.parts.set(pk, (prev || 0) + qq);
        m.uses.add(r.zh);
      }
    }
  }
  const out = {};
  for (const m of map.values()) {
    const qty = [...m.parts.entries()].map(([u, q]) => {
      if (u !== 'vol') return fmtQty(q, u === '_' ? '' : u);
      if (q == null) return '适量';
      if (q >= 12) return fmtQty(q / 48, 'cup');
      if (q >= 3) return fmtQty(q / 3, 'tbsp');
      return fmtQty(q, 'tsp');
    }).join(' + ');
    (out[m.aisle] = out[m.aisle] || []).push({ key: m.key, name: m.name, qty, uses: [...m.uses] });
  }
  return out;
}
if (typeof module !== 'undefined') module.exports = { RECIPES, fmtQty, scaled, shoppingList };
