let LANG = 'en';
// saved choice first; English for anyone who hasn't picked
let LANG_SAVED = null; try { LANG_SAVED = JSON.parse(localStorage.getItem('hf2-lang')); } catch (e) { /* none */ }
LANG = LANG_SAVED || 'en';
const AISLES_I = {
  zh: { veg: '蔬果', meat: '肉蛋海鲜', dairy: '乳制品', grain: '主食', pantry: '调味与常备', other: '其他' },
  en: { veg: 'Produce', meat: 'Meat, eggs & seafood', dairy: 'Dairy', grain: 'Grains & staples', pantry: 'Pantry & seasonings', other: 'Other' },
};
const DAYS_I = { zh: ['周一', '周二', '周三', '周四', '周五', '周六', '周日'], en: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'] };
const DAYS_LONG_EN = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'];
const aisleName = a => AISLES_I[LANG][a];
const dayName = i => DAYS_I[LANG][i];
// Chinese count units -> English [one, many]; blank means just the number ("2 eggs")
const UNIT_EN = { '大块': ['large piece', 'large pieces'], '头': ['head', 'heads'], '颗': ['', ''], '小把': ['small handful', 'small handfuls'], '瓣': ['clove', 'cloves'],
  '袋': ['bag', 'bags'], '片': ['slice', 'slices'], '朵': ['floret', 'florets'], '张': ['', ''], '棵': ['head', 'heads'], '寸': ['inch', 'inches'], '份': ['portion', 'portions'],
  '盒': ['pack', 'packs'], '包': ['pack', 'packs'], '罐': ['can', 'cans'], '个': ['', ''], '根': ['', ''], '把': ['handful', 'handfuls'], '粒': ['', ''], '只': ['', ''],
  '球': ['ball', 'balls'], '块': ['piece', 'pieces'] };
const TO_TASTE = () => LANG === 'en' ? 'to taste' : '适量';
function withUnit(n, u, q) {
  let lab = u || '';
  if (LANG === 'en' && UNIT_EN[lab]) lab = UNIT_EN[lab][q > 1.01 ? 1 : 0];
  return n + (lab ? ' ' + lab : '');
}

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
  if (q == null) return TO_TASTE();
  if (u === 'tsp' && q >= 3) { q = q / 3; u = 'tbsp'; }
  if (u === 'tbsp' && q >= 4) { q = q / 16; u = 'cup'; }
  if (COUNT.includes(u) && q >= 3) return withUnit(Math.round(q), u, q);
  // weights: small amounts in pounds rounded to ¼ lb hid the difference between 2 and 4 servings;
  // show ounces under a pound, and grams alongside so it reads the same in any kitchen
  if (u === 'lb' || u === 'oz') {
    const g = Math.round(q * (u === 'lb' ? 453.6 : 28.35) / 5) * 5, oz = u === 'lb' ? q * 16 : q;
    const main = u === 'lb' && q >= 1 ? fracStr(q, [4, 3]) + ' lb' : (oz >= 10 ? Math.round(oz) : Math.round(oz * 2) / 2) + ' oz';
    return `${main} (${g} g)`;
  }
  if (VOL.includes(u)) return withUnit(fracStr(q, [4, 3]), u, q);
  if (COUNT.includes(u)) return withUnit(fracStr(q, [2, 3]), u, q);
  if (u === 'g' || u === 'ml') return (q >= 20 ? Math.round(q / 5) * 5 : Math.round(q)) + ' ' + u;
  return withUnit(Math.round(q * 10) / 10, u, q);
}
function parseFlags(f) {
  const [flags, note] = (f || '').split('|');
  return { assume: (flags || '').includes('a'), skip: (flags || '').includes('x'), note: note || '' };
}
function scaled(recipe, verKey, servings) {
  const vk = recipe.versions[verKey] ? verKey : 'orig';
  const v = LANG === 'en' ? recipe.i18n.en.v[vk] : recipe.versions[vk];
  const k = servings / recipe.base;
  return v.groups.map(([g, rows]) => [g, rows.map(([key, name, q, u, aisle, f]) => ({
    key, name, q: q == null ? null : q * k, u, aisle, ...parseFlags(f),
  }))]);
}
function shopName(n) { return LANG === 'en' ? n.split(', ')[0].replace(/\s*\([^)]*\)$/, '') : n.split('，')[0].replace(/（[^）]*）$/, ''); }
// Merge plan entries into a shopping list: same key + same unit adds up; different units stay side by side.
function shoppingList(plan) {
  const map = new Map();
  for (const e of plan) {
    const r = RECIPES.find(x => x.id === e.id);
    for (const [, rows] of scaled(r, e.ver, e.servings)) {
      for (const it of rows) {
        if (it.skip) continue;
        const k = it.key;
        if (!map.has(k)) map.set(k, { key: k, name: shopName(it.name), aisle: it.aisle, parts: new Map(), uses: new Set() });
        const m = map.get(k);
        // tsp / tbsp / cup are one volume: add them up in tsp (no volume-to-weight conversion)
        const TSP = { tsp: 1, tbsp: 3, cup: 48 };
        const pk = TSP[it.u] ? 'vol' : (it.u || '_');
        const qq = it.q == null ? null : (TSP[it.u] ? it.q * TSP[it.u] : it.q);
        const prev = m.parts.get(pk);
        if (qq == null) { if (!prev) m.parts.set(pk, null); }
        else m.parts.set(pk, (prev || 0) + qq);
        m.uses.add(LANG === 'en' ? r.en : r.zh);
      }
    }
  }
  const out = {};
  for (const m of map.values()) {
    const qty = [...m.parts.entries()].sort((x, y) => (x[1] == null) - (y[1] == null)).map(([u, q]) => {
      if (u !== 'vol') return fmtQty(q, u === '_' ? '' : u);
      if (q == null) return TO_TASTE();
      if (q >= 12) return fmtQty(q / 48, 'cup');
      if (q >= 3) return fmtQty(q / 3, 'tbsp');
      return fmtQty(q, 'tsp');
    }).join(' + ');
    (out[m.aisle] = out[m.aisle] || []).push({ key: m.key, name: m.name, qty, uses: [...m.uses] });
  }
  return out;
}

