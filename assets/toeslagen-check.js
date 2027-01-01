/* All allowances in one check (AR/NL/EN), amounts for 2027. Runs in the browser, sends nothing.
 * zorgtoeslag and kindgebonden budget come from calc-zorgtoeslag.js and calc-kindgebondenbudget.js; huurtoeslag is calculated here.
 * huurtoeslag 2027: Staatscourant 2026, 39507 (limits, income points), Wet op de huurtoeslag art. 16-21 (27% / 22% taper),
 *   own share, 65% and 40%: Ministerie van BZK, werking en berekening huurtoeslag.
 * huurtoeslag 2026 (used by the tests): Dienst Toeslagen, Berekening huurtoeslag 2026 (tg0831z62fd.pdf), with its three examples.
 * kinderbijslag: SVB, amounts from 1 July 2026 (the 2027 amounts are not published yet). */
(function (root) {
  'use strict';

  var H = {
    2026: { max: 932.93, maxYoung: 498.20, base1: 202.52, base2: 200.71, q: 498.20, cap: 713.02, cap3: 764.14, inc1: 23425, inc2: 31500, assets: 38479 },
    2027: { max: 959.71, maxYoung: 517.14, base1: 212.70, base2: 210.89, q: 517.14, cap: 740.12, cap3: 793.18, inc1: 24150, inc2: 32475, assets: 39480 }
  };
  var KB = { a: 298.40, b: 362.35, c: 426.29 };   // per quarter: 0-5, 6-11, 12-17

  /* input: {year, persons, partner, income (household, per year), rent (kale huur), assets, young: everyone under 21 without a child} */
  function calcHuurtoeslag(i) {
    var p = H[i.year || 2027], one = i.persons < 2, base = one ? p.base1 : p.base2, rent = Math.min(i.rent, i.young ? p.maxYoung : p.max);
    var limit = i.partner ? 2 * p.assets : p.assets;
    if (i.assets > limit) return { amount: 0, reason: 'assets', limit: limit };
    if (rent <= base) return { amount: 0, reason: 'rent', limit: base };
    var cap = i.persons > 2 ? p.cap3 : p.cap;
    var part = function (lo, hi) { return Math.max(0, Math.min(rent, hi) - lo); };
    var full = part(base, p.q) + (i.young ? 0 : 0.65 * part(p.q, cap) + 0.4 * part(cap, p.max));
    var from = one ? p.inc1 : p.inc2, rate = one ? 0.27 : 0.22;
    var amount = Math.floor(full - Math.max(0, i.income - from) * rate / 12 + 1e-9);
    return amount > 0 ? { amount: amount } : { amount: 0, reason: 'income', limit: Math.round(from + full * 12 / rate) };
  }

  /* s: {partner, kids: [0-11, 12-15, 16-17], income (year), home: 'rent'|'room'|'own', rent, assets, young} */
  function check(s) {
    var kids = s.kids[0] + s.kids[1] + s.kids[2];
    var z = root.calcZorgtoeslag({ year: 2027, partner: s.partner, income: s.income, assets: s.assets });
    var k = kids ? root.calcKindgebondenbudget({ year: 2027, partner: s.partner, income: s.income, assets: s.assets, kids0to11: s.kids[0], kids12to15: s.kids[1], kids16to17: s.kids[2] }) : null;
    var h = s.home === 'rent' ? calcHuurtoeslag({ year: 2027, persons: 1 + (s.partner ? 1 : 0) + kids, partner: s.partner, income: s.income, rent: s.rent, assets: s.assets, young: s.young && !kids })
      : { amount: 0, reason: s.home };
    var old = (s.kids[1] + s.kids[2]) * KB.c;
    return {
      total: (z.amountMonth || 0) + (k ? k.amountMonth : 0) + h.amount,
      zorg: { amount: z.amountMonth || 0, reason: z.reasons[0], limit: z.reasons[0] === 'assets' ? z.assetLimit : z.incomeLimit },
      kind: k && { amount: k.amountMonth, reason: k.reasons[0], limit: k.reasons[0] === 'assets' ? k.assetLimit : k.incomeLimit },
      huur: h,
      kinderbijslag: kids ? [s.kids[0] * KB.a + old, s.kids[0] * KB.b + old] : null
    };
  }

  if (typeof module !== 'undefined' && module.exports) { module.exports = { calcHuurtoeslag: calcHuurtoeslag, check: check }; return; }

  var app = document.getElementById('tc-app');
  if (!app) return;
  var lang = (document.documentElement.lang || 'ar').slice(0, 2), ix = lang === 'nl' ? 1 : lang === 'en' ? 2 : 0;
  var pre = ['', '/nl', '/en'][ix];
  var t = function () { return arguments[ix]; };
  var A = function (s) { return pre + '/articles/' + s + '.html'; };
  var nf = new Intl.NumberFormat(ix === 1 ? 'nl-NL' : 'en-GB', { style: 'currency', currency: 'EUR', maximumFractionDigits: 0 });
  var eur = function (x) { return '<bdi dir="ltr">' + nf.format(Math.round(x)) + '</bdi>'; };
  var BD = 'https://www.belastingdienst.nl/wps/wcm/connect/nl/';
  var ASSET1 = H[2027].assets;

  var S = { partner: false, kids: [0, 0, 0], inc: 2000, per: 'm', home: 'rent', rent: 700, saved: false, assets: 0, young: false };

  /* ---- form ---- */
  function seg(name, opts, legend) {
    return '<fieldset class="tc-q"><legend>' + legend + '</legend><div class="tc-seg">' + opts.map(function (o) {
      return '<label><input type="radio" name="' + name + '" value="' + o[0] + '"' + (String(S[name]) === o[0] ? ' checked' : '') + '><span>' + o[1] + '</span></label>';
    }).join('') + '</div></fieldset>';
  }
  function step(i, label) {
    return '<div class="tc-step"><span id="tc-k' + i + '">' + label + '</span><div role="group" aria-labelledby="tc-k' + i + '">'
      + '<button type="button" data-k="' + i + '" data-d="-1" aria-label="' + t('أنقص', 'Minder', 'Fewer') + '">−</button><output id="tc-n' + i + '">0</output>'
      + '<button type="button" data-k="' + i + '" data-d="1" aria-label="' + t('زيد', 'Meer', 'More') + '">+</button></div></div>';
  }
  function money(name, value, label) {
    return '<label class="tc-money"><span class="tc-sr">' + label + '</span><b aria-hidden="true">€</b><input name="' + name + '" type="number" inputmode="numeric" min="0" max="9999999" step="any" dir="ltr" value="' + value + '"></label>';
  }
  app.innerHTML =
    '<div class="tc-total" role="status" aria-live="polite"></div>'
    + '<form class="tc-form" novalidate>'
    + seg('partner', [['false', t('لحالي', 'Alleen', 'On my own')], ['true', t('مع زوج أو شريك', 'Met partner', 'With a partner')]], t('ساكن لحالك ولا مع شريك؟', 'Woon je alleen of met een partner?', 'Do you live alone or with a partner?'))
    + '<fieldset class="tc-q"><legend>' + t('كم ولد عندك تحت 18؟', 'Hoeveel kinderen onder de 18?', 'How many children under 18?') + '</legend>'
    + step(0, t('من 0 إلى 11 سنة', '0 t/m 11 jaar', 'Aged 0 to 11')) + step(1, t('من 12 إلى 15 سنة', '12 t/m 15 jaar', 'Aged 12 to 15')) + step(2, t('16 أو 17 سنة', '16 of 17 jaar', 'Aged 16 or 17')) + '</fieldset>'
    + '<fieldset class="tc-q"><legend>' + t('كم الدخل قبل الضريبة (bruto)؟', 'Wat is het bruto inkomen?', 'What is your gross income?') + '</legend><div class="tc-row">'
    + money('inc', S.inc, t('الدخل باليورو', 'Inkomen in euro', 'Income in euros'))
    + '<div class="tc-seg tc-mini"><label><input type="radio" name="per" value="m" checked><span>' + t('بالشهر', 'per maand', 'per month') + '</span></label><label><input type="radio" name="per" value="y"><span>' + t('بالسنة', 'per jaar', 'per year') + '</span></label></div></div>'
    + '<small id="tc-inc-note"></small></fieldset>'
    + seg('home', [['rent', t('مستأجر بيت أو شقة', 'Ik huur een woning', 'I rent a home')], ['room', t('غرفة', 'Kamer', 'Room')], ['own', t('بيت ملك', 'Koopwoning', 'I own it')]], t('وين ساكن؟', 'Hoe woon je?', 'Where do you live?'))
    + '<div class="tc-q" id="tc-rent"><p class="tc-lab">' + t('الإيجار بالشهر بدون خدمات (kale huur)', 'Kale huur per maand', 'Basic rent per month, without service costs (kale huur)') + '</p>' + money('rent', S.rent, t('الإيجار باليورو', 'Huur in euro', 'Rent in euros')) + '</div>'
    + '<label class="tc-chk"><input type="checkbox" name="saved"><span id="tc-saved"></span></label><div class="tc-q" id="tc-assets" hidden><p class="tc-lab">' + t('كم المدخرات كلها بـ 1 يناير 2027؟', 'Hoeveel vermogen heb je in totaal op 1 januari 2027?', 'How much do you have in total on 1 January 2027?') + '</p>' + money('assets', '', t('المدخرات باليورو', 'Vermogen in euro', 'Savings in euros')) + '</div>'
    + '<label class="tc-chk" id="tc-young"><input type="checkbox" name="young"><span>' + t('كل اللي بالبيت عمرهم تحت 21', 'Iedereen in huis is jonger dan 21', 'Everyone in the home is under 21') + '</span></label>'
    + '</form><div class="tc-cards"></div>';

  var form = app.querySelector('form'), total = app.querySelector('.tc-total'), cards = app.querySelector('.tc-cards');
  var $ = function (id) { return document.getElementById(id); };
  var n = function (name) { var v = parseFloat(String(form.elements[name].value).replace(',', '.')); return isFinite(v) && v > 0 ? v : 0; };

  /* ---- result ---- */
  function why(kind, r) {
    if (r.reason === 'assets') return t('مدخراتك فوق الحد: ', 'Je vermogen is hoger dan de grens: ', 'Your savings are above the limit: ') + eur(r.limit) + '.';
    if (r.reason === 'room') return t('الغرفة غالباً ما إلها مرتجعات ضريبية للإيجار. الاستثناء: سكنات محددة مثل بعض سكنات الطلاب.', 'Voor een kamer krijg je meestal geen huurtoeslag. Uitzondering: aangewezen gebouwen, zoals sommige studentenhuizen.', 'A room usually gives no rent allowance. The exception: designated buildings, such as some student housing.');
    if (r.reason === 'own') return t('هالمرتجع الضريبي للمستأجرين فقط.', 'Deze toeslag is alleen voor huurders.', 'This allowance is only for tenants.');
    if (r.reason === 'rent') return t('إيجارك أقل من الجزء اللي بيدفعه كل مستأجر بنفسه: ', 'Je huur is lager dan het deel dat iedereen zelf betaalt: ', 'Your rent is below the part every tenant pays: ') + eur(r.limit) + '.';
    return t((S.partner ? 'دخلكم' : 'دخلك') + ' أعلى من الحد لوضعك. الحد تقريباً ', (S.partner ? 'Jullie' : 'Je') + ' inkomen is te hoog. De grens is ongeveer ', 'Your income is too high. The limit is about ') + eur(r.limit) + t(' بالسنة.', ' per jaar.', ' per year.');
  }
  function card(ico, name, sub, r, ok, href) {
    var yes = r.amount > 0;
    return '<li class="tc-card' + (yes ? ' yes' : '') + '"><i class="gi-' + ico + '" aria-hidden="true"></i><div><h3>' + name + '</h3><p>' + (yes ? ok : why(name, r)) + '</p><a href="' + href + '">' + t('التفاصيل', 'Meer uitleg', 'Details') + ' <span class="tc-sr">' + sub + '</span></a></div><strong>'
      + (yes ? eur(r.amount) + '<small>' + t('بالشهر', 'per maand', 'per month') + '</small>' : '<span class="tc-no">' + t('ما بيطلعلك', 'Geen recht', 'Not for you') + '</span>') + '</strong></li>';
  }
  function draw() {
    S.partner = form.elements.partner.value === 'true'; S.per = form.elements.per.value; S.home = form.elements.home.value;
    S.inc = n('inc'); S.rent = n('rent'); S.saved = form.elements.saved.checked; S.young = form.elements.young.checked;
    var kids = S.kids[0] + S.kids[1] + S.kids[2], lim = S.partner ? 2 * ASSET1 : ASSET1;
    S.kids.forEach(function (v, i) { $('tc-n' + i).textContent = v; form.querySelector('[data-k="' + i + '"][data-d="-1"]').disabled = !v; });
    $('tc-rent').hidden = S.home !== 'rent'; $('tc-young').hidden = kids > 0 || S.home !== 'rent'; $('tc-assets').hidden = !S.saved;
    $('tc-saved').innerHTML = t('عندك مدخرات أكثر من ', 'Meer spaargeld dan ', 'More savings than ') + eur(lim);
    var year = S.per === 'm' ? S.inc * 12 * 1.08 : S.inc;
    $('tc-inc-note').innerHTML = S.per === 'm' ? t('يعني ', 'Dat is ', 'That is ') + eur(year) + t(' بالسنة مع بدل الإجازة 8%.', ' per jaar, met 8% vakantiegeld.', ' per year, with 8% holiday pay.') + (S.partner ? t(' اجمع راتبك وراتب شريكك.', ' Tel jullie inkomens op.', ' Add both incomes together.') : '')
      : (S.partner ? t('اجمع راتبك وراتب شريكك.', 'Tel jullie inkomens op.', 'Add both incomes together.') : t('الرقم موجود بكشف السنة (jaaropgave).', 'Je vindt het op je jaaropgave.', 'You find it on your annual statement (jaaropgave).'));

    var r = check({ partner: S.partner, kids: S.kids, income: year, home: S.home, rent: S.rent, assets: S.saved ? n('assets') || lim + 1 : 0, young: S.young });
    total.innerHTML = r.total
      ? '<span>' + t('بيطلعلكم تقريباً', 'Jullie krijgen ongeveer', 'You get about') .replace('Jullie krijgen', S.partner || kids ? 'Jullie krijgen' : 'Je krijgt').replace('بيطلعلكم', S.partner || kids ? 'بيطلعلكم' : 'بيطلعلك') + '</span><strong>' + eur(r.total) + '</strong><span>' + t('بالشهر، 2027', 'per maand, 2027', 'per month, 2027') + '</span>'
      : '<span>' + t('على هالأرقام ما في بدل شهري. شوف السبب تحت كل بدل.', 'Met deze gegevens krijg je geen toeslag. De reden staat per toeslag.', 'With these details there is no monthly allowance. See the reason for each one.') + '</span>';

    var h = '<ul>'
      + card('health', t('المرتجعات الضريبية للتأمين الصحي', 'Zorgtoeslag', 'Healthcare allowance'), 'zorgtoeslag', r.zorg, t('<bdi>zorgtoeslag</bdi>: بيساعدك بقسط التأمين الصحي.', 'Bijdrage voor je zorgverzekering.', '<bdi>zorgtoeslag</bdi>: helps to pay your health insurance.'), pre + '/calculators/zorgtoeslag.html')
      + card('home', t('المرتجعات الضريبية للإيجار', 'Huurtoeslag', 'Rent allowance'), 'huurtoeslag', r.huur, t('<bdi>huurtoeslag</bdi>: بيرجّعلك جزء من الإيجار.', 'Bijdrage voor je huur.', '<bdi>huurtoeslag</bdi>: pays part of your rent.'), A('housing-rent-allowance-2026'))
      + (r.kind ? card('child', t('بدل الأطفال حسب الدخل', 'Kindgebonden budget', 'Child-related budget'), 'kindgebonden budget', r.kind, t('<bdi>kindgebonden budget</bdi>: فوق الـ kinderbijslag.', 'Komt boven op de kinderbijslag.', '<bdi>kindgebonden budget</bdi>: on top of kinderbijslag.'), pre + '/calculators/kindgebonden-budget.html') : '')
      + '</ul>';
    if (r.total) h += '<p class="tc-do"><a class="tc-go" href="' + BD + 'toeslagen/content/inloggen-op-mijn-toeslagen" target="_blank" rel="noopener">' + t('قدّم الطلب عند Dienst Toeslagen', 'Vraag aan bij Dienst Toeslagen', 'Apply at Dienst Toeslagen') + '</a><small>' + t('الطلب مجاني وبالـ DigiD. إذا بتاخد المرتجع الضريبي أصلاً، بس تأكد إن دخلك المسجّل عندهم صح.', 'Aanvragen is gratis en gaat met DigiD. Krijg je de toeslag al? Controleer dan alleen je inkomen.', 'Applying is free and uses DigiD. Already receiving it? Just check that they have your correct income.') + '</small></p>';
    if (r.kinderbijslag) {
      var kb = r.kinderbijslag, range = Math.round(kb[0]) === Math.round(kb[1]) ? eur(kb[0]) : eur(kb[0]) + ' – ' + eur(kb[1]);
      h += '<div class="tc-kb"><h3>' + t('وفوقها: kinderbijslag', 'Daarnaast: kinderbijslag', 'On top of that: kinderbijslag') + '</h3><p>' + range + t(' كل 3 شهور من SVB، مهما كان دخلك. السعر حسب عمر الولد.', ' per kwartaal van de SVB, los van je inkomen. Het bedrag hangt af van de leeftijd.', ' every 3 months from the SVB, whatever your income. The amount depends on the child’s age.')
        + ' <small>' + t('هاي أسعار النصف الثاني من 2026؛ أسعار 2027 لسا ما نزلت.', 'Bedragen van juli tot en met december 2026; die van 2027 zijn nog niet bekend.', 'Amounts for July to December 2026; the 2027 amounts are not published yet.') + '</small></p><a href="' + A('kinderbijslag-guide') + '">' + t('كيف تقدّم عليها', 'Zo vraag je het aan', 'How to apply') + '</a></div>';
    }
    var more = [];
    if (S.kids[0]) more.push([t('ولادك بالحضانة وإنتو بتشتغلوا؟', 'Gaan je kinderen naar de opvang en werken jullie?', 'Children in day care while you work?'), 'kinderopvangtoeslag', 'childcare-allowance-kinderopvangtoeslag']);
    more.push([t('دخلك قليل؟ ممكن تنعفى من ضرائب البلدية', 'Laag inkomen? Misschien hoef je geen gemeentebelasting te betalen', 'Low income? You may not have to pay municipal tax'), 'kwijtschelding', 'municipal-taxes-exemption-kwijtschelding']);
    more.push([t('مصروف ضروري وما معك تدفعه؟', 'Noodzakelijke kosten die je niet kunt betalen?', 'Necessary costs you cannot pay?'), 'bijzondere bijstand', 'special-assistance-bijzondere-bijstand']);
    more.push([t('فاتورة الكهربا والغاز عالية؟', 'Hoge energierekening?', 'High energy bill?'), t('صندوق الطاقة', 'energiefonds', 'energy fund'), 'energy-emergency-fund-2027']);
    h += '<div class="tc-more"><h3>' + t('ممكن يطلعلك كمان', 'Misschien heb je ook recht op', 'You may also be entitled to') + '</h3><ul>' + more.map(function (m) { return '<li><a href="' + A(m[2]) + '"><span>' + m[0] + '</span><b><bdi>' + m[1] + '</bdi></b></a></li>'; }).join('') + '</ul></div>'
      + '<p class="tc-disc">' + t('هاد تقدير مو قرار. إذا ساكن معك بالغين غيرك وغير شريكك، بتتغيّر المرتجعات الضريبية للإيجار. ', 'Dit is een schatting, geen besluit. Wonen er nog andere volwassenen bij je, dan verandert de huurtoeslag. ', 'This is an estimate, not a decision. If other adults live with you, the rent allowance changes. ')
      + '<a href="' + BD + 'toeslagen/content/hulpmiddel-proefberekening-toeslagen" target="_blank" rel="noopener">' + t('تأكد بالحاسبة الرسمية', 'Controleer het met de officiële proefberekening', 'Check it with the official calculator') + '</a></p>';
    cards.innerHTML = h;
  }

  form.addEventListener('click', function (e) {
    var b = e.target.closest('[data-k]'); if (!b) return;
    var i = +b.dataset.k; S.kids[i] = Math.max(0, Math.min(9, S.kids[i] + +b.dataset.d)); draw();
  });
  form.addEventListener('submit', function (e) { e.preventDefault(); });
  form.addEventListener('input', draw); form.addEventListener('change', draw);
  draw();
})(typeof window !== 'undefined' ? window : globalThis);
