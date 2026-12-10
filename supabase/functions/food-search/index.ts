// food-search: free food lookup for the food log.
//   {q: "greek yogurt"}  -> USDA FoodData Central (generic and branded foods) + Open Food Facts (packaged foods)
//   {barcode: "0123..."} -> Open Food Facts product by barcode
// Nutrition is returned per 100 g, plus a serving size when the source has one.
import { createClient } from 'npm:@supabase/supabase-js@2';

const CORS = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': 'authorization, x-client-info, apikey, content-type', 'Access-Control-Allow-Methods': 'POST, OPTIONS' };
const json = (b: unknown, status = 200) => new Response(JSON.stringify(b), { status, headers: { ...CORS, 'Content-Type': 'application/json' } });
const UA = { 'User-Agent': 'HomeFood/1.0 (private household app)' };
const r1 = (x: unknown) => (x === null || x === undefined || isNaN(Number(x)) ? null : Math.round(Number(x) * 10) / 10);

type Food = { source: string; id: string; name: string; brand: string; per100: { kcal: number | null; P: number | null; C: number | null; F: number | null }; serving: { label: string; grams: number } | null };

function fromOff(p: Record<string, any>, lang: string): Food | null {
  const n = p.nutriments || {};
  const kcal = n['energy-kcal_100g'] ?? (n['energy_100g'] ? n['energy_100g'] / 4.184 : null);
  if (kcal === null || kcal === undefined) return null;
  const name = (lang === 'zh' && (p.product_name_zh || p.product_name_zh_CN)) || p.product_name_en || p.product_name || p.generic_name || '';
  if (!name) return null;
  const sq = Number(p.serving_quantity);
  return { source: 'off', id: String(p.code || p._id || name), name, brand: String(p.brands || '').split(',')[0].trim(),
    per100: { kcal: r1(kcal), P: r1(n.proteins_100g), C: r1(n.carbohydrates_100g), F: r1(n.fat_100g) },
    serving: sq > 0 ? { label: String(p.serving_size || `${sq} g`), grams: sq } : null };
}

