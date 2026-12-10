// ---- Today: food log and daily goals (Phase 5a) ----
// Entries: { uid, user, date 'YYYY-MM-DD', meal, recipe_id, ver, portion, label, kcal, P, C, F }
// user is the Supabase user id in the synced app, 'me' in the preview.
Object.assign(T.zh, {
  tToday: '今天', plIncl: n => `含晚饭计划 ${n} kcal`, woH: '运动', woAdd: '记运动', woNone: '今天没有手动记的运动。Apple Watch 记到的会自动算进去。', woMin: '多少分钟', woKcal: '消耗（kcal，可改）', woHint: '热量按类型、时长和你最近的体重估算。只记 Apple Watch 没记到的，免得重复。', woSave: '保存', minS: '分钟', wo_walk: '散步', wo_run: '跑步', wo_bike: '骑车', wo_strength: '力量', wo_yoga: '瑜伽', wo_swim: '游泳', wo_hiit: 'HIIT', wo_other: '其他', weekH: '本周热量', weekLogged: n => `记录了 ${n} 天`, weekAvg: '日均热量', weekOnK: '没超热量的天', weekOnP: '蛋白达标的天', bodyFat: '体脂率', burnedB: n => `运动 +${n}`, comboBtn: '组合一餐', comboH: '组合一餐', comboHint: '用上面的搜索、扫码、常吃的或计划里的菜加进来，每加一样都会放到这里；加完一起记。', comboEmpty: '还没有加东西。', comboName: '给这顿起个名字（存到常吃的，下次一键记）', comboLog: n => `记这一餐 · ${n} kcal`, comboCancel: '取消组合', comboAdd: '加到这一餐', mealAdd: '+ 添加', mealNone: '还没记', macOver: n => `${n}超出`, stepsH: '步数', burnedH: '消耗热量', exMin: n => `运动 ${n} 分钟`, recovH: '恢复（Oura）', noAct: '今天还没有运动数据', pageN: (i, n) => `第 ${i} / ${n} 页`, swipeHint: '左右滑动看更多', wH: '体重', wLb: '体重 lb', wBf: '体脂 %', wSave: '记录', wLogBtn: '记体重', wUpdate: '更新', wDel: '删除这天的体重', wSaved: '已记录。', wBad: '请输入 50–550 之间的体重（lb）。', wTrend: (t, c) => `趋势 ${t} lb${c != null ? ` · 每周 ${c > 0 ? '+' : ''}${c} lb` : ''}`, wLast: d => `最近一次：${d}`, wNone: '还没有记录。每天早上空腹称一次最准。', wWeek: n => `本周 ${n}/7 天`, wStreak: n => `连续 ${n} 天`, w30: '过去 30 天', todayEyebrow: 'Today · 今天', kLeft: '还能吃', kOver: '超出目标', kEaten: '已吃热量', eatGoal: (e, g) => `已吃 ${e} · 目标 ${g}`, macLeft: n => `${n}还差`, macEaten: n => `${n}已吃`, logJump: '记一餐', goalSet: '在「我」里设每天的目标', eaten: '已吃', left: n => `还差 ${n}`, over: n => `超了 ${n}`,
  protein: '蛋白质', carbs: '碳水', fat: '脂肪', mealB: '早餐', mealL: '午餐', mealD: '晚餐', mealS: '加餐', nothing: '还没记录',
  logTitle: '记一餐', fromPlan: '这天计划里的', noPlanToday: '今天菜单上没有菜。可以在食谱里打开一道菜记录，或者手填。',
  other: '手填其他食物', foodName: '吃了什么', kcalL: '热量 kcal', proteinL: '蛋白质 g', carbsL: '碳水 g', fatL: '脂肪 g', portion: '份量', meal: '哪一餐',
  log: '记录', logged: '已记到今天。', remove: '删除', goalsH: '每天的目标', kcalGoal: '热量 kcal', proteinGoal: '蛋白质 g', saveGoals: '保存目标',
  goalsSaved: '目标已保存。', goalsHint: '只用来显示进度。对方也看得到你的记录和目标。', logRecipe: '记到今天的饮食', portionN: p => `${p} 份`,
  dayLabel: d => `${d.getMonth() + 1}月${d.getDate()}日 ${DAYS_I.zh[(d.getDay() + 6) % 7]}`, prevDay: '前一天', nextDay: '后一天', today: '回到今天',
  photoBtn: '拍照 / 相册估算热量', suppH: '补剂', photoCam: '拍照估算', photoLib: '从相册选', aiMeta: (c, n) => `AI 估算 · 可信度${{ low: '低', medium: '中', high: '高' }[c] || ''}${n ? ' · ' + n : ''}`, aiHint: '改克数或份量，总数会跟着变；也可以直接改下面的总数。', aiPortion: '份量', aiGrams: n => `${n} 的克数`, aiDel: n => `去掉 ${n}`, aiTotals: '名称和总数', photoBusy: '正在看照片…', photoNote: (c, n) => `AI 估算，可信度${{ low: '低', medium: '中', high: '高' }[c] || ''}。${n || ''} 数字可以改了再记录。`,
  photoErr: { not_configured: '拍照估算还没开通：需要在 Supabase 里加一个 API key（见 Claude 的说明）。', daily_cap: '今天拍照估算的次数用完了，明天再试，或者手填。', not_food: '照片里好像没有食物，换一张试试。', offline: '没联网，联网后再试。', bad_image: '照片读不出来，换一张试试。', default: '估算失败了，可以再试一次或者手填。' },
  photoLocal: '拍照估算只在同步版里能用。',
  healthH: '健康数据', steps: '步数', activeKcal: '活动消耗', exercise: '锻炼', restingHr: '静息心率', weight: '体重', sleep: '睡眠',
  readiness: 'Readiness 准备度', sleepScore: '睡眠分', hrv: 'HRV', minutes: n => `${n} 分钟`, hrsMin: (h, m) => `${h} 小时 ${m} 分`,
  noHealth: '这天还没有健康数据。', setupHealth: '设置 Apple Health 自动上传',
  ahH: 'Apple Health 自动上传', ahNone: '还没有设置。生成一个上传码，再按下面的步骤在 iPhone 上建一个快捷指令。', ahHas: d => `上传码建于 ${d}。忘了的话可以重新生成，旧的会失效。`,
  ahGen: '生成上传码', ahRegen: '重新生成上传码', ahShown: '这个上传码只显示这一次，先复制到快捷指令里：', copy: '复制', copied: '已复制', ahUrl: '上传地址',
  ahSteps: '在 iPhone 上怎么设置', ahLast: d => `最近一次上传：${d}`,
  dbSearch: '搜食物库', dbPh: '比如 鸡胸肉、豆浆、greek yogurt', dbGo: '搜', dbBusy: '搜索中…', dbNone: '没找到。换个说法，或者用英文搜（食物库是英文的）。', dbHint: '免费的美国农业部（USDA）和 Open Food Facts 食物库，英文搜结果最多。',
  scan: '扫条形码', scanBusy: '在读条形码…', scanFail: '没读出条形码。拍近一点、对准条码再试，或者手动输入数字：', barNum: '条形码数字', barGo: '查', barNone: '这个条形码在库里没找到，可以手填。',
  per100: '每 100 g', amount: '吃了多少（克）', oneServing: s => `1 份（${s}）`, g100: '100 g',
  ouraH: 'Oura', ouraConnect: '连接 Oura', ouraOff: '还没连接。点下面的按钮，用你的 Oura 账号登录并同意，就连上了。', ouraOn: d => `已连接${d ? `，最近同步：${d}` : ''}。每天早上和下午自动同步。`,
  ouraSync: '现在同步', ouraSyncing: '同步中…', ouraDisc: '断开 Oura', ouraErr: { not_configured: 'Oura 的 Client ID 和 Secret 还没加到 Supabase（见 Claude 的说明）。', default: '没连上，再试一次。' },
  ouraBack: { connected: 'Oura 已连接，最近 30 天的数据正在同步。', cancelled: '你取消了 Oura 授权。', expired: '授权超时了，再点一次「连接 Oura」。', failed: 'Oura 授权没成功，再试一次。' },
  ouraLastErr: e => `上次同步出错：${e}`,
  alsoFor: n => `同时给 ${n} 记一份`, loggedBoth: n => `已记到你和 ${n} 今天的饮食里。`,
  foodsH: '常吃的', quickH: '快速记录', qPhoto: '拍照', qScan: '扫码', qSearch: '搜食物', qPhotoS: '拍一下估热量', qScanS: '包装食品', qSearchS: '查食物数据库', qFoodsS: '一键记', qWoS: '手表没记到的', qWS: '早上空腹称', foodsAll: n => `全部 ${n} 个`, foodsLess: '收起', foodSearch: '搜常吃的', saveFood: '存到常吃的，下次直接选', removeFood: '从常吃里删掉', noFoods: '手填或拍照记过的食物会存在这里，下次点一下就能记。', perPortion: '每份',
  whose: '看谁的', readOnly: n => `${n} 的记录，只能看。`, macroShort: (p, c, f) => `蛋白 ${p} · 碳水 ${c} · 脂肪 ${f}`, partnerNoGoal: '还没设目标',
});
Object.assign(T.en, {
  tToday: 'Today', todayEyebrow: 'Today', goalSet: 'Set daily goals in Me', eaten: 'Eaten', left: n => `${n} to go`, over: n => `${n} over`,
  protein: 'Protein', carbs: 'Carbs', fat: 'Fat', mealB: 'Breakfast', mealL: 'Lunch', mealD: 'Dinner', mealS: 'Snack', nothing: 'Nothing logged yet',
  logTitle: 'Log a meal', plIncl: n => `Includes planned dinner ${n} kcal`, woH: 'Exercise', woAdd: 'Add exercise', woNone: 'No manual exercise today. Whatever your Apple Watch records is counted automatically.', woMin: 'Minutes', woKcal: 'Burned (kcal, editable)', woHint: 'Estimated from the type, how long, and your latest weight. Only add what the Watch missed, so it isn\u2019t counted twice.', woSave: 'Save', minS: 'min', wo_walk: 'Walk', wo_run: 'Run', wo_bike: 'Cycling', wo_strength: 'Strength', wo_yoga: 'Yoga', wo_swim: 'Swim', wo_hiit: 'HIIT', wo_other: 'Other', weekH: 'This week', weekLogged: n => `${n} ${n === 1 ? 'day' : 'days'} logged`, weekAvg: 'Avg per day', weekOnK: 'Within calories', weekOnP: 'Protein hit', bodyFat: 'Body fat', burnedB: n => `+${n} burned`, comboBtn: 'Build a meal', comboH: 'Building a meal', comboHint: 'Add things with search, scan, My foods or the plan above; each one lands here, then log them together.', comboEmpty: 'Nothing added yet.', comboName: 'Name this meal (saved to My foods for one-tap next time)', comboLog: n => `Log this meal · ${n} kcal`, comboCancel: 'Cancel', comboAdd: 'Add to this meal', mealAdd: '+ Add', mealNone: 'Nothing yet', macOver: n => `${n} over`, stepsH: 'Steps', burnedH: 'Calories burned', exMin: n => `${n} min exercise`, recovH: 'Recovery (Oura)', noAct: 'No activity data for this day yet', pageN: (i, n) => `Page ${i} of ${n}`, swipeHint: 'Swipe for more', wH: 'Weight', wLb: 'Weight (lb)', wBf: 'Body fat %', wSave: 'Log', wLogBtn: 'Log weight', wUpdate: 'Update', wDel: 'Delete this day’s weight', wSaved: 'Logged.', wBad: 'Enter a weight between 50 and 550 lb.', wTrend: (t, c) => `Trend ${t} lb${c != null ? ` · ${c > 0 ? '+' : ''}${c} lb / week` : ''}`, wLast: d => `Last: ${d}`, wNone: 'Nothing logged yet. Weigh in the morning before eating for the steadiest numbers.', wWeek: n => `${n}/7 this week`, wStreak: n => `${n}-day streak`, w30: 'Last 30 days', kLeft: 'Calories left', kOver: 'Over goal', kEaten: 'Calories eaten', eatGoal: (e, g) => `${e} eaten · goal ${g}`, macLeft: n => `${n} left`, macEaten: n => `${n} eaten`, logJump: 'Log a meal', fromPlan: 'On this day’s plan', noPlanToday: 'Nothing planned today. Open a recipe to log it, or enter something by hand.',
  other: 'Something else', foodName: 'What you ate', kcalL: 'Calories (kcal)', proteinL: 'Protein (g)', carbsL: 'Carbs (g)', fatL: 'Fat (g)', portion: 'Portion', meal: 'Meal',
  log: 'Log it', logged: 'Logged for today.', remove: 'Remove', goalsH: 'Daily goals', kcalGoal: 'Calories (kcal)', proteinGoal: 'Protein (g)', saveGoals: 'Save goals',
  goalsSaved: 'Goals saved.', goalsHint: 'Only used to show progress. Your partner can see your log and goals too.', logRecipe: 'Log to today’s food', portionN: p => `${p} portion${p === 1 ? '' : 's'}`,
  dayLabel: d => d.toLocaleDateString('en-US', { weekday: 'short', month: 'short', day: 'numeric' }), prevDay: 'Previous day', nextDay: 'Next day', today: 'Back to today',
  photoBtn: 'Photo estimate', suppH: 'Supplements', photoCam: 'Take a photo', photoLib: 'Choose from album', aiMeta: (c, n) => `AI estimate · ${c || 'unknown'} confidence${n ? ' · ' + n : ''}`, aiHint: 'Change grams or the portion and the totals follow; or edit the totals below directly.', aiPortion: 'Portion', aiGrams: n => `Grams of ${n}`, aiDel: n => `Remove ${n}`, aiTotals: 'Name and totals', photoBusy: 'Looking at the photo…', photoNote: (c, n) => `AI estimate, ${c || 'unknown'} confidence. ${n || ''} Adjust the numbers before logging if needed.`,
  photoErr: { not_configured: 'Photo estimates aren’t switched on yet: an API key needs adding in Supabase (see Claude’s note).', daily_cap: 'Today’s photo estimates are used up. Try tomorrow or enter it by hand.', not_food: 'That photo doesn’t seem to show food. Try another.', offline: 'You’re offline. Try again when connected.', bad_image: 'Couldn’t read that photo. Try another.', default: 'The estimate failed. Try again or enter it by hand.' },
  photoLocal: 'Photo estimates work only in the synced app.',
  healthH: 'Health', steps: 'Steps', activeKcal: 'Active energy', exercise: 'Exercise', restingHr: 'Resting heart rate', weight: 'Weight', sleep: 'Sleep',
  readiness: 'Readiness', sleepScore: 'Sleep score', hrv: 'HRV', minutes: n => `${n} min`, hrsMin: (h, m) => `${h} h ${m} min`,
  noHealth: 'No health data for this day yet.', setupHealth: 'Set up Apple Health upload',
  ahH: 'Apple Health upload', ahNone: 'Not set up yet. Create an upload code, then build a Shortcut on your iPhone with the steps below.', ahHas: d => `Upload code created ${d}. If you lose it, create a new one; the old one stops working.`,
  ahGen: 'Create upload code', ahRegen: 'Create a new upload code', ahShown: 'This code is shown only once. Copy it into the Shortcut now:', copy: 'Copy', copied: 'Copied', ahUrl: 'Upload address',
  ahSteps: 'How to set it up on iPhone', ahLast: d => `Last upload: ${d}`,
  dbSearch: 'Search foods', dbPh: 'e.g. chicken breast, soy milk, greek yogurt', dbGo: 'Search', dbBusy: 'Searching\u2026', dbNone: 'Nothing found. Try other words; the database is in English.', dbHint: 'Free USDA and Open Food Facts databases; English searches find the most.',
  scan: 'Scan a barcode', scanBusy: 'Reading the barcode\u2026', scanFail: 'Couldn\u2019t read a barcode. Get closer and centre it, or type the number:', barNum: 'Barcode number', barGo: 'Look up', barNone: 'That barcode isn\u2019t in the database. Enter it by hand instead.',
  per100: 'per 100 g', amount: 'How much (grams)', oneServing: s => `1 serving (${s})`, g100: '100 g',
  ouraH: 'Oura', ouraConnect: 'Connect Oura', ouraOff: 'Not connected. Tap below, sign in with your Oura account and approve.', ouraOn: d => `Connected${d ? `; last sync ${d}` : ''}. Syncs automatically every morning and afternoon.`,
  ouraSync: 'Sync now', ouraSyncing: 'Syncing\u2026', ouraDisc: 'Disconnect Oura', ouraErr: { not_configured: 'The Oura Client ID and Secret haven\u2019t been added to Supabase yet.', default: 'Couldn\u2019t connect. Try again.' },
  ouraBack: { connected: 'Oura connected; the last 30 days are syncing.', cancelled: 'You cancelled the Oura sign-in.', expired: 'The sign-in timed out. Tap Connect Oura again.', failed: 'The Oura sign-in didn\u2019t work. Try again.' },
  ouraLastErr: e => `Last sync error: ${e}`,
  alsoFor: n => `Also log it for ${n}`, loggedBoth: n => `Logged for you and ${n}.`,
  foodsAll: n => `All ${n}`, foodsLess: 'Show less', foodsH: 'My foods', quickH: 'Quick log', qPhoto: 'Photo', qScan: 'Scan', qSearch: 'Search', qPhotoS: 'Snap to estimate', qScanS: 'Packaged food', qSearchS: 'Food database', qFoodsS: 'One tap', qWoS: 'Not on your watch', qWS: 'Morning, before food', foodSearch: 'Search my foods', saveFood: 'Save to My foods for next time', removeFood: 'Remove from My foods', noFoods: 'Foods you enter by hand or from a photo are kept here, so next time it\u2019s one tap.', perPortion: 'per portion',
  whose: 'Whose log', readOnly: n => `${n}’s log, view only.`, macroShort: (p, c, f) => `P ${p} · C ${c} · F ${f} g`, partnerNoGoal: 'No goals yet',
});
ICON.today = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v3m0 12v3M3 12h3m12 0h3M5.6 5.6l2.1 2.1m8.6 8.6 2.1 2.1m0-12.8-2.1 2.1m-8.6 8.6-2.1 2.1"/><circle cx="12" cy="12" r="3.2"/></svg>';

