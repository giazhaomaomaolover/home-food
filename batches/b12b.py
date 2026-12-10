import sys; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib2 import *
from b12 import K, bn, GARLIC, GINGER, SOJ, RPM, DAD

GRILL_NOTE = ('腌汁只算吸进去的部分（约三成）。', 'Only the marinade that clings (about a third) is counted.')

# ---------- Spicy BBQ squid ----------
K('sm-spicy-bbq-squid', '辣烤鱿鱼', 'Spicy BBQ squid', '매운 오징어 구이', 7, ('15–25 分钟 + 腌 2 小时到过夜', '15–25 min + 2 hr to overnight'),
  ('整只鱿鱼泡在糖、粗辣椒粉、辣酱、麻油、糖浆、蒜姜做的辣腌酱里，大火烤到刚变白，撒葱和芝麻。', 'Whole squid soaked in a marinade of sugar, coarse gochugaru, gochujang, sesame oil, syrup, garlic and ginger, grilled hot just until opaque, with green onions and sesame.'),
  bn('271–272', '原书 6–8 人份，按 7 人算。', 'The book serves 6–8; counted as 7.', GRILL_NOTE), ['squid', 'chili', 'sesame'],
  V([G('', [I('sugar', '白糖', 1, 'cup'), I('gochugaru', '粗韩式辣椒粉', 14, 'tbsp'), I('gochujang', '韩式辣酱', 0.75, 'cup'), I('sesame-oil', '麻油', 0.75, 'cup'), I('corn-syrup', '玉米糖浆', 0.5, 'cup'),
          GARLIC(0.25, 'cup'), I('soy-sauce', '酱油', 2, 'tbsp'), GINGER(4), I('black-pepper', '黑胡椒', 4, 'tsp'), I('squid', ('整只鱿鱼，洗净（约 5–6 lb）', 'Whole squid, cleaned (about 5–6 lb)'), 6, '只', 'meat'),
          I('green-onion', '葱花', 3, '根', 'veg'), I('sesame-seeds', '熟芝麻', 0.5, 'tsp')])],
    [('糖、辣椒粉、辣酱、麻油、糖浆、酱油、蒜、姜和黑胡椒拌成腌酱，鱿鱼裹匀，冷藏至少 2 小时或过夜。', 'Stir the sugar, gochugaru, gochujang, sesame oil, syrup, soy, garlic, ginger and pepper together; coat the squid and refrigerate at least 2 hours or overnight.'),
     ('烤架大火预热，鱿鱼烤 3–5 分钟翻一两次，刚变白就好；装盘撒葱花和芝麻。', 'Heat the grill on high and cook the squid 3–5 minutes, turning once or twice, just until opaque; top with green onions and sesame seeds.')],
    {'div': 7, 'items': [['squid', 2500], ['sugar', 70], ['gochugaru', 30], ['gochujang', 70], ['sesame_oil', 50], ['corn_syrup', 50], ['garlic', 20], ['light_soy', 10], ['green_onion', 30]]}))

# ---------- Spicy stir-fried squid ----------
K('sm-spicy-squid-stir-fry', '辣炒鱿鱼', 'Spicy stir-fried squid with vegetables', '오징어볶음', 5, ('20–30 分钟', '20–30 min'),
  ('鱿鱼打花刀切块，先爆蒜再下辣腌酱和糖，加胡萝卜、洋葱、西葫芦大火炒，收尾放麻油和葱段。', 'Scored squid stir-fried after the garlic with the spicy marinade and sugar, then carrot, onion and zucchini over high heat, finished with sesame oil and green onions.'),
  bn('273–274', '原书 4–6 人份，按 5 人算。', 'The book serves 4–6; counted as 5.'), ['squid', 'carrot', 'onion'],
  V([G('', [I('squid', ('整只鱿鱼，洗净', 'Whole squid, cleaned'), 2.5, 'lb', 'meat'), I('carrot', '中等胡萝卜', 1, '根', 'veg'), I('zucchini', '中等西葫芦', 1, '个', 'veg'), I('oil', '植物油', 2, 'tbsp'),
          GARLIC(2), RPM(0.67), I('sugar', '白糖', 2, 'tbsp'), I('gochugaru', '粗韩式辣椒粉', 1, 'tbsp'), I('black-pepper', '黑胡椒', 0.25, 'tsp'), I('onion', ('大黄洋葱，切 1 寸片', 'Large yellow onion, 1-inch slices'), 1, '个', 'veg'),
          I('jalapeno', ('墨西哥辣椒（可选）', 'Jalapeño (optional)'), 0.5, '个', 'veg'), I('sesame-oil', '麻油', 1, 'tbsp'), I('green-onion', ('葱，切 2 寸段', 'Green onions, 2-inch lengths'), 4, '根', 'veg'),
          I('sesame-seeds', '熟芝麻', 1, 'tbsp'), I('water', '水', 2, 'tbsp', 'other', 'x')])],
    [('鱿鱼表面浅浅划几刀，和胡萝卜、西葫芦都切成约 1×2 寸的块。', 'Score the squid lightly and cut it, the carrot and the zucchini into roughly 1-by-2-inch pieces.'),
     ('大火热油后转中火，炒蒜 30 秒到 1 分钟出香；下鱿鱼拌辣腌酱和糖，再加辣椒粉和胡椒。', 'Heat the oil on high, drop to medium and fry the garlic 30 seconds to a minute; add the squid with the marinade and sugar, then the gochugaru and pepper.'),
     ('转大火，先炒胡萝卜 2–3 分钟，再加洋葱、西葫芦、辣椒和水；鱿鱼熟透就拌入麻油和葱段，撒芝麻出锅。', 'Turn the heat to high, cook the carrot 2–3 minutes, then add the onion, zucchini, jalapeño and water; as soon as the squid is cooked stir in the sesame oil and green onions, sprinkle sesame seeds and serve.')],
    {'div': 5, 'items': [['squid', 1134], ['carrot', 70], ['zucchini', 200], ['oil', 27], ['garlic', 18], ['red_pepper_marinade', 180], ['sugar', 25], ['gochugaru', 7], ['onion', 220], ['sesame_oil', 13], ['green_onion', 60], ['sesame_seeds', 9]]}))

