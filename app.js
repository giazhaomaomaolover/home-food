const STATUS = { ok: ['ok', '650 以内'], maybe: ['maybe', '可能超 650'], over: ['over', '超过 650'] };
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const byId = id => RECIPES.find(r => r.id === id);

const DEFAULT_PLAN = [
  { id: 'lemongrass-chicken', ver: 'light', servings: 2, day: 0 },
  { id: 'gochujang-udon', ver: 'light', servings: 2, day: 1 },
  { id: 'steamed-fish', ver: 'light', servings: 2, day: 2 },
  { id: 'chimichurri-wrap', ver: 'orig', servings: 2, day: 3 },
  { id: 'martini-pasta', ver: 'orig', servings: 2, day: 5 },
];
function load(k, d) { try { const v = localStorage.getItem('hf-' + k); return v ? JSON.parse(v) : d; } catch (e) { return d; } }
function save(k, v) { try { localStorage.setItem('hf-' + k, JSON.stringify(v)); } catch (e) { /* storage unavailable: keep in memory */ } }

const S = {
  tab: 'cook', recipe: null, ver: 'orig', servings: 2, addDay: 0, added: '',
  plan: load('plan', DEFAULT_PLAN), checked: load('checked', {}), range: 'week',
};
function persist() { save('plan', S.plan); save('checked', S.checked); }

function pill(status) { const [c, t] = STATUS[status]; return `<span class="pill ${c}">${t}</span>`; }

function viewCook() {
  const cards = RECIPES.map(r => {
    const o = r.versions.orig, l = r.versions.light;
    return `<button class="card rcard" data-act="open" data-id="${r.id}">
      <div><div class="name">${esc(r.zh)}</div><div class="en">${esc(r.en)}</div></div>
      <div class="kcal"><b>${o.n.kcal}</b><span>kcal / 人</span></div>
      <div class="meta"><span>${r.cuisine}</span><span>${r.time}</span>${pill(o.status)}${l ? `<span class="pill lite">减脂版 ${l.n.kcal}</span>` : ''}</div>
    </button>`;
  }).join('');
  return `<header class="top"><div style="flex:1"><h1>食谱</h1><div class="sub">样稿 5 道，来自你的 Instagram Home Food 收藏夹</div></div></header>
  <main>${cards}
  <p class="note">kcal 是每人一餐的估算，含主食和配菜。超过或可能超过 650 的正餐都有减脂版，原版保留不变。</p></main>`;
}