const MEALS = ['breakfast', 'lunch', 'dinner', 'snack'];
const mealName = m => t({ breakfast: 'mealB', lunch: 'mealL', dinner: 'mealD', snack: 'mealS' }[m]);
const PORTIONS = [0.5, 0.8, 1, 1.5, 2];
S.intake = load('intake', []);
S.goals = load('goals', {});          // { [user]: { kcal, protein } }
S.foods = load('foods', []);
S.alsoPartner = load('alsoPartner', false);
Object.assign(S, { foodQ: '', dayOff: 0, whose: null, logForm: null, logMsg: '', photo: null, ingest: null, health: load('health', {}), weights: load('weights', {}), wMsg: '', workouts: load('workouts', []), woForm: null });
const persistFit = () => { save('intake', S.intake); save('goals', S.goals); save('foods', S.foods); };

const me = () => (Sync.enabled && Sync.st.user ? Sync.st.user.id : 'me');
const pad2 = n => String(n).padStart(2, '0');
const ymdOf = d => `${d.getFullYear()}-${pad2(d.getMonth() + 1)}-${pad2(d.getDate())}`;
function dateAt(off) { const d = new Date(); d.setHours(12, 0, 0, 0); d.setDate(d.getDate() + off); return d; }
function mondayOf(d) { const x = new Date(d); x.setDate(x.getDate() - (x.getDay() + 6) % 7); return ymdOf(x); }
function defaultMeal() { if (S.logMeal) return S.logMeal; const h = new Date().getHours(); return h < 10 ? 'breakfast' : h < 15 ? 'lunch' : h < 21 ? 'dinner' : 'snack'; }
// "610–770" -> 690: a range is logged at its midpoint
const mid = s => { const a = String(s).replace(/,/g, '').match(/[\d.]+/g).map(Number); return a.reduce((x, y) => x + y, 0) / a.length; };

function recipeEntry(r, ver, portion, meal, date) {
  const n = (r.versions[ver] || r.versions.orig).n;
  const k = x => Math.round(mid(x) * portion);
  return { uid: Sync.newId(), user: me(), date, meal, recipe_id: r.id, ver: r.versions[ver] ? ver : 'orig', portion, label: '', kcal: k(n.kcal), P: k(n.P), C: k(n.C), F: k(n.F) };
}
function partner() { return Sync.enabled && Sync.st.user ? Sync.st.members.find(m => m.user_id !== Sync.st.user.id) : null; }
function addEntry(e, single) {
  if (S.combo && !e.combo) { S.combo.items.push({ label: entryTitle(e) + (e.portion && e.portion !== 1 ? ` × ${e.portion}` : ''), kcal: e.kcal || 0, P: e.P || 0, C: e.C || 0, F: e.F || 0 }); return null; }
  S.intake.push(e); persistFit(); Sync.op('intake_upsert', e);
  const p = partner();
  if (!single && S.alsoPartner && p) { const copy = { ...e, uid: Sync.newId(), user: p.user_id }; S.intake.push(copy); persistFit(); Sync.op('intake_upsert', copy); return p.display_name || ''; }
  return null;
}
function entryTitle(e) {
  if (!e.recipe_id) { const sp = typeof SUPPS !== 'undefined' && SUPPS.find(x => x.label === e.label); return sp ? (sp[LANG] || sp.en) : e.label; }
  const r = byId(e.recipe_id); if (!r) return e.label || e.recipe_id;
  return title(r) + (r.versions.light ? ` · ${t(e.ver === 'light' ? 'light' : 'orig')}` : '');
}

function bar(label, val, goal, unit) {
  const pct = goal ? Math.min(100, Math.round(val / goal * 100)) : 0, overBy = goal && val > goal;
  const note = goal ? (overBy ? t('over', `${val - goal} ${unit}`) : t('left', `${goal - val} ${unit}`)) : '';
  return `<div class="gbar"><div class="gtop"><span>${label}</span><b>${val}${goal ? ` / ${goal}` : ''} ${unit}</b></div>
    ${goal ? `<div class="track"><span class="${overBy ? 'over' : ''}" style="width:${pct}%"></span></div><span class="muted gnote">${note}</span>` : ''}</div>`;
}