# ---------- Braised fish with radish ----------
K('sm-braised-fish-radish', '辣炖银鳕鱼萝卜', 'Braised fish with radish and vegetables', '생선조림', 7, ('40–50 分钟', '40–50 min'),
  ('萝卜片垫底，铺上银鳕鱼块、辣椒、青椒仔和洋葱，淋辣腌酱和调味酱油，不盖盖边浇汁边煮到汤汁收一半。', 'Radish slices underneath, black cod, chilies, shishitos and onions on top, braised uncovered in spicy marinade and seasoned soy while basting until the sauce reduces by half.'),
  bn('275–276', '原书 6–8 人份，按 7 人算。酱汁按吃进一半算。', 'The book serves 6–8; counted as 7. Half the braising sauce counted as eaten.'), ['fish', 'radish', 'chili'],
  V([G(('鱼和菜', 'Fish and vegetables'), [I('daikon', ('韩国白萝卜，去皮', 'Korean radish, peeled'), 1, 'lb', 'veg'), I('black-cod', ('银鳕鱼，处理干净（有鱼头可留）', 'Black cod, cleaned (keep the head if you have it)'), 3, 'lb', 'meat'),
       I('jalapeno', ('墨西哥辣椒，切片', 'Jalapeño, sliced'), 1, '个', 'veg'), I('shishito', '青椒仔（shishito）', 2, 'cup', 'veg'), I('onion', ('中等黄洋葱，切 1 cm 片', 'Medium yellow onion, ½-inch slices'), 1, '个', 'veg'),
       I('green-onion', ('葱，切 2 寸段', 'Green onions, 2-inch lengths'), 1, '把', 'veg')]),
     G(('炖汁', 'Braising liquid'), [RPM(1.75), SOJ(1.75), GARLIC(2.5), I('sesame-oil', '麻油', 4.5, 'tsp'), I('black-pepper', '黑胡椒', 0.5, 'tsp'), GINGER(0.5), I('water', '水', 0.5, 'cup', 'other', 'x'),
       I('sesame-seeds', ('熟芝麻（装饰）', 'Toasted sesame seeds (garnish)'), 1.5, 'tsp')])],
    [('萝卜切约 1 cm 厚、2 寸宽的片，单层铺锅底；上面放 2 寸鱼块，再放辣椒和青椒仔（太长的切半），最后铺洋葱和葱段。', 'Lay the radish in a single layer in slices about ½ inch thick and 2 inches wide; add 2-inch pieces of fish, then the jalapeño and shishitos (halve any long ones), then the onions.'),
     ('辣腌酱、调味酱油、蒜、麻油、胡椒、姜和水拌匀，均匀淋上去。', 'Stir the marinade, seasoned soy, garlic, sesame oil, pepper, ginger and water together and pour evenly over the layers.'),
     ('大火煮开，不盖盖滚 20–30 分钟，不停舀汁浇在上面，直到汤汁收一半、鱼肉紧实熟透；撒芝麻。', 'Bring to a boil on high and boil uncovered 20–30 minutes, spooning the liquid over again and again until it reduces by half and the fish is firm and cooked; finish with sesame seeds.')],
    {'div': 7, 'items': [['daikon', 454], ['black_cod', 1150], ['shishito', 120], ['onion', 150], ['green_onion', 80], ['red_pepper_marinade', 215], ['seasoned_soy', 215], ['garlic', 15], ['sesame_oil', 20], ['sesame_seeds', 4]]},
    ('银鳕鱼按去骨可食约 1150 g 算。', 'Black cod counted at about 1150 g edible.')))

# ---------- LA galbi ----------
K('sm-la-galbi', 'LA 排骨', 'LA galbi', '양념 갈비', 8, ('25–35 分钟 + 腌 8 小时到过夜', '25–35 min + 8 hr to overnight'),
  ('横切薄牛小排拍松、泡两轮冷水，用奇异果、糖、酱油、糖浆、蒜和麻油的腌汁腌一夜，大火烤，铺在炒洋葱上。', 'Thin cross-cut short ribs pounded, soaked twice in cold water and marinated overnight in kiwi, sugar, soy, syrup, garlic and sesame oil, grilled hot and laid over sautéed onions.'),
  bn('277–278', '原书 6–8 人份（10 磅排骨，适合聚会），按 8 人算；排骨按可食约六成算。', 'The book serves 6–8 with 10 lb ribs (a party amount); counted as 8, with about 60% of the rib weight edible.', GRILL_NOTE), ['beef', 'onion', 'sesame'],
  V([G(('排骨和腌汁', 'Ribs and marinade'), [I('short-rib', ('LA 式横切薄牛小排', 'LA-style thin cross-cut short ribs'), 10, 'lb', 'meat'), I('kiwi', ('小奇异果，去皮压泥过滤', 'Small kiwi, peeled, mashed and strained'), 1, '个', 'veg'),
       I('sugar', '白糖', 3, 'cup'), I('soy-sauce', '酱油', 2, 'cup'), I('corn-syrup', '玉米糖浆', 1, 'cup'), GARLIC(0.75, 'cup'), I('sesame-oil', '麻油', 6, 'tbsp'), I('black-pepper', '黑胡椒', 3.75, 'tsp'),
       GINGER(1.25), I('water', ('腌汁用水（另备泡肉的冷水）', 'Water for the marinade (plus cold water for soaking)'), 7, 'cup', 'other', 'x')]),
     G(('上桌', 'To serve'), [I('onion', ('半个黄洋葱，切丝', '½ yellow onion, thinly sliced'), 0.5, '个', 'veg'), I('green-onion', '葱花', 2, '根', 'veg'), I('sesame-seeds', '熟芝麻', 0.5, 'tsp')])],
    [('排骨用肉锤拍松，泡冷水冷藏 1 小时；换水再泡 1 小时，冲洗沥干。', 'Pound the ribs with a meat tenderizer, cover with cold water and refrigerate 1 hour; change the water and refrigerate another hour, then rinse and drain.'),
     ('腌汁水加奇异果泥、糖、酱油、糖浆、蒜、麻油、胡椒和姜拌匀，排骨平铺进去，冷藏至少 6 小时，最好过夜。', 'Mix the measured water with the kiwi, sugar, soy, syrup, garlic, sesame oil, pepper and ginger; lay the ribs flat in it and refrigerate at least 6 hours, ideally overnight.'),
     ('大火烤或热铸铁锅每面煎几分钟。另起锅中火用一点油炒洋葱到软带焦边，排骨铺在洋葱上，撒葱花和芝麻。', 'Grill on high or sear in a hot cast-iron pan a few minutes a side. Separately sauté the onion in a splash of oil until soft and lightly charred; lay the ribs over it and scatter green onions and sesame.')],
    {'div': 8, 'items': [['beef_short_rib', 2720], ['sugar', 90], ['light_soy', 70], ['corn_syrup', 50], ['garlic', 20], ['sesame_oil', 12], ['kiwi', 10], ['onion', 60], ['oil', 5], ['green_onion', 15]]}),
  V([G(('排骨和腌汁（¼ 量）', 'Ribs and marinade (¼ batch)'), [I('short-rib', ('LA 式横切薄牛小排', 'LA-style thin cross-cut short ribs'), 2.5, 'lb', 'meat'), I('kiwi', ('奇异果泥', 'Kiwi, mashed'), 0.5, '个', 'veg'),
       I('sugar', '白糖', 0.33, 'cup'), I('soy-sauce', '低钠酱油', 0.5, 'cup'), GARLIC(3), I('sesame-oil', '麻油', 1, 'tbsp'), I('black-pepper', '黑胡椒', 1, 'tsp'), GINGER(0.5), I('water', '水', 1.75, 'cup', 'other', 'x')]),
     G(('上桌', 'To serve'), [I('lettuce', ('生菜和苏子叶（包肉）', 'Lettuce and perilla leaves for wraps'), 2, '颗', 'veg'), I('onion', '洋葱丝', 1, '个', 'veg'), I('cucumber', ('黄瓜条', 'Cucumber sticks'), 2, '根', 'veg')])],
    [('同原版拍松泡水。', 'Pound and soak as in the original.'), ('腌汁做 ¼ 量，糖减半、不放糖浆，腌一夜。', 'Make a quarter of the marinade with half the sugar and no syrup; marinate overnight.'),
     ('烤好后剪掉肥边，4 人分，每人约 3–4 条。', 'Grill, trim off the fatty edges and share among 4, about 3–4 strips each.'), ('多配生菜包、洋葱和黄瓜。', 'Serve with plenty of lettuce wraps, onion and cucumber.')],
    {'div': 4, 'items': [['beef_short_rib', 620], ['sugar', 25], ['light_soy', 35], ['garlic', 8], ['sesame_oil', 5], ['kiwi', 5], ['salad_greens', 200], ['onion', 110], ['cucumber', 200]]},
    changes=[(('份量', 'Portion'), ('每人约 340 g 可食排骨 → 约 155 g', 'About 340 g edible ribs each → about 155 g'), (('10 磅是聚会量，家里做 2.5 磅够 4 人', 'Ten pounds is for a crowd; 2.5 lb serves 4 at home'))),
             (('腌汁', 'Marinade'), ('糖减半，不放玉米糖浆', 'Half the sugar, no corn syrup'), None), (('肥边', 'Fat'), ('烤好剪掉', 'Trim after grilling'), None), (('配菜', 'Sides'), ('+ 生菜包、洋葱、黄瓜', '+ lettuce wraps, onion, cucumber'), None)]))

