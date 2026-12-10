# Home Food batch build — working notes (for Claude)

Goal: turn the 73 remaining "完整食谱 Full recipe" posts (/home/claude/ig/todo.json, index 0–72) into recipe JSON files,
with nutrition, lighter versions where needed, an AI cover each, then publish to the same artifact.

Artifact: slug 73c12425-1c8d-4b7a-9b94-0971bbdce286 (https://claude.ai/artifact/FJ3XRsXndrSFG9uoCXXYQ5). Publish with
publish_files mode "patch": index.html + any new covers/<id>.jpg. Keep base_version = last publish result's version.

## Per batch (~10 recipes)
1. Read captions: built-in browser tab on instagram.com (tabId "seed"), SPA nav via history.pushState + popstate,
   read <main> innerText caption (between first and second time-stamp lines). Site access for instagram.com is persistent.
2. Write recipes/<id>.json (schema below). Steps paraphrased in Chinese, own words. Ingredients keep the original units.
3. `python3 build2.py` → prints NEEDS LIGHT / LIGHT STILL HIGH; add/adjust "light" until fixed. Add missing foods to nutdb.py.
4. Covers: Figma file 7gEN9dM5A4224EPYNClLCG, session 1835adb9-e824-46ef-a76c-4b663d1b2304, generate_image 1536×1024,
   same style suffix (matte cream ceramic, warm beige linen, soft window light from left, warm muted palette, no text/hands).
   Check thumbnail matches recipe. Capture: browser tab on figma.com file, resize_window 1200×800, JS __show(asset) + __quad(q)
   for q=0..3, screenshot scale 1 each (files land in /tmp/claude-tool-results/.../*.jpg), stitch 2×2 → 1500×1000 JPEG q82
   into covers/<id>.jpg. Reset viewport to desktop when done.
5. build2.py, quick check, publish; copy covers to G:\My Drive\AI\Agent\05-app-design-agent\deliverables\home-food-cooking-app\covers.
6. Append batch line below.

## Recipe JSON (non-fixed)
{"id","zh","en","cuisine","type":"M|B|S|D|K","creator","url","src":shortcode,"base":servings,"time","blurb","basenote"?,
 "hero":[3 ingredient keys], "bakery"?:true,
 "orig":{"groups":[[group,[[key,name,qty|null,unit,aisle,flags]]]],"steps":[...],"nnote":"...",
         "calc":{"items":[[nutdb key, grams]...],"div":servings,"plate":[[key,grams per person]...],"alt":{...overrides for high estimate}}},
 "light"?:{same + "changes":[[what, change, why]]}}
aisle: veg meat dairy grain pantry other. flags: 'a' assumption, 'x' not bought, '|note'.
Rule: meals (M,B) over 650 kcal/person, or range crossing 650 → lighter version (≤650), keep flavour sources, cut oil/cream/refined
starch, add protein + veg. D/K/S → status 'na' (no 650 rule). Bakery exempt.
Icons: map new ingredient keys in icons-extra.js HF_ICON (fallback bowl icon exists).

## Done
- Pilot 5 (fixed JSON): martini-pasta, lemongrass-chicken, gochujang-udon, steamed-fish, chimichurri-wrap.

## Fitness decisions heard (2026-11-18, for DECISIONS v0.3)
- User has Oura membership; boyfriend wears Apple Watch, may buy Oura later.
- Plan told to user: Apple Health via iOS Shortcuts for both; Oura API (OAuth2) for user's Readiness/Sleep score/HRV.
- Batch 1 (todo 0–9): yogurt-pasta, pork-soba-salad, miso-eggs-rice, cauli-sushi-rolls, peanut-chicken-ramen, greek-chicken-rice,
  lasagna-soup, lemon-meatball-rice (cover regenerated: meatballs only), churro-toast, carbonara-tteokbokki. Script: batches/b01.py
  Published version 1795024456-6663 (15 recipes, all with covers).
- Batch 2 (todo 10–19): kimchi-shrimp-kelp-noodles, meatball-glass-noodle-soup, taco-bowl, chicken-potato-bowl, burger-bowl, fajita-bowl
  (4 bowls from one post; covers = quadrants of one image), ube-matcha-freddo, longan-date-milk, shrimp-kelp-japchae, crispy-chilli-beef,
  buffalo-chicken, egg-cottage-wraps, lemon-turmeric-bombs. Script batches/b02.py. Status now uses value rounded to 10.
  Published version 1795024934-e6ff (28 recipes).

## Batch 3 done (todo 20–29)
braised-beef-noodle-soup, tj-shrimp-scampi-pasta, butternut-gnocchi, gyeran-jjim(S), red-curry-salmon, tomato-egg, peking-chicken, three-cup-chicken, shrimp-toast(S), matcha-latte-cookies(D bakery).
Published version 1795025530-7850 (38 recipes, 38 covers). Next: batch 4 = todo 30–39.
Check script: /tmp/chk.py (playwright; clicks .card[data-id], checks '开火' text, pageerror, broken imgs) — recreate if /tmp wiped.

## Batch 4 done (todo 30–39)
mango-coconut-smoothie(K), tres-leches-tiramisu(D), chicken-masala-burgers, teriyaki-salmon(+light 640), panzanella-burrata, mayak-eggs(S), spicy-wontons(S), surf-turf-fried-rice(+light 630), mango-tiramisu(D), mayak-eggs-easy(S).
Published version 1795026043-9e4e (48 recipes, 48 covers). Next: batch 5 = todo 40–49. Icon check: node /tmp/icons.js (prints keys falling back to bowl).

## Batch 5 done (todo 40–49)
honey-chipotle-quesadillas, honey-soy-chicken-bowl(+light ~600), mango-sago(D), crispy-roast-potatoes(S), rice-cooker-bibimbap, tandoori-sliders, lemongrass-chicken-airfryer, shrimp-hand-rolls, summer-pasta(+light 570), mediterranean-chicken-bowl.
Published version 1795026503-25f4 (58 recipes). Next: batch 6 = todo 50–59.
IG caption helpers: if __caps missing after reload, redefine (__parse finds lines matching /^\d+[smhdw]$/; caption between 1st ts and 2nd ts-2).

## Batch 6 done (todo 50–59)
avocado-sushi-boats, dumpling-salad(+light 600), thai-basil-chicken, anatolian-roast-chicken(+light 500), blackened-salmon, soup-dumplings-miso, steamed-garlic-prawn-noodles, pad-see-ew(+light ~630), mango-chia-pudding(D), yogurt-cheesecake(D).
anatolian cover: blurred embossed text on skillet handle (soft ellipse 872,760,1018,822).
Published version 1795026956-6f4c (68 recipes). Next: batch 7 = todo 60–72 (13 left).

## Batch 7 done (todo 60–72) — ALL FULL RECIPES DONE
81 recipes, 81 covers, 32 with lighter versions, all light ≤650. Published 1795027662-7dcd. tab-2 viewport reset to desktop.
Next: backup to G drive (covers + source zip), then DECISIONS_AND_PLAN v0.3.
Backup done: 76 new covers + home-food-app-source.zip + home-food-preview.html committed to G:\...\home-food-cooking-app\ (pilot 5 covers were already there). Next: DECISIONS_AND_PLAN v0.3 (needs user confirm).

## 2026-11-18 · English version (Phase 3b)
- English for all 81 recipes: names, ingredients, notes, steps, the lighter version's changes, and nutrition notes (i18n/dict_en.json 897 entries + i18n/e1–e7.txt → long_en.json).
- The app has a 中文 / EN toggle in the top right of every page; the choice is remembered. Search finds dishes in either language.
- Units in English: cloves, slices, cans, and so on; 适量 → to taste.
- Merged the 粤式 cuisine into 粤菜 (both were "Cantonese" in English).
- Checked: all 81 recipes open in both languages, no errors, no broken images, no Chinese left in the English pages (except the 中文 toggle itself).
- Next: Phase 4, accounts and sync. Waiting on the hosting decision.