// supplements: generic types (no brands). Taking one logs it as a snack entry so protein counts toward the day.
const SUPPS = [
  { k: 'whey', label: '乳清蛋白 · Whey protein', zh: '乳清蛋白', en: 'Whey protein', dose: { zh: '1 勺（约 30 g）', en: '1 scoop (~30 g)' }, kcal: 120, P: 23, C: 3, F: 2 },
  { k: 'collagen', label: '胶原蛋白肽 · Collagen peptides', zh: '胶原蛋白肽', en: 'Collagen peptides', dose: { zh: '2 勺（20 g）', en: '2 scoops (20 g)' }, kcal: 70, P: 18, C: 0, F: 0 },
  { k: 'creatine', label: '肌酸 · Creatine', zh: '肌酸', en: 'Creatine', dose: { zh: '5 g', en: '5 g' }, kcal: 0, P: 0, C: 0, F: 0 },
  { k: 'eaa', label: '必需氨基酸 EAA · Essential amino acids', zh: '必需氨基酸（EAA）', en: 'Essential amino acids (EAA)', dose: { zh: '1 勺', en: '1 scoop' }, kcal: 0, P: 0, C: 0, F: 0 },
];
const SUPP_LABELS = new Set(SUPPS.map(x => x.label));
function suppCard(rows, mine) {
  const taken = new Set(rows.filter(e => SUPP_LABELS.has(e.label)).map(e => e.label));
  const n = SUPPS.filter(x => taken.has(x.label)).length;
  return `<section class="acard supps"><div class="whead"><span class="label">${t('suppH')}</span><span class="muted small">${n}/${SUPPS.length}</span></div>
    <div class="suppgrid">${SUPPS.map(x => { const on = taken.has(x.label); return `<button class="supp${on ? ' on' : ''}" data-act="supp" data-k="${x.k}" aria-pressed="${on}" ${mine ? '' : 'disabled'}>
      <span class="sck" aria-hidden="true">${on ? '✓' : ''}</span><span class="snm">${esc(x[LANG] || x.en)}</span><span class="sds">${esc(x.dose[LANG] || x.dose.en)}${x.P ? ` · ${x.P} g ${t('protein').toLowerCase()}` : ''}</span></button>`; }).join('')}</div></section>`;
}
// dinner planned for a day this week counts toward that day until something is logged as dinner
function plannedFor(who, ds) {
  const today = ymdOf(new Date()); if (ds > today) return [];
  const d0 = new Date(ds + 'T12:00:00'); if (mondayOf(d0) !== mondayOf(new Date())) return [];
  const wd = (d0.getDay() + 6) % 7, eaten = S.intake.filter(e => e.user === who && e.date === ds);
  return (S.plans[thisWeekKey()] || []).filter(e => e.day === wd && (isCook(e) || e.kind === 'leftover') && byId(e.id) && !eaten.some(x => x.meal === (e.meal || 'dinner') || (x.recipe_id === e.id && x.meal === (e.meal || 'dinner'))))
    .map(e => ({ ...recipeEntry(byId(e.id), e.ver, e.kind === 'leftover' ? (+e.portion || 1) : 1, e.meal || 'dinner', ds), user: who, planned: true, pv: e.ver, pp: e.kind === 'leftover' ? (+e.portion || 1) : 1 }));
}
// manual workouts (for when the Watch wasn't started): MET × kg × hours, minus the resting part, like Apple's "active" calories
const WO_KINDS = [['walk', 3.5], ['run', 9.8], ['bike', 7.5], ['strength', 5], ['yoga', 2.5], ['swim', 7], ['hiit', 8], ['other', 4]];
function woKg() { const last = Object.keys(S.weights).sort().pop(); return last ? +S.weights[last].kg : 60; }
function woEstimate(kind, min) { const met = (WO_KINDS.find(k => k[0] === kind) || WO_KINDS[7])[1]; return Math.max(0, Math.round((met - 1) * woKg() * (+min || 0) / 60)); }
function workoutsFor(who, ds) { return (S.workouts || []).filter(w => w.user === who && w.date === ds); }
function woCard(who, ds, mine) {
  const list = workoutsFor(who, ds), f = S.woForm;
  const items = list.length ? `<ul class="wol">${list.map(w => `<li><span>${esc(t('wo_' + w.kind) || w.kind)}${w.min ? ` · ${w.min} ${t('minS')}` : ''}</span><b>${w.kcal} kcal</b>${mine ? `<button class="xdel" data-act="wodel" data-u="${w.uid}" aria-label="${t('remove')}">×</button>` : ''}</li>`).join('')}</ul>` : `<p class="muted small">${t('woNone')}</p>`;
  const form = mine && f ? `<div class="woform"><div class="chips">${WO_KINDS.map(([k]) => `<button class="chip sm" data-act="wokind" data-k="${k}" aria-pressed="${f.kind === k}">${t('wo_' + k)}</button>`).join('')}</div>
      <div class="two"><label class="field"><span>${t('woMin')}</span><input id="wo-min" type="number" inputmode="numeric" min="1" max="600" value="${esc(f.min || '')}"></label>
      <label class="field"><span>${t('woKcal')}</span><input id="wo-kcal" type="number" inputmode="numeric" min="0" max="5000" value="${esc(f.kcal ?? '')}"></label></div>
      <p class="muted small">${t('woHint')}</p>
      <div class="row"><button class="action" data-act="wosave">${t('woSave')}</button><button class="ghost" data-act="wocancel">${t('pickCancel')}</button></div></div>` : '';
  return `<section class="panel"><div class="row between"><span class="label">${t('woH')}</span>${mine && !f ? `<button class="ghost sm" data-act="woadd">＋ ${t('woAdd')}</button>` : ''}</div>${items}${form}</section>`;
}
function viewToday() {
  const d = dateAt(S.dayOff), date = ymdOf(d), who = S.whose || me(), mine = who === me();
  const people = Sync.enabled && Sync.st.members.length > 1 ? Sync.st.members : null;
  const rows = S.intake.filter(e => e.user === who && e.date === date), planned = plannedFor(who, date), all = [...rows, ...planned];
  const sum = k => all.reduce((x, e) => x + (e[k] || 0), 0), plK = planned.reduce((x, e) => x + e.kcal, 0);
  const manualK = workoutsFor(who, date).reduce((x, w) => x + (w.kcal || 0), 0);
  const g = S.goals[who] || {}, tg = targetsFor(who, date);
  const name = people ? ((people.find(m => m.user_id === who) || {}).display_name || '') : '';
  const kc = sum('kcal'), gk = tg.kcal, over = gk && kc > gk;
  const big = gk ? Math.abs(gk - kc) : kc;
  const h = mine ? (S.health[date] || {}) : {}, ap = h.apple || {}, ou = h.oura || {};
  const calCard = `<section class="sumcard"><div><b class="big">${big.toLocaleString()}</b>
      <span class="sl">${gk ? t(over ? 'kOver' : 'kLeft') : t('kEaten')}${(ap.active_kcal || 0) + manualK ? ` <span class="burn">${ICON.flameS}${esc(t('burnedB', (ap.active_kcal || 0) + manualK))}</span>` : ''}</span>
      ${gk ? `<span class="ss">${t('eatGoal', kc.toLocaleString(), gk.toLocaleString())}</span>` : ''}${plK ? `<span class="ss">${esc(t('plIncl', plK))}</span>` : ''}</div>
    ${ringSvg(104, 10, gk ? kc / gk : 0, over ? 'var(--over)' : 'var(--ink)', ICON.flame, gk ? Math.round(kc / gk * 100) + '%' : kc + ' kcal', '#F3F3F1')}</section>`;
  const mac = [['P', t('protein'), tg.P, 'var(--p)', ICON.mProt, '#FDEDEA'], ['C', t('carbs'), tg.C, 'var(--c)', ICON.mCarb, '#FCF3DE'], ['F', t('fat'), tg.F, 'var(--f)', ICON.mFat, '#E9F0FC']].map(([k, n, goal, col, ic, tint]) => {
    const v = sum(k), over2 = goal && v > goal;
    return `<div class="mac"><b>${goal ? Math.abs(goal - v) : v}<small>g</small></b><span>${goal ? (over2 ? t('macOver', n) : t('macLeft', n)) : t('macEaten', n)}</span>
      ${ringSvg(64, 7, goal ? v / goal : 0, col, ic, `${v} / ${goal || '–'} g`, tint)}</div>`;
  }).join('');
  const pages = [`<div class="pg">${calCard}<div class="macs">${mac}</div></div>`];
  if (mine) {
    const steps = ap.steps, burned = ap.active_kcal != null || manualK ? (ap.active_kcal || 0) + manualK : null;
    pages.push(`<div class="pg"><div class="two-cards">
      <section class="acard"><span class="ah">${t('stepsH')}</span><b class="an">${steps != null ? steps.toLocaleString() : '–'}<small>/10,000</small></b>
        ${ringSvg(104, 10, steps ? steps / 10000 : 0, 'var(--ink)', ICON.walk, `${steps || 0} / 10000`, '#F3F3F1')}</section>
      <section class="acard"><span class="ah">${t('burnedH')}</span><b class="an">${burned != null ? burned : '–'}<small> kcal</small></b>
        ${ap.exercise_min != null ? `<p class="arow"><svg viewBox="0 0 24 24" aria-hidden="true">${ICON.walk}</svg><span>${esc(t('exMin', ap.exercise_min))}</span></p>` : ''}
        ${ap.resting_hr != null ? `<p class="arow">${ICON.heart}<span>${ap.resting_hr} bpm</span></p>` : ''}
        ${steps == null && burned == null ? `<p class="muted small">${t('noAct')}</p>` : ''}</section></div></div>`);
    if (Object.values(S.health).some(x => x && x.oura)) {
      const cell = (lab, v, pct, col) => `<section class="acard sm"><span class="ah">${lab}</span><b class="an">${v}</b>${pct != null ? `<div class="mtrack"><i style="width:${Math.min(100, pct)}%;background:${col}"></i></div>` : ''}</section>`;
      const sl = ou.sleep_min != null ? `${Math.floor(ou.sleep_min / 60)}h ${ou.sleep_min % 60}m` : '–';
      pages.push(`<div class="pg"><span class="label">${t('recovH')}</span><div class="grid2">
        ${cell(t('readiness'), ou.readiness ?? '–', ou.readiness, 'var(--ok)')}${cell(t('sleepScore'), ou.sleep_score ?? '–', ou.sleep_score, 'var(--f)')}
        ${cell(t('hrv'), ou.hrv_ms != null ? ou.hrv_ms + ' ms' : '–', null)}${cell(t('sleep'), sl, ou.sleep_min != null ? ou.sleep_min / 480 * 100 : null, 'var(--f)')}</div></div>`);
    }
    pages.push(`<div class="pg">${suppCard(rows, mine)}</div>`);
  }
  const pager = pages.length > 1 ? `<div class="pager" id="pager" aria-label="${t('swipeHint')}">${pages.join('')}</div>
    <div class="dots" aria-hidden="true">${pages.map((_, i) => `<i class="${i === (S.todayPage || 0) ? 'on' : ''}"></i>`).join('')}</div>` : pages[0];
  if (pages.length > 1) setTimeout(() => { const el = document.getElementById('pager'); if (el && S.todayPage) el.scrollLeft = S.todayPage * el.clientWidth; }, 0);
  const summary = `${pager}
    ${mine && checkinDue(who) ? `<button class="cibanner linkish" data-act="tab" data-t="me">${t('ciBanner')}</button>` : ''}${!tg.kcal && !tg.P ? `<p class="muted">${mine ? `<button class="linkish" data-act="tab" data-t="me">${t('goalSet')}</button>` : t('partnerNoGoal')}</p>` : ''}`;
  const whoSeg = people ? `<div class="seg" role="group" aria-label="${t('whose')}" style="align-self:flex-start">${people.map(m => `<button data-act="whose" data-u="${m.user_id}" aria-pressed="${m.user_id === who}">${esc(m.display_name || '—')}</button>`).join('')}</div>` : '';
  return `<main><div class="page-head"><div class="bar"><div class="hgroup"><span class="datel">${esc(t('dayLabel', d))}</span><h1>${S.dayOff ? esc(dayShort(d)) : t('tToday')}</h1></div>
      <div class="navbtns"><button class="round" data-act="dprev" aria-label="${t('prevDay')}">‹</button><button class="round" data-act="dnext" aria-label="${t('nextDay')}">›</button></div>${langBtn()}</div>
      ${syncLine()}</div>
    ${weekStrip(who)}${whoSeg}${!mine ? `<p class="muted">${esc(t('readOnly', name))}</p>` : ''}
    ${summary}${weekCard(who, d)}${mine ? weightCard(d, date) : ''}${woCard(who, date, mine)}${mine && S.quick ? quickSheet() : ''}
    ${mine ? `<button class="fab" data-act="quick" aria-expanded="${!!S.quick}" aria-label="${t('quickH')}"><svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg></button>` : ''}</main>`;
}
function quickSheet() {
  const sync = Sync.enabled, it = (act, icon, lab, sub) => `<button class="qa" data-act="${act}">${icon}<b>${lab}</b>${sub ? `<small>${sub}</small>` : ''}</button>`;
  const file = (id, icon, lab, sub, extra) => `<label class="qa">${icon}<b>${lab}</b><small>${sub}</small><input id="${id}" type="file" accept="image/*" ${extra} hidden></label>`;
  return `<div class="sheet-bg" data-act="qx"></div><div class="sheet" role="dialog" aria-modal="true" aria-labelledby="q-t"><h2 id="q-t">${t('quickH')}</h2>
    <div class="qgrid">${sync ? file('q-photo', ICON.camera, t('qPhoto'), t('qPhotoS'), '') + file('q-bar', ICON.barcode, t('qScan'), t('qScanS'), 'capture="environment"') + it('qsearch', ICON.search, t('qSearch'), t('qSearchS')) : ''}
    ${it('qfoods', Q_ICON.star, t('foodsH'), t('qFoodsS'))}${it('qwo', Q_ICON.run, t('woAdd'), t('qWoS'))}${it('qw', Q_ICON.scale, t('wLogBtn'), t('qWS'))}</div>
    <button class="ghost" data-act="qx">${t('cancelPick')}</button></div>`;
}
const Q_ICON = {
  star: '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8-4.3-4.1 5.9-.9z"/></svg>',
  run: '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="14" cy="4.5" r="1.8"/><path d="M8 21l3-6 3 2v5M6 12l3-3.5 4 1 2.5 3.5H19M11 15l-1.5-6.5"/></svg>',
  scale: '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="17" rx="4"/><path d="M8.5 9a5 5 0 0 1 7 0M12 9.5l1.2-1.6"/></svg>',
};
function goLog() {
  S.quick = false; S.logEdit = true; const d0 = dateAt(S.dayOff); S.tab = 'plan';
  S.planDay = mondayOf(d0) === mondayOf(new Date()) ? (d0.getDay() + 6) % 7 : (new Date().getDay() + 6) % 7; S.logForm = null; S.logMsg = '';
}
function scrollToSel(sel) { setTimeout(() => { const el = document.querySelector(sel); if (el) el.scrollIntoView({ block: 'center', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); }, 40); }
function dayShort(d) { return LANG === 'en' ? DAYS_LONG_EN[(d.getDay() + 6) % 7] : DAYS_I.zh[(d.getDay() + 6) % 7]; }

function logPanel(d, date) {
  const f = S.logForm;
  const sameWeek = mondayOf(d) === mondayOf(new Date());
  const planned = sameWeek ? S.plan.filter(e => e.day === (d.getDay() + 6) % 7) : [];
  const chips = planned.length ? `<div class="chips">${planned.map(e => { if (e.kind === 'out') return `<button class="chip" data-act="lother" aria-pressed="false">${esc(t('outT') + (parsePlace(e.note).name ? ' · ' + parsePlace(e.note).name : ''))}</button>`; const r = byId(e.id); return `<button class="chip" data-act="lpick" data-id="${r.id}" data-v="${e.ver}" data-p="${e.kind === 'leftover' ? (+e.portion || 1) : 1}" aria-pressed="${!!(f && f.recipe_id === r.id)}">${esc(e.kind === 'leftover' ? t('loOf', title(r)) : title(r))}</button>`; }).join('')}
      <button class="chip" data-act="lother" aria-pressed="${!!(f && f.other)}">${t('other')}</button></div>`
    : `<p class="muted">${t('noPlanToday')}</p><div class="chips"><button class="chip" data-act="lother" aria-pressed="${!!(f && f.other)}">${t('other')}</button></div>`;
  const q = S.foodQ.trim().toLowerCase();
  const allF = [...S.foods].sort((a, b) => (b.uses - a.uses) || String(b.last_used).localeCompare(String(a.last_used)));
  const hits = q ? allF.filter(x => x.name.toLowerCase().includes(q)) : allF;
  const shown = q || S.foodsAll ? hits.slice(0, 40) : hits.slice(0, 5);
  const foodBlock = S.foods.length ? `<div class="foods"><div class="row between"><span class="label">${t('foodsH')}</span>${!q && allF.length > 5 ? `<button class="linkish sm" data-act="lfall">${S.foodsAll ? t('foodsLess') : t('foodsAll', allF.length)}</button>` : ''}</div>
    ${allF.length > 5 ? `<label class="field fsearch"><span class="sr">${t('foodSearch')}</span>${ICON.search}<input id="l-fq" type="search" placeholder="${t('foodSearch')}" value="${esc(S.foodQ)}"></label>` : ''}
    ${shown.length ? `<ul class="dbres foodl">${shown.map(x => `<li><button data-act="lfood" data-id="${x.id}" aria-pressed="${!!(f && f.food === x.id)}"><span class="nm">${esc(x.name)}</span><span class="q">${x.kcal ?? '–'}<small>kcal</small></span></button></li>`).join('')}</ul>` : `<p class="muted">${t('dbNone')}</p>`}</div>`
    : `<span class="label">${t('foodsH')}</span><p class="muted">${t('noFoods')}</p>`;
  let form = '';
  if (f) {
    const segMeal = `<div class="row"><span class="label">${t('meal')}</span><div class="seg fill">${MEALS.map(m => `<button data-act="lmeal" data-m="${m}" aria-pressed="${f.meal === m}">${mealName(m)}</button>`).join('')}</div></div>`;
    if (f.other) form = `${f.ai ? aiCard(f) : ''}${segMeal}<label class="field"><span>${t('foodName')}</span><input id="l-name" type="text" value="${esc(f.name || '')}"></label>
      <div class="two">${[['l-kcal', 'kcalL', 'kcal'], ['l-p', 'proteinL', 'p'], ['l-c', 'carbsL', 'c'], ['l-f', 'fatL', 'fat']].map(([id, lab, k]) =>
        `<label class="field"><span>${t(lab)}</span><input id="${id}" type="number" inputmode="decimal" min="0" value="${esc(f[k] || '')}"></label>`).join('')}</div>
      <label class="check"><input id="l-keep" type="checkbox" ${f.keep === false ? '' : 'checked'}> ${t('saveFood')}</label>
      <button class="action" data-act="lsave">${t('log')}</button>`;
    else if (f.search) {
      const sr = S.search || {};
      form = `<p class="muted">${t('dbHint')}</p><div class="searchrow"><label class="field"><span class="sr">${t('dbSearch')}</span><input id="l-sq" type="search" enterkeyhint="search" placeholder="${esc(t('dbPh'))}" value="${esc(sr.q || '')}"></label>
        <button class="action" data-act="ldbgo" ${sr.busy ? 'disabled' : ''}>${sr.busy ? t('dbBusy') : t('dbGo')}</button></div>
        ${f.scanFail ? `<p class="err">${t('scanFail')}</p><div class="searchrow"><label class="field"><span class="sr">${t('barNum')}</span><input id="l-bn" type="text" inputmode="numeric" placeholder="${t('barNum')}"></label><button class="action" data-act="lbargo">${t('barGo')}</button></div>` : ''}
        ${sr.error ? `<p class="err">${esc(sr.error === 'not_found' ? t('barNone') : t('dbNone'))}</p>` : ''}
        ${sr.results ? (sr.results.length ? `<ul class="dbres">${sr.results.map((x, i) => `<li><button data-act="ldbpick" data-i="${i}"><span class="nm">${esc(x.name)}${x.brand ? ` <small>${esc(x.brand)}</small>` : ''}</span>
          <span class="q">${x.per100.kcal ?? '–'} kcal<small>${t('per100')}</small></span></button></li>`).join('')}</ul>` : `<p class="muted">${t('dbNone')}</p>`) : ''}`;
    } else if (f.pick) {
      const x = f.pick, g = +f.grams || 0, k = v => Math.round((v || 0) * g / 100);
      form = `<p><b>${esc(x.name)}</b>${x.brand ? ` · ${esc(x.brand)}` : ''}</p>
        <p class="muted">${t('per100')}: ${x.per100.kcal ?? '–'} kcal · ${t('macroShort', x.per100.P ?? '–', x.per100.C ?? '–', x.per100.F ?? '–')}</p>
        ${segMeal}<label class="field"><span>${t('amount')}</span><input id="l-g" type="number" inputmode="decimal" min="1" value="${esc(f.grams)}"></label>
        <div class="chips">${x.serving ? `<button class="chip" data-act="lgram" data-g="${x.serving.grams}">${esc(t('oneServing', x.serving.label))}</button>` : ''}<button class="chip" data-act="lgram" data-g="100">${t('g100')}</button></div>
        <label class="check"><input id="l-keep" type="checkbox" ${f.keep === false ? '' : 'checked'}> ${t('saveFood')}</label>
        <button class="action" data-act="lsave">${t('log')} · ${k(x.per100.kcal)} kcal · ${k(x.per100.P)} g ${t('protein')}</button>`;
    } else if (f.food) {
      const x = S.foods.find(y => y.id === f.food) || {}, k = v => Math.round((v || 0) * f.portion);
      form = `${segMeal}<p class="muted">${esc(x.name)} · ${t('perPortion')} ${x.kcal} kcal · ${t('macroShort', x.P, x.C, x.F)}</p>
        <div class="row"><span class="label">${t('portion')}</span><div class="seg">${PORTIONS.map(p => `<button data-act="lport" data-p="${p}" aria-pressed="${f.portion === p}">${p}</button>`).join('')}</div></div>
        <button class="action" data-act="lsave">${t('log')} · ${k(x.kcal)} kcal · ${k(x.P)} g ${t('protein')}</button>
        <button class="ghost" data-act="lfdel" style="align-self:flex-start">${t('removeFood')}</button>`;
    } else {
      const r = byId(f.recipe_id), e = recipeEntry(r, f.ver, f.portion, f.meal, date);
      form = `${segMeal}${r.versions.light ? `<div class="row"><span class="label">${t('version')}</span><div class="seg"><button data-act="lver" data-v="orig" aria-pressed="${f.ver === 'orig'}">${t('orig')}</button><button data-act="lver" data-v="light" aria-pressed="${f.ver === 'light'}">${t('light')}</button></div></div>` : ''}
        <div class="row"><span class="label">${t('portion')}</span><div class="seg">${PORTIONS.map(p => `<button data-act="lport" data-p="${p}" aria-pressed="${f.portion === p}">${p}</button>`).join('')}</div></div>
        <button class="action" data-act="lsave">${t('log')} · ${e.kcal} kcal · ${e.P} g ${t('protein')}</button>`;
    }
  }
  const ph = S.photo || {};
  const photo = Sync.enabled
    ? (ph.error ? `<p class="err" role="alert">${esc((T[LANG].photoErr)[ph.error] || T[LANG].photoErr.default)}</p>` : '')
    : `<p class="muted">${t('photoLocal')}</p>`;
  const formAfterPlan = f && f.recipe_id ? form : '', formAfterFoods = f && !f.recipe_id && !f.search && !f.pick ? form : '';
  const tools = Sync.enabled ? `<div class="chips"><button class="chip" data-act="lcombo" aria-pressed="${!!S.combo}">＋ ${t('comboBtn')}</button><button class="chip" data-act="lsearch" aria-pressed="${!!(f && f.search)}">${ICON.search} ${t('dbSearch')}</button>
      <label class="chip filepick ${S.scan && S.scan.busy ? 'busy' : ''}">${ICON.barcode} ${S.scan && S.scan.busy ? t('scanBusy') : t('scan')}<input id="l-bar" type="file" accept="image/*" capture="environment"></label>
      ${ph.busy ? `<span class="chip filepick busy">${ICON.camera} ${t('photoBusy')}</span>` : `<label class="chip filepick">${ICON.camera} ${t('photoBtn')}<input id="l-photo" type="file" accept="image/*"></label>`}</div>` : '';
  const formTop = f && (f.search || f.pick) ? form : '';
  const pp = partner();
  const also = pp ? `<label class="check"><input id="l-also" type="checkbox" data-act="lalso" ${S.alsoPartner ? 'checked' : ''}> ${esc(t('alsoFor', pp.display_name || '—'))}</label>` : '';
  return `<div class="section-title" id="logpanel"><h2>${t('logTitle')}</h2></div><section class="panel">${photo}${tools}${comboCard()}${also}${formTop}<span class="label">${t('fromPlan')}</span>${chips}${formAfterPlan}${foodBlock}${formAfterFoods}
    ${S.logMsg ? `<span class="toast" role="status">${esc(S.logMsg)}</span>` : ''}</section>`;
}

// clicks for this tab; returns true when handled
function fitnessClick(a, b) {
  if (a === 'quick') { S.quick = !S.quick; render(); return true; }
  if (a === 'qx') { S.quick = false; render(); return true; }
  if (a === 'qsearch') { goLog(); S.logForm = { search: true, meal: defaultMeal() }; render(); scrollToSel('#logpanel'); setTimeout(() => { const el = document.getElementById('l-sq'); if (el) el.focus(); }, 80); return true; }
  if (a === 'qfoods') { goLog(); render(); scrollToSel('.foods, #logpanel'); return true; }
  if (a === 'qwo') { S.quick = false; S.woForm = { kind: 'walk', min: '', kcal: '' }; render(); scrollToSel('.woform'); return true; }
  if (a === 'qw') { S.quick = false; S.wOpen = true; render(); scrollToSel('#w-lb'); setTimeout(() => { const el = document.getElementById('w-lb'); if (el) el.focus({ preventScroll: true }); }, 80); return true; }
  if (a === 'woadd') { S.woForm = { kind: 'walk', min: '', kcal: '' }; render(); return true; }
  if (a === 'wocancel') { S.woForm = null; render(); return true; }
  if (a === 'wokind') { const m = (document.getElementById('wo-min') || {}).value || S.woForm.min; S.woForm = { kind: b.dataset.k, min: m, kcal: m ? woEstimate(b.dataset.k, m) : '' }; render(); return true; }
  if (a === 'wosave') {
    const min = Math.round(+(document.getElementById('wo-min') || {}).value || 0), kc0 = (document.getElementById('wo-kcal') || {}).value;
    if (!(min > 0)) { const el = document.getElementById('wo-min'); if (el) el.focus(); return true; }
    const w = { uid: Sync.newId(), user: me(), date: ymdOf(dateAt(S.dayOff)), kind: S.woForm.kind, min, kcal: kc0 !== '' && kc0 != null ? Math.max(0, Math.round(+kc0)) : woEstimate(S.woForm.kind, min) };
    S.workouts = [...(S.workouts || []), w]; save('workouts', S.workouts); Sync.op('workout_upsert', w); S.woForm = null; render(); return true;
  }
  if (a === 'wodel') { const w = (S.workouts || []).find(x => x.uid === b.dataset.u); S.workouts = (S.workouts || []).filter(x => x !== w); save('workouts', S.workouts); if (w) Sync.op('workout_delete', w.uid); render(); return true; }
  if (a === 'lfall') { S.foodsAll = !S.foodsAll; render(); return true; }
  if (a === 'plog') { const ds = b.dataset.date; const e = recipeEntry(byId(b.dataset.id), b.dataset.v, +b.dataset.p || 1, b.dataset.m || 'dinner', ds); addEntry(e, true); render(); return true; }
  if (a === 'supp') {
    const x = SUPPS.find(y => y.k === b.dataset.k); if (!x) return false;
    const date = ymdOf(dateAt(S.dayOff)), i = S.intake.findIndex(e => e.user === me() && e.date === date && e.label === x.label);
    if (i >= 0) { const [e] = S.intake.splice(i, 1); persistFit(); Sync.op('intake_delete', e.uid); }
    else addEntry({ uid: Sync.newId(), user: me(), date, meal: 'snack', recipe_id: null, ver: null, portion: 1, label: x.label, kcal: x.kcal, P: x.P, C: x.C, F: x.F }, true);
    render(); return true;
  }
  const val = id => (document.getElementById(id) || {}).value || '';
  const date = S.tab === 'plan' ? ymdOf(planDate(S.planDay ?? 0)) : ymdOf(dateAt(S.dayOff));
  if (comboClick(a, b, date)) { persistFit(); render(); return true; }
  const reset = () => { S.logForm = null; };
  // keep what was typed in the free-entry form when another button re-renders it
  if (S.logForm && S.logForm.pick && document.getElementById('l-g')) { S.logForm.grams = val('l-g'); S.logForm.keep = document.getElementById('l-keep').checked; }
  if (S.logForm && S.logForm.search && document.getElementById('l-sq')) S.search = { ...(S.search || {}), q: val('l-sq') };
  if (S.logForm && S.logForm.other) Object.assign(S.logForm, { name: val('l-name'), kcal: val('l-kcal'), p: val('l-p'), c: val('l-c'), fat: val('l-f'), keep: (document.getElementById('l-keep') || { checked: true }).checked });
  switch (a) {
    case 'oconnect': case 'osync': case 'odisc': ouraClick(a); return true;
    case 'aiport': if (S.logForm && S.logForm.ai) { const ai = S.logForm.ai; ai.portion = Math.min(4, Math.max(0.5, ai.portion + +b.dataset.d)); aiRecalc(S.logForm); } break;
    case 'aidel': if (S.logForm && S.logForm.ai) { S.logForm.ai.items.splice(+b.dataset.i, 1); aiRecalc(S.logForm); } break;
    case 'logedit': S.logEdit = true; S.logMsg = ''; break;
    case 'logdone': S.logEdit = false; S.logForm = null; S.logMsg = ''; break;
    case 'logjump': {
      S.logEdit = true; const d0 = dateAt(S.dayOff); S.tab = 'plan'; S.planDay = mondayOf(d0) === mondayOf(new Date()) ? (d0.getDay() + 6) % 7 : (new Date().getDay() + 6) % 7; S.logForm = null; render();
      setTimeout(() => { const el = document.getElementById('logpanel'); if (el) el.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); }, 30); return true;
    }
    case 'wsave': {
      const lb = parseFloat(val('w-lb')), bfv = val('w-bf').trim(), bf = bfv === '' ? null : parseFloat(bfv);
      if (!(lb >= 50 && lb <= 550) || (bf !== null && !(bf >= 2 && bf <= 75))) { S.wMsg = 'bad'; S.wForm = { date, lb: val('w-lb'), bf: bfv }; break; }
      const kg = Math.round(lb * KG * 100) / 100;
      S.weights[date] = { kg, bf: bf === null ? null : Math.round(bf * 10) / 10 }; save('weights', S.weights);
      Sync.op('weigh_upsert', { day: date, kg, bf: S.weights[date].bf }); S.wMsg = 'ok'; S.wForm = null; S.wOpen = false; break;
    }
    case 'wopen': S.wOpen = true; setTimeout(() => { const el = document.getElementById('w-lb'); if (el) el.focus(); }, 0); break;
    case 'wdel': delete S.weights[date]; save('weights', S.weights); Sync.op('weigh_delete', date); S.wMsg = ''; S.wForm = null; break;
    case 'dset': S.dayOff = +b.dataset.o; reset(); S.logMsg = ''; S.wMsg = ''; S.wForm = null; break;
    case 'laddmeal': S.logMeal = b.dataset.m; S.logForm = null; if (S.combo) S.combo.meal = b.dataset.m; setTimeout(() => { const el = document.getElementById('logpanel'); if (el) el.scrollIntoView({ behavior: 'smooth' }); }, 30); break;
    case 'lalso': S.alsoPartner = !!b.checked; save('alsoPartner', S.alsoPartner); return true;
    case 'meview': S.meView = b.dataset.v; break;
    case 'trange': S.trendRange = +b.dataset.n; break;
    case 'dprev': S.dayOff--; reset(); S.logMsg = ''; S.wMsg = ''; S.wForm = null; break;
    case 'dnext': S.dayOff++; reset(); S.logMsg = ''; S.wMsg = ''; S.wForm = null; break;
    case 'dtoday': S.dayOff = 0; reset(); S.logMsg = ''; break;
    case 'whose': S.whose = b.dataset.u; reset(); break;
    case 'lpick': S.logForm = { recipe_id: b.dataset.id, ver: b.dataset.v, portion: +b.dataset.p || 1, meal: defaultMeal() }; S.logMsg = ''; break;
    case 'lother': S.logForm = { other: true, meal: defaultMeal() }; S.logMsg = ''; break;
    case 'lsearch': S.logForm = { search: true, meal: (S.logForm && S.logForm.meal) || defaultMeal() }; S.logMsg = ''; setTimeout(() => { const el = document.getElementById('l-sq'); if (el) el.focus(); }, 0); break;
    case 'ldbgo': { const q = (S.search && S.search.q || '').trim(); if (q) dbSearch({ q }); return true; }
    case 'lbargo': { const n = val('l-bn').replace(/\D/g, ''); if (n) dbSearch({ barcode: n }); return true; }
    case 'ldbpick': { const x = S.search.results[+b.dataset.i]; S.logForm = { pick: x, grams: x.serving ? x.serving.grams : 100, meal: S.logForm.meal || defaultMeal() }; break; }
    case 'lgram': S.logForm.grams = b.dataset.g; break;
    case 'lfood': S.logForm = { food: b.dataset.id, portion: 1, meal: (S.logForm && S.logForm.meal) || defaultMeal() }; S.logMsg = ''; break;
    case 'lfdel': { const id = S.logForm.food; S.foods = S.foods.filter(x => x.id !== id); Sync.op('food_delete', id); reset(); break; }
    case 'lmeal': S.logForm.meal = b.dataset.m; break;
    case 'lver': S.logForm.ver = b.dataset.v; break;
    case 'lport': S.logForm.portion = +b.dataset.p; break;
    case 'lsave': {
      const f = S.logForm;
      if (f.other) {
        const label = val('l-name').trim(), kcal = Math.round(+val('l-kcal'));
        if (!label || !(kcal >= 0)) return true;
        const P = Math.round(+val('l-p')) || 0, C = Math.round(+val('l-c')) || 0, F = Math.round(+val('l-f')) || 0;
        addEntry({ uid: Sync.newId(), user: me(), date, meal: f.meal, recipe_id: null, ver: null, portion: 1, label, kcal, P, C, F });
        if ((document.getElementById('l-keep') || { checked: true }).checked) {
          const old = S.foods.find(x => x.name.toLowerCase() === label.toLowerCase());
          const food = { id: old ? old.id : Sync.newId(), name: label, kcal, P, C, F, uses: (old ? old.uses : 0) + 1, last_used: new Date().toISOString() };
          S.foods = [...S.foods.filter(x => x !== old), food]; Sync.op('food_upsert', food);
        }
      } else if (f.pick) {
        const x = f.pick, g = +val('l-g') || 0; if (!(g > 0)) return true;
        const k = v => Math.round((v || 0) * g / 100);
        const label = `${x.name}${x.brand ? ` (${x.brand})` : ''}`.slice(0, 90);
        const e = { uid: Sync.newId(), user: me(), date, meal: f.meal, recipe_id: null, ver: null, portion: 1, label: `${label} · ${Math.round(g)} g`, kcal: k(x.per100.kcal), P: k(x.per100.P), C: k(x.per100.C), F: k(x.per100.F) };
        addEntry(e);
        if (document.getElementById('l-keep').checked) {
          const name = `${label} · ${Math.round(g)} g`, old = S.foods.find(y => y.name.toLowerCase() === name.toLowerCase());
          const food = { id: old ? old.id : Sync.newId(), name, kcal: e.kcal, P: e.P, C: e.C, F: e.F, uses: (old ? old.uses : 0) + 1, last_used: new Date().toISOString() };
          S.foods = [...S.foods.filter(y => y !== old), food]; Sync.op('food_upsert', food);
        }
      } else if (f.food) {
        const x = S.foods.find(y => y.id === f.food); if (!x) return true;
        const k = v => Math.round((v || 0) * f.portion);
        addEntry({ uid: Sync.newId(), user: me(), date, meal: f.meal, recipe_id: null, ver: null, portion: f.portion, label: x.name, kcal: k(x.kcal), P: k(x.P), C: k(x.C), F: k(x.F) });
        x.uses += 1; x.last_used = new Date().toISOString(); Sync.op('food_upsert', x);
      } else addEntry(recipeEntry(byId(f.recipe_id), f.ver, f.portion, f.meal, date));
      reset(); if (!S.combo) S.logEdit = false; S.logMsg = S.combo ? '' : S.alsoPartner && partner() ? t('loggedBoth', partner().display_name || '') : t('logged'); break;
    }
    case 'ldel': { const i = S.intake.findIndex(e => e.uid === b.dataset.u); if (i >= 0) { S.intake.splice(i, 1); persistFit(); Sync.op('intake_delete', b.dataset.u); } break; }
    case 'rlog': {   // from the recipe page: log the version and portion being viewed
      const r = byId(S.recipe), ver = r.versions.light ? S.ver : 'orig';
      addEntry(recipeEntry(r, ver, 1, defaultMeal(), ymdOf(dateAt(0)))); S.logged = r.id; break;
    }
    case 'ahgen': Sync.rpc('create_ingest_token').then(r => { if (r.data) S.ingest = { loaded: true, since: new Date().toISOString(), token: r.data }; render(); }); return true;
    case 'copy': { const v = b.dataset.v; navigator.clipboard && navigator.clipboard.writeText(v).then(() => { b.textContent = t('copied'); }).catch(() => {}); return true; }
    default: return false;
  }
  persistFit(); render(); return true;
}