# ---------- Braised spicy pork ribs ----------
PORK_SOAK = ('猪肋排顺骨切开，每根划几刀，加橙汁和刚好淹过的冷水，冷藏至少 2 小时；沥干冲洗。', 'Cut between the bones, score each rib a few times, and refrigerate in the orange juice with cold water to cover for at least 2 hours; drain and rinse.')
K('sm-braised-spicy-pork-ribs', '辣炖猪排骨', 'Braised spicy pork ribs', '매운양념돼지갈비찜', 4, ('2 小时 20 分钟 + 泡 2 小时', '2 hr 20 min + 2 hr soak'),
  ('猪肋排先泡橙汁水，再用烧酒、辣椒粉、辣椒酱、调味酱油和蒜姜的辣汁大火收一半，转中火炖一个半小时，加洋葱和葱段。', 'Pork spareribs soaked in orange juice water, then boiled down by half in a sauce of soju, gochugaru, gochujang, seasoned soy, garlic and ginger, simmered 1½ hours and finished with onion and green onions.'),
  bn('288–289', '4 人份；排骨按可食约六成算，酱汁按吃进一半算。', 'Serves 4; ribs counted at about 60% edible and half the sauce eaten.'), ['pork', 'chili', 'onion'],
  V([G(('排骨', 'Ribs'), [I('pork-ribs', '猪肋排', 4, 'lb', 'meat'), I('orange-juice', ('橙汁（泡肉用）', 'Orange juice (for soaking)'), 1.5, 'cup', 'other', 'x')]),
     G(('炖汁', 'Braising sauce'), [I('jalapeno', ('墨西哥辣椒，切片', 'Jalapeños, sliced'), 2, '个', 'veg'), I('soju', '烧酒', 0.5, 'cup'), I('sugar', '白糖', 6, 'tbsp'), I('gochugaru', '粗韩式辣椒粉', 5, 'tbsp'), DAD(0.25, 'cup'),
       SOJ(0.25), GARLIC(3), I('gochujang', '韩式辣酱', 2, 'tbsp'), I('sesame-oil', ('麻油（分次用）', 'Toasted sesame oil (divided)'), 4.5, 'tsp'), GINGER(1.5), I('black-pepper', '黑胡椒', 1.5, 'tsp'),
       I('water', ('水（不够再加 ½ 杯）', 'Water (plus up to ½ cup)'), 2.5, 'cup', 'other', 'x')]),
     G(('收尾', 'Finish'), [I('onion', ('黄洋葱，切片', 'Yellow onion, sliced'), 1, '个', 'veg'), I('green-onion', ('葱（切段 + 1 根切花装饰）', 'Green onions (cut in lengths, plus 1 chopped to garnish)'), 7, '根', 'veg'), I('sesame-seeds', '熟芝麻', 1, 'tbsp')])],
    [PORK_SOAK, ('水、辣椒、烧酒、糖、辣椒粉、辣椒酱、调味酱油、蒜、辣酱、1 汤匙麻油、姜和胡椒拌成炖汁。', 'Stir the water, jalapeños, soju, sugar, gochugaru, dadaegi, seasoned soy, garlic, gochujang, 1 tbsp sesame oil, ginger and pepper together.'),
     ('排骨和炖汁大火煮开，汤不够盖住就补最多 ½ 杯水。30–40 分钟里勤浇汁、撇浮沫，收到至少一半；转中火再炖 1½ 小时，常浇汁。', 'Boil the ribs in the sauce on high, adding up to ½ cup water to cover. For 30–40 minutes baste often and skim until it reduces by at least half; then simmer on medium 1½ hours, basting often.'),
     ('加洋葱和葱段煮 5–10 分钟到软，拌入剩下的 1½ 小匙麻油，撒芝麻和葱花，连汁上桌。', 'Add the onion and green onion lengths for 5–10 minutes until tender; stir in the remaining 1½ tsp sesame oil, add sesame seeds and serve with the sauce and chopped green onion.')],
    {'div': 4, 'items': [['pork_ribs', 1090], ['sugar', 38], ['gochugaru', 18], ['dadaegi', 30], ['seasoned_soy', 30], ['garlic', 14], ['gochujang', 18], ['sesame_oil', 20], ['onion', 150], ['green_onion', 90], ['sesame_seeds', 9]]}),
  V([G(('肉', 'Meat'), [I('pork-tenderloin', ('猪肩肉（去掉外层肥油，切大块）或去皮鸡腿', 'Pork shoulder (outer fat trimmed, in large chunks) or skinless chicken thighs'), 2, 'lb', 'meat'), I('orange-juice', ('橙汁（泡肉）', 'Orange juice (soak)'), 1, 'cup', 'other', 'x')]),
     G(('炖汁', 'Braising sauce'), [I('jalapeno', '墨西哥辣椒', 2, '个', 'veg'), I('soju', '烧酒', 0.5, 'cup'), I('sugar', '白糖', 2, 'tbsp'), I('gochugaru', '粗韩式辣椒粉', 4, 'tbsp'), DAD(0.25, 'cup'), SOJ(0.25),
       GARLIC(3), I('gochujang', '韩式辣酱', 2, 'tbsp'), I('sesame-oil', '麻油', 1, 'tsp'), GINGER(1.5), I('water', '水', 2.5, 'cup', 'other', 'x')]),
     G(('收尾', 'Finish'), [I('onion', '黄洋葱', 1, '个', 'veg'), I('daikon', ('白萝卜块', 'Korean radish chunks'), 1, 'lb', 'veg'), I('green-onion', '葱段', 6, '根', 'veg')])],
    [('猪肩肉切大块、修掉外层肥油，泡橙汁水 1–2 小时。', 'Cut the trimmed shoulder into big chunks and soak in the orange juice water 1–2 hours.'), ('炖汁同原版，糖减到 2 汤匙、麻油 1 小匙。', 'Make the sauce as in the original with 2 tbsp sugar and 1 tsp sesame oil.'),
     ('大火煮开收汁 30 分钟，加萝卜块，转中火炖 1 小时到肉软；表面的油撇掉。', 'Boil down 30 minutes, add the radish and simmer on medium about an hour until tender; skim off the fat.'), ('加洋葱和葱段煮 5–10 分钟。', 'Add the onion and green onions for 5–10 minutes.')],
    {'div': 4, 'items': [['pork_shoulder', 860], ['sugar', 13], ['gochugaru', 14], ['dadaegi', 30], ['seasoned_soy', 30], ['garlic', 14], ['gochujang', 18], ['sesame_oil', 2], ['onion', 150], ['daikon', 454], ['green_onion', 80]]},
    changes=[(('肉', 'Meat'), ('4 lb 带骨肋排 → 2 lb 修过肥的猪肩（或去皮鸡腿）', '4 lb bone-in spareribs → 2 lb trimmed shoulder (or skinless thighs)'), None),
             (('糖和油', 'Sugar and oil'), ('糖 6 → 2 汤匙，麻油 4½ → 1 小匙', 'Sugar 6 → 2 tbsp, sesame oil 4½ → 1 tsp'), None), (('加萝卜', 'Add radish'), ('+ 1 lb 白萝卜', '+ 1 lb Korean radish'), (('吸满汤汁，补体积', 'Soaks up the sauce, adds volume'))),
             (('撇油', 'Skim'), ('炖好把浮油撇掉', 'Skim the fat after braising'), None)]))

