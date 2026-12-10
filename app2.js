const STATUS_I = {
  zh: { ok: '650 以内', maybe: '可能超 650', over: '超过 650', na: '非正餐' },
  en: { ok: 'Under 650', maybe: 'May top 650', over: 'Over 650', na: 'Not a main meal' },
};
const TYPES_I = {
  zh: { M: '正餐', B: '早餐', S: '小吃小菜', D: '甜点', K: '饮品' },
  en: { M: 'Main', B: 'Breakfast', S: 'Snack & side', D: 'Dessert', K: 'Drink' },
};
const typeName = k => TYPES_I[LANG][k] || '';
const ser = s => s === 1 ? '1 serving' : s + ' servings';
const T = {
  zh: {
    title: 'HomeState', brandSub: '我们俩的吃、动、身体 · OUR HOME', search: '搜索食谱', ph: '菜名或食材，比如 虾、香茅', byType: '按类型', byCuisine: '按菜系',
    all: '全部', allTypes: '全部类型', allCuisines: '全部菜系', low: '650 以内', lowCarb: '低碳水', lowFat: '低脂', byNut: '按营养', count: (n, t) => `${n} 道菜${n < t ? `（共 ${t} 道）` : ''}`,
    empty: '没有找到。换个菜名或食材试试。', footCook: 'kcal 是每人一餐的估算，含主食和配菜。超过或可能超过 650 的正餐都有减脂版，原版保留不变。营养筛选按原版或减脂版任一达到就算：650 以内只看正餐和早餐；低碳水是碳水占热量 26% 以下；低脂是脂肪占热量 30% 以下。',
    pp: 'kcal / 人', lightN: k => `减脂版 ${k}`, alt: n => `${n}的成品示意图`, ai: 'AI 示意图', noCover: '封面待补',
    back: '‹ 全部食谱', addWeek: '加入本周 →', saveL: '收藏', source: (a, ig) => ig ? `来源 ${a} 的 Instagram` : `来源 ${a}`,
    version: '版本', orig: '原版', light: '减脂版', onlyOrig: '只有原版：650 以内，不需要减脂版', servings: '份数', nServ: s => `${s} 人份`, nPpl: s => `${s} 人`,
    nutAria: '每人营养估算', P: '蛋白质 g', C: '碳水 g', F: '脂肪 g', Fib: '纤维 g', kept: '原版保留不变，随时可以切回去。',
    chgEyebrow: 'Lighter · 减脂版改了什么', s1: '01 / Get ready · 准备', ing: '食材',
    prepLine: (rd, tot, base, sv) => `${rd} / ${tot} 样已备好 · 原文 ${base} 人份，现在按 ${sv} 人份换算，单位跟原文。`, tasteUp: ' 调味放大后先少放再尝。',
    ready: n => `备好 ${n}`, assume: '假设', s2: '02 / At the stove · 开火', steps: '步骤', s3: '03 / Plan · 安排', addTitle: '加入本周', pickDay: '选哪天', addFab: '加入本周', addedFab: d => `已加入${d}`, pickDayQ: '加到哪一天？', nDish: n => `${n} 道`, planCancelS: '取消',
    addBtn: (d, v, s) => `加入${d} · ${v} · ${s} 人份`, added: d => `已加入${d}，采购单已更新。`,
    planEyebrow: 'This week · 本周', planH: '一周晚饭', planSub: '每道菜单独选份数和版本，采购单跟着变。', switchTo: v => `换成${v}`, del: '删除',
    delAria: n => `从计划里删除${n}`, none: '没安排', weekend: ' · 周末', planFoot: '剩菜和外食不进采购单。外食那天可以在下面的「记一餐」里拍照或手动记一笔。', addLo: '+ 剩菜', updH: '更新', updSub: '做完觉得哪里要改？用量、步骤、换食材、口味心得都写在这里，我会按这些更新菜谱。', updPh: '比如：酱油少放一半；烤 15 分钟就够', updSend: '提交', updDone: '已更新', updOpen: '待更新', updSaved: '已提交，下次更新菜谱时会处理。', updDelA: '删除这条', addDish: '+ 加一道菜', pickFor: d => `正在给${d}选菜：点一道菜，再点「加到${d}」`, pickCancel: '取消', dinnerH: '晚饭计划', logFuture: '到了那天就能在这里记录吃了什么。', wkThis: '本周', moveT: '换到别的天', moveAria: n => `把${n}换到别的天`, moveQ: '换到哪一天？', moveHint: '那天原来的安排会换到这一天，相当于两天对调。', wkNext: '下周', wkLast: '上周', wkPrevA: '上一周', wkNextA: '下一周', editLog: '编辑', doneLog: '完成', nothingYet: '这天还没记。', portionsL: '份数', portionsS: '份', plTag: '计划', plAte: '吃了', loggedH: '已记录', addOut: '+ 外食', loOf: n => `剩菜 · ${n}`, loFrom: d => `${d}做的`, outT: '外食', outPh: '输入餐厅名搜索，或粘贴 Google Maps 链接', mapsBtn: 'Google Maps', mapsFind: '在 Google Maps 找', placeOk: '确认这家', placeOkTyped: '确认', placeAgain: '重新搜', placeEdit: '改', placeHint: '输入名字，点下面的结果就选好了；之后点名字会直接在 Google Maps 打开这家店。搜不到的话，输入名字或粘贴 Google Maps 分享链接，再点「确认」。', mapsHint: '在 Google Maps 里点「分享 → 复制链接」，粘贴到上面就行。', loPickH: '吃哪道的剩菜？', loPortion: '吃多少', portionX: p => `${p} 份`, loNone: '这周前几天还没安排菜。', cancelPick: '取消',
    shopEyebrow: 'Shopping · 采购', shopH: '采购单', shopStats: (d, n, x) => `${d} 道菜 · ${n} 项 · 已买 ${x}`, range: '采购范围', week: '全周', weekdays: '工作日', weekendR: '周末',
    pantry: '常备品：买之前先看看家里有没有。', selectAll: '全部打勾', unselectAll: '全部取消', shopEmpty: '这个范围里还没安排菜。去「本周」加几道。',
    shopFoot: '同一种食材、同一种单位会自动加在一起；勺和杯会换算合并，但不会把体积换成重量。米饭按生米算。', sep: '、',
    tCook: '食谱', tPlan: '本周', tShop: '采购', tMe: '我', nav: '主导航', langBtn: 'EN', langAria: 'Switch to English',
    authTitle: '登录 HomeState', authSub: '用邮箱和密码登录。', authSubNew: '第一次用：用邮箱设一个密码（至少 6 位）。不会发邮件。', modeIn: '登录', modeNew: '注册', pw: '密码', pwNew: '设一个密码（至少 6 位）', forgot: '忘了密码就告诉 Claude。登录后可以在「我」里改密码。', email: '邮箱', sendCode: '发送验证码',
    codeSub: e => `验证码已发到 ${e}。没收到的话看看垃圾邮件。`, code: '验证码', verify: '登录', changeEmail: '换个邮箱',
    hhTitle: '建一个家，或者加入', hhSub: '你们俩共用一个家：本周计划、采购单、收藏和饮食记录共享，健康数据各自私人。对方已经建好的话，在下面输入邀请码加入，不要再新建一个家。', yourName: '你的名字（对方看得到）',
    hhName: '家的名字', create: '新建一个家', joinL: '对方已经建好了？输入邀请码', join: '加入', busy: '请稍候…', loading: '加载中…',
    meEyebrow: 'Account · 账号', meH: '我的', inviteCode: '邀请码', inviteHint: '把这个码发给对方，对方登录后输入就能加入。', members: '成员', you: '（你）',
    signOut: '退出登录', language: '语言', synced: '已同步', syncing: '同步中…', pending: n => `${n} 项改动还没上传，联网后会自动上传。`,
    privateNote: '本周计划、采购单、收藏和饮食记录两个人都看得到，各自只改自己的；健康数据（Apple Health、Oura）只有自己看得到。', localOnly: '这是预览版：数据只存在这台设备上，不会同步。',
    errCode: '邀请码不对，再核对一下。', errFull: '这个家已经有两个人了。', errOtp: '邮箱或密码不对。', errExists: '这个邮箱已经注册过了，切到「登录」。', errWeak: '密码太短，至少 6 位。', errConfirm: 'Supabase 还开着邮箱确认，需要先关掉（见 Claude 的说明）。', errGeneric: m => `出错了：${m}`, partnerSaved: n => `${n || '对方'} 也收藏了`, partnerRated: (n, r) => `${n || '对方'} 也收藏了${r ? ` · ${'★'.repeat(r)}` : ''}`, myRating: '我的评分', saveToRate: '收藏这道菜，再给它打星', favOnly: '我的收藏', clearRating: '清除评分', newPw: '新密码（至少 6 位）', changePw: '修改密码', pwChanged: '密码已改好，下次用新密码登录。',
  },
  en: {
    title: 'HomeState', brandSub: 'OUR HOME · eat, move, feel', search: 'Search recipes', ph: 'Dish or ingredient, e.g. shrimp, lemongrass', byType: 'By type', byCuisine: 'By cuisine',
    all: 'All', allTypes: 'All types', allCuisines: 'All cuisines', low: 'Under 650', lowCarb: 'Low carb', lowFat: 'Low fat', byNut: 'By nutrition', count: (n, t) => `${n} recipes${n < t ? ` (of ${t})` : ''}`,
    empty: 'Nothing found. Try another dish or ingredient.', footCook: 'kcal is an estimate for one person’s meal, including rice or sides. Every main that is or may be over 650 has a lighter version; the original stays as it is. The nutrition filters count a dish if either the original or the lighter version qualifies: Under 650 covers mains and breakfasts only; low carb means carbs are under 26% of calories; low fat means fat is under 30% of calories.',
    pp: 'kcal / person', lightN: k => `Lighter ${k}`, alt: n => `Illustration of ${n}`, ai: 'AI illustration', noCover: 'Cover to come',
    back: '‹ All recipes', addWeek: 'Add to this week →', saveL: 'Save', source: (a, ig) => ig ? `From ${a} on Instagram` : `From ${a}`,
    version: 'Version', orig: 'Original', light: 'Lighter', onlyOrig: 'Original only: under 650, no lighter version needed', servings: 'Servings', nServ: ser, nPpl: s => `for ${s}`,
    nutAria: 'Estimated nutrition per person', P: 'protein g', C: 'carbs g', F: 'fat g', Fib: 'fiber g', kept: 'The original is unchanged; you can switch back anytime.',
    chgEyebrow: 'Lighter · What changed', s1: '01 / Get ready', ing: 'Ingredients',
    prepLine: (rd, tot, base, sv) => `${rd} / ${tot} ready · The original serves ${base}; scaled to ${sv}, in the original’s units.`, tasteUp: ' Seasoning is scaled up too: add less at first, then taste.',
    ready: n => `${n} ready`, assume: 'Assumed', s2: '02 / At the stove', steps: 'Method', s3: '03 / Plan', addTitle: 'Add to this week', pickDay: 'Pick a day', addFab: 'Add to a day', addedFab: d => `Added to ${d}`, pickDayQ: 'Which day?', nDish: n => `${n} planned`, planCancelS: 'Cancel',
    addBtn: (d, v, s) => `Add to ${d} · ${v} · ${ser(s)}`, added: d => `Added to ${DAYS_LONG_EN[DAYS_I.en.indexOf(d)] || d}; shopping list updated.`,
    planEyebrow: 'This week', planH: 'Dinners this week', planSub: 'Pick servings and version for each dish; the shopping list follows.', switchTo: v => `Switch to ${v.toLowerCase()}`, del: 'Remove',
    delAria: n => `Remove ${n} from the plan`, none: 'Nothing planned', weekend: ' · Weekend', planFoot: 'Leftovers and eating out don\u2019t add to the shopping list. On an eating-out day, log it below with a photo or by hand.', addLo: '+ Leftovers', updH: 'Update', updSub: 'Anything to change after cooking it? Amounts, steps, swaps, how it tasted: write it here and I’ll update the recipe.', updPh: 'e.g. half the soy sauce; 15 min in the oven is enough', updSend: 'Submit', updDone: 'Updated', updOpen: 'Waiting', updSaved: 'Submitted; it will be handled at the next recipe update.', updDelA: 'Delete this note', addDish: '+ Add a dish', pickFor: d => `Choosing a dish for ${d}: tap one, then “Add to ${d}”.`, pickCancel: 'Cancel', dinnerH: 'Dinner plan', logFuture: 'You can log what you ate here on the day.', wkThis: 'This week', moveT: 'Move to another day', moveAria: n => `Move ${n} to another day`, moveQ: 'Move to which day?', moveHint: 'Whatever is on that day comes here, so the two days swap.', wkNext: 'Next week', wkLast: 'Last week', wkPrevA: 'Previous week', wkNextA: 'Next week', editLog: 'Edit', doneLog: 'Done', nothingYet: 'Nothing logged for this day yet.', portionsL: 'Portions', portionsS: '×', plTag: 'planned', plAte: 'Ate it', loggedH: 'Logged', addOut: '+ Eating out', loOf: n => `Leftovers · ${n}`, loFrom: d => `Cooked ${d}`, outT: 'Eating out', outPh: 'Type a restaurant name, or paste a Maps link', mapsBtn: 'Google Maps', mapsFind: 'Find on Google Maps', placeOk: 'Confirm this place', placeOkTyped: 'Confirm', placeAgain: 'Search again', placeEdit: 'Change', placeHint: 'Type a name and tap a result to choose it; tapping the name later opens that place in Google Maps. If it isn\u2019t listed, type the name or paste a Google Maps share link and tap Confirm.', mapsHint: 'In Google Maps tap Share → Copy link and paste it above.', loPickH: 'Leftovers of which dish?', loPortion: 'How much', portionX: p => `${p} ${p === 1 ? 'portion' : 'portions'}`, loNone: 'Nothing planned earlier this week yet.', cancelPick: 'Cancel',
    shopEyebrow: 'Shopping', shopH: 'Shopping list', shopStats: (d, n, x) => `${d} ${d === 1 ? 'dish' : 'dishes'} · ${n} items · ${x} bought`, range: 'Shopping range', week: 'Whole week', weekdays: 'Weekdays', weekendR: 'Weekend',
    pantry: 'Pantry staples: check what you already have before buying.', selectAll: 'Check all', unselectAll: 'Uncheck all', shopEmpty: 'Nothing planned in this range yet. Add a few dishes in This week.',
    shopFoot: 'The same ingredient in the same unit adds up automatically; spoons and cups are combined, but volume is never converted to weight. Rice is counted uncooked.', sep: ', ',
    tCook: 'Recipes', tPlan: 'This week', tShop: 'Shopping', tMe: 'Me', nav: 'Main', langBtn: '中文', langAria: '切换到中文',
    authTitle: 'Sign in to HomeState', authSub: 'Sign in with your email and password.', authSubNew: 'First time here: choose a password for your email (at least 6 characters). No email is sent.', modeIn: 'Sign in', modeNew: 'Create account', pw: 'Password', pwNew: 'Choose a password (at least 6 characters)', forgot: 'Forgot it? Tell Gia. Once signed in, you can change it in Me.', email: 'Email', sendCode: 'Send code',
    codeSub: e => `We sent a code to ${e}. Check spam if it isn’t there.`, code: 'Code', verify: 'Sign in', changeEmail: 'Use a different email',
    hhTitle: 'Create or join a household', hhSub: 'You two share one household: the weekly plan, shopping list, favorites and food log are shared; health data stays private. If your partner already created one, enter their invite code below; don\u2019t create a second household.', yourName: 'Your name (your partner sees this)',
    hhName: 'Household name', create: 'Create a household', joinL: 'Partner already set one up? Enter the invite code', join: 'Join', busy: 'One moment…', loading: 'Loading…',
    meEyebrow: 'Account', meH: 'Me', inviteCode: 'Invite code', inviteHint: 'Send this code to your partner; they enter it after signing in.', members: 'Members', you: ' (you)',
    signOut: 'Sign out', language: 'Language', synced: 'Synced', syncing: 'Syncing…', pending: n => `${n} change${n === 1 ? '' : 's'} not uploaded yet; ${n === 1 ? 'it' : 'they'}’ll upload when you’re online.`,
    privateNote: 'You both see the weekly plan, shopping list, favorites and food log, and each of you edits only your own; health data (Apple Health, Oura) is visible only to you.', localOnly: 'This is the preview: data stays on this device and isn’t synced.',
    errCode: 'That invite code wasn’t found. Check it and try again.', errFull: 'That household already has two people.', errOtp: 'Wrong email or password.', errExists: 'That email already has an account. Switch to Sign in.', errWeak: 'Password is too short: at least 6 characters.', errConfirm: 'Email confirmation is still on in Supabase and needs to be turned off.', errGeneric: m => `Something went wrong: ${m}`, partnerSaved: n => `${n || 'Your partner'} saved this too`, partnerRated: (n, r) => `${n || 'Your partner'} saved this too${r ? ` · ${'★'.repeat(r)}` : ''}`, myRating: 'My rating', saveToRate: 'Save this dish to rate it', favOnly: 'My favorites', clearRating: 'Clear rating', newPw: 'New password (at least 6 characters)', changePw: 'Change password', pwChanged: 'Password changed. Use the new one next time.',
  },
};
const t = (k, ...a) => { const v = T[LANG][k]; return typeof v === 'function' ? v(...a) : v; };
const EN = r => r.i18n.en;
const title = r => LANG === 'en' ? r.en : r.zh;
const subtitle = r => LANG === 'en' ? r.zh : r.en;
const cuisineName = c => { if (LANG !== 'en') return c; const r = RECIPES.find(x => x.cuisine === c); return r ? EN(r).cuisine : c; };
const rf = (r, k) => LANG === 'en' ? EN(r)[k] : r[k];
const vf = (r, vk, k) => LANG === 'en' ? (EN(r).v[vk] || {})[k] : r.versions[vk][k];
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const byId = id => RECIPES.find(r => r.id === id);
const ICON = {
  swap: '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 4v14"/><path d="m3 14 4 4 4-4"/><path d="M17 20V6"/><path d="m21 10-4-4-4 4"/></svg>',
  pin: '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-6-5.6-6-11a6 6 0 0 1 12 0c0 5.4-6 11-6 11z"/><circle cx="12" cy="10" r="2.2"/></svg>',
  out: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M7 3v8a2 2 0 0 0 2 2v8M5 3v5a2 2 0 0 0 2 2M9 3v5a2 2 0 0 1-2 2M17 21V3c-2 1-3 4-3 7v3h3"/></svg>',
  book: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 21V5M8 7h7"/></svg>',
  cal: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4m8-4v4"/></svg>',
  cart: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 4h2l2.4 11h11l2-8H6.3"/><circle cx="9" cy="19" r="1.4"/><circle cx="17" cy="19" r="1.4"/></svg>',
  search: '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/></svg>',
  me: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="8.5" r="3.8"/><path d="M4.5 20c1.2-3.6 4-5.3 7.5-5.3s6.3 1.7 7.5 5.3"/></svg>',
  markSmall: '<svg viewBox="0 0 24 24" width="14" height="14" fill="currentColor"><path d="M6 3h12v18l-6-4.5L6 21z"/></svg>',
  mark: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M6 3h12v18l-6-4-6 4z"/></svg>',
};