ICON.camera = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M4 8h3l1.6-2.4h6.8L17 8h3v11H4z"/><circle cx="12" cy="13.2" r="3.6"/></svg>';

// ---- photo estimate: shrink the photo on the phone, send it, prefill the manual form ----
async function shrinkPhoto(file) {
  const bmp = await createImageBitmap(file);
  const k = Math.min(1, 1024 / Math.max(bmp.width, bmp.height));
  const c = document.createElement('canvas'); c.width = Math.round(bmp.width * k); c.height = Math.round(bmp.height * k);
  c.getContext('2d').drawImage(bmp, 0, 0, c.width, c.height);
  return c.toDataURL('image/jpeg', 0.8);
}
async function estimatePhoto(file) {
  S.photo = { busy: true }; render();
  let image;
  try { image = await shrinkPhoto(file); } catch (e) { S.photo = { error: 'bad_image' }; render(); return; }
  const res = await Sync.invoke('food-photo', { image, lang: LANG });
  if (res.error || !res.total) { S.photo = { error: res.error || 'default' }; render(); return; }
  const tt = res.total, r0 = x => String(Math.round(+x || 0));
  S.photo = null;
  const items = (res.items || []).map(i => ({ name: i.name, g0: +i.grams || 0, g: Math.round(+i.grams || 0), kcal: +i.kcal || 0, P: +i.protein_g || 0, C: +i.carbs_g || 0, F: +i.fat_g || 0 }));
  let img = ''; try { img = URL.createObjectURL(file); } catch (e) { img = ''; }
  S.logForm = { other: true, meal: (S.logForm && S.logForm.meal) || defaultMeal(), name: res.dish || '', kcal: r0(tt.kcal), p: r0(tt.protein_g), c: r0(tt.carbs_g), fat: r0(tt.fat_g),
    ai: { confidence: res.confidence, note: res.note, items, portion: 1, img } };
  S.logMsg = ''; render();
}
document.addEventListener('change', ev => {
  if ((ev.target.id !== 'l-photo' && ev.target.id !== 'l-photo2' && ev.target.id !== 'q-photo') || !ev.target.files || !ev.target.files[0]) return;
  ev.stopImmediatePropagation(); if (ev.target.id === 'q-photo') { goLog(); render(); scrollToSel('#logpanel'); } estimatePhoto(ev.target.files[0]);
}, true);