function viewRecipe() {
  const r = byId(S.recipe), hasLight = !!r.versions.light;
  const verKey = hasLight ? S.ver : 'orig', v = r.versions[verKey];
  const groups = scaled(r, verKey, S.servings);
  const ing = groups.map(([g, rows]) => `<h3>${esc(g)}</h3><ul class="ing">${rows.map(it => `
      <li><span>${esc(it.name)}${it.assume ? '<span class="assume">假设</span>' : ''}</span><span class="q">${fmtQty(it.q, it.u)}</span>
      ${it.note ? `<span class="n2">${esc(it.note)}</span>` : ''}</li>`).join('')}</ul>`).join('');
  const steps = v.steps.map(s => `<li><span>${esc(s)}</span></li>`).join('');
  const changes = verKey === 'light' ? `<section class="card"><h2>减脂版改了什么</h2>
      <table class="chg">${v.changes.map(([a, b, c]) => `<tr><td>${esc(a)}</td><td>${esc(b)}${c ? `<span class="why">${esc(c)}</span>` : ''}</td></tr>`).join('')}</table></section>` : '';
  const n = v.n;
  const nnote = verKey === 'orig' ? (v.nnote || '') : '';
  return `<header class="top"><button class="back" data-act="back" aria-label="返回食谱">‹ 食谱</button><div style="flex:1"><h1>${esc(r.zh)}</h1><div class="sub">${esc(r.en)} · ${r.cuisine} · ${r.time}</div></div></header>
  <main>
    <p style="margin:0">${esc(r.blurb)} <span class="note">来源 <a href="${r.url}">${esc(r.creator)}</a></span></p>
    <div class="card" style="display:flex;flex-direction:column;gap:10px">
      ${hasLight ? `<div class="row"><span class="label">版本</span><div class="seg" role="group" aria-label="版本">
        <button data-act="ver" data-v="orig" aria-pressed="${verKey === 'orig'}">原版</button>
        <button data-act="ver" data-v="light" aria-pressed="${verKey === 'light'}">减脂版</button></div></div>` : '<div class="row"><span class="label">版本</span><span class="note">只有原版：650 以内，不需要减脂版</span></div>'}
      <div class="row"><span class="label">份数</span><div class="seg" role="group" aria-label="份数">
        ${[1, 2, 4].map(s => `<button data-act="serv" data-s="${s}" aria-pressed="${S.servings === s}">${s} 人份</button>`).join('')}</div></div>
    </div>
    <div class="nut" aria-label="每人营养估算">
      <div><b>${n.kcal}</b><span>kcal / 人</span></div><div><b>${n.P}</b><span>蛋白质 g</span></div>
      <div><b>${n.C}</b><span>碳水 g</span></div><div><b>${n.F}</b><span>脂肪 g</span></div><div><b>${n.Fib}</b><span>纤维 g</span></div>
    </div>
    <div class="row">${pill(v.status)}<span class="note">${esc(nnote)}</span></div>
    ${changes}
    <section class="card"><h2>食材 · ${S.servings} 人份</h2>
      <p class="note" style="margin:4px 0 0">原文是 ${r.base} 人份，按比例换算，单位跟原文。${r.basenote ? esc(r.basenote) : ''}${S.servings > r.base ? '盐、辣酱这类调味放大后先少放再尝。' : ''}</p>
      ${ing}</section>
    <section class="card"><h2>步骤</h2><ol class="steps" style="margin-top:10px">${steps}</ol></section>
    <section class="card" style="display:flex;flex-direction:column;gap:10px"><h2>加入本周计划</h2>
      <div class="days" role="group" aria-label="选哪天">${DAYS.map((d, i) => `<button data-act="day" data-d="${i}" aria-pressed="${S.addDay === i}">${d}</button>`).join('')}</div>
      <button class="primary" data-act="add">加入${DAYS[S.addDay]} · ${verKey === 'light' ? '减脂版' : '原版'} · ${S.servings} 人份</button>
      ${S.added ? `<span class="toast" role="status">${esc(S.added)}</span>` : ''}
    </section>
  </main>`;
}

function viewPlan() {
  const days = DAYS.map((d, i) => {
    const items = S.plan.map((e, idx) => ({ e, idx })).filter(x => x.e.day === i);
    const list = items.length ? items.map(({ e, idx }) => {
      const r = byId(e.id), v = r.versions[e.ver] || r.versions.orig;
      return `<div class="card entry"><div><div class="t">${esc(r.zh)}</div><div class="s">${e.ver === 'light' ? '减脂版' : '原版'} · ${v.n.kcal} kcal / 人</div></div>${pill(v.status)}
        <div class="ctl"><div class="seg" role="group" aria-label="份数">${[1, 2, 4].map(s => `<button data-act="pserv" data-i="${idx}" data-s="${s}" aria-pressed="${e.servings === s}">${s} 人</button>`).join('')}</div>
        ${r.versions.light ? `<button class="ghost" data-act="pver" data-i="${idx}">换成${e.ver === 'light' ? '原版' : '减脂版'}</button>` : ''}
        <button class="ghost" data-act="pdel" data-i="${idx}" aria-label="从计划里删除${esc(r.zh)}">删除</button></div></div>`;
    }).join('') : '<div class="empty">没安排</div>';
    return `<section class="day"><div class="dname">${d}${i >= 5 ? ' · 周末' : ''}</div>${list}</section>`;
  }).join('');
  return `<header class="top"><div style="flex:1"><h1>本周</h1><div class="sub">每道菜可以单独选份数和版本，采购单跟着变</div></div></header>
  <main>${days}<p class="note">这里先做晚餐一格。早餐、午餐、剩菜和外食的格子，等第一版再加。</p></main>`;
}