# ---------- Soy-marinated BBQ pork ribs ----------
K('sm-soy-bbq-pork-ribs', '酱烤猪排骨', 'Soy-marinated BBQ pork ribs', '양념돼지갈비구이', 4, ('1 小时 30 分钟 + 7 小时到过夜', '1 hr 30 min + 7 hr to overnight'),
  ('猪肋排泡橙汁水后，用调味酱油、烧酒、糖、蒜姜和洋葱腌一夜，连腌汁煮软，中途拿出来大火烤焦再放回去焖。', 'Spareribs soaked in orange juice water, marinated overnight in seasoned soy, soju, sugar, garlic, ginger and onion, simmered in the marinade, seared on a hot grill midway and returned to the sauce.'),
  bn('290–291', '4 人份；排骨按可食约六成、酱汁吃进一半算。', 'Serves 4; ribs counted at about 60% edible and half the sauce eaten.'), ['pork', 'soy', 'onion'],
  V([G(('排骨', 'Ribs'), [I('pork-ribs', '猪肋排', 4, 'lb', 'meat'), I('orange-juice', ('橙汁（泡肉用）', 'Orange juice (for soaking)'), 1.5, 'cup', 'other', 'x')]),
     G(('腌汁', 'Marinade and sauce'), [SOJ(1), I('soju', '烧酒', 0.5, 'cup'), I('sugar', '白糖', 0.25, 'cup'), GARLIC(3), GINGER(1.5), I('black-pepper', '黑胡椒', 1, 'tsp'),
       I('onion', ('中等黄洋葱，切 8 瓣', 'Medium yellow onion, cut into 8 wedges'), 1, '个', 'veg'), I('jalapeno', ('墨西哥辣椒，切片', 'Jalapeño, sliced'), 1, '个', 'veg'), I('water', ('水（不够再加 ½ 杯）', 'Water (plus up to ½ cup)'), 2, 'cup', 'other', 'x')]),
     G(('收尾', 'Finish'), [I('green-onion', ('葱（4 根切段 + 1 根切花）', 'Green onions (4 sliced, 1 chopped to garnish)'), 5, '根', 'veg'), I('sesame-oil', '麻油', 1, 'tbsp'), I('sesame-seeds', '熟芝麻', 2, 'tbsp')])],
    [PORK_SOAK, ('水、调味酱油、烧酒、糖、蒜、姜和胡椒拌匀，放排骨、洋葱和辣椒，冷藏至少 5 小时或过夜。', 'Mix the water, seasoned soy, soju, sugar, garlic, ginger and pepper; add the ribs, onion wedges and jalapeño and refrigerate at least 5 hours or overnight.'),
     ('连腌汁大火煮开（不够淹就加最多 ½ 杯水），不盖盖滚 35 分钟，转小火 20 分钟。葱段拌麻油放进锅，盖盖 5–10 分钟，同时烤架大火预热。', 'Bring the ribs and marinade to a boil (adding up to ½ cup water to cover) and boil uncovered 35 minutes, then simmer 20 minutes. Toss the sliced green onions with the sesame oil, add them, cover 5–10 minutes, and heat the grill on high.'),
     ('排骨夹出来每面烤 1–2 分钟到焦糖色，放回汤汁盖盖小火 15–20 分钟到软；装盘淋汁，撒葱花和芝麻。', 'Lift the ribs out and grill 1–2 minutes a side until caramelized, return them to the sauce, cover and cook on low 15–20 minutes until tender; plate with sauce, green onion and sesame.')],
    {'div': 4, 'items': [['pork_ribs', 1090], ['seasoned_soy', 120], ['sugar', 25], ['garlic', 14], ['onion', 150], ['green_onion', 60], ['sesame_oil', 13], ['sesame_seeds', 18]]}),
  V([G(('肉', 'Meat'), [I('pork-tenderloin', ('猪里脊或修过肥的猪肩，切厚片', 'Pork tenderloin or trimmed shoulder, thick slices'), 2, 'lb', 'meat')]),
     G(('腌汁', 'Marinade'), [SOJ(0.75), I('soju', '烧酒', 0.25, 'cup'), I('sugar', '白糖', 2, 'tbsp'), GARLIC(3), GINGER(1.5), I('onion', '黄洋葱，切瓣', 1, '个', 'veg'), I('water', '水', 1, 'cup', 'other', 'x')]),
     G('', [I('green-onion', '葱花', 4, '根', 'veg'), I('sesame-seeds', '熟芝麻', 1, 'tbsp'), I('lettuce', ('生菜包', 'Lettuce wraps'), 1, '颗', 'veg')])],
    [('猪肉切 2 cm 厚片，腌汁腌 5 小时到过夜。', 'Cut the pork into ¾-inch slices and marinate 5 hours to overnight.'), ('连腌汁小火煮 20 分钟到入味，夹出来大火烤到焦糖色。', 'Simmer in the marinade 20 minutes, then grill hot until caramelized.'),
     ('剩下的汁收浓淋上，撒葱花芝麻，配生菜。', 'Reduce the remaining sauce, spoon it over, add green onions and sesame, and serve with lettuce.')],
    {'div': 4, 'items': [['pork_tenderloin', 907], ['seasoned_soy', 90], ['sugar', 13], ['garlic', 14], ['onion', 150], ['green_onion', 50], ['sesame_seeds', 9], ['salad_greens', 150]]},
    changes=[(('肉', 'Meat'), ('带骨肋排 → 猪里脊或修过肥的猪肩', 'Bone-in spareribs → tenderloin or trimmed shoulder'), None), (('糖和油', 'Sugar and oil'), ('糖 ¼ 杯 → 2 汤匙，不拌麻油', 'Sugar ¼ cup → 2 tbsp; no sesame oil'), None),
             (('时间', 'Time'), ('里脊不用炖 1 小时，20 分钟就够', 'Tenderloin needs 20 minutes, not an hour'), None)]))