function fromUsda(f: Record<string, any>): Food | null {
  const get = (...ids: number[]) => { for (const id of ids) { const x = (f.foodNutrients || []).find((n: any) => n.nutrientId === id && n.unitName !== 'kJ'); if (x) return x.value; } return null; };
  const kcal = get(1008, 2047, 2048);
  if (kcal === null) return null;
  const unit = String(f.servingSizeUnit || '').toLowerCase();
  const grams = (unit === 'g' || unit === 'grm' || unit === 'ml' || unit === 'mlt') && f.servingSize ? Number(f.servingSize) : 0;
  const name = String(f.description || '').toLowerCase().replace(/(^|[\s,(])\S/g, (s: string) => s.toUpperCase());
  return { source: 'usda', id: String(f.fdcId), name, brand: String(f.brandName || f.brandOwner || ''),
    per100: { kcal: r1(kcal), P: r1(get(1003)), C: r1(get(1005)), F: r1(get(1004)) },
    serving: grams > 0 ? { label: f.householdServingFullText ? `${f.householdServingFullText} (${Math.round(grams)} g)` : `${Math.round(grams)} g`, grams } : null };
}


// common Chinese food words -> English, because the free databases are in English
const ZH: Record<string, string> = {"米饭": "rice white cooked", "白米饭": "rice white cooked", "糙米饭": "brown rice cooked", "糙米": "brown rice cooked", "粥": "rice porridge", "白粥": "rice congee", "面条": "noodles cooked", "意面": "pasta cooked", "拉面": "ramen noodles", "乌冬": "udon noodles", "米粉": "rice noodles cooked", "荞麦面": "soba noodles cooked", "面包": "bread", "全麦面包": "whole wheat bread", "吐司": "white bread toast", "贝果": "bagel", "馒头": "steamed bun", "包子": "steamed bun pork", "饺子": "dumplings pork", "燕麦": "oats rolled", "燕麦片": "oatmeal", "麦片": "granola", "鸡蛋": "egg whole", "水煮蛋": "egg hard boiled", "煎蛋": "egg fried", "蛋白": "egg white", "鸡胸肉": "chicken breast cooked", "鸡胸": "chicken breast cooked", "鸡腿": "chicken thigh cooked", "鸡肉": "chicken cooked", "牛肉": "beef cooked", "牛排": "beef steak cooked", "猪肉": "pork cooked", "五花肉": "pork belly", "三文鱼": "salmon cooked", "鲑鱼": "salmon cooked", "金枪鱼": "tuna", "虾": "shrimp cooked", "虾仁": "shrimp cooked", "豆腐": "tofu firm", "嫩豆腐": "tofu silken", "牛奶": "milk 2%", "脱脂牛奶": "milk nonfat", "全脂牛奶": "milk whole", "豆浆": "soy milk", "燕麦奶": "oat milk", "杏仁奶": "almond milk", "酸奶": "yogurt plain", "希腊酸奶": "greek yogurt plain", "奶酪": "cheese cheddar", "芝士": "cheese cheddar", "拿铁": "latte", "咖啡": "coffee brewed", "美式": "coffee americano", "卡布奇诺": "cappuccino", "奶茶": "bubble tea milk tea", "可乐": "cola", "果汁": "orange juice", "橙汁": "orange juice", "啤酒": "beer", "红酒": "red wine", "香蕉": "banana", "苹果": "apple", "橙子": "orange", "草莓": "strawberries", "蓝莓": "blueberries", "葡萄": "grapes", "芒果": "mango", "西瓜": "watermelon", "牛油果": "avocado", "梨": "pear", "桃子": "peach", "猕猴桃": "kiwi", "西兰花": "broccoli cooked", "菠菜": "spinach", "生菜": "lettuce", "黄瓜": "cucumber", "番茄": "tomato", "西红柿": "tomato", "胡萝卜": "carrot", "土豆": "potato baked", "红薯": "sweet potato baked", "玉米": "corn sweet", "蘑菇": "mushrooms", "沙拉": "salad green", "花生": "peanuts", "花生酱": "peanut butter", "杏仁": "almonds", "核桃": "walnuts", "坚果": "mixed nuts", "巧克力": "chocolate", "黑巧克力": "dark chocolate", "饼干": "cookies", "薯片": "potato chips", "冰淇淋": "ice cream", "蛋糕": "cake", "蛋白粉": "protein powder whey", "蛋白棒": "protein bar", "能量棒": "granola bar", "汉堡": "hamburger", "披萨": "pizza", "薯条": "french fries", "寿司": "sushi", "炒饭": "fried rice", "三明治": "sandwich", "卷饼": "burrito", "墨西哥卷": "taco", "橄榄油": "olive oil", "黄油": "butter", "蜂蜜": "honey", "糖": "sugar", "米": "rice white cooked"};
function toEnglish(q: string) {
  if (!/[\u4e00-\u9fff]/.test(q)) return q;
  if (ZH[q]) return ZH[q];
  let rest = q; const parts: string[] = [];
  for (const k of Object.keys(ZH).sort((a, b) => b.length - a.length)) if (rest.includes(k)) { parts.push(ZH[k]); rest = rest.split(k).join(' '); }
  const latin = rest.replace(/[\u4e00-\u9fff]/g, ' ').trim();
  return [...parts, latin].filter(Boolean).join(' ') || q;
}

async function getJson(url: string, init?: RequestInit) {
  const ctl = new AbortController(); const tm = setTimeout(() => ctl.abort(), 8000);
  try { const r = await fetch(url, { ...init, signal: ctl.signal, headers: { ...UA, ...(init?.headers || {}) } }); return r.ok ? await r.json() : null; }
  catch { return null; } finally { clearTimeout(tm); }
}

Deno.serve(async (req) => {
  if (req.method === 'OPTIONS') return new Response('ok', { headers: CORS });
  const pub = JSON.parse(Deno.env.get('SUPABASE_PUBLISHABLE_KEYS') || '{}').default || Deno.env.get('SUPABASE_ANON_KEY')!;
  const uc = createClient(Deno.env.get('SUPABASE_URL')!, pub, { global: { headers: { Authorization: req.headers.get('Authorization') || '' } } });
  const { data: u } = await uc.auth.getUser();
  if (!u?.user) return json({ error: 'not_signed_in' }, 401);

  let body: { q?: string; barcode?: string; lang?: string };
  try { body = await req.json(); } catch { return json({ error: 'bad_request' }, 400); }
  const lang = body.lang === 'en' ? 'en' : 'zh';

  if (body.barcode) {
    const code = String(body.barcode).replace(/\D/g, '');
    if (code.length < 6) return json({ error: 'bad_barcode' }, 400);
    const d = await getJson(`https://world.openfoodfacts.org/api/v2/product/${code}.json?fields=code,product_name,product_name_en,product_name_zh,generic_name,brands,nutriments,serving_size,serving_quantity`);
    const food = d && d.product ? fromOff({ ...d.product, code }, lang) : null;
    return json(food ? { results: [food] } : { results: [], error: 'not_found' });
  }

  const asked = String(body.q || '').trim().slice(0, 80);
  const q = toEnglish(asked);
  if (asked.length < 1) return json({ results: [] });
  const key = Deno.env.get('USDA_API_KEY') || 'DEMO_KEY';
  const [usda, off] = await Promise.all([
    getJson(`https://api.nal.usda.gov/fdc/v1/foods/search?api_key=${key}`, { method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ query: q, pageSize: 12, dataType: ['Foundation', 'SR Legacy', 'Survey (FNDDS)', 'Branded'] }) }),
    getJson(`https://world.openfoodfacts.org/cgi/search.pl?search_terms=${encodeURIComponent(q)}&search_simple=1&action=process&json=1&page_size=10&fields=code,product_name,product_name_en,product_name_zh,generic_name,brands,nutriments,serving_size,serving_quantity`),
  ]);
  const a = ((usda && usda.foods) || []).map(fromUsda).filter(Boolean) as Food[];
  const b = ((off && off.products) || []).map((p: any) => fromOff(p, lang)).filter(Boolean) as Food[];
  // generic USDA foods first, then packaged products; drop exact duplicates
  const seen = new Set<string>(); const results: Food[] = [];
  for (const f of [...a.filter((x) => !x.brand), ...b, ...a.filter((x) => x.brand)]) {
    const k = (f.name + '|' + f.brand).toLowerCase(); if (seen.has(k)) continue; seen.add(k); results.push(f);
  }
  return json({ results: results.slice(0, 20), searched: q, sources: { usda: !!usda, off: !!off } });
});