function planInRange() {
  return S.plan.filter(e => S.range === 'week' || (S.range === 'weekday' ? e.day < 5 : e.day >= 5));
}
function viewShop() {
  const list = shoppingList(planInRange());
  const order = ['veg', 'meat', 'dairy', 'grain', 'pantry', 'other'];
  let total = 0, done = 0;
  const sections = order.filter(a => list[a]).map(a => {
    const rows = list[a].map(it => {
      total++; const id = 'c-' + it.key; const on = !!S.checked[it.key]; if (on) done++;
      return `<li class="${on ? 'done' : ''}"><input type="checkbox" id="${id}" data-act="check" data-k="${it.key}" ${on ? 'checked' : ''}>
        <label for="${id}" class="nm">${esc(it.name)}</label><span class="q">${esc(it.qty)}</span>
        <span class="n2">${esc(it.uses.join('、'))}</span></li>`;
    }).join('');
    return `<section class="card"><h2>${AISLES[a]}</h2>${a === 'pantry' ? '<p class="note" style="margin:2px 0 0">常备品：买之前先看看家里有没有。</p>' : ''}<ul class="ing shop">${rows}</ul></section>`;
  }).join('');
  const n = planInRange().length;
  return `<header class="top"><div style="flex:1"><h1>采购单</h1><div class="sub">${n} 道菜 · ${total} 项 · 已买 ${done}</div></div></header>
  <main>
    <div class="seg" role="group" aria-label="采购范围" style="align-self:flex-start">
      ${[['week', '全周'], ['weekday', '工作日'], ['weekend', '周末']].map(([k, t]) => `<button data-act="range" data-r="${k}" aria-pressed="${S.range === k}">${t}</button>`).join('')}</div>
    ${sections || '<div class="card empty">这个范围里还没安排菜。去「本周」加几道。</div>'}
    <p class="note">同一种食材、同一种单位会自动加在一起；勺和杯会换算合并，但不会把体积换成重量。米饭按生米算。</p>
  </main>`;
}

function tabs() {
  const t = [['cook', '食谱', ''], ['plan', '本周', S.plan.length], ['shop', '采购', '']];
  return `<nav class="tabs" aria-label="主导航">${t.map(([k, name, b]) => `<button data-act="tab" data-t="${k}" ${S.tab === k ? 'aria-current="page"' : ''}>${name}${b ? `<span class="badge">${b}</span>` : ''}</button>`).join('')}</nav>`;
}

function render() {
  const body = S.tab === 'cook' ? (S.recipe ? viewRecipe() : viewCook()) : S.tab === 'plan' ? viewPlan() : viewShop();
  document.getElementById('app').innerHTML = body + tabs();
}

document.addEventListener('click', ev => {
  const b = ev.target.closest('[data-act]'); if (!b || b.dataset.act === 'check') return;
  const a = b.dataset.act, scrollTop = a === 'open' || a === 'back' || a === 'tab';
  if (a === 'open') { const r = byId(b.dataset.id); S.recipe = r.id; S.ver = r.versions.light ? 'light' : 'orig'; S.servings = 2; S.added = ''; }
  if (a === 'back') S.recipe = null;
  if (a === 'tab') { S.tab = b.dataset.t; if (S.tab === 'cook') S.recipe = null; }
  if (a === 'ver') { S.ver = b.dataset.v; S.added = ''; }
  if (a === 'serv') { S.servings = +b.dataset.s; S.added = ''; }
  if (a === 'day') { S.addDay = +b.dataset.d; S.added = ''; }
  if (a === 'add') {
    const r = byId(S.recipe), ver = r.versions.light ? S.ver : 'orig';
    S.plan.push({ id: r.id, ver, servings: S.servings, day: S.addDay });
    S.added = `已加入${DAYS[S.addDay]}，采购单已更新。`;
  }
  if (a === 'pserv') S.plan[+b.dataset.i].servings = +b.dataset.s;
  if (a === 'pver') { const e = S.plan[+b.dataset.i]; e.ver = e.ver === 'light' ? 'orig' : 'light'; }
  if (a === 'pdel') S.plan.splice(+b.dataset.i, 1);
  if (a === 'range') S.range = b.dataset.r;
  persist(); render();
  if (scrollTop) window.scrollTo(0, 0);
});
document.addEventListener('change', ev => {
  const c = ev.target.closest('[data-act="check"]'); if (!c) return;
  if (c.checked) S.checked[c.dataset.k] = true; else delete S.checked[c.dataset.k];
  persist(); render();
});
render();