# ---------- Spicy braised chicken ----------
K('sm-spicy-braised-chicken', '辣炖鸡（dakdoritang）', 'Spicy braised chicken', '닭도리탕', 4, ('35–45 分钟 + 腌 6 小时到过夜', '35–45 min + 6 hr to overnight'),
  ('整鸡去大部分皮切块划刀，用辣腌酱、辣椒粉和蒜姜腌一夜，和胡萝卜、辣椒、洋葱分两次加水煮熟，收尾放糖浆、麻油和葱段。', 'Chicken pieces, mostly skinned and scored, marinated overnight in spicy marinade, gochugaru, garlic and ginger, braised with carrot, chili and onion in two additions of water, finished with syrup, sesame oil and green onions.'),
  bn('292–293', '4 人份；鸡肉按去皮去骨可食约 1 kg 算。', 'Serves 4; chicken counted at about 1 kg edible, skin mostly removed.'), ['chicken', 'chili', 'carrot'],
  V([G(('鸡和腌酱', 'Chicken and marinade'), [I('chicken', ('整鸡或鸡块', 'Whole chicken or parts'), 3, 'lb', 'meat'), RPM(1), I('gochugaru', '粗韩式辣椒粉', 2, 'tbsp'), GARLIC(2), I('sesame-oil', ('麻油（分次用）', 'Toasted sesame oil (divided)'), 4.5, 'tsp'),
       GINGER(0.25), I('black-pepper', '黑胡椒', 0.25, 'tsp'), I('water', ('水（腌和炖分次用）', 'Water (divided between marinade and braise)'), 1.25, 'cup', 'other', 'x')]),
     G(('蔬菜和收尾', 'Vegetables and finish'), [I('carrot', ('中等胡萝卜，切 1 寸块', 'Medium carrot, 1-inch pieces'), 1, '根', 'veg'), I('jalapeno', ('墨西哥辣椒，切片', 'Jalapeños, sliced'), 1, '个', 'veg'),
       I('onion', ('中等黄洋葱，切 2 寸块', 'Medium yellow onion, 2-inch pieces'), 1, '个', 'veg'), I('corn-syrup', '玉米糖浆', 2, 'tbsp'), I('green-onion', ('葱，切 2 寸段', 'Green onions, 2-inch lengths'), 4, '根', 'veg')])],
    [('整鸡的话拆成翅、腿、腿排和胸，去掉大部分鸡皮；腿排和胸切 2 寸块，划几刀。', 'If using a whole chicken, separate the wings, legs, thighs and breasts and remove most of the skin; cut thighs and breasts into 2-inch pieces and score them.'),
     ('辣腌酱、辣椒粉、蒜、1 汤匙麻油、姜、胡椒和 ¼ 杯水拌匀，裹鸡块，冷藏至少 6 小时，最好过夜。', 'Stir the marinade, gochugaru, garlic, 1 tbsp sesame oil, ginger, pepper and ¼ cup water together; coat the chicken and refrigerate at least 6 hours, ideally overnight.'),
     ('浅锅大火，鸡、胡萝卜、辣椒加 ½ 杯水煮 10–15 分钟；再加 ½ 杯水和洋葱煮 10–15 分钟到鸡熟。关火拌入糖浆和剩下的麻油，放葱段。', 'In a shallow pan on high, boil the chicken, carrot, jalapeño and ½ cup water 10–15 minutes; add another ½ cup water and the onion and boil 10–15 minutes until cooked. Off the heat stir in the syrup and the rest of the sesame oil and add the green onions.')],
    {'div': 4, 'items': [['chicken_whole_noskin', 1000], ['red_pepper_marinade', 250], ['gochugaru', 14], ['garlic', 18], ['sesame_oil', 20], ['carrot', 70], ['onion', 150], ['corn_syrup', 40], ['green_onion', 60]]}))

# ---------- Rib eye hot pot ----------
K('sm-rib-eye-hot-pot', '肋眼牛肉火锅（bulgogi jeongol）', 'Rib eye hot pot', '불고기 전골', 4, ('30–40 分钟 + 腌牛肉', '30–40 min + beef marinade'),
  ('卷心菜、杂菇、洋葱、小白菜和豆腐摆进浅锅，加牛肉高汤、蒜和鱼露，煮开放米粉，中间放腌好的烤牛肉，桌上小火边煮边吃。', 'Cabbage, mixed mushrooms, onion, bok choy and tofu arranged in a shallow pot with beef broth, garlic and fish sauce; rice noodles go in, marinated bulgogi beef in the center, kept at a bare simmer at the table.'),
  bn('294–295', '4 人份。腌牛肉用本 app 里的「烤牛肉（bulgogi）」腌汁。', 'Serves 4. The beef uses the marinade from the Bulgogi recipe in this app.'), ['beef', 'mushroom', 'tofu'],
  V([G('', [I('rice-noodles', ('米粉（干）', 'Dried rice noodles'), 8, 'oz', 'grain'), I('cabbage', ('绿卷心菜或白菜，切 2 寸块', 'Green or napa cabbage, 2-inch pieces'), 2, 'cup', 'veg'),
          I('mushroom', ('杂菇（香菇、蟹味菇、金针菇、杏鲍菇），撕成 1 寸', 'Mixed mushrooms (shiitake, beech, enoki, trumpet), torn into 1-inch pieces'), 1, 'lb', 'veg'), I('onion', '黄洋葱丝', 1, 'cup', 'veg'),
          I('bok-choy', ('小白菜，洗净切段', 'Bok choy, washed and cut bite-size'), 1, 'lb', 'veg'), I('green-onion', ('葱，切 2 寸段', 'Green onions, 2-inch lengths'), 2, '根', 'veg'), I('beef-broth', ('牛肉高汤（或水，按口味加）', 'Beef broth (or water, plus more to taste)'), 4, 'cup'),
          GARLIC(4.5, 'tsp'), I('fish-sauce', '鱼露', 1.5, 'tsp'), I('black-pepper', '黑胡椒', 0.5, 'tsp'), I('tofu', ('老豆腐，沥干切丁', 'Firm tofu, drained and diced'), 19, 'oz', 'veg'), I('soy-sauce', '酱油', 2, 'tbsp'),
          I('bulgogi-beef', ('腌好的生烤牛肉（bulgogi）', 'Marinated uncooked bulgogi beef'), 1.75, 'lb', 'meat')])],
    [('米粉泡水，同时在锅里摆好卷心菜、蘑菇、洋葱、葱和小白菜；倒高汤，加蒜、鱼露和胡椒，再放豆腐，酱油直接淋在豆腐上。', 'Soak the noodles while you arrange the cabbage, mushrooms, onions and bok choy in the pot; add the broth, garlic, fish sauce and pepper, then the tofu, spooning the soy sauce over it.'),
     ('大火煮开，转小火放沥干的米粉，小滚 3–5 分钟到粉和菜熟；中间放腌牛肉，小火煮几分钟到刚熟。', 'Bring to a boil, turn to low and add the drained noodles; simmer 3–5 minutes until the noodles and vegetables are done. Add the beef in the center and simmer a few minutes until just cooked.'),
     ('想多点汤就加高汤，用鱼露或酱油调味；放桌上卡式炉保持微滚，或垫着锅垫上桌。', 'Add more broth if you like and season with fish sauce or soy; keep it barely simmering on a table burner or serve on a trivet.')],
    {'div': 4, 'items': [['rice_noodles_dry', 227], ['cabbage', 140], ['mushroom', 454], ['onion', 115], ['bok_choy', 454], ['green_onion', 30], ['beef_broth', 960], ['garlic', 22], ['fish_sauce', 9], ['tofu', 540], ['light_soy', 30],
                         ['ribeye', 794], ['sugar', 30], ['light_soy', 40], ['corn_syrup', 12], ['sesame_oil', 4]]},
    ('牛肉腌汁按吸进去的部分算。', 'Beef marinade counted as absorbed.')),
  V([G('', [I('rice-noodles', ('米粉（干）', 'Dried rice noodles'), 4, 'oz', 'grain'), I('cabbage', '白菜块', 3, 'cup', 'veg'), I('mushroom', '杂菇', 1, 'lb', 'veg'), I('onion', '黄洋葱丝', 1, 'cup', 'veg'),
          I('bok-choy', '小白菜', 1, 'lb', 'veg'), I('green-onion', '葱段', 2, '根', 'veg'), I('beef-broth', '牛肉高汤', 5, 'cup'), GARLIC(4.5, 'tsp'), I('fish-sauce', '鱼露', 1.5, 'tsp'),
          I('tofu', '老豆腐丁', 19, 'oz', 'veg'), I('soy-sauce', '酱油', 2, 'tbsp'), I('sirloin', ('瘦牛肉薄片（西冷），用减糖版腌汁腌', 'Thin lean beef (sirloin), in the low-sugar bulgogi marinade'), 1, 'lb', 'meat')])],
    [('同原版摆锅，白菜加量，加 5 杯高汤。', 'Build the pot as in the original with more cabbage and 5 cups broth.'), ('米粉减半，煮 3–5 分钟。', 'Use half the noodles and simmer 3–5 minutes.'),
     ('中间放腌好的瘦牛肉，刚熟就吃。', 'Add the marinated lean beef in the center and eat as soon as it’s just cooked.')],
    {'div': 4, 'items': [['rice_noodles_dry', 113], ['cabbage', 210], ['mushroom', 454], ['onion', 115], ['bok_choy', 454], ['green_onion', 30], ['beef_broth', 1200], ['garlic', 22], ['fish_sauce', 9], ['tofu', 540], ['light_soy', 50], ['sirloin', 454], ['sugar', 6], ['sesame_oil', 3]]},
    changes=[(('牛肉', 'Beef'), ('1.75 lb 肋眼 → 1 lb 瘦西冷', '1.75 lb rib eye → 1 lb lean sirloin'), None), (('米粉', 'Noodles'), ('8 → 4 oz', '8 → 4 oz'), None), (('腌汁', 'Marinade'), ('用减糖版', 'Low-sugar version'), None),
             (('蔬菜和汤', 'Vegetables and broth'), ('白菜加量，高汤 4 → 5 杯', 'More cabbage; broth 4 → 5 cups'), None)]))