const DEFAULT_PLAN = [
  { id: 'lemongrass-chicken', ver: 'light', servings: 2, day: 0 },
  { id: 'gochujang-udon', ver: 'light', servings: 2, day: 1 },
  { id: 'steamed-fish', ver: 'light', servings: 2, day: 2 },
  { id: 'chimichurri-wrap', ver: 'orig', servings: 2, day: 3 },
  { id: 'martini-pasta', ver: 'orig', servings: 2, day: 5 },
];
function load(k, d) { try { const v = localStorage.getItem('hf2-' + k); return v ? JSON.parse(v) : d; } catch (e) { return d; } }
function save(k, v) { try { localStorage.setItem('hf2-' + k, JSON.stringify(v)); } catch (e) { /* keep in memory */ } }

const S = {
  tab: 'cook', recipe: null, rtype: '*', ver: 'orig', servings: 2, addDay: 0, q: '', cuisine: '*', nut: { low: false, carb: false, fat: false },
  addedDay: null, checked: load('checked', {}), saved: load('saved', {}), prep: {}, range: 'week', weekOff: 0,
  plans: (() => { const p = load('plans', null); if (p) return p; const old = load('plan', Sync.enabled ? [] : DEFAULT_PLAN); return { [thisWeekKey()]: old }; })(),
};
// the plan is kept per week (Monday's date); S.plan is the week being viewed in "This week"
function ymdL(d) { return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`; }
function thisWeekKey() { const d = new Date(); d.setHours(12, 0, 0, 0); d.setDate(d.getDate() - (d.getDay() + 6) % 7); return ymdL(d); }
function viewWeekKey() { return ymdL(planDate(0)); }
Object.defineProperty(S, 'plan', { get() { const k = viewWeekKey(); return S.plans[k] || (S.plans[k] = []); }, set(v) { S.plans[viewWeekKey()] = v; } });
Object.values(S.plans).forEach(list => list.forEach(e => { if (!e.uid) e.uid = Sync.newId(); }));
function persist() { const keep = ymdL(new Date(Date.now() - 21 * 864e5)); for (const k of Object.keys(S.plans)) if (k < keep) delete S.plans[k]; save('plans', S.plans); save('checked', S.checked); save('saved', S.saved); }
const pill = (st, type) => `<span class="pill ${st}">${st === 'na' && typeName(type) ? typeName(type) : STATUS_I[LANG][st]}</span>`;

function cover(r, cls = '') {
  if (r.cover) return `<div class="cover ${cls}"><img src="${r.cover}" alt="${esc(t('alt', title(r)))}">${cls.includes('thumb') ? '' : `<span class="pending">${t('ai')}</span>`}</div>`;
  return `<div class="cover ${cls}"><div class="art">${r.hero.map(hfIcon).join('')}</div>${cls.includes('thumb') ? '' : `<span class="pending">${t('noCover')}</span>`}</div>`;
}
function ingredientText(r) {
  const vs = [...Object.values(r.versions), ...Object.values(EN(r).v)];
  return vs.flatMap(v => v.groups.flatMap(([, rows]) => rows.map(x => x[1]))).join(' ');
}

const numOf = s => Math.max(...String(s).replace(/,/g, '').match(/[\d.]+/g).map(Number));
const VER_TEST = {
  low: v => v.status === 'ok',
  carb: v => numOf(v.n.C) * 4 / numOf(v.n.kcal) <= 0.26,
  fat: v => numOf(v.n.F) * 9 / numOf(v.n.kcal) <= 0.30,
};
const activeNut = () => Object.keys(S.nut).filter(k => S.nut[k]);
const verPasses = v => activeNut().every(k => VER_TEST[k](v));
// the version to show for a dish: lighter if it meets the active filters, otherwise the original
function pickVer(r) {
  if (r.versions.light && verPasses(r.versions.light)) return 'light';
  if (verPasses(r.versions.orig)) return 'orig';
  return r.versions.light ? 'light' : 'orig';
}
function viewCook() {
  const cnt = {}; RECIPES.forEach(r => cnt[r.cuisine] = (cnt[r.cuisine] || 0) + 1);
  const cuisines = ['*', ...Object.keys(cnt).sort((x, y) => cnt[y] - cnt[x])];
  const q = S.q.trim().toLowerCase();
  const list = RECIPES.filter(r =>
    (S.cuisine === '*' || r.cuisine === S.cuisine) && (S.rtype === '*' || r.type === S.rtype) &&
    Object.values(r.versions).some(verPasses) &&
    (!S.favOnly || S.saved[r.id]) &&
    (!q || (r.zh + ' ' + r.en + ' ' + ingredientText(r)).toLowerCase().includes(q)));
  // favorites: highest rated first
  if (S.favOnly) list.sort((x, y) => (+S.saved[y.id] || 0) - (+S.saved[x.id] || 0));
  const cards = list.map(r => {
    const o = r.versions.orig, l = r.versions.light;
    // with a nutrition filter on, the tag shows the version that meets it
    const shown = activeNut().length ? r.versions[pickVer(r)] : o;
    return `<button class="card" data-act="open" data-id="${r.id}" aria-label="${esc(title(r))}">
      ${cover(r)}<span class="kcal-tag">${pill(shown.status, r.type)}</span>
      <div class="card-body"><span class="eyebrow">${esc(rf(r, 'cuisine'))} · ${typeName(r.type)}</span>
        <span class="card-title">${esc(title(r))}</span><span class="en">${esc(subtitle(r))}</span>
        <span class="meta">${S.saved[r.id] ? `<span class="stars-mini">${typeof S.saved[r.id] === 'number' ? '★'.repeat(S.saved[r.id]) : ICON.markSmall}</span>` : ''}<b class="ck">${shown.n.kcal} kcal</b><span class="ct">${esc(rf(r, 'time')).replace(/^(About|约|大约)\s*/i, '')}</span></span></div>
    </button>`;
  }).join('');
  return `<main><div class="page-head"><div class="bar"><h1>${t('tCook')}</h1>${langBtn()}</div></div>
    ${S.pickDay != null ? `<div class="pickbar" role="status"><span>${esc(t('pickFor', dayName(S.pickDay)))}</span><button class="ghost" data-act="pickcancel">${t('pickCancel')}</button></div>` : ''}
    <label class="search">${ICON.search}<span style="position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)">${t('search')}</span><input id="q" type="search" placeholder="${esc(t('ph'))}" value="${esc(S.q)}" autocomplete="off"></label>
    <div class="filters"><label class="pick${S.rtype !== '*' ? ' on' : ''}"><span class="sr">${t('byType')}</span><select data-act="rtype-sel" aria-label="${t('byType')}">${['*', ...Object.keys(TYPES_I.zh)].map(k => `<option value="${k}" ${S.rtype === k ? 'selected' : ''}>${k === '*' ? t('allTypes') : `${typeName(k)} (${RECIPES.filter(r => r.type === k).length})`}</option>`).join('')}</select></label>
      <label class="pick${S.cuisine !== '*' ? ' on' : ''}"><span class="sr">${t('byCuisine')}</span><select data-act="cuisine-sel" aria-label="${t('byCuisine')}">${cuisines.map(c => `<option value="${esc(c)}" ${S.cuisine === c ? 'selected' : ''}>${c === '*' ? t('allCuisines') : `${esc(cuisineName(c))} (${cnt[c]})`}</option>`).join('')}</select></label></div>
    <div class="frow" role="group" aria-label="${t('byNut')}">${`<button class="chip favf" data-act="favonly" aria-pressed="${!!S.favOnly}">${ICON.markSmall} ${t('favOnly')}</button>`}${[['low', 'low'], ['carb', 'lowCarb'], ['fat', 'lowFat']].map(([k, lab]) => `<button class="chip nutf" data-act="nut" data-k="${k}" aria-pressed="${S.nut[k]}">${t(lab)}</button>`).join('')}</div>
    <p class="count">${t('count', list.length, RECIPES.length)}</p>
    <div class="cards">${cards || `<p class="empty">${t('empty')}</p>`}</div>
    <p class="muted">${t('footCook')}</p>
  </main>`;
}

function starsRow(id) {
  const cur = typeof S.saved[id] === 'number' ? S.saved[id] : 0;
  return `<div class="stars" role="group" aria-label="${t('myRating')}"><span class="label">${t('myRating')}</span>${[1, 2, 3, 4, 5].map(n =>
    `<button data-act="rate" data-id="${id}" data-n="${n}" aria-pressed="${n <= cur}" aria-label="${n} ★">${n <= cur ? '★' : '☆'}</button>`).join('')}</div>`;
}
function viewRecipe() {
  const r = byId(S.recipe), hasLight = !!r.versions.light;
  const verKey = hasLight ? S.ver : 'orig', v = r.versions[verKey], n = v.n;
  const groups = scaled(r, verKey, S.servings);
  const pk = r.id + ':' + verKey; const prep = S.prep[pk] || {};
  let total = 0, ready = 0;
  const ing = groups.map(([g, rows], gi) => `<h3 class="group">${esc(g)}</h3><ul class="ing">${rows.map((it, i) => {
    const id = `p-${gi}-${i}`; total++; const on = !!prep[id]; if (on) ready++;
    return `<li class="${on ? 'done' : ''}"><input type="checkbox" id="${id}" data-act="prep" data-k="${id}" ${on ? 'checked' : ''} aria-label="${esc(t('ready', it.name))}">
      <span class="tile">${hfIcon(it.key)}</span>
      <label for="${id}"><span class="nm">${esc(it.name)}${it.assume ? `<span class="assume">${t('assume')}</span>` : ''}</span>${it.note ? `<span class="n2">${esc(it.note)}</span>` : ''}</label>
      <span class="q">${fmtQty(it.q, it.u)}</span></li>`;
  }).join('')}</ul>`).join('');
  const changes = verKey === 'light' ? `<section class="panel"><span class="eyebrow">${t('chgEyebrow')}</span>
      <table class="chg">${vf(r, 'light', 'changes').map(([a, b, c]) => `<tr><td>${esc(a)}</td><td>${esc(b)}${c ? `<span class="why">${esc(c)}</span>` : ''}</td></tr>`).join('')}</table></section>` : '';
  return `<main>
    <div class="bar"><button class="back" data-act="back">${t('back')}</button>
      <button class="save small" data-act="save" data-id="${r.id}" aria-pressed="${!!S.saved[r.id]}" aria-label="${t('saveL')}">${ICON.mark}</button>${langBtn()}</div>
    <div class="dcwrap">${cover(r, 'detail-cover')}<button class="addfab${S.addedDay != null ? ' done' : ''}" data-act="addsheet">${S.addedDay != null ? '✓ ' + esc(t('addedFab', dayName(S.addedDay))) : '＋ ' + t('addFab')}</button></div>
    <div class="intro"><span class="eyebrow">${esc(rf(r, 'cuisine'))} · ${esc(rf(r, 'time'))}</span><h1>${esc(title(r))}</h1><span class="en">${esc(subtitle(r))}</span>
      <p>${esc(rf(r, 'blurb'))}</p><p class="muted">${t('source', `<a href="${r.url}">${esc(r.creator)}</a>`, /instagram\.com/.test(r.url || ''))}</p>${S.saved[r.id] ? starsRow(r.id) : `<button class="linkish" data-act="save" data-id="${r.id}">${t('saveToRate')}</button>`}
      ${(S.partnerSaved || {})[r.id] ? `<p class="sync">${esc(S.partnerSaved[r.id].map(x => t('partnerRated', x.name, x.rating)).join(t('sep')))}</p>` : ''}</div>
    <section class="panel">
      ${hasLight ? `<div class="row"><span class="label">${t('version')}</span><div class="seg" role="group" aria-label="${t('version')}">
        <button data-act="ver" data-v="orig" aria-pressed="${verKey === 'orig'}">${t('orig')}</button><button data-act="ver" data-v="light" aria-pressed="${verKey === 'light'}">${t('light')}</button></div></div>`
        : `<div class="row"><span class="label">${t('version')}</span><span class="muted">${t('onlyOrig')}</span></div>`}
      <div class="row"><span class="label">${t('servings')}</span><div class="seg" role="group" aria-label="${t('servings')}">${[1, 2, 4].map(s => `<button data-act="serv" data-s="${s}" aria-pressed="${S.servings === s}">${t('nServ', s)}</button>`).join('')}</div></div>
      <div class="nut" aria-label="${t('nutAria')}"><div><b>${n.kcal}</b><span>${t('pp')}</span></div><div><b>${n.P}</b><span>${t('P')}</span></div><div><b>${n.C}</b><span>${t('C')}</span></div><div><b>${n.F}</b><span>${t('F')}</span></div><div><b>${n.Fib}</b><span>${t('Fib')}</span></div></div>
      <div class="row">${pill(v.status, r.type)}<span class="muted" style="flex:1;min-width:200px">${esc(verKey === 'orig' ? (vf(r, 'orig', 'nnote') || '') : t('kept'))}</span></div>
    </section>
    ${changes}
    <div class="section-title"><span class="eyebrow">${t('s1')}</span><h2>${t('ing')}</h2>
      <p class="muted">${t('prepLine', ready, total, r.base, S.servings)}${rf(r, 'basenote') ? ' ' + esc(rf(r, 'basenote')) : ''}${S.servings > r.base ? t('tasteUp') : ''}</p></div>
    <div>${ing}</div>
    <div class="section-title"><span class="eyebrow">${t('s2')}</span><h2>${t('steps')}</h2></div>
    <ol class="steps">${vf(r, verKey, 'steps').map(s => `<li><span>${esc(s)}</span></li>`).join('')}</ol>
    ${updatesSection(r)}
  </main>${S.addSheet ? addSheet(r, verKey) : ''}`;
}

function isCook(e) { return !e.kind || e.kind === 'recipe'; }
function dayLabel(i) { return LANG === 'en' ? DAYS_LONG_EN[i] : DAYS_I[LANG][i]; }
function planDate(i) { const d = new Date(); d.setHours(12, 0, 0, 0); d.setDate(d.getDate() - (d.getDay() + 6) % 7 + i + 7 * (S.weekOff || 0)); return d; }
function planEntryHtml(e, idx, i) {
  const delBtn = n => `<div class="eacts"><button class="xmove" data-act="pmove" data-i="${idx}" aria-label="${esc(t('moveAria', n))}" title="${esc(t('moveT'))}">${ICON.swap}</button><button class="xdel" data-act="pdel" data-i="${idx}" aria-label="${esc(t('delAria', n))}" title="${esc(t('del'))}">×</button></div>`;
  if (e.kind === 'out') return `<div class="entry kind-out"><div class="kicon" aria-hidden="true">${ICON.out}</div><div><div class="t">${t('outT')}</div>
    ${outBody(e, idx)}</div>${delBtn(t('outT'))}</div>`;
  const r = byId(e.id), v = r.versions[e.ver] || r.versions.orig;
  if (e.kind === 'leftover') {
    const src = S.plan.find(x => isCook(x) && x.id === e.id && x.day < i);
    return `<div class="entry kind-lo">${cover(r, 'thumb')}<div class="dl"><button class="dishlink" data-act="open" data-id="${r.id}"><span class="t">${esc(t('loOf', title(r)))}</span><span class="chev" aria-hidden="true">›</span></button><div class="s">${src ? esc(t('loFrom', dayLabel(src.day))) + ' · ' : ''}${t('portionX', +e.portion || 1)}</div></div>${delBtn(t('loOf', title(r)))}
    <div class="ctl"><div class="seg sm" role="group" aria-label="${t('loPortion')}">${[0.5, 0.8, 1, 1.5].map(p => `<button data-act="pport" data-i="${idx}" data-p="${p}" aria-pressed="${(+e.portion || 1) === p}">${p}</button>`).join('')}</div></div></div>`;
  }
  return `<div class="entry">${cover(r, 'thumb')}<div class="dl"><button class="dishlink" data-act="open" data-id="${r.id}"><span class="t">${esc(title(r))}</span><span class="chev" aria-hidden="true">›</span></button><div class="s">${v.n.kcal} ${t('pp')} ${pill(v.status, r.type)}</div></div>${delBtn(title(r))}
    <div class="ctl"><div class="seg sm" role="group" aria-label="${t('servings')}">${[1, 2, 4].map(s => `<button data-act="pserv" data-i="${idx}" data-s="${s}" aria-pressed="${e.servings === s}">${t('nPpl', s)}</button>`).join('')}</div>
    ${r.versions.light ? `<div class="seg sm" role="group" aria-label="${esc(t('version'))}">${['orig', 'light'].map(k => `<button data-act="${(e.ver || 'orig') === k ? 'noop' : 'pver'}" data-i="${idx}" aria-pressed="${(e.ver || 'orig') === k}">${t(k)}</button>`).join('')}</div>` : ''}</div></div>`;
}
// one day at a time, picked from a strip (or by swiping), like Cal AI; logging what you ate lives here too
function viewPlan() {
  const realToday = (new Date().getDay() + 6) % 7, off = S.weekOff || 0;
  const todayIdx = off === 0 ? realToday : off > 0 ? -1 : 7;   // days after todayIdx are "future" (no logging yet)
  if (S.planDay == null) S.planDay = off === 0 ? realToday : 0;
  const i = S.planDay, d = planDate(i), date = ymdOf(d);
  const d0 = planDate(0), d6 = planDate(6), fmt = x => LANG === 'en' ? x.toLocaleDateString('en-US', { month: 'short', day: 'numeric' }) : `${x.getMonth() + 1}月${x.getDate()}日`;
  const wkName = off === 0 ? t('wkThis') : off === 1 ? t('wkNext') : off === -1 ? t('wkLast') : '';
  const weekNav = `<div class="wknav"><button class="ghost sm" data-act="wkprev" aria-label="${t('wkPrevA')}" ${off <= -1 ? 'disabled' : ''}>‹</button><div class="wkl"><b>${wkName || fmt(d0)}</b><span>${fmt(d0)} – ${fmt(d6)}</span></div><button class="ghost sm" data-act="wknext" aria-label="${t('wkNextA')}" ${off >= 4 ? 'disabled' : ''}>›</button></div>`;
  const strip = weekNav + `<nav class="wstrip">${DAYS_I[LANG].map((dn, k) => { const has = S.plan.some(e => e.day === k), dd = planDate(k);
    return `<button class="wday${k === i ? ' sel' : ''}" data-act="pday" data-d="${k}" aria-pressed="${k === i}" aria-label="${esc(dayLabel(k))}"><span>${LANG === 'en' ? DAYS_LONG_EN[k].slice(0, 3) : dn}</span><i class="${has ? 'has' : ''}${off === 0 && k === realToday ? ' today' : ''}">${dd.getDate()}</i></button>`; }).join('')}</nav>`;
  const PM = ['breakfast', 'lunch', 'dinner'], mealOf = e => e.meal || 'dinner';
  const loPicker = m => {
    const seen = new Set(), cands = S.plan.filter(x => isCook(x) && (x.day < i || (x.day === i && PM.indexOf(mealOf(x)) < PM.indexOf(m))) && !seen.has(x.id) && seen.add(x.id));
    return `<div class="lopick"><span class="label">${t('loPickH')}</span>${cands.length ? `<div class="chips">${cands.map(x => `<button class="chip" data-act="plo" data-day="${i}" data-m="${m}" data-id="${x.id}" data-v="${x.ver}">${esc(title(byId(x.id)))} <small>${esc(dayLabel(x.day))}</small></button>`).join('')}</div>` : `<p class="muted">${t('loNone')}</p>`}
      <button class="linkish" data-act="plocancel">${t('cancelPick')}</button></div>`;
  };
  const mealSec = m => {
    const its = S.plan.map((e, idx) => ({ e, idx })).filter(x => x.e.day === i && mealOf(x.e) === m), key = i + ':' + m;
    const adds = `<div class="dayadd">${m === 'dinner' ? `<button class="chip main" data-act="ppick" data-day="${i}">${t('addDish')}</button>` : ''}<button class="chip" data-act="plopen" data-day="${i}" data-m="${m}" aria-expanded="${S.loPick === key}">${t('addLo')}</button><button class="chip" data-act="pout" data-day="${i}" data-m="${m}">${t('addOut')}</button></div>`;
    if (!its.length && m !== 'dinner') return `<div class="pmeal empty-m"><span class="label">${mealName(m)}</span>${adds}</div>${S.loPick === key ? loPicker(m) : ''}`;
    return `<div class="pmeal"><span class="label">${mealName(m)}</span>${its.length ? its.map(({ e, idx }) => planEntryHtml(e, idx, i)).join('') : `<div class="empty">${t('none')}</div>`}${S.loPick === key ? loPicker(m) : ''}${adds}</div>`;
  };
  const planSecs = PM.map(mealSec).join('');
  const logged = S.intake.filter(e => e.user === me() && e.date === date);
  const planned = plannedFor(me(), date), plK = planned.reduce((a, e) => a + e.kcal, 0);
  const totK = logged.reduce((a, e) => a + (e.kcal || 0), 0) + plK;
  const viewPart = `<section class="logview"><div class="row between"><span class="label">${t('loggedH')}${totK ? ` · ${totK} kcal` : ''}</span>${logged.length ? `<button class="ghost sm" data-act="logedit">${t('editLog')}</button>` : ''}</div>
      ${logged.length || planned.length ? MEALS.map(m => { const rows = [...logged.filter(e => e.meal === m), ...planned.filter(e => e.meal === m)]; if (!rows.length) return '';
        return `<div class="lv"><span class="lvm">${mealName(m)}</span><ul>${rows.map(e => `<li${e.planned ? ' class="pl"' : ''}><span>${esc(entryTitle(e))}${e.portion && e.portion !== 1 ? ` × ${e.portion}` : ''}${e.planned ? ` <em>${t('plTag')}</em>` : ''}</span><b>${e.kcal}</b>${e.planned ? `<button class="chip sm ok" data-act="plog" data-id="${e.recipe_id}" data-v="${e.pv}" data-p="${e.pp}" data-m="${e.meal}" data-date="${date}">✓ ${t('plAte')}</button>` : ''}</li>`).join('')}</ul></div>`; }).join('') : `<p class="muted">${t('nothingYet')}</p>`}
      <button class="action" data-act="logedit">＋ ${t('logJump')}</button>${S.logMsg ? `<span class="toast" role="status">${esc(S.logMsg)}</span>` : ''}</section>`;
  const logPart = i > todayIdx ? null : !S.logEdit ? viewPart
    : `<div class="row between"><span class="label">${t('loggedH')}</span><button class="ghost sm" data-act="logdone">${t('doneLog')}</button></div>` + `<section class="meals">${MEALS.map(m => { const rows = logged.filter(e => e.meal === m), kc = rows.reduce((a, e) => a + (e.kcal || 0), 0);
        return `<div class="mealbox"><div class="mhead"><h3 class="group">${mealName(m)}</h3><span class="muted small">${rows.length ? kc + ' kcal' : t('mealNone')}</span><button class="chip sm" data-act="laddmeal" data-m="${m}">${t('mealAdd')}</button></div>
        ${rows.length ? `<ul class="ing log">${rows.map(e => `<li><span class="nm">${esc(entryTitle(e))}</span><label class="pq"><input type="number" inputmode="decimal" step="0.1" min="0.1" max="20" value="${+e.portion || 1}" data-u="${e.uid}" aria-label="${t('portionsL')} ${esc(entryTitle(e))}"><span>${t('portionsS')}</span></label><span class="q">${e.kcal} kcal<small>${t('macroShort', e.P, e.C, e.F)}</small></span><button class="ghost" data-act="ldel" data-u="${e.uid}" aria-label="${t('remove')} ${esc(entryTitle(e))}">${t('remove')}</button></li>`).join('')}</ul>` : ''}</div>`; }).join('')}</section>${logPanel(d, date)}`;
  const logPart2 = logPart == null ? `<p class="muted">${t('logFuture')}</p>` : logPart;
  return (S.moveIdx != null ? moveSheet() : '') + `<main><div class="page-head"><div class="bar"><h1>${t('tPlan')}</h1>${langBtn()}</div>${syncLine()}</div>
    ${strip}<div class="dayview" id="dayview"><div class="daytitle"><h2>${esc(dayLabel(i))}</h2><span class="muted">${esc(t('dayLabel', d))}</span></div>
    ${planSecs}${logPart2}</div><p class="muted">${t('planFoot')}</p></main>`;
}

function syncLine() {
  if (!Sync.enabled) return '';
  const n = Sync.pending();
  const txt = n ? t('pending', n) : Sync.st.status === 'syncing' ? t('syncing') : t('synced');
  return `<p class="sync ${n ? 'warn' : ''}" role="status">${esc(txt)}</p>`;
}
function errText(e) {
  if (!e) return '';
  const m = /code not found/.test(e) ? t('errCode') : /household is full/.test(e) ? t('errFull') : /already registered|already exists/i.test(e) ? t('errExists')
    : /at least|weak|short/i.test(e) ? t('errWeak') : /confirm email is on|not confirmed/i.test(e) ? t('errConfirm') : /invalid|credentials/i.test(e) ? t('errOtp') : t('errGeneric', e);
  return `<p class="err" role="alert">${esc(m)}</p>`;
}
function viewAuth() {
  const z = Sync.st, dis = z.busy ? 'disabled' : '';
  let body;
  if (z.stage === 'loading') body = `<p class="muted">${t('loading')}</p>`;
  else if (z.stage === 'email' || z.stage === 'code') {
    const isNew = z.mode === 'new';
    body = `<h1>${t('authTitle')}</h1><p class="muted">${t(isNew ? 'authSubNew' : 'authSub')}</p>
      <div class="seg" role="group" aria-label="${t('authTitle')}" style="align-self:flex-start"><button data-act="a-mode" data-m="in" aria-pressed="${!isNew}">${t('modeIn')}</button><button data-act="a-mode" data-m="new" aria-pressed="${isNew}">${t('modeNew')}</button></div>
      <label class="field"><span>${t('email')}</span><input id="a-email" type="email" autocomplete="email" inputmode="email" value="${esc(z.email)}"></label>
      <label class="field"><span>${t(isNew ? 'pwNew' : 'pw')}</span><input id="a-pw" type="password" autocomplete="${isNew ? 'new-password' : 'current-password'}" minlength="6"></label>
      <button class="action" data-act="a-login" ${dis}>${z.busy ? t('busy') : t(isNew ? 'modeNew' : 'modeIn')}</button>
      ${isNew ? '' : `<p class="muted">${t('forgot')}</p>`}`;
  }
  else body = `<h1>${t('hhTitle')}</h1><p class="muted">${t('hhSub')}</p>
      <label class="field"><span>${t('yourName')}</span><input id="a-name" type="text" autocomplete="given-name"></label>
      <section class="panel"><label class="field"><span>${t('hhName')}</span><input id="a-hh" type="text" value="Home"></label>
        <button class="action" data-act="a-create" ${dis}>${z.busy ? t('busy') : t('create')}</button></section>
      <section class="panel"><label class="field"><span>${t('joinL')}</span><input id="a-join" type="text" autocapitalize="characters" maxlength="6"></label>
        <button class="action" data-act="a-join" ${dis}>${z.busy ? t('busy') : t('join')}</button></section>
      <button class="ghost" data-act="a-out" style="align-self:flex-start">${t('signOut')}</button>`;
  return `<header class="masthead"><span class="seal mark"><img src="data:image/png;base64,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" alt="" width="42" height="42" style="border-radius:10px;display:block"></span><span class="brand">HomeState<small>${t('brandSub')}</small></span>${langBtn()}</header>
    <main class="auth">${body}${errText(z.error)}</main>`;
}
function viewMe() {
  const z = Sync.st;
  const acct = Sync.enabled && z.household ? `<section class="panel"><span class="label">${t('inviteCode')}</span><b class="code">${esc(z.household.code)}</b><p class="muted">${t('inviteHint')}</p></section>
    <section class="panel"><span class="label">${t('members')} · ${esc(z.household.name)}</span>
      <ul class="plain">${z.members.map(m => `<li>${esc(m.display_name || '—')}${m.user_id === z.user.id ? t('you') : ''}</li>`).join('')}</ul></section>
    ${syncLine()}<p class="muted">${t('privateNote')}</p>
    <section class="panel"><label class="field"><span>${t('newPw')}</span><input id="a-newpw" type="password" autocomplete="new-password" minlength="6"></label>
      <button class="ghost" data-act="a-pw" style="align-self:flex-start" ${z.busy ? 'disabled' : ''}>${t('changePw')}</button>
      ${z.pwMsg ? `<span class="toast" role="status">${t('pwChanged')}</span>` : ''}${errText(z.error)}</section>
    <p class="muted">${esc(z.user.email || '')}</p><button class="ghost" data-act="a-out" style="align-self:flex-start">${t('signOut')}</button>`
    : `<p class="muted">${t('localOnly')}</p>`;
  const seg = `<div class="seg" role="group" aria-label="${t('meH')}" style="align-self:flex-start">${['trends', 'settings'].map(k => `<button data-act="meview" data-v="${k}" aria-pressed="${S.meView === k}">${t(k === 'trends' ? 'viewTrends' : 'viewSettings')}</button>`).join('')}</div>`;
  return `<main><div class="page-head"><div class="bar"><span class="eyebrow">${t('meEyebrow')}</span>${langBtn()}</div><h1>${t('meH')}</h1></div>${seg}
    ${S.meView === 'settings' ? `${goalsPanel()}${healthPanel()}${ouraPanel()}${acct}` : viewTrends()}</main>`;
}
function planInRange() { return S.plan.filter(e => isCook(e) && (S.range === 'week' || (S.range === 'weekday' ? e.day < 5 : e.day >= 5))); }
function viewShop() {
  const list = shoppingList(planInRange());
  const order = ['veg', 'meat', 'dairy', 'grain', 'pantry', 'other'];
  let total = 0, done = 0;
  const sections = order.filter(a => list[a]).map(a => {
    const rows = list[a].map(it => {
      total++; const id = 'c-' + it.key, on = !!S.checked[it.key]; if (on) done++;
      return `<li class="${on ? 'done' : ''}"><input type="checkbox" id="${id}" data-act="check" data-k="${it.key}" ${on ? 'checked' : ''}>
        <span class="tile">${hfIcon(it.key)}</span><label for="${id}"><span class="nm">${esc(it.name)}</span><span class="n2">${esc(it.uses.join(t('sep')))}</span></label><span class="q">${esc(it.qty)}</span></li>`;
    }).join('');
    return `<section><h3 class="group">${aisleName(a)}</h3>${a === 'pantry' ? `<p class="muted" style="margin:2px 0 0">${t('pantry')}</p>` : ''}<ul class="ing shop">${rows}</ul></section>`;
  }).join('');
  return `<main><div class="page-head"><div class="bar"><span class="eyebrow">${t('shopEyebrow')}</span>${langBtn()}</div><h1>${t('shopH')}</h1><p class="muted" style="margin-top:6px">${t('shopStats', planInRange().length, total, done)}</p>${syncLine()}</div>
    <div class="seg" role="group" aria-label="${t('range')}" style="align-self:flex-start">${[['week', t('week')], ['weekday', t('weekdays')], ['weekend', t('weekendR')]].map(([k, t]) => `<button data-act="range" data-r="${k}" aria-pressed="${S.range === k}">${t}</button>`).join('')}</div>
    ${total ? `<button class="ghost" data-act="checkall" style="align-self:flex-start">${t(done === total ? 'unselectAll' : 'selectAll')}</button>` : ''}
    ${sections || `<p class="empty">${t('shopEmpty')}</p>`}
    <p class="muted">${t('shopFoot')}</p></main>`;
}

function tabs() {
  const tb = [['cook', t('tCook'), ICON.book, ''], ['plan', t('tPlan'), ICON.cal, S.plan.length], ['shop', t('tShop'), ICON.cart, ''], ['today', t('tToday'), ICON.today, ''], ['me', t('tMe'), ICON.me, '']];
  return `<nav class="tabs" aria-label="${t('nav')}">${tb.map(([k, name, ic, b]) => `<button data-act="tab" data-t="${k}" ${S.tab === k ? 'aria-current="page"' : ''}>${ic}${b ? `<span class="badge">${b}</span>` : ''}${name}</button>`).join('')}</nav>`;
}
function langBtn() { return `<button class="lang" data-act="lang" aria-label="${t('langAria')}" lang="${LANG === 'en' ? 'zh-Hans' : 'en'}">${t('langBtn')}</button>`; }
function moveSheet() {
  const e = S.plan[S.moveIdx]; if (!e) return '';
  const name = e.kind === 'out' ? t('outT') : (e.kind === 'leftover' ? t('loOf', title(byId(e.id))) : title(byId(e.id)));
  const what = d => { const xs = S.plan.filter(x => x.day === d && x !== e); return xs.length ? xs.map(x => x.kind === 'out' ? t('outT') : title(byId(x.id))).join(' · ') : '—'; };
  return `<div class="sheet-bg" data-act="pmovex"></div><div class="sheet" role="dialog" aria-modal="true" aria-labelledby="mv-t">
    <h2 id="mv-t">${t('moveQ')}</h2><p class="muted small">${esc(name)} · ${esc(dayLabel(e.day))}</p>
    <div class="mvdays">${DAYS_I[LANG].map((dn, d) => `<button data-act="pmto" data-d="${d}" ${d === e.day ? 'aria-current="true" disabled' : ''}><b>${LANG === 'en' ? DAYS_LONG_EN[d].slice(0, 3) : dn} ${planDate(d).getDate()}</b><span>${esc(what(d))}</span></button>`).join('')}</div>
    <p class="muted small">${t('moveHint')}</p>
    <button class="ghost" data-act="pmovex">${t('planCancelS')}</button></div>`;
}
function addSheet(r, verKey) {
  const cnt = i => S.plan.filter(e => e.day === i).length;
  return `<div class="sheet-bg" data-act="sheetx"></div><div class="sheet" role="dialog" aria-modal="true" aria-labelledby="sh-t">
    <h2 id="sh-t">${t('pickDayQ')}</h2><p class="muted small">${esc(title(r))} · ${t(verKey === 'light' ? 'light' : 'orig')} · ${t('nServ', S.servings)}</p>
    <div class="sdays">${DAYS_I[LANG].map((d, i) => `<button data-act="addto" data-d="${i}" aria-pressed="${S.pickDay === i}"><b>${d}</b><span>${cnt(i) ? t('nDish', cnt(i)) : '—'}</span></button>`).join('')}</div>
    <button class="ghost" data-act="sheetx">${t('planCancelS')}</button></div>`;
}
function render() {
  document.documentElement.lang = LANG === 'en' ? 'en' : 'zh-Hans'; document.title = t('title');
  if (Sync.enabled && Sync.st.stage !== 'ready') { document.getElementById('app').innerHTML = viewAuth(); return; }
  const body = S.tab === 'cook' ? (S.recipe ? viewRecipe() : viewCook()) : S.tab === 'plan' ? viewPlan() : S.tab === 'me' ? viewMe() : S.tab === 'today' ? viewToday() : viewShop();
  document.getElementById('app').innerHTML = body + tabs();
}

document.addEventListener('click', ev => {
  if (typeof PLS !== 'undefined' && PLS.swallow && Date.now() < PLS.swallow) { ev.preventDefault(); ev.stopPropagation(); return; }
  const b = ev.target.closest('[data-act]'); if (!b) return;
  // dropdowns and text boxes handle themselves: re-rendering on tap would close them before they open (iPhone)
  if (b.tagName === 'SELECT' || b.tagName === 'TEXTAREA' || (b.tagName === 'INPUT' && !/^(checkbox|radio)$/.test(b.type))) return;
  let a = b.dataset.act; if (a === 'check' || a === 'prep') return;
  const val = id => (document.getElementById(id) || {}).value || '';
  if (a === 'a-mode') { Sync.st.email = val('a-email').trim(); Sync.setMode(b.dataset.m); return; }
  if (a === 'a-login') { const e = val('a-email').trim(), pw = val('a-pw'); if (e && pw) Sync.signIn(e, pw, Sync.st.mode === 'new'); return; }
  if (a === 'a-create') { Sync.createHousehold(val('a-hh').trim(), val('a-name').trim()); return; }
  if (a === 'a-join') { const c = val('a-join').trim(); if (c) Sync.joinHousehold(c, val('a-name').trim()); return; }
  if (a === 'a-out') { Sync.signOut(); return; }
  if (a === 'a-pw') { const pw = val('a-newpw'); if (pw) Sync.changePassword(pw); return; }
  if (fitnessClick(a, b) || goalsClick(a, b)) return;
  if (a === 'jump') { ev.preventDefault(); S.addSheet = true; render(); return; }
  const toTop = a === 'open' || a === 'back' || a === 'tab';
  if (a === 'open') { S.updMsg = false; const r = byId(b.dataset.id); S.tab = 'cook'; S.recipe = r.id; S.ver = pickVer(r); S.servings = 2; S.addedDay = null; S.logged = null; if (S.pickDay != null) S.addDay = S.pickDay; }
  if (a === 'back') S.recipe = null;
  if (a === 'tab') { S.logMsg = ''; S.pickDay = null; if (b.dataset.t === 'plan' && S.tab !== 'plan' && (S.weekOff || 0) !== 0) { S.weekOff = 0; S.planDay = null; S.logEdit = false; if (Sync.enabled) Sync.refresh(); } if (b.dataset.t === 'me') S.meView = b.classList.contains('linkish') ? 'settings' : 'trends'; S.tab = b.dataset.t; if (S.tab === 'cook') S.recipe = null; }
  if (a === 'cuisine') S.cuisine = b.dataset.c;
  if (a === 'rtype') S.rtype = b.dataset.t;
  if (a === 'nut') S.nut[b.dataset.k] = !S.nut[b.dataset.k];
  if (a === 'favonly') S.favOnly = !S.favOnly;
  if (a === 'rate') { const id = b.dataset.id, n = +b.dataset.n; S.saved[id] = S.saved[id] === n ? true : n; Sync.op('fav_add', { id, rating: typeof S.saved[id] === 'number' ? S.saved[id] : null }); }
  if (a === 'checkall') {
    const keys = Object.values(shoppingList(planInRange())).flat().map(it => it.key);
    const all = keys.every(k => S.checked[k]);
    keys.forEach(k => { if (all) { if (S.checked[k]) { delete S.checked[k]; Sync.op('check_del', k); } } else if (!S.checked[k]) { S.checked[k] = true; Sync.op('check_add', k); } });
  }
  if (a === 'save') { const id = b.dataset.id; if (S.saved[id]) { delete S.saved[id]; Sync.op('fav_del', id); } else { S.saved[id] = true; Sync.op('fav_add', { id, rating: null }); } }
  if (a === 'lang') { LANG = LANG === 'en' ? 'zh' : 'en'; save('lang', LANG); }
  if (a === 'ver') { S.ver = b.dataset.v; S.addedDay = null; }
  if (a === 'serv') { S.servings = +b.dataset.s; S.addedDay = null; }
  if (a === 'day') { S.addDay = +b.dataset.d; S.addedDay = null; }
  if (a === 'addsheet') S.addSheet = true;
  if (a === 'sheetx') S.addSheet = false;
  if (a === 'addto') { S.addDay = +b.dataset.d; S.addSheet = false; a = 'add'; }
  if (a === 'add') { const r = byId(S.recipe); const e = { uid: Sync.newId(), id: r.id, ver: r.versions.light ? S.ver : 'orig', servings: S.servings, day: S.addDay }; S.plan.push(e); Sync.op('plan_upsert', e); S.addedDay = S.addDay; if (S.pickDay != null) { S.planDay = S.addDay; S.pickDay = null; S.tab = 'plan'; S.recipe = null; window.scrollTo(0, 0); } }
  if (a === 'pserv') { const e = S.plan[+b.dataset.i]; e.servings = +b.dataset.s; Sync.op('plan_upsert', e); }
  if (a === 'pver') { const e = S.plan[+b.dataset.i]; e.ver = e.ver === 'light' ? 'orig' : 'light'; Sync.op('plan_upsert', e); }
  if (a === 'plopen') { const k = b.dataset.day + ':' + (b.dataset.m || 'dinner'); S.loPick = S.loPick === k ? null : k; }
  if (a === 'plocancel') { S.loPick = null; }
  if (a === 'plo') { const e = { uid: Sync.newId(), kind: 'leftover', id: b.dataset.id, ver: b.dataset.v || 'orig', servings: 2, portion: 1, day: +b.dataset.day, meal: b.dataset.m || 'dinner' }; S.plan.push(e); Sync.op('plan_upsert', e); S.loPick = null; }
  if (a === 'pout') { const e = { uid: Sync.newId(), kind: 'out', id: '_out', ver: 'orig', servings: 2, day: +b.dataset.day, note: '', meal: b.dataset.m || 'dinner' }; S.plan.push(e); Sync.op('plan_upsert', e); }
  if (a === 'pport') { const e = S.plan[+b.dataset.i]; e.portion = +b.dataset.p; Sync.op('plan_upsert', e); }
  if (a === 'pmove') { S.moveIdx = +b.dataset.i; render(); return; }
  if (a === 'pmovex') { S.moveIdx = null; render(); return; }
  if (a === 'pmto') {
    const e = S.plan[S.moveIdx], to = +b.dataset.d; S.moveIdx = null;
    if (e && to !== e.day) {
      const from = e.day;
      // swap: whatever was on the target day goes to this dish's day
      S.plan.filter(x => x.day === to && x !== e).forEach(x => { x.day = from; Sync.op('plan_upsert', x); });
      e.day = to; Sync.op('plan_upsert', e); persist(); S.planDay = to;
    }
    render(); return;
  }
  if (a === 'wkprev' || a === 'wknext') { S.weekOff = Math.max(-1, Math.min(4, (S.weekOff || 0) + (a === 'wknext' ? 1 : -1))); S.planDay = null; S.logEdit = false; S.loPick = null; if (Sync.enabled) Sync.refresh(); render(); return; }
  if (a === 'pday') { S.logEdit = false; S.planDay = +b.dataset.d; S.loPick = null; S.logForm = null; S.logMsg = ''; }
  if (a === 'ppick') { S.pickDay = +b.dataset.day; S.addDay = S.pickDay; S.addedDay = null; S.tab = 'cook'; S.recipe = null; window.scrollTo(0, 0); }
  if (a === 'pickcancel') { S.pickDay = null; S.tab = 'plan'; S.recipe = null; }
  if (a === 'pdel') { const [e] = S.plan.splice(+b.dataset.i, 1); Sync.op('plan_delete', e.uid); }
  if (a === 'plpick') { placeConfirm(b); return; }
  if (a === 'plsx') { if (S.plSel) delete S.plSel[b.dataset.i]; }
  if (a === 'pok' && S.plSel && S.plSel[b.dataset.i]) {
    const e = S.plan[+b.dataset.i], p = S.plSel[b.dataset.i]; delete S.plSel[b.dataset.i]; PLS.session = '';
    if (e) { const full = p.addr ? `${p.name}, ${p.addr}` : p.name;
      e.note = (`✓${full}\nhttps://www.google.com/maps/search/?api=1&query=${encodeURIComponent(full)}&query_place_id=${encodeURIComponent(p.id)}`).slice(0, 400); Sync.op('plan_upsert', e); }
    persist(); render(); return;
  }
  if (a === 'pok' || a === 'punok') {
    const e = S.plan[+b.dataset.i]; if (!e) return;
    const inp = document.getElementById('pnote-' + b.dataset.i), raw = (inp ? inp.value : e.note || '').trim();
    if (a === 'pok') { if (!parsePlace(raw).name) { if (inp) inp.focus(); return; } e.note = ('✓' + raw.replace(/^✓/, '')).slice(0, 400); }
    else e.note = parsePlace(e.note).name || String(e.note || '').replace(/^✓/, '');
    Sync.op('plan_upsert', e);
  }
  if (a === 'range') S.range = b.dataset.r;
  persist(); render();
  if (toTop) window.scrollTo(0, 0);
});
document.addEventListener('change', ev => {
  const pn = ev.target.closest('[data-act="pnote"]');
  if (pn) { const e = S.plan[+pn.dataset.i]; if (e) { e.note = pn.value.trim().slice(0, 400); Sync.op('plan_upsert', e); persist(); } return; }
  const sel = ev.target.closest('select[data-act]');
  if (sel) { if (sel.dataset.act === 'rtype-sel') S.rtype = sel.value; if (sel.dataset.act === 'cuisine-sel') S.cuisine = sel.value; render(); return; }
  const c = ev.target.closest('[data-act="check"],[data-act="prep"]'); if (!c) return;
  if (c.dataset.act === 'check') { const k = c.dataset.k; if (c.checked) { S.checked[k] = true; Sync.op('check_add', k); } else { delete S.checked[k]; Sync.op('check_del', k); } persist(); }
  else { const r = byId(S.recipe), pk = r.id + ':' + (r.versions.light ? S.ver : 'orig'); S.prep[pk] = S.prep[pk] || {}; S.prep[pk][c.dataset.k] = c.checked; }
  const y = window.scrollY; render(); window.scrollTo(0, y);
});
function placeConfirm(b) {
  const e = S.plan[+b.dataset.i]; if (!e) return;
  if (document.activeElement && document.activeElement.blur) document.activeElement.blur(); // let the box's own "change" save first, then overwrite it
  const full = b.dataset.addr ? `${b.dataset.name}, ${b.dataset.addr}` : b.dataset.name; PLS.session = '';
  e.note = (`✓${full}\nhttps://www.google.com/maps/search/?api=1&query=${encodeURIComponent(full)}&query_place_id=${encodeURIComponent(b.dataset.id)}`).slice(0, 400);
  Sync.op('plan_upsert', e); persist(); render();
}
document.addEventListener('pointerdown', ev => { const b = ev.target.closest && ev.target.closest('.psi[data-act="plpick"]'); if (!b) return; ev.preventDefault(); PLS.swallow = Date.now() + 700; placeConfirm(b); });
// back to the app after a while: show this week and today again
(function () {
  let hiddenAt = 0, day = new Date().toDateString();
  document.addEventListener('visibilitychange', () => {
    if (document.visibilityState === 'hidden') { hiddenAt = Date.now(); return; }
    const newDay = new Date().toDateString() !== day; day = new Date().toDateString();
    if (newDay || (hiddenAt && Date.now() - hiddenAt > 30 * 60e3)) { S.weekOff = 0; S.planDay = null; S.logEdit = false; S.dayOff = 0; render(); }
  });
})();
// changing how many portions a logged item was: scale its calories and macros with it
document.addEventListener('change', ev => {
  const inp = ev.target.closest && ev.target.closest('.pq input'); if (!inp) return;
  const e = S.intake.find(x => x.uid === inp.dataset.u); if (!e) return;
  const nv = Math.round(Math.min(20, Math.max(0.1, parseFloat(String(inp.value).replace(',', '.')) || 0)) * 10) / 10;
  const ov = +e.portion || 1; if (!nv || nv === ov) { inp.value = ov; return; }
  const f = nv / ov; e.portion = nv;
  for (const k of ['kcal', 'P', 'C', 'F']) if (e[k] != null) e[k] = Math.round(e[k] * f * (k === 'kcal' ? 1 : 10)) / (k === 'kcal' ? 1 : 10);
  save('intake', S.intake); Sync.op('intake_upsert', e); render();
});
// typing a restaurant name: Google Places suggestions under the box (server-side key; quiet if not set up)
const PLS = { timer: 0, session: '', loc: null, asked: false, off: false };
function plsLoc() {
  if (PLS.asked || !navigator.geolocation) return; PLS.asked = true;
  navigator.geolocation.getCurrentPosition(p => { PLS.loc = { lat: p.coords.latitude, lng: p.coords.longitude }; }, () => {}, { maximumAge: 3600e3, timeout: 8000 });
}
document.addEventListener('focusin', ev => { if (ev.target.matches && ev.target.matches('[data-act="pnote"]') && Sync.enabled && !PLS.off) plsLoc(); });
document.addEventListener('input', ev => {
  const pn = ev.target.closest && ev.target.closest('[data-act="pnote"]');
  if (!pn || !Sync.enabled || PLS.off) return;
  const idx = pn.dataset.i, q = pn.value.trim(), box = document.getElementById('psug-' + idx);
  clearTimeout(PLS.timer);
  if (q.length < 2 || /^https?:/.test(q)) { if (box) box.innerHTML = ''; return; }
  PLS.timer = setTimeout(async () => {
    if (!PLS.session) PLS.session = Sync.newId();
    const r = await Sync.invoke('place-search', { q, session: PLS.session, lang: LANG, ...(PLS.loc || {}) });
    const d = (r && r.data) || r || {};
    if (d.error === 'not_configured') { PLS.off = true; return; }
    const el = document.getElementById('psug-' + idx); if (!el || (document.getElementById('pnote-' + idx) || {}).value.trim() !== q) return;
    el.innerHTML = (d.items || []).map(p => `<button type="button" class="psi" data-act="plpick" data-i="${idx}" data-id="${esc(p.id)}" data-name="${esc(p.name)}" data-addr="${esc(p.addr)}"><b>${esc(p.name)}</b><span>${esc(p.addr)}</span></button>`).join('');
  }, 300);
});
document.addEventListener('input', ev => {
  if (ev.target.id !== 'q') return;
  S.q = ev.target.value; const pos = ev.target.selectionStart; render();
  const el = document.getElementById('q'); el.focus(); el.setSelectionRange(pos, pos);
});