// ---- health card on Today ----
function healthCard(date) {
  const h = S.health[date] || {}, a = h.apple || {}, o = h.oura || {};
  const cells = [];
  const add = (label, v) => { if (v !== null && v !== undefined && v !== '') cells.push(`<div><b>${v}</b><span>${label}</span></div>`); };
  add(t('steps'), a.steps != null ? a.steps.toLocaleString() : null);
  add(t('activeKcal'), a.active_kcal != null ? `${a.active_kcal} kcal` : null);
  add(t('exercise'), a.exercise_min != null ? t('minutes', a.exercise_min) : null);
  add(t('restingHr'), a.resting_hr != null ? `${a.resting_hr} bpm` : null);
  add(t('weight'), a.weight_kg != null ? `${Math.round(a.weight_kg / 0.45359237)} lb <small>${a.weight_kg} kg</small>` : null);
  add(t('bodyFat'), a.body_fat_pct != null ? `${a.body_fat_pct}%` : null);
  add(t('sleep'), a.sleep_min != null ? t('hrsMin', Math.floor(a.sleep_min / 60), a.sleep_min % 60) : null);
  add(t('readiness'), o.readiness); add(t('sleepScore'), o.sleep_score); add(t('hrv'), o.hrv_ms != null ? `${o.hrv_ms} ms` : null);
  return `<section class="panel"><span class="label">${t('healthH')}</span>${cells.length ? `<div class="hgrid">${cells.join('')}</div>`
    : `<p class="muted">${t('noHealth')}${Sync.enabled ? ` <button class="linkish" data-act="tab" data-t="me">${t('setupHealth')}</button>` : ''}</p>`}</section>`;
}