# ---------- Slow-cooked brisket ----------
K('sm-slow-cooked-brisket', '白切牛胸（suyuk）', 'Slow-cooked brisket', '수육', 9, ('2½–3 小时 + 泡 2 小时', '2½–3 hr + 2 hr soak'),
  ('牛胸肉泡水去血，和胡椒粒、整蒜、干辣椒、洋葱和整把葱一起大锅煮两个多小时，加米酒再煮，切薄片配葱丝芥末酱油蘸。', 'Brisket soaked, then boiled two-plus hours with peppercorns, whole garlic, dried chilies, onion and whole green onions, finished with rice wine, sliced thin with a scallion-wasabi soy dip.'),
  bn('296–298', '原书 8–10 人份（8 磅牛胸），按 9 人算；牛胸按煮后约六成重量算。', 'The book serves 8–10 with 8 lb brisket; counted as 9, with brisket cooking down to about 60% of its weight.'), ['beef', 'green-onion', 'garlic'],
  V([G(('牛胸', 'Brisket'), [I('brisket', ('牛胸肉，修整过', 'Beef brisket, trimmed'), 8, 'lb', 'meat'), I('peppercorns', '黑胡椒粒', 12, '粒'), I('garlic', ('整瓣蒜', 'Garlic cloves, whole'), 12, '瓣', 'veg'),
       I('dried-chili', ('干辣椒（或半个墨西哥辣椒）', 'Dried red chilies (or ½ jalapeño)'), 3, '个'), I('soy-sauce', '酱油', 1, 'tbsp'), I('green-onion', ('整把葱（带根）', 'Whole bunches of green onions, roots on'), 3, '把', 'veg'),
       I('onion', ('黄洋葱，带皮切四瓣', 'Yellow onion, unpeeled and quartered'), 1, '个', 'veg'), I('rice-wine', '料理米酒', 1, 'cup'), I('water', ('煮肉用水（另备泡肉的水）', 'Water for cooking (plus more for soaking)'), 5, 'qt', 'other', 'x')]),
     G(('蘸酱', 'Dipping sauce'), [I('green-onion', '葱花', 0.5, '把', 'veg'), SOJ(0.25), I('wasabi', '芥末（按口味加）', 1, 'tsp'), I('vinegar', '白醋', 1, 'tsp'), I('rice-wine', '料理米酒', 1, 'tsp')])],
    [('牛胸切成 6–8 寸长的块，泡冷水冷藏 2 小时，沥干。', 'Cut the brisket into 6–8-inch pieces, cover with cold water and refrigerate 2 hours; drain.'),
     ('大锅水大火烧开，放胡椒粒、蒜、辣椒和酱油煮 15–20 分钟；放牛胸和两种葱，边煮边撇沫。约 1½ 小时后加米酒再煮 30 分钟，检查软度，不够就每 5–10 分钟再看，总共约 2–2½ 小时。', 'Boil the cooking water on high with the peppercorns, garlic, chilies and soy for 15–20 minutes; add the brisket and both onions and keep boiling, skimming as needed. After about 1½ hours add the wine and boil about 30 minutes more; check tenderness every 5–10 minutes after that. It takes about 2–2½ hours in all.'),
     ('煮肉时把葱花、调味酱油、芥末、醋和米酒拌成蘸酱，芥末按口味加。', 'While it cooks, mix the green onions, seasoned soy, wasabi, vinegar and wine for the dip; adjust the wasabi.'),
     ('牛胸放凉 15 分钟。想多要汤就往锅里加 4 杯水再煮 30–40 分钟，过滤。牛胸逆纹切薄片铺盘，淋一点汤，配蘸酱。', 'Rest the brisket 15 minutes. For extra broth add 4 cups water to the pot and boil 30–40 minutes more, then strain. Slice the meat thin across the grain, fan it on a platter, spoon over some broth and serve with the dip.')],
    {'div': 9, 'items': [['brisket', 3628], ['garlic', 20], ['seasoned_soy', 60], ['green_onion', 40]]},
    ('按生重算（煮掉的油脂未扣除，偏高估）。', 'Counted at raw weight (rendered fat not subtracted, so this runs high).')),
  V([G(('牛胸', 'Brisket'), [I('brisket', ('牛胸肉（选瘦的 flat 部分）', 'Brisket flat (the leaner cut)'), 3, 'lb', 'meat'), I('garlic', '整瓣蒜', 8, '瓣', 'veg'), I('peppercorns', '黑胡椒粒', 10, '粒'),
       I('green-onion', '整把葱', 2, '把', 'veg'), I('onion', '黄洋葱，切四瓣', 1, '个', 'veg'), I('rice-wine', '料理米酒', 0.5, 'cup'), I('water', '水', 3, 'qt', 'other', 'x')]),
     G(('配', 'To serve'), [I('lettuce', ('生菜、苏子叶、白菜叶（包着吃）', 'Lettuce, perilla and napa leaves for wraps'), 2, '颗', 'veg'), I('kimchi', '泡菜', 1, 'cup', 'veg'), SOJ(2, 'tbsp'), I('wasabi', '芥末', 1, 'tsp')])],
    [('选瘦的 brisket flat，修掉外层肥油，泡水 2 小时。', 'Use the lean flat, trim the outer fat and soak 2 hours.'), ('同原版加香料煮约 2 小时到软，表面的油撇掉。', 'Boil with the aromatics about 2 hours until tender, skimming the fat.'),
     ('每人约 120 g 熟肉，切薄片，配一大盘生菜叶和泡菜包着吃。', 'About 120 g cooked meat per person, sliced thin, eaten in leaf wraps with kimchi.')],
    {'div': 6, 'items': [['flank_steak', 1100], ['garlic', 15], ['seasoned_soy', 30], ['salad_greens', 300], ['kimchi', 150], ['green_onion', 30]]},
    changes=[(('部位', 'Cut'), ('整块牛胸 → 瘦的 flat 部分，修掉外层肥', 'Whole brisket → lean flat, outer fat trimmed'), None), (('份量', 'Portion'), ('每人约 120 g 熟肉', 'About 120 g cooked per person'), None),
             (('配菜', 'Sides'), ('+ 生菜包、泡菜', '+ leaf wraps and kimchi'), (('白切肉本来就适合包着吃', 'Suyuk is made for wraps')))]))