// ---- "Update" box at the bottom of each recipe: notes collected for the next recipe update ----
S.updates = load('updates', []);
function updatesSection(r) {
  const list = (S.updates || []).filter(u => u.recipe === r.id);
  const who = u => ((Sync.st && Sync.st.members) || []).find(m => m.user_id === u.by) || {};
  return `<section class="panel upd" id="upd"><span class="label">${t('updH')}</span><p class="muted small">${t('updSub')}</p>
    ${list.length ? `<ul class="updlist">${list.map(u => `<li class="${u.status}"><div><span class="ustat">${t(u.status === 'done' ? 'updDone' : 'updOpen')}</span><span class="muted small">${esc(who(u).display_name || '')} · ${esc(String(u.at || '').slice(0, 10))}</span></div><p>${esc(u.body)}</p>
      ${u.by === me() && u.status === 'open' ? `<button class="linkish small" data-act="upddel" data-id="${u.id}">${t('updDelA')}</button>` : ''}</li>`).join('')}</ul>` : ''}
    <label class="field"><span class="sr">${t('updH')}</span><textarea id="upd-body" rows="3" maxlength="1000" placeholder="${esc(t('updPh'))}"></textarea></label>
    <button class="action" data-act="updsend" style="align-self:flex-start">${t('updSend')}</button>
    ${S.updMsg ? `<p class="toast" role="status">${t('updSaved')}</p>` : ''}</section>`;
}
document.addEventListener('click', ev => {
  const b = ev.target.closest('[data-act="updsend"],[data-act="upddel"]'); if (!b) return;
  if (b.dataset.act === 'updsend') {
    const el = document.getElementById('upd-body'), body = (el && el.value || '').trim(); if (!body || !S.recipe) return;
    const u = { id: Sync.newId(), recipe: S.recipe, body: body.slice(0, 1000), by: me(), status: 'open', at: new Date().toISOString() };
    S.updates.push(u); save('updates', S.updates); Sync.op('upd_add', u); S.updMsg = true;
  } else {
    S.updates = S.updates.filter(u => u.id !== b.dataset.id); save('updates', S.updates); Sync.op('upd_del', b.dataset.id);
  }
  render(); setTimeout(() => { const s = document.getElementById('upd'); if (s) s.scrollIntoView({ block: 'center' }); }, 0);
}, true);