// ---- Apple Health upload code in Me ----
const INGEST_URL = () => (Sync.url || '') + '/functions/v1/health-ingest';
function healthPanel() {
  if (!Sync.enabled) return '';
  const g = S.ingest || {};
  if (g.loaded === undefined) { S.ingest = { loaded: false }; Sync.rpc('has_ingest_token').then(r => { S.ingest = { loaded: true, since: r.data }; render(); }); }
  const lastDay = Object.keys(S.health).filter(d => S.health[d].apple).sort().pop();
  const steps = LANG === 'en' ? [
    'Open the Shortcuts app → Automation → + → Time of Day → 9:30 PM, Daily → Run Immediately → Next → New Blank Automation.',
    'Add "Find Health Samples": Type Steps, Start Date is Today. Then add "Calculate Statistics": Sum. Rename the result Steps.',
    'Repeat for Active Energy (Sum) and Exercise Minutes (Sum).',
    'Add "Find Health Samples": Type Resting Heart Rate, sort by Start Date, Latest First, Limit 1. Do the same for Weight.',
    'Add "Get Contents of URL": paste the upload address; Method POST; Headers: x-hf-token = your upload code; Request Body JSON with keys steps, active_kcal, exercise_min, resting_hr, and weight_lb (or weight_kg), each set to the matching result.',
    'Tap ▶︎ once to test. The response should say "ok": true, and the numbers appear on Today.',
  ] : [
    '打开"快捷指令"→ 自动化 → + → 特定时间 → 晚上 9:30、每天 → 立即运行 → 下一步 → 新建空白自动化。',
    '加"查找健康样本"：类型 步数，开始日期 是 今天。再加"计算统计数据"：总和。把结果改名为 Steps。',
    '同样做"活动能量"（总和）和"锻炼分钟数"（总和）。',
    '加"查找健康样本"：类型 静息心率，按开始日期排序、最新的在前、限制 1 个。体重同样做一次。',
    '加"获取 URL 内容"：粘贴上传地址；方法 POST；头部加 x-hf-token = 你的上传码；请求体选 JSON，键是 steps、active_kcal、exercise_min、resting_hr，体重用 weight_lb（磅）或 weight_kg（公斤），每个值选对应的结果。',
    '点 ▶︎ 运行一次试试：返回里有 "ok": true，就能在「今天」里看到数字。',
  ];
  return `<section class="panel"><span class="label">${t('ahH')}</span>
    ${g.token ? `<p class="muted">${t('ahShown')}</p><code class="tok">${esc(g.token)}</code><button class="ghost" data-act="copy" data-v="${esc(g.token)}">${t('copy')}</button>`
      : `<p class="muted">${g.since ? esc(t('ahHas', new Date(g.since).toLocaleDateString())) : t('ahNone')}</p>`}
    <button class="ghost" data-act="ahgen" style="align-self:flex-start">${t(g.since || g.token ? 'ahRegen' : 'ahGen')}</button>
    <span class="label">${t('ahUrl')}</span><code class="tok">${esc(INGEST_URL())}</code><button class="ghost" data-act="copy" data-v="${esc(INGEST_URL())}">${t('copy')}</button>
    ${lastDay ? `<p class="sync">${esc(t('ahLast', lastDay))}</p>` : ''}
    <details><summary>${t('ahSteps')}</summary><ol class="steps small">${steps.map(x => `<li><span>${esc(x)}</span></li>`).join('')}</ol></details></section>`;
}

// manual exercise: fill in the estimate as the minutes are typed, unless the calories were edited by hand
document.addEventListener('input', ev => {
  if (ev.target.id === 'wo-kcal' && S.woForm) { S.woForm.kcalEdited = true; S.woForm.kcal = ev.target.value; return; }
  if (ev.target.id !== 'wo-min' || !S.woForm) return;
  S.woForm.min = ev.target.value; const k = document.getElementById('wo-kcal');
  if (k && !S.woForm.kcalEdited) { k.value = ev.target.value ? woEstimate(S.woForm.kind, ev.target.value) : ''; S.woForm.kcal = k.value; }
});
// search inside My foods without losing the keyboard
document.addEventListener('input', ev => {
  if (ev.target.id !== 'l-fq') return;
  S.foodQ = ev.target.value; const pos = ev.target.selectionStart; render();
  const el = document.getElementById('l-fq'); if (el) { el.focus(); el.setSelectionRange(pos, pos); }
});

ICON.barcode = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M4 6v12M7 6v12M10 6v12M14 6v12M16 6v12M20 6v12"/></svg>';

// ---- free food database search and barcode lookup ----
async function dbSearch(body) {
  S.search = { ...(S.search || {}), busy: true, error: '', results: null }; render();
  const res = await Sync.invoke('food-search', { ...body, lang: LANG });
  S.search = { ...S.search, busy: false, results: res.results || [], error: res.error && res.error !== 'not_signed_in' ? res.error : (res.results && res.results.length ? '' : (body.barcode ? 'not_found' : '')) };
  if (body.barcode && res.results && res.results[0]) { const x = res.results[0]; S.logForm = { pick: x, grams: x.serving ? x.serving.grams : 100, meal: (S.logForm && S.logForm.meal) || defaultMeal() }; }
  render();
}
let zxingLoading = null;
function loadZxing() {
  if (window.ZXing) return Promise.resolve();
  return zxingLoading || (zxingLoading = new Promise((ok, no) => {
    const s = document.createElement('script'); s.src = 'https://cdn.jsdelivr.net/npm/@zxing/library@0.21.3/umd/index.min.js'; s.onload = ok; s.onerror = no; document.head.appendChild(s);
  }));
}
async function readBarcode(file) {
  // the phone's own detector when it has one (Android Chrome), otherwise the ZXing library (iPhone)
  if ('BarcodeDetector' in window) {
    try { const bmp = await createImageBitmap(file); const r = await new BarcodeDetector({ formats: ['ean_13', 'ean_8', 'upc_a', 'upc_e'] }).detect(bmp); if (r[0]) return r[0].rawValue; } catch (e) { /* fall through */ }
  }
  await loadZxing();
  const url = URL.createObjectURL(file);
  try {
    const hints = new Map(); hints.set(ZXing.DecodeHintType.TRY_HARDER, true);
    const res = await new ZXing.BrowserMultiFormatReader(hints).decodeFromImageUrl(url);
    return res && res.getText();
  } catch (e) { return null; } finally { URL.revokeObjectURL(url); }
}
document.addEventListener('change', async ev => {
  if ((ev.target.id !== 'l-bar' && ev.target.id !== 'q-bar') || !ev.target.files || !ev.target.files[0]) return;
  ev.stopImmediatePropagation(); if (ev.target.id === 'q-bar') { goLog(); render(); scrollToSel('#logpanel'); }
  const file = ev.target.files[0];
  S.scan = { busy: true }; render();
  let code = null; try { code = await readBarcode(file); } catch (e) { code = null; }
  S.scan = null;
  S.logForm = { search: true, meal: (S.logForm && S.logForm.meal) || defaultMeal(), scanFail: !code };
  if (code) dbSearch({ barcode: code }); else render();
}, true);
document.addEventListener('keydown', ev => {
  if (ev.key === 'Enter' && ev.target.id === 'l-sq') { ev.preventDefault(); S.search = { ...(S.search || {}), q: ev.target.value }; const q = ev.target.value.trim(); if (q) dbSearch({ q }); }
});
// update the total live while typing grams
document.addEventListener('input', ev => {
  if (ev.target.id !== 'l-g' || !S.logForm || !S.logForm.pick) return;
  S.logForm.grams = ev.target.value; const keep = document.getElementById('l-keep'); if (keep) S.logForm.keep = keep.checked;
  const pos = ev.target.selectionStart; render();
  const el = document.getElementById('l-g'); if (el) { el.focus(); try { el.setSelectionRange(pos, pos); } catch (e) { /* number inputs */ } }
});

