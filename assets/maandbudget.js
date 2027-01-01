/* مخطط الميزانية الشهرية / Maandbudget planner — income vs. fixed and daily costs, live totals, and advice
 * that links to the right tool or guide on this site (AR/NL). Everything is calculated in the browser;
 * the last entries are remembered only in this browser (localStorage).
 */
(function () {
  'use strict';
  var LANG = (document.documentElement.lang || 'ar').slice(0, 2), AR = LANG !== 'nl' && LANG !== 'en', EN = LANG === 'en', P = AR ? '' : EN ? '/en' : '/nl';
  var KEY = 'gn_budget_v1';
  var CHEAPEST_ZORG = 148.40;   // cheapest basic premium 2027 (assets/zorg/premies-2027.json)
  var GROUPS = [
    { id: 'house', color: '#3b82f6', items: [['rent', 1500], ['energy', 500], ['localtax', 200], ['internet', 200]] },
    { id: 'ins', color: '#22c55e', items: [['zorg', 800], ['otherins', 150], ['transport', 500]] },
    { id: 'daily', color: '#f59e0b', items: [['food', 1500], ['kids', 800], ['clothes', 400], ['subs', 300]] },
    { id: 'debt', color: '#ef4444', items: [['loans', 1000]] }
  ];
  var EX = { income: 2750, adults: 2, kids: 2, rent: 750, energy: 180, localtax: 60, internet: 65, zorg: 345, otherins: 25, transport: 120, food: 650, kidsc: 120, clothes: 80, subs: 40, loans: 0 };
  var T = AR ? {
    g: { house: 'السكن والفواتير', ins: 'التأمين والمواصلات', daily: 'المصاريف اليومية', debt: 'ديون وأقساط' },
    i: { rent: 'الإيجار أو قسط البيت', energy: 'الكهرباء والغاز والمياه', localtax: 'ضرائب البلدية والمياه', internet: 'إنترنت وتلفون',
      zorg: 'التأمين الصحي (كل العيلة)', otherins: 'تأمينات تانية (مسؤولية، بيت)', transport: 'المواصلات (OV، سيارة، بنزين)',
      food: 'أكل وسوبرماركت', kids: 'مصاريف الأولاد (مدرسة، نشاطات)', clothes: 'ملابس وأغراض البيت', subs: 'اشتراكات وترفيه', loans: 'قروض وأقساط ودفعات مؤجلة' },
    income: 'صافي دخل البيت بالشهر (مع المرتجعات الضريبية)', adults: 'كبار بالبيت', kids: 'أولاد',
    total: 'مجموع المصاريف', left: 'الفائض بالشهر', short: 'العجز بالشهر', rate: 'نسبة الادخار',
    exNote: 'الأرقام هون مثال بس. حط أرقامك إنت، والموقع بيتذكرها على جهازك.', reset: 'امسح الأرقام', example: 'رجّع المثال',
    adviceH: 'النتيجة والنصيحة', share: 'شارك الأداة', copied: 'انتسخ الرابط',
    a: {
      deficit: function (x) { return '🔴 مصاريفك أكتر من دخلك بـ <b>' + x + '</b> بالشهر. ابدأ بالمصاريف اللي فيك تغيّرها (تأمين، طاقة، اشتراكات)، وإذا عندك ديون، اطلب <a href="' + P + '/articles/debt-help-schuldhulp.html">مساعدة البلدية المجانية بالديون</a> بكير.'; },
      tight: '🟠 فائضك صغير. خلّي مبلغ ثابت على جنب أول الشهر حتى لو كان قليل، لأنو أي فاتورة مفاجئة ممكن تعمل عجز.',
      ok: function (r) { return '🟢 منيح: عم تدّخر ' + r + '% من دخلك. إذا قدرت توصل لـ 20%، بتبني احتياطي أسرع.'; },
      good: function (r) { return '🟢 ممتاز: عم تدّخر ' + r + '% من دخلك. حطّه بحساب توفير منفصل حتى ما تصرفه.'; },
      buffer: function (x) { return '💡 نصيحة: اعمل احتياطي للطوارئ بحدود 3 أشهر من مصاريفك الثابتة، يعني تقريباً <b>' + x + '</b>.'; },
      rentHigh: function (r) { return '🏠 الإيجار ' + r + '% من دخلك، وهاد كتير. شوف إذا بتستحق <a href="' + P + '/articles/housing-rent-allowance-2026.html">المرتجعات الضريبية للإيجار huurtoeslag</a>، أو اسأل عن <a href="' + P + '/articles/social-housing-sociale-huurwoning.html">بيت اجتماعي</a>.'; },
      zorg: function (x) { return '🏥 تأمينك الصحي أغلى من أرخص بوليصة 2027 بحوالي <b>' + x + '</b> بالسنة. شوف <a href="' + P + '/calculators/zorgverzekering-2027.html">أنسب تأمين صحي إلك بـ 2027</a>، والتبديل لحد 31 ديسمبر.'; },
      energy: '⚡ فاتورة الطاقة عالية. <a href="' + P + '/calculators/energiecontract-vergelijken.html">قارن عقود الكهربا والغاز</a> و<a href="' + P + '/calculators/stroomprijs-vandaag.html">أرخص ساعات الكهرباء اليوم</a>.',
      transport: '🚆 احسب إذا في اشتراك أرخص لمواصلاتك بـ <a href="' + P + '/calculators/ov-reiskosten.html">حاسبة المواصلات</a>.',
      kids: '👨‍👩‍👧 مع أولاد: تأكد إنك عم تاخد <a href="' + P + '/articles/kinderbijslag-guide.html">بدل الأولاد kinderbijslag</a>، واحسب <a href="' + P + '/calculators/kindgebonden-budget.html">kindgebonden budget</a>.',
      toeslag: '💶 دخلك محدود؟ شوف <a href="' + P + '/calculators/zorgtoeslag.html">zorgtoeslag</a>، وإذا احتجت مساعدة إضافية اسأل بلديتك عن <a href="' + P + '/articles/special-assistance-bijzondere-bijstand.html">bijzondere bijstand</a>.',
      debt: '📉 الديون والأقساط عم تاكل جزء كبير من دخلك. لا توقّع على قروض جديدة، واحكي مع <a href="' + P + '/articles/debt-help-schuldhulp.html">خدمة الديون بالبلدية</a>.',
      subs: '📺 راجع الاشتراكات اللي ما بتستعملها، هي أسهل مصروف بتقدر توفّره.',
      income0: 'اكتب صافي دخل البيت بالشهر حتى نقدر نعطيك نصيحة.'
    },
    shareMsg: 'خطّط ميزانيتك الشهرية بهولندا بدقيقة، وشوف وين فيك توفّر:'
  } : EN ? {
    g: { house: 'Housing and fixed costs', ins: 'Insurance and transport', daily: 'Daily spending', debt: 'Debts and repayments' },
    i: { rent: 'Rent or mortgage', energy: 'Energy and water', localtax: 'Municipal taxes and water board', internet: 'Internet and phone',
      zorg: 'Health insurance (whole household)', otherins: 'Other insurance (liability, contents)', transport: 'Transport (public transport, car, fuel)',
      food: 'Groceries', kids: 'Children (school, activities)', clothes: 'Clothing and household', subs: 'Subscriptions and outings', loans: 'Loans, repayments, buy now pay later' },
    income: 'Net household income per month (including allowances)', adults: 'Adults', kids: 'Children',
    total: 'Total spending', left: 'Left per month', short: 'Shortfall per month', rate: 'Savings rate',
    exNote: 'The amounts are an example. Enter your own amounts; they are only remembered on this device.', reset: 'Clear amounts', example: 'Restore example',
    adviceH: 'Result and advice', share: 'Share the tool', copied: 'Link copied',
    a: {
      deficit: function (x) { return '🔴 You spend <b>' + x + '</b> more per month than you earn. Start with costs you can change (insurance, energy, subscriptions) and ask for <a href="' + P + '/articles/debt-help-schuldhulp.html">free debt help from the municipality</a> in time if you have debts.'; },
      tight: '🟠 You have little left over. Put a fixed amount aside at the start of the month, however small; one unexpected bill can cause a shortfall.',
      ok: function (r) { return '🟢 Fine: you save ' + r + '% of your income. If you manage 20%, you build a buffer faster.'; },
      good: function (r) { return '🟢 Doing well: you save ' + r + '% of your income. Put it in a separate savings account.'; },
      buffer: function (x) { return '💡 Tip: build a buffer of about 3 months of fixed costs, so around <b>' + x + '</b>.'; },
      rentHigh: function (r) { return '🏠 Your rent is ' + r + '% of your income; that is a lot. See whether you get <a href="' + P + '/articles/housing-rent-allowance-2026.html">rent allowance (huurtoeslag)</a> or ask about <a href="' + P + '/articles/social-housing-sociale-huurwoning.html">social housing</a>.'; },
      zorg: function (x) { return '🏥 Your health insurance is about <b>' + x + '</b> per year more expensive than the cheapest 2027 policy. Look at <a href="' + P + '/calculators/zorgverzekering-2027.html">the best-fitting health insurance 2027</a>; you can switch until 31 December.'; },
      energy: '⚡ Your energy bill is high. <a href="' + P + '/calculators/energiecontract-vergelijken.html">Compare energy contracts</a> and look at <a href="' + P + '/calculators/stroomprijs-vandaag.html">the cheapest electricity hours</a>.',
      transport: '🚆 See whether a subscription is cheaper with the <a href="' + P + '/calculators/ov-reiskosten.html">public transport cost calculator</a>.',
      kids: '👨‍👩‍👧 With children: check your <a href="' + P + '/articles/kinderbijslag-guide.html">child benefit (kinderbijslag)</a> and calculate your <a href="' + P + '/calculators/kindgebonden-budget.html">child-related budget</a>.',
      toeslag: '💶 Low income? Look at <a href="' + P + '/calculators/zorgtoeslag.html">healthcare allowance</a> and ask the municipality about <a href="' + P + '/articles/special-assistance-bijzondere-bijstand.html">special assistance (bijzondere bijstand)</a>.',
      debt: '📉 Repayments take a large part of your income. Do not take out new loans and contact <a href="' + P + '/articles/debt-help-schuldhulp.html">debt help from the municipality</a>.',
      subs: '📺 Cancel subscriptions you do not use: the easiest saving.',
      income0: 'Enter your net household income for advice.'
    },
    shareMsg: 'Plan your monthly budget in a minute and see where you can save:'
  } : {
    g: { house: 'Wonen en vaste lasten', ins: 'Verzekeringen en vervoer', daily: 'Dagelijkse uitgaven', debt: 'Schulden en aflossingen' },
    i: { rent: 'Huur of hypotheek', energy: 'Energie en water', localtax: 'Gemeentelijke belastingen en waterschap', internet: 'Internet en telefoon',
      zorg: 'Zorgverzekering (hele huishouden)', otherins: 'Andere verzekeringen (aansprakelijkheid, inboedel)', transport: 'Vervoer (ov, auto, brandstof)',
      food: 'Boodschappen', kids: 'Kinderen (school, activiteiten)', clothes: 'Kleding en huishouden', subs: 'Abonnementen en uitjes', loans: 'Leningen, aflossingen, achteraf betalen' },
    income: 'Netto huishoudinkomen per maand (met toeslagen)', adults: 'Volwassenen', kids: 'Kinderen',
    total: 'Totale uitgaven', left: 'Over per maand', short: 'Tekort per maand', rate: 'Spaarpercentage',
    exNote: 'De bedragen zijn een voorbeeld. Vul je eigen bedragen in; ze worden alleen op dit apparaat onthouden.', reset: 'Bedragen wissen', example: 'Voorbeeld terugzetten',
    adviceH: 'Uitkomst en advies', share: 'Deel de tool', copied: 'Link gekopieerd',
    a: {
      deficit: function (x) { return '🔴 Je geeft <b>' + x + '</b> per maand meer uit dan je verdient. Begin bij kosten die je kunt veranderen (verzekering, energie, abonnementen) en vraag bij schulden op tijd <a href="' + P + '/articles/debt-help-schuldhulp.html">gratis schuldhulp van de gemeente</a>.'; },
      tight: '🟠 Je houdt weinig over. Zet aan het begin van de maand een vast bedrag apart, hoe klein ook; één onverwachte rekening kan een tekort geven.',
      ok: function (r) { return '🟢 Prima: je spaart ' + r + '% van je inkomen. Lukt 20%, dan bouw je sneller een buffer op.'; },
      good: function (r) { return '🟢 Goed bezig: je spaart ' + r + '% van je inkomen. Zet het op een aparte spaarrekening.'; },
      buffer: function (x) { return '💡 Tip: bouw een buffer van ongeveer 3 maanden vaste lasten op, dus zo’n <b>' + x + '</b>.'; },
      rentHigh: function (r) { return '🏠 Je huur is ' + r + '% van je inkomen; dat is veel. Kijk of je <a href="' + P + '/articles/housing-rent-allowance-2026.html">huurtoeslag</a> krijgt of vraag naar een <a href="' + P + '/articles/social-housing-sociale-huurwoning.html">sociale huurwoning</a>.'; },
      zorg: function (x) { return '🏥 Je zorgverzekering is ongeveer <b>' + x + '</b> per jaar duurder dan de goedkoopste polis van 2027. Bekijk <a href="' + P + '/calculators/zorgverzekering-2027.html">de best passende zorgverzekering 2027</a>; overstappen kan tot 31 december.'; },
      energy: '⚡ Je energierekening is hoog. <a href="' + P + '/calculators/energiecontract-vergelijken.html">Vergelijk energiecontracten</a> en bekijk <a href="' + P + '/calculators/stroomprijs-vandaag.html">de goedkoopste stroomuren</a>.',
      transport: '🚆 Kijk of een abonnement voordeliger is met de <a href="' + P + '/calculators/ov-reiskosten.html">OV-reiskostenrekenaar</a>.',
      kids: '👨‍👩‍👧 Met kinderen: controleer je <a href="' + P + '/articles/kinderbijslag-guide.html">kinderbijslag</a> en bereken je <a href="' + P + '/calculators/kindgebonden-budget.html">kindgebonden budget</a>.',
      toeslag: '💶 Laag inkomen? Kijk naar <a href="' + P + '/calculators/zorgtoeslag.html">zorgtoeslag</a> en vraag de gemeente naar <a href="' + P + '/articles/special-assistance-bijzondere-bijstand.html">bijzondere bijstand</a>.',
      debt: '📉 Aflossingen nemen een groot deel van je inkomen. Sluit geen nieuwe leningen af en neem contact op met <a href="' + P + '/articles/debt-help-schuldhulp.html">schuldhulp van de gemeente</a>.',
      subs: '📺 Zeg abonnementen op die je niet gebruikt: de makkelijkste besparing.',
      income0: 'Vul je netto huishoudinkomen in voor advies.'
    },
    shareMsg: 'Maak in een minuut je maandbudget en zie waar je kunt besparen:'
  };

  function fmt(n) { var s = Math.round(Math.abs(n)).toString().replace(/\B(?=(\d{3})+(?!\d))/g, AR || EN ? ',' : '.'); return '<bdi dir="ltr" class="mb-eur">€ ' + (n < 0 ? '-' : '') + s + '</bdi>'; }
  function load() { try { return JSON.parse(localStorage.getItem(KEY) || 'null'); } catch (e) { return null; } }
  function save(v) { try { localStorage.setItem(KEY, JSON.stringify(v)); } catch (e) { /* ignore */ } }

  function init() {
    var root = document.getElementById('maandbudget');
    if (!root) return;
    var V = load() || JSON.parse(JSON.stringify(EX));
    var app = root.querySelector('.mb-app');
    var h = '<div class="mb-sum"><div><small>' + T.total + '</small><b class="mb-total"></b></div><div><small class="mb-lefth"></small><b class="mb-left"></b></div><div><small>' + T.rate + '</small><b class="mb-rate"></b></div></div>'
      + '<label class="mb-inc"><span>' + T.income + '</span><span class="mb-in"><span dir="ltr">€</span><input type="number" inputmode="decimal" min="0" max="50000" step="10" dir="ltr" data-k="income"></span></label>'
      + '<div class="mb-hh"><div><span>' + T.adults + '</span><div class="mb-seg" data-k="adults">' + [1, 2, 3].map(function (n) { return '<button type="button" data-v="' + n + '">' + n + (n === 3 ? '+' : '') + '</button>'; }).join('') + '</div></div>'
      + '<div><span>' + T.kids + '</span><div class="mb-seg" data-k="kids">' + [0, 1, 2, 3, 4].map(function (n) { return '<button type="button" data-v="' + n + '">' + n + (n === 4 ? '+' : '') + '</button>'; }).join('') + '</div></div></div>'
      + '<div class="mb-barwrap" aria-hidden="true"><div class="mb-stack"></div></div>'
      + GROUPS.map(function (g) {
        return '<details class="mb-g" open><summary><i style="background:' + g.color + '"></i><span>' + T.g[g.id] + '</span><em class="mb-gp" data-g="' + g.id + '"></em><b class="mb-gs" data-g="' + g.id + '"></b></summary>'
          + g.items.map(function (it) {
            var k = it[0] === 'kids' ? 'kidsc' : it[0];
            return '<label class="mb-row"><span>' + T.i[it[0]] + '</span><span class="mb-ctl"><input type="range" min="0" max="' + it[1] + '" step="5" data-k="' + k + '" aria-label="' + T.i[it[0]] + '"><span class="mb-in"><span dir="ltr">€</span><input type="number" inputmode="decimal" min="0" max="20000" step="1" dir="ltr" data-k="' + k + '" aria-label="' + T.i[it[0]] + '"></span></span></label>';
          }).join('') + '</details>';
      }).join('')
      + '<p class="muted mb-note">' + T.exNote + ' <button type="button" class="mb-link mb-reset">' + T.reset + '</button> · <button type="button" class="mb-link mb-ex">' + T.example + '</button></p>'
      + '<section class="mb-adv"><h3>' + T.adviceH + '</h3><ul></ul></section>'
      + '<p class="tool-actions"><button type="button" class="tool-button secondary mb-share">' + T.share + '</button></p>';
    app.innerHTML = h;

    function setInputs() {
      [].forEach.call(app.querySelectorAll('input[data-k]'), function (inp) { var v = V[inp.getAttribute('data-k')]; inp.value = v == null ? '' : v; });
      [].forEach.call(app.querySelectorAll('.mb-seg'), function (s) { var k = s.getAttribute('data-k'); [].forEach.call(s.children, function (b) { var on = +b.getAttribute('data-v') === +V[k]; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); }); });
    }
    function num(k) { var n = parseFloat(V[k]); return isNaN(n) ? 0 : n; }
    function update() {
      var tot = 0, gs = {};
      GROUPS.forEach(function (g) { gs[g.id] = 0; g.items.forEach(function (it) { var k = it[0] === 'kids' ? 'kidsc' : it[0]; gs[g.id] += num(k); }); tot += gs[g.id]; });
      var inc = num('income'), left = inc - tot, rate = inc > 0 ? Math.round(Math.max(0, left) / inc * 100) : 0;
      app.querySelector('.mb-total').innerHTML = fmt(tot);
      app.querySelector('.mb-lefth').textContent = left >= 0 ? T.left : T.short;
      var le = app.querySelector('.mb-left'); le.innerHTML = fmt(Math.abs(left)); le.className = 'mb-left ' + (left >= 0 ? 'pos' : 'neg');
      app.querySelector('.mb-rate').textContent = rate + '%';
      var st = app.querySelector('.mb-stack');
      st.innerHTML = GROUPS.map(function (g) { return tot > 0 && gs[g.id] > 0 ? '<span style="flex:' + gs[g.id] + ';background:' + g.color + '"></span>' : ''; }).join('');
      GROUPS.forEach(function (g) {
        app.querySelector('.mb-gs[data-g="' + g.id + '"]').innerHTML = fmt(gs[g.id]);
        app.querySelector('.mb-gp[data-g="' + g.id + '"]').textContent = inc > 0 ? Math.round(gs[g.id] / inc * 100) + '%' : '';
      });
      // advice
      var A = [];
      if (inc <= 0) A.push(T.a.income0);
      else {
        if (left < 0) A.push(T.a.deficit(fmt(-left)));
        else if (rate < 10) A.push(T.a.tight);
        else if (rate < 20) A.push(T.a.ok(rate));
        else A.push(T.a.good(rate));
        var rentR = Math.round(num('rent') / inc * 100);
        if (rentR >= 40) A.push(T.a.rentHigh(rentR));
        var adults = +V.adults || 1, zorgExtra = (num('zorg') - CHEAPEST_ZORG * adults) * 12;
        if (num('zorg') > 0 && zorgExtra > 120) A.push(T.a.zorg(fmt(zorgExtra)));
        if (num('energy') > 200) A.push(T.a.energy);
        if (num('transport') > 150) A.push(T.a.transport);
        if (+V.kids > 0) A.push(T.a.kids);
        if (num('loans') / inc >= 0.15) A.push(T.a.debt);
        if (num('subs') > 80) A.push(T.a.subs);
        if (left < 0 || inc < 2500) A.push(T.a.toeslag);
        var fixed = gs.house + num('zorg') + num('otherins') + num('loans');
        if (left >= 0) A.push(T.a.buffer(fmt(fixed * 3)));
      }
      app.querySelector('.mb-adv ul').innerHTML = A.map(function (x) { return '<li>' + x + '</li>'; }).join('');
      save(V);
    }
    app.addEventListener('input', function (e) {
      var k = e.target.getAttribute('data-k'); if (!k) return;
      V[k] = e.target.value === '' ? '' : Math.max(0, parseFloat(e.target.value) || 0);
      [].forEach.call(app.querySelectorAll('input[data-k="' + k + '"]'), function (o) { if (o !== e.target) o.value = V[k]; });
      update();
    });
    [].forEach.call(app.querySelectorAll('.mb-seg'), function (s) {
      s.addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; V[s.getAttribute('data-k')] = +b.getAttribute('data-v'); setInputs(); update(); });
    });
    app.querySelector('.mb-reset').addEventListener('click', function () { Object.keys(V).forEach(function (k) { if (k !== 'adults' && k !== 'kids') V[k] = ''; }); setInputs(); update(); });
    app.querySelector('.mb-ex').addEventListener('click', function () { V = JSON.parse(JSON.stringify(EX)); setInputs(); update(); });
    var sh = app.querySelector('.mb-share'), url = location.origin + location.pathname;
    if (window.gnShare) window.gnShare.set(T.shareMsg, url);
    sh.addEventListener('click', function () {
      if (navigator.share) { navigator.share({ title: document.title, text: T.shareMsg, url: url }).catch(function () {}); return; }
      (navigator.clipboard ? navigator.clipboard.writeText(T.shareMsg + '\n' + url) : Promise.reject()).then(function () { sh.textContent = '✅ ' + T.copied; }).catch(function () { window.prompt(T.share, url); });
    });
    setInputs(); update();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