# ---------- Soy-marinated BBQ chicken ----------
K('sm-soy-bbq-chicken', '酱烤鸡', 'Soy-marinated BBQ chicken', '양념 닭고기 구이', 5, ('20–30 分钟 + 腌 5 小时到过夜', '20–30 min + 5 hr to overnight'),
  ('去骨鸡腿或鸡胸片用酱油、糖、蒜、糖浆、米酒和麻油的腌汁腌至少 5 小时，大火烤到焦糖色、中心 165°F。', 'Boneless thighs or butterflied breasts marinated at least 5 hours in soy, sugar, garlic, syrup, rice wine and sesame oil, grilled until caramelized and 165°F inside.'),
  bn('299–300', '原书 4–6 人份，按 5 人算。', 'The book serves 4–6; counted as 5.', GRILL_NOTE), ['chicken', 'soy', 'garlic'],
  V([G('', [I('chicken-thigh', ('去骨去皮鸡腿或鸡胸', 'Boneless skinless chicken thighs or breasts'), 2, 'lb', 'meat'), I('soy-sauce', '酱油', 0.5, 'cup'), I('sugar', '白糖', 0.5, 'cup'), GARLIC(2), I('corn-syrup', '玉米糖浆', 2, 'tbsp'),
          I('rice-wine', '料理米酒', 2, 'tbsp'), I('sesame-oil', '麻油', 1, 'tbsp'), I('black-pepper', '黑胡椒', 0.75, 'tsp'), GINGER(0.5), I('water', '水', 1, 'cup', 'other', 'x'), I('oil', ('植物油（刷烤架）', 'Neutral oil (for the grill)'), None, '')])],
    [('水、酱油、糖、蒜、糖浆、米酒、麻油、胡椒和姜拌匀。鸡胸的话横剖成两片薄的。鸡肉裹匀，冷藏至少 5 小时或过夜。', 'Stir the water, soy, sugar, garlic, syrup, wine, sesame oil, pepper and ginger together. Slice breasts horizontally into two thin fillets. Coat the chicken and refrigerate at least 5 hours or overnight.'),
     ('烤架大火预热刷油，每面烤 4–6 分钟到焦糖色，最厚处 165°F。平底锅版：中火加少许油两面煎上色，转小火煎 8–12 分钟到熟。', 'Heat and oil the grill on high and cook 4–6 minutes a side until caramelized and 165°F at the thickest point. In a skillet: brown both sides over medium in a little oil, then cook on low 8–12 minutes until done.')],
    {'div': 5, 'items': [['thigh_skinless', 907], ['light_soy', 40], ['sugar', 35], ['garlic', 6], ['corn_syrup', 13], ['sesame_oil', 5], ['oil', 5]]}))

# ---------- Spicy BBQ chicken ----------
K('sm-spicy-bbq-chicken', '辣烤鸡', 'Spicy BBQ chicken', '매운 닭고기 구이', 4, ('30–40 分钟 + 腌 5 小时到过夜', '30–40 min + 5 hr to overnight'),
  ('鸡腿或鸡胸片泡在粗辣椒粉、糖、辣椒酱、辣椒调味酱、糖浆和蒜姜的辣汁里一夜，中大火烤到焦香，撒葱花芝麻。', 'Chicken thighs or breasts soaked overnight in coarse gochugaru, sugar, gochujang, dadaegi, syrup, garlic and ginger, grilled over medium-high until charred, with green onions and sesame.'),
  bn('301–302', '4 人份。', 'Serves 4.', GRILL_NOTE), ['chicken', 'chili', 'sesame'],
  V([G(('鸡和腌酱', 'Chicken and marinade'), [I('gochugaru', '粗韩式辣椒粉', 0.75, 'cup'), I('sugar', '白糖', 0.5, 'cup'), I('soy-sauce', '酱油', 0.25, 'cup'), I('gochujang', '韩式辣酱', 0.25, 'cup'), DAD(0.25, 'cup'),
       I('corn-syrup', '玉米糖浆', 3, 'tbsp'), GARLIC(2), I('sesame-oil', '麻油', 2, 'tbsp'), I('black-pepper', '黑胡椒', 1.5, 'tsp'), GINGER(0.75), I('chicken-thigh', ('去骨去皮鸡腿或鸡胸', 'Boneless skinless chicken thighs or breasts'), 3, 'lb', 'meat'),
       I('water', '水', 1.75, 'cup', 'other', 'x')]),
     G(('烤和装饰', 'Cooking and garnish'), [I('oil', ('植物油（刷烤架）', 'Neutral oil (for the grill)'), None, ''), I('green-onion', '葱花', None, '', 'veg'), I('sesame-seeds', '熟芝麻', None, '')])],
    [('水和辣椒粉、糖、酱油、辣椒酱、辣椒调味酱、糖浆、蒜、麻油、胡椒和姜拌匀。鸡胸横剖成两片。鸡肉裹匀冷藏 5 小时或过夜。', 'Stir the water with the gochugaru, sugar, soy, gochujang, dadaegi, syrup, garlic, sesame oil, pepper and ginger. Halve breasts horizontally. Coat the chicken and refrigerate 5 hours or overnight.'),
     ('烤架刷油中大火预热，一面烤到焦，翻面烤到最厚处 165°F，共约 20–30 分钟；撒葱花芝麻。平底锅版：中火两面上色，转小火 8–12 分钟。', 'Oil the grill and heat to medium-high; char the first side, turn and cook to 165°F at the thickest point, about 20–30 minutes in all; scatter green onions and sesame. In a skillet: brown both sides over medium, then low for 8–12 minutes.')],
    {'div': 4, 'items': [['thigh_skinless', 1360], ['gochugaru', 25], ['sugar', 35], ['light_soy', 20], ['gochujang', 25], ['dadaegi', 20], ['corn_syrup', 20], ['garlic', 6], ['sesame_oil', 9], ['oil', 5], ['green_onion', 15], ['sesame_seeds', 4]]}))