// ---- Oura link in Me ----
S.oura = null; S.ouraMsg = '';
(function readOuraReturn() {
  try {
    const q = new URLSearchParams(location.search), v = q.get('oura');
    if (v) { S.ouraReturn = v; S.tab = 'me'; S.meView = 'settings'; history.replaceState(null, '', location.pathname); }
  } catch (e) { /* ignore */ }
})();
function ouraPanel() {
  if (!Sync.enabled) return '';
  const o = S.oura || {};
  if (!S.oura) { S.oura = { loading: true }; Sync.rpc('oura_status').then(r => { S.oura = r.data || {}; render(); }); }
  const back = S.ouraReturn ? `<p class="${S.ouraReturn === 'connected' ? 'sync' : 'err'}" role="status">${esc(T[LANG].ouraBack[S.ouraReturn] || '')}</p>` : '';
  const err = S.ouraMsg ? `<p class="err" role="alert">${esc(S.ouraMsg)}</p>` : '';
  const last = o.last_sync ? new Date(o.last_sync).toLocaleString(LANG === 'en' ? 'en-US' : 'zh-CN', { month: 'numeric', day: 'numeric', hour: 'numeric', minute: '2-digit' }) : '';
  return `<section class="panel"><span class="label">${t('ouraH')}</span>${back}
    ${o.connected ? `<p class="muted">${esc(t('ouraOn', last))}</p>${o.last_error ? `<p class="err">${esc(t('ouraLastErr', o.last_error))}</p>` : ''}
      <div class="chips"><button class="chip" data-act="osync" ${o.busy ? 'disabled' : ''}>${o.busy ? t('ouraSyncing') : t('ouraSync')}</button><button class="chip" data-act="odisc">${t('ouraDisc')}</button></div>`
    : `<p class="muted">${t('ouraOff')}</p><button class="action" data-act="oconnect" style="align-self:flex-start" ${o.busy ? 'disabled' : ''}>${o.busy ? t('busy') : t('ouraConnect')}</button>`}${err}</section>`;
}
async function ouraClick(a) {
  S.ouraMsg = ''; S.ouraReturn = '';
  if (a === 'oconnect') {
    S.oura = { ...(S.oura || {}), busy: true }; render();
    const r = await Sync.invoke('oura-start', {});
    if (r.url) { location.href = r.url; return; }
    S.oura = { ...S.oura, busy: false }; S.ouraMsg = (T[LANG].ouraErr[r.error] || T[LANG].ouraErr.default); render();
  }
  if (a === 'osync') {
    S.oura = { ...S.oura, busy: true }; render();
    const r = await Sync.invoke('oura-sync', { days: 7 });
    S.oura = null; if (r.error) S.ouraMsg = (T[LANG].ouraErr[r.error] || T[LANG].ouraErr.default);
    render(); Sync.refresh && Sync.refresh();
  }
  if (a === 'odisc') { await Sync.rpc('oura_disconnect'); S.oura = null; render(); }
}

// ---- photo estimate result: per-item grams, portion, live totals ----
function aiSum(ai) {
  const tot = { kcal: 0, P: 0, C: 0, F: 0 };
  for (const it of ai.items) { const k = it.g0 > 0 ? (+it.g || 0) / it.g0 : 1; tot.kcal += it.kcal * k; tot.P += it.P * k; tot.C += it.C * k; tot.F += it.F * k; }
  for (const x in tot) tot[x] *= ai.portion;
  return tot;
}
function aiRecalc(f) {
  if (!f.ai.items.length) return;
  const tt = aiSum(f.ai), r = v => String(Math.round(v));
  Object.assign(f, { kcal: r(tt.kcal), p: r(tt.P), c: r(tt.C), fat: r(tt.F) });
}
function aiCard(f) {
  const ai = f.ai, kc = Math.round(+f.kcal || 0);
  const mac = [['proteinL', f.p, 'm-p'], ['carbsL', f.c, 'm-c'], ['fatL', f.fat, 'm-f']]
    .map(([l, v, c]) => `<div class="aim ${c}"><span><i aria-hidden="true"></i>${t(l).replace(/\s*\(.*\)/, '')}</span><b>${Math.round(+v || 0)} g</b></div>`).join('');
  const rows = ai.items.map((it, i) => {
    const k = it.g0 > 0 ? (+it.g || 0) / it.g0 : 1;
    return `<li><span class="nm">${esc(it.name)}</span><label class="gin"><span class="sr">${esc(t('aiGrams', it.name))}</span><input class="ai-g" data-i="${i}" id="ai-g-${i}" type="number" inputmode="numeric" min="0" value="${esc(String(it.g))}"><span aria-hidden="true">g</span></label>
      <span class="kc">${Math.round(it.kcal * k * ai.portion)} kcal</span><button class="x" data-act="aidel" data-i="${i}" aria-label="${esc(t('aiDel', it.name))}">×</button></li>`;
  }).join('');
  return `<div class="aicard">${ai.img ? `<img class="aiimg" src="${ai.img}" alt="">` : ''}
    <p class="aimeta">${esc(t('aiMeta', ai.confidence, ai.note))}</p>
    <div class="aitop"><div class="aik"><b>${kc}</b> kcal</div>
      <div class="stepper" role="group" aria-label="${t('aiPortion')}"><button data-act="aiport" data-d="-0.5" aria-label="−0.5" ${ai.portion <= 0.5 ? 'disabled' : ''}>−</button><span>${ai.portion}×</span><button data-act="aiport" data-d="0.5" aria-label="+0.5" ${ai.portion >= 4 ? 'disabled' : ''}>+</button></div></div>
    <div class="aimacs">${mac}</div>
    ${rows ? `<ul class="aiitems">${rows}</ul><p class="muted small">${t('aiHint')}</p>` : ''}
    <span class="label">${t('aiTotals')}</span></div>`;
}
document.addEventListener('input', ev => {
  const el = ev.target; if (!el.classList || !el.classList.contains('ai-g') || !S.logForm || !S.logForm.ai) return;
  const f = S.logForm, i = +el.dataset.i;
  const v = (id => (document.getElementById(id) || {}).value); Object.assign(f, { name: v('l-name') ?? f.name });
  f.ai.items[i].g = el.value; aiRecalc(f);
  const pos = el.selectionStart; render();
  const n = document.getElementById('ai-g-' + i); if (n) { n.focus(); try { n.setSelectionRange(pos, pos); } catch (e) { /* number input */ } }
});

// ---- weigh-ins (typed in the app, private to each person) ----
const KG = 0.45359237, toLb = kg => Math.round(kg / KG * 10) / 10;
function weightTrend(upTo) {
  // smoothed weight, carried day by day (same idea as MacroFactor's trend weight)
  const days = Object.keys(S.weights).filter(d => d <= upTo).sort();
  if (!days.length) return null;
  const out = {}; let t = null; const a = 0.15;
  const d0 = new Date(days[0] + 'T12:00:00'), end = new Date(upTo + 'T12:00:00');
  for (let d = new Date(d0); d <= end; d.setDate(d.getDate() + 1)) {
    const k = ymdOf(d), w = S.weights[k];
    if (w) t = t === null ? w.kg : t + a * (w.kg - t);
    out[k] = t;
  }
  return out;
}
// Today: the week at a glance — calories per day against that day's target, plus averages
function weekCard(who, d) {
  const mon = new Date(mondayOf(d) + 'T12:00:00'), today = ymdOf(new Date());
  const days = [...Array(7)].map((_, k) => { const x = new Date(mon); x.setDate(x.getDate() + k); const ds = ymdOf(x);
    const rows = [...S.intake.filter(e => e.user === who && e.date === ds), ...plannedFor(who, ds)], kc = rows.reduce((a, e) => a + (e.kcal || 0), 0), P = rows.reduce((a, e) => a + (e.P || 0), 0);
    return { ds, k, kc, P, tg: targetsFor(who, ds), n: rows.length, fut: ds > today }; });
  const logged = days.filter(x => x.n && !x.fut);
  const max = Math.max(1, ...days.map(x => Math.max(x.kc, x.tg.kcal || 0))) * 1.08;
  const bars = days.map(x => { const h = x.kc / max * 100, th = x.tg.kcal ? x.tg.kcal / max * 100 : null, over = x.tg.kcal && x.kc > x.tg.kcal;
    return `<div class="wb${x.ds === ymdOf(d) ? ' sel' : ''}${x.fut ? ' fut' : ''}" title="${x.kc} kcal"><div class="wbt">${th != null ? `<i class="tl" style="bottom:${th}%"></i>` : ''}<i class="bar${over ? ' over' : ''}" style="height:${h}%"></i></div><span>${DAYS_I[LANG][x.k]}</span></div>`; }).join('');
  const avg = logged.length ? Math.round(logged.reduce((a, x) => a + x.kc, 0) / logged.length) : null;
  const onK = logged.filter(x => x.tg.kcal && x.kc <= x.tg.kcal).length, onP = logged.filter(x => x.tg.P && x.P >= x.tg.P).length;
  const stat = (v, l) => `<div class="wst"><b>${v}</b><span>${l}</span></div>`;
  return `<section class="panel weekcard"><div class="row between"><span class="label">${t('weekH')}</span><span class="muted small">${t('weekLogged', logged.length)}</span></div>
    <div class="wbars" role="img" aria-label="${esc(days.map(x => `${DAYS_I[LANG][x.k]} ${x.kc} kcal`).join(', '))}">${bars}</div>
    <div class="wstats">${stat(avg != null ? avg.toLocaleString() : '–', t('weekAvg'))}${stat(logged.length ? `${onK}/${logged.length}` : '–', t('weekOnK'))}${stat(logged.length ? `${onP}/${logged.length}` : '–', t('weekOnP'))}</div></section>`;
}
function weightCard(d, date) {
  const w = S.weights[date], tr = weightTrend(date) || {};
  const tNow = tr[date];
  const wk = new Date(d); wk.setDate(wk.getDate() - 7); const tPrev = tr[ymdOf(wk)];
  const change = tNow != null && tPrev != null ? Math.round((tNow - tPrev) / KG * 10) / 10 : null;
  const lastDay = Object.keys(S.weights).filter(x => x <= date).sort().pop();
  const big = w ? toLb(w.kg) : lastDay ? toLb(S.weights[lastDay].kg) : null;
  // habit squares: last 30 days, this week, streak
  const sq = []; let streak = 0;
  for (let i = 29; i >= 0; i--) { const x = new Date(d); x.setDate(x.getDate() - i); sq.push(!!S.weights[ymdOf(x)]); }
  // consecutive days ending today (or yesterday, if today isn't logged yet)
  for (let i = S.weights[date] ? 0 : 1; i < 366; i++) { const x = new Date(d); x.setDate(x.getDate() - i); if (S.weights[ymdOf(x)]) streak++; else break; }
  const mon = new Date(d); mon.setDate(mon.getDate() - ((mon.getDay() + 6) % 7));
  let week = 0; for (let i = 0; i < 7; i++) { const x = new Date(mon); x.setDate(x.getDate() + i); if (S.weights[ymdOf(x)]) week++; }
  const f = S.wForm && S.wForm.date === date ? S.wForm : { lb: w ? String(toLb(w.kg)) : '', bf: w && w.bf != null ? String(w.bf) : '' };
  return `<section class="wcard"><div class="whead"><span class="label">${t('wH')}</span><span class="wmeta">${t('wWeek', week)}${streak > 1 ? ' · ' + t('wStreak', streak) : ''}</span></div>
    ${big != null ? `<div class="wbig"><b>${big.toFixed(1)}</b> lb${w && w.bf != null ? `<span class="wbf">${w.bf}%</span>` : ''}</div>
      <span class="ss">${w ? '' : esc(t('wLast', lastDay)) + ' · '}${tNow != null ? esc(t('wTrend', toLb(tNow).toFixed(1), change)) : ''}</span>` : `<p class="muted">${t('wNone')}</p>`}
    ${!S.wOpen && !(S.wForm && S.wForm.date === date) ? `<button class="ghost wopen" data-act="wopen">${w ? t('wUpdate') : t('wLogBtn')}</button>` : `<div class="wform"><label class="field"><span>${t('wLb')}</span><input id="w-lb" type="number" inputmode="decimal" step="0.1" min="50" max="550" value="${esc(f.lb)}"></label>
      <label class="field"><span>${t('wBf')}</span><input id="w-bf" type="number" inputmode="decimal" step="0.1" min="2" max="75" value="${esc(f.bf)}"></label>
      <button class="action" data-act="wsave">${w ? t('wUpdate') : t('wSave')}</button></div>`}
    ${S.wMsg ? `<p class="${S.wMsg === 'bad' ? 'err' : 'toast'}" role="status">${t(S.wMsg === 'bad' ? 'wBad' : 'wSaved')}</p>` : ''}
    <div class="wdots" role="img" aria-label="${esc(t('w30'))}: ${sq.filter(Boolean).length}/30">${sq.map(x => `<i class="${x ? 'on' : ''}"></i>`).join('')}</div>
    ${w ? `<button class="linkish small" data-act="wdel">${t('wDel')}</button>` : ''}</section>`;
}