// ---- eating out ↔ Google Maps: a pasted share link opens that place; a typed name searches Maps ----
function parsePlace(note) {
  let s = String(note || ''); const ok = s.startsWith('✓'); if (ok) s = s.slice(1);
  const m = s.match(/https?:\/\/\S+/);
  const url = m && /(maps\.app\.goo\.gl|goo\.gl\/maps|google\.[a-z.]+\/maps|maps\.google\.)/i.test(m[0]) ? m[0] : null;
  let name = s.replace(/https?:\/\/\S+/g, '').split('\n').map(x => x.trim()).filter(Boolean)[0] || '';
  // a shared place often comes as "Name, 123 Street, City" or "Name 123 Street…": keep just the name
  name = name.replace(/\s*[·|]\s.*$/, '').replace(/,.*$/, '').replace(/\s+\d{1,6}\s+[A-Za-z0-9].*$/, '').trim();
  const full = s.replace(/https?:\/\/\S+/g, '').replace(/\s+/g, ' ').trim();
  return { url, name, ok, full };
}
// a confirmed place: the shared Maps link if there was one, otherwise a Maps search for the exact name (opens the place when it's unique)
function placeUrl(p) { return p.url || 'https://www.google.com/maps/search/?api=1&query=' + encodeURIComponent(p.full || p.name); }
function mapsHref(note) {
  const p = parsePlace(note);
  if (p.url) return p.url;
  return 'https://www.google.com/maps/search/?api=1&query=' + encodeURIComponent(p.name || (LANG === 'en' ? 'restaurants near me' : '附近餐厅'));
}
function outPlace(e) {
  const p = parsePlace(e.note);
  if (!p.url) return '';
  return `<a class="placelink" href="${esc(p.url)}" target="_blank" rel="noopener">${esc(p.name || 'Google Maps')} ›</a>`;
}
function outBody(e, idx) {
  const p = parsePlace(e.note);
  if (p.ok && p.name) return `<a class="placecard" href="${esc(placeUrl(p))}" target="_blank" rel="noopener">${ICON.pin || ''}<span>${esc(p.name)}</span><span class="chev" aria-hidden="true">›</span></a>
    <button class="linkish small" data-act="punok" data-i="${idx}">${t('placeEdit')}</button>`;
  const sel = (S.plSel || {})[idx];
  if (sel) return `<div class="placesel">${ICON.pin || ''}<div><b>${esc(sel.name)}</b>${sel.addr ? `<span class="muted small">${esc(sel.addr)}</span>` : ''}</div></div>
    <div class="chips"><button class="chip sm ok" data-act="pok" data-i="${idx}">✓ ${t('placeOk')}</button><button class="chip sm" data-act="plsx" data-i="${idx}">${t('placeAgain')}</button></div>`;
  return `${outPlace(e)}<label class="field slim"><span class="sr">${t('outPh')}</span><input type="text" id="pnote-${idx}" data-act="pnote" data-i="${idx}" maxlength="400" placeholder="${esc(t('outPh'))}" value="${esc(e.note || '')}" autocomplete="off"></label><div class="psug" id="psug-${idx}" role="listbox"></div>
    <div class="chips"><button class="chip sm" data-act="pok" data-i="${idx}">${t('placeOkTyped')}</button></div><p class="muted small">${t('placeHint')}</p>`;
}

// keep the screen on while the app is open (cooking with messy hands); re-acquire when the app comes back to the front
(function keepAwake() {
  if (!('wakeLock' in navigator)) return;
  let lock = null;
  const get = async () => { try { if (document.visibilityState === 'visible' && !lock) { lock = await navigator.wakeLock.request('screen'); lock.addEventListener('release', () => { lock = null; }); } } catch (e) { lock = null; } };
  document.addEventListener('visibilitychange', get);
  ['pointerdown', 'touchend'].forEach(ev => document.addEventListener(ev, get, { passive: true }));
  get();
})();