# ---------- Spicy BBQ pork ----------
K('sm-spicy-bbq-pork', '辣烤猪肉（jeyuk）', 'Spicy BBQ pork', '매운 돼지 불고기', 4, ('20–30 分钟 + 腌 8 小时到过夜', '20–30 min + 8 hr to overnight'),
  ('薄切猪肩或五花泡两轮冷水，泡进辣椒粉、糖、麻油、糖浆、辣椒酱、调味酱油和鱼露的辣汁里一夜，大火烤，铺在炒洋葱上配生菜。', 'Thin-sliced pork shoulder or belly soaked twice in cold water, marinated overnight in gochugaru, sugar, sesame oil, syrup, gochujang, seasoned soy and fish sauce, grilled hot over sautéed onions with lettuce.'),
  bn('304–305', '4 人份（3–4 磅猪肉，按 3.5 磅、肩肉五花各半算）。', 'Serves 4 (3–4 lb pork; counted as 3.5 lb, half shoulder and half belly).', GRILL_NOTE), ['pork', 'chili', 'onion'],
  V([G(('猪肉和腌酱', 'Pork and marinade'), [I('pork-shoulder', ('薄切猪肩肉、五花或两种都要', 'Thinly sliced pork shoulder, belly or both'), 3.5, 'lb', 'meat'), I('jalapeno', '墨西哥辣椒片', 3, '片', 'veg'), I('gochugaru', '粗韩式辣椒粉', 6, 'tbsp'),
       I('sugar', '白糖', 5, 'tbsp'), I('sesame-oil', ('麻油（另留一点炒洋葱）', 'Toasted sesame oil (plus a little for the onions)'), 5, 'tbsp'), I('corn-syrup', '玉米糖浆', 5, 'tbsp'), SOJ(0.25), I('rice-wine', '料理米酒', 0.25, 'cup'),
       I('gochujang', '韩式辣酱', 3, 'tbsp'), GARLIC(3), DAD(2), I('fish-sauce', '鱼露', 1, 'tbsp'), GINGER(1.5), I('black-pepper', '黑胡椒', 1, 'tsp'), I('water', ('腌汁用水（另备泡肉的水）', 'Water for the marinade (plus more for soaking)'), 1, 'cup', 'other', 'x')]),
     G(('上桌', 'To serve'), [I('onion', ('中等黄洋葱，切丝', 'Medium yellow onion, thinly sliced'), 1, '个', 'veg'), I('green-onion', '葱花', 5, '根', 'veg'), I('lettuce', ('生菜叶（可选）', 'Leaf lettuce (optional)'), 1, '颗', 'veg')])],
    [('猪肉泡冷水冷藏 2 小时，冲洗后换水再泡 2 小时，冲洗沥干。', 'Cover the pork with cold water and refrigerate 2 hours; rinse, soak in fresh water 2 more hours, rinse again and drain.'),
     ('辣椒片、辣椒粉、糖、麻油、糖浆、调味酱油、米酒、辣椒酱、蒜、辣椒调味酱、鱼露、姜、胡椒和水拌匀，猪肉泡进去冷藏至少 4 小时或过夜。', 'Mix the jalapeño, gochugaru, sugar, sesame oil, syrup, seasoned soy, rice wine, gochujang, garlic, dadaegi, fish sauce, ginger, pepper and water; submerge the pork and refrigerate at least 4 hours or overnight.'),
     ('大火分批每面烤几分钟到熟，或中大火抹油的平底锅煎。另用一点油把洋葱炒软带焦边，猪肉铺在洋葱上，撒葱花，配生菜。', 'Grill on high in batches a few minutes a side until cooked, or sear in an oiled skillet over medium-high. Sauté the onion in a splash of oil until soft and charred at the edges; serve the pork over the onions with green onions and lettuce.')],
    {'div': 4, 'items': [['pork_shoulder', 794], ['pork_belly', 794], ['gochugaru', 15], ['sugar', 20], ['sesame_oil', 22], ['corn_syrup', 33], ['seasoned_soy', 20], ['gochujang', 18], ['garlic', 9], ['dadaegi', 10], ['onion', 150], ['oil', 5], ['green_onion', 75], ['salad_greens', 150]]}),
  V([G(('猪肉和腌酱', 'Pork and marinade'), [I('pork-tenderloin', ('薄切猪里脊或修过肥的猪肩', 'Thinly sliced pork tenderloin or trimmed shoulder'), 2, 'lb', 'meat'), I('gochugaru', '粗韩式辣椒粉', 4, 'tbsp'), I('sugar', '白糖', 1, 'tbsp'),
       I('sesame-oil', '麻油', 1, 'tbsp'), SOJ(0.25), I('rice-wine', '料理米酒', 0.25, 'cup'), I('gochujang', '韩式辣酱', 2, 'tbsp'), GARLIC(3), DAD(2), I('fish-sauce', '鱼露', 1, 'tbsp'), GINGER(1.5), I('water', '水', 0.5, 'cup', 'other', 'x')]),
     G(('上桌', 'To serve'), [I('onion', '黄洋葱丝', 2, '个', 'veg'), I('cabbage', ('卷心菜丝', 'Shredded cabbage'), 3, 'cup', 'veg'), I('green-onion', '葱花', 5, '根', 'veg'), I('lettuce', '生菜叶', 1, '颗', 'veg')])],
    [('瘦猪肉泡水两轮（同原版）。', 'Soak the lean pork twice as in the original.'), ('腌酱减糖减油：糖 1 汤匙、麻油 1 汤匙、不放糖浆，腌 4 小时到过夜。', 'Marinate with less sugar and oil (1 tbsp each, no syrup) for 4 hours to overnight.'),
     ('大火快炒或烤，最后加洋葱和卷心菜一起炒软。', 'Grill or stir-fry hot, adding the onions and cabbage at the end until soft.'), ('配生菜包着吃。', 'Eat wrapped in lettuce.')],
    {'div': 4, 'items': [['pork_tenderloin', 907], ['gochugaru', 12], ['sugar', 6], ['sesame_oil', 6], ['seasoned_soy', 20], ['gochujang', 15], ['garlic', 9], ['dadaegi', 10], ['onion', 300], ['cabbage', 210], ['green_onion', 75], ['salad_greens', 150]]},
    changes=[(('肉', 'Meat'), ('3.5 lb 肩肉加五花 → 2 lb 瘦里脊或修过肥的肩肉', '3.5 lb shoulder and belly → 2 lb lean tenderloin or trimmed shoulder'), None),
             (('腌酱', 'Marinade'), ('糖 5 → 1 汤匙，麻油 5 → 1 汤匙，不放糖浆', 'Sugar 5 → 1 tbsp, sesame oil 5 → 1 tbsp, no syrup'), None), (('加菜', 'More veg'), ('洋葱 1 → 2 个，+ 3 杯卷心菜', 'Onion 1 → 2, + 3 cups cabbage'), None)]))

done()
print('ok')