// ---- Cal AI-style pieces for Today ----
function ringSvg(size, w, frac, color, icon, label, tint) {
  const r = (size - w) / 2, c = 2 * Math.PI * r, f = Math.max(0, Math.min(1, frac || 0)), h = size / 2;
  const ic = Math.round(size * 0.34), disc = r - w / 2 - Math.max(6, size * 0.08);
  return `<svg class="ring" width="${size}" height="${size}" viewBox="0 0 ${size} ${size}" role="img" aria-label="${esc(label || '')}">
    <circle cx="${h}" cy="${h}" r="${r}" fill="none" stroke="#ECECEF" stroke-width="${w}"/>
    ${f > 0 ? `<circle cx="${h}" cy="${h}" r="${r}" fill="none" stroke="${color}" stroke-width="${w}" stroke-linecap="round" stroke-dasharray="${(c * f).toFixed(1)} ${c.toFixed(1)}" transform="rotate(-90 ${h} ${h})"/>` : ''}
    ${tint ? `<circle cx="${h}" cy="${h}" r="${disc.toFixed(1)}" fill="${tint}"/>` : ''}
    <svg x="${h - ic / 2}" y="${h - ic / 2}" width="${ic}" height="${ic}" viewBox="0 0 24 24" class="ricon">${icon || ''}</svg></svg>`;
}
Object.assign(ICON, {
  flame: '<path d="M8.5 14.5A2.5 2.5 0 0 0 11 12c0-1.38-.5-2-1-3-1.07-2.14-.22-4.05 2-6 .5 2.5 2 4.9 4 6.5 2 1.6 3 3.5 3 5.5a7 7 0 1 1-14 0c0-1.15.43-2.29 1-3a2.5 2.5 0 0 0 2.5 2.5z" fill="none" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" stroke="#111"/>',
  flameS: '<svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true"><path d="M8.5 14.5A2.5 2.5 0 0 0 11 12c0-1.38-.5-2-1-3-1.07-2.14-.22-4.05 2-6 .5 2.5 2 4.9 4 6.5 2 1.6 3 3.5 3 5.5a7 7 0 1 1-14 0c0-1.15.43-2.29 1-3a2.5 2.5 0 0 0 2.5 2.5z" fill="#FCE8DC" stroke="#E8590C" stroke-width="2" stroke-linejoin="round"/></svg>',
  mProt: '<g fill="none" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" stroke="#E0533D"><path d="M15.4 15.63a7.88 6 135 1 1 6.23-6.23 4.5 3.43 135 0 0-6.23 6.23"/><path d="m8.29 12.71-2.6 2.6a2.5 2.5 0 1 0-1.65 4.65A2.5 2.5 0 1 0 8.7 18.3l2.59-2.59"/></g>',
  mCarb: '<g fill="none" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" stroke="#D98E04"><path d="M2 22 16 8"/><path d="M3.47 12.53 5 11l1.53 1.53a3.5 3.5 0 0 1 0 4.94L5 19l-1.53-1.53a3.5 3.5 0 0 1 0-4.94Z"/><path d="M7.47 8.53 9 7l1.53 1.53a3.5 3.5 0 0 1 0 4.94L9 15l-1.53-1.53a3.5 3.5 0 0 1 0-4.94Z"/><path d="M11.47 4.53 13 3l1.53 1.53a3.5 3.5 0 0 1 0 4.94L13 11l-1.53-1.53a3.5 3.5 0 0 1 0-4.94Z"/><path d="M20 2h2v2a4 4 0 0 1-4 4h-2V6a4 4 0 0 1 4-4Z"/><path d="M11.47 17.47 13 19l-1.53 1.53a3.5 3.5 0 0 1-4.94 0L5 19l1.53-1.53a3.5 3.5 0 0 1 4.94 0Z"/><path d="M15.47 13.47 17 15l-1.53 1.53a3.5 3.5 0 0 1-4.94 0L9 15l1.53-1.53a3.5 3.5 0 0 1 4.94 0Z"/><path d="M19.47 9.47 21 11l-1.53 1.53a3.5 3.5 0 0 1-4.94 0L13 11l1.53-1.53a3.5 3.5 0 0 1 4.94 0Z"/></g>',
  mFat: '<path d="M12 22a7 7 0 0 0 7-7c0-2-1-3.9-3-5.5s-3.5-4-4-6.5c-.5 2.5-2 4.9-4 6.5C6 11.1 5 13 5 15a7 7 0 0 0 7 7z" fill="none" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" stroke="#3B6FE0"/>',
  walk: '<g fill="none" stroke="#111" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="13" cy="4" r="1.6" fill="#111" stroke="none"/><path d="M9 21l2.5-6.5L14 17v4M8 12l3-4.5 3 1.5 2.5 3.5M11 7.5l1.5 7"/></g>',
  heart: '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z" fill="#E5484D"/></svg>',
});
// a week of days to tap, like Cal AI: dashed ring = nothing logged, solid = logged
function weekStrip(who) {
  const out = [];
  for (let o = -5; o <= 1; o++) {
    const d = dateAt(o), ds = ymdOf(d), has = S.intake.some(e => e.user === who && e.date === ds), sel = o === S.dayOff, fut = o > 0;
    out.push(`<button class="wday${sel ? ' sel' : ''}${fut ? ' fut' : ''}" data-act="dset" data-o="${o}" aria-pressed="${sel}" aria-label="${esc(t('dayLabel', d))}">
      <span>${LANG === 'en' ? DAYS_LONG_EN[(d.getDay() + 6) % 7].slice(0, 3) : DAYS_I.zh[(d.getDay() + 6) % 7]}</span><i class="${has ? 'has' : ''}">${d.getDate()}</i></button>`);
  }
  return `<nav class="wstrip">${out.join('')}</nav>`;
}
// keep the page dots in step with swiping
document.addEventListener('scroll', ev => {
  const el = ev.target; if (!el || el.id !== 'pager') return;
  const i = Math.round(el.scrollLeft / el.clientWidth); if (i === S.todayPage) return;
  S.todayPage = i; document.querySelectorAll('.dots i').forEach((x, k) => x.classList.toggle('on', k === i));
}, true);

// swipe left / right on the day view to move between days
(function () {
  let x0 = null, y0 = null;
  document.addEventListener('touchstart', ev => { const v = ev.target.closest && ev.target.closest('#dayview'); if (!v || ev.target.closest('input,select,textarea,.seg,.frow')) { x0 = null; return; } x0 = ev.touches[0].clientX; y0 = ev.touches[0].clientY; }, { passive: true });
  document.addEventListener('touchend', ev => {
    if (x0 === null) return; const dx = ev.changedTouches[0].clientX - x0, dy = ev.changedTouches[0].clientY - y0; x0 = null;
    if (Math.abs(dx) < 60 || Math.abs(dy) > Math.abs(dx) * 0.6) return;
    const n = Math.max(0, Math.min(6, (S.planDay ?? 0) + (dx < 0 ? 1 : -1))); if (n === S.planDay) return;
    S.planDay = n; S.loPick = null; S.logForm = null; S.logMsg = ''; render();
  }, { passive: true });
})();

// ---- build one meal out of several foods, then log it together ----
function comboCard() {
  const c = S.combo; if (!c) return '';
  const sum = k => c.items.reduce((a, x) => a + (x[k] || 0), 0);
  return `<div class="combo"><div class="whead"><span class="label">${t('comboH')}</span><button class="linkish small" data-act="lcombox">${t('comboCancel')}</button></div>
    <p class="muted small">${t('comboHint')}</p>
    <div class="seg fill">${MEALS.map(m => `<button data-act="lcmeal" data-m="${m}" aria-pressed="${c.meal === m}">${mealName(m)}</button>`).join('')}</div>
    ${c.items.length ? `<ul class="ing log">${c.items.map((x, i) => `<li><span class="nm">${esc(x.label)}</span><span class="q">${x.kcal} kcal<small>${t('macroShort', x.P, x.C, x.F)}</small></span><button class="ghost" data-act="lcdel" data-i="${i}" aria-label="${t('remove')} ${esc(x.label)}">×</button></li>`).join('')}</ul>
      <p class="ctot"><b>${sum('kcal')} kcal</b> · ${t('macroShort', sum('P'), sum('C'), sum('F'))}</p>
      <label class="field"><span>${t('comboName')}</span><input id="l-cname" type="text" maxlength="80" value="${esc(c.name || '')}"></label>
      <button class="action" data-act="lclog">${t('comboLog', sum('kcal'))}</button>` : `<p class="muted">${t('comboEmpty')}</p>`}</div>`;
}
function comboClick(a, b, date) {
  const c = S.combo;
  switch (a) {
    case 'lcombo': S.combo = c ? null : { meal: defaultMeal(), items: [], name: '' }; S.logForm = null; S.logMsg = ''; return true;
    case 'lcombox': S.combo = null; return true;
    case 'lcmeal': c.meal = b.dataset.m; c.name = (document.getElementById('l-cname') || {}).value ?? c.name; return true;
    case 'lcdel': c.items.splice(+b.dataset.i, 1); return true;
    case 'lclog': {
      const name = ((document.getElementById('l-cname') || {}).value || '').trim();
      const sum = k => c.items.reduce((x, y) => x + (y[k] || 0), 0);
      const e = { uid: Sync.newId(), user: me(), date, meal: c.meal, recipe_id: null, ver: null, portion: 1, combo: true,
        label: (name || c.items.map(x => x.label).join(' + ')).slice(0, 120), kcal: sum('kcal'), P: sum('P'), C: sum('C'), F: sum('F') };
      const pn = addEntry(e); delete e.combo;
      if (name) {
        const old = S.foods.find(x => x.name.toLowerCase() === name.toLowerCase());
        const food = { id: old ? old.id : Sync.newId(), name, kcal: e.kcal, P: e.P, C: e.C, F: e.F, uses: (old ? old.uses : 0) + 1, last_used: new Date().toISOString() };
        S.foods = [...S.foods.filter(x => x !== old), food]; Sync.op('food_upsert', food);
      }
      S.combo = null; S.logMsg = pn ? t('loggedBoth', pn) : t('logged'); persistFit(); return true;
    }
  }
  return false;
}
