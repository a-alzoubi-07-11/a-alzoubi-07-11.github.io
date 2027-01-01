/* Zorgtoeslag 2026 + 2027 calculator — estimate only. Vanilla JS, no network calls.
 * Pure function: calcZorgtoeslag(input) -> {amountMonth, amountYear, eligible, reasons[], ...}
 * UI binder: reads the form inside #calc-zorgtoeslag and writes into .tool-result.
 */
(function () {
  'use strict';

  /* ALL 2026 parameters. Main source: Dienst Toeslagen, "Berekening zorgtoeslag 2026" (TG 082 - 1Z61FD, januari 2026):
   * https://download.belastingdienst.nl/toeslagen/docs/berekening_zorgtoeslag_tg0821z61fd.pdf */
  var P = {
    year: 2026,
    // Standaardpremie 2026 per verzekerde (×2 with a toeslagpartner). Source: PDF above, stap 1.
    standaardpremie: 2119,
    // Drempelinkomen 2026. Source: PDF above, stap 3.
    drempelinkomen: 29736,
    // Normpercentage of the drempelinkomen. Source: PDF above, stap 3, and Besluit percentages drempel- en
    // toetsingsinkomen zorgtoeslag (wijziging 2026): https://zoek.officielebekendmakingen.nl/stcrt-2025-42977.html
    pctDrempelSingle: 0.01912,
    pctDrempelPartner: 0.04289,
    // Afbouwpercentage on the toetsingsinkomen above the drempelinkomen (single and partner). Same sources.
    pctAfbouw: 0.1373,
    // Income limits (toetsingsinkomen, combined with partner). Sources: PDF above, stap 2, and
    // https://www.belastingdienst.nl/wps/wcm/connect/nl/zorgtoeslag/content/kan-ik-zorgtoeslag-krijgen
    incomeLimitSingle: 40857,
    incomeLimitPartner: 51142,
    // Vermogensgrens on 1 January 2026 (combined with partner). Sources: PDF above and
    // https://www.belastingdienst.nl/wps/wcm/connect/nl/zorgtoeslag/content/maximaal-vermogen-zorgtoeslag
    assetLimitSingle: 146011,
    assetLimitPartner: 184633,
    // Partner without a Dutch zorgverzekering: 50% of the calculated toeslag. Sources: PDF above, stap 4, and
    // https://www.belastingdienst.nl/wps/wcm/connect/nl/zorgtoeslag/content/zorgtoeslag-andere-nationaliteit
    partnerUninsuredFactor: 0.5
    // Maximum for checking (PDF, stap 3): € 1.550 single / € 2.963 with partner per year.
    // Monthly advance: yearly rounded to whole euros, / 12, rounded DOWN — matches the official table on
    // https://www.belastingdienst.nl/wps/wcm/connect/nl/zorgtoeslag/content/hoeveel-zorgtoeslag
  };

  /* 2027: the calculation PDF is not published yet, so we read the official monthly table (steps of € 500, "toetsingsinkomen tot"):
   * https://www.belastingdienst.nl/wps/wcm/connect/nl/zorgtoeslag/content/hoeveel-zorgtoeslag (read 23 December 2026).
   * Limits: .../maximaal-inkomen-voor-zorgtoeslag and .../maximaal-vermogen-zorgtoeslag */
  var P27 = {
    year: 2027,
    incomeLimitSingle: 43017, incomeLimitPartner: 54290,
    assetLimitSingle: 119122, assetLimitPartner: 158748,
    tableStart: 30500, tableStep: 500,
    single: [140, 139, 134, 128, 122, 116, 111, 105, 99, 93, 88, 82, 76, 70, 65, 59, 53, 48, 42, 36, 30, 25, 19, 13, 7, 2],
    partner: [270, 269, 263, 257, 251, 246, 240, 234, 228, 223, 217, 211, 206, 200, 194, 188, 183, 177, 171, 165, 160, 154, 148, 142, 137, 131, 125, 120, 114, 108, 102, 97, 91, 85, 79, 74, 68, 62, 56, 51, 45, 39, 34, 28, 22, 16, 11, 5]
  };

  function num(v) {
    var n = typeof v === 'number' ? v : parseFloat(String(v == null ? '' : v).replace(/\s/g, '').replace(',', '.'));
    return isFinite(n) ? n : NaN;
  }
  function cents(x) { return Math.round(x * 100) / 100; }

  /* input: {partner:boolean, partnerInsured:boolean(default true), income:number (yearly toetsingsinkomen,
   *         combined if partner), assets:number (1 Jan 2026, combined), age18:boolean, insured:boolean, legalStay:boolean} */
  function calcZorgtoeslag(input) {
    input = input || {};
    var partner = !!input.partner;
    var partnerInsured = input.partnerInsured !== false;
    var income = num(input.income);
    var assets = num(input.assets);
    if (!isFinite(assets) || assets < 0) assets = 0;
    var reasons = [];

    if (input.age18 === false) reasons.push('age');
    if (input.insured === false) reasons.push('insurance');
    if (input.legalStay === false) reasons.push('residence');
    if (!isFinite(income) || income < 0) { reasons.push('income_missing'); income = NaN; }

    var y27 = +input.year === 2027, L = y27 ? P27 : P;
    var incomeLimit = partner ? L.incomeLimitPartner : L.incomeLimitSingle;
    var assetLimit = partner ? L.assetLimitPartner : L.assetLimitSingle;
    if (assets > assetLimit) reasons.push('assets');
    if (isFinite(income) && income > incomeLimit) reasons.push('income');

    var inc = isFinite(income) ? Math.max(0, income) : 0;
    var premie = P.standaardpremie * (partner ? 2 : 1);
    var normpremie = cents((partner ? P.pctDrempelPartner : P.pctDrempelSingle) * P.drempelinkomen +
      P.pctAfbouw * Math.max(0, inc - P.drempelinkomen));
    var year = Math.max(0, cents(premie - normpremie));
    if (y27) {
      var row = partner ? P27.partner : P27.single;
      year = 12 * (row[Math.max(0, Math.ceil((inc - P27.tableStart) / P27.tableStep))] || 0);
    }
    if (partner && !partnerInsured) year = cents(year * P.partnerUninsuredFactor);
    if (year <= 0 && reasons.indexOf('income') < 0 && reasons.indexOf('income_missing') < 0) reasons.push('normpremie');

    var eligible = reasons.length === 0 && year > 0;
    if (!eligible) year = 0;
    return {
      eligible: eligible,
      year: L.year,
      amountYear: year,
      amountMonth: eligible ? Math.floor(Math.round(year) / 12) : 0,
      amountMonthExact: eligible ? cents(year / 12) : 0,
      standaardpremie: premie,
      normpremie: normpremie,
      incomeLimit: incomeLimit,
      assetLimit: assetLimit,
      reasons: reasons
    };
  }

  var PROEF = 'https://www.belastingdienst.nl/wps/wcm/connect/nl/toeslagen/content/hulpmiddel-proefberekening-toeslagen';
  var T = {
    ar: {
      fill: 'أدخل الدخل السنوي المتوقع لعام 2026 (رقماً، ويمكن أن يكون 0).',
      month: 'تقدير المرتجعات الضريبية للتأمين الصحي شهرياً',
      year: 'المبلغ السنوي لعام 2026',
      exact: 'المتوسط الدقيق شهرياً',
      calc: 'طريقة الحساب',
      table: 'المبلغ الشهري من جدول 2027 الرسمي لدى Dienst Toeslagen (بخطوات 500 يورو).',
      premie: 'القسط المعياري (standaardpremie)',
      norm: 'القسط المفترض أن تدفعه (normpremie)',
      half: 'شريكك بلا تأمين صحي هولندي: تحصل على نصف المبلغ المحسوب.',
      no: 'على الأرجح لا تستحق المرتجعات الضريبية للتأمين الصحي في 2026',
      why: 'السبب:',
      r: {
        age: 'يجب أن يكون عمرك 18 سنة أو أكثر؛ من هم دون 18 لا يدفعون قسط التأمين ولا يحصلون على المرتجع الضريبي.',
        insurance: 'يجب أن يكون لديك تأمين صحي هولندي أساسي (zorgverzekering).',
        residence: 'يجب أن تكون إقامتك في هولندا قانونية (إقامة سارية أو طلب إقامة قيد الدراسة)، وكذلك شريكك.',
        income_missing: 'لم تُدخل الدخل.',
        assets: 'الأصول في 1 يناير 2026 أعلى من الحد المسموح ({lim}).',
        income: 'الدخل الخاضع للاحتساب (toetsingsinkomen) أعلى من الحد المسموح ({lim}).',
        normpremie: 'القسط المفترض أن تدفعه وفق دخلك أعلى من القسط المعياري، فلا يبقى مبلغ.'
      },
      disc: 'هذا تقدير فقط وليس قراراً رسمياً. المبلغ النهائي تحدده Dienst Toeslagen بعد معرفة دخلك الفعلي. تحقّق عبر ',
      proef: 'الحساب التجريبي الرسمي (proefberekening)'
    },
    nl: {
      fill: 'Vul je verwachte jaarinkomen 2026 in (een getal, 0 mag ook).',
      month: 'Geschatte zorgtoeslag per maand',
      year: 'Bedrag over heel 2026',
      exact: 'Exact maandgemiddelde',
      calc: 'Berekening',
      table: 'Maandbedrag uit de officiële tabel 2027 van Dienst Toeslagen (stappen van € 500).',
      premie: 'Standaardpremie',
      norm: 'Normpremie',
      half: 'Je partner heeft geen Nederlandse zorgverzekering: je krijgt de helft van het berekende bedrag.',
      no: 'Waarschijnlijk geen recht op zorgtoeslag in 2026',
      why: 'Reden:',
      r: {
        age: 'Je moet 18 jaar of ouder zijn; onder de 18 betaal je geen premie en krijg je geen zorgtoeslag.',
        insurance: 'Je moet een Nederlandse zorgverzekering (basisverzekering) hebben.',
        residence: 'Je moet rechtmatig in Nederland verblijven (geldige verblijfsvergunning of aanvraag in behandeling); je toeslagpartner ook.',
        income_missing: 'Je hebt geen inkomen ingevuld.',
        assets: 'Je vermogen op 1 januari 2026 is hoger dan de grens ({lim}).',
        income: 'Je toetsingsinkomen is hoger dan de grens ({lim}).',
        normpremie: 'De normpremie bij jouw inkomen is hoger dan de standaardpremie, dus er blijft niets over.'
      },
      disc: 'Dit is een schatting, geen officieel besluit. Dienst Toeslagen stelt het definitieve bedrag vast op basis van je werkelijke inkomen. Controleer het met de ',
      proef: 'officiële proefberekening'
    },
    en: {
      fill: 'Enter your expected yearly income for 2026 (a number, 0 is fine).',
      month: 'Estimated healthcare allowance per month',
      year: 'Amount for the whole of 2026',
      exact: 'Exact monthly average',
      calc: 'Calculation',
      table: 'Monthly amount from the official 2027 table of Dienst Toeslagen (steps of € 500).',
      premie: 'Standard premium',
      norm: 'Norm premium',
      half: 'Your partner has no Dutch health insurance: you get half of the calculated amount.',
      no: 'You probably have no right to healthcare allowance in 2026',
      why: 'Reason:',
      r: {
        age: 'You must be 18 or older; under 18 you pay no premium and get no healthcare allowance.',
        insurance: 'You must have Dutch health insurance (basic cover).',
        residence: 'You must live lawfully in the Netherlands (valid residence permit or application pending); so must your allowance partner.',
        income_missing: 'You did not enter an income.',
        assets: 'Your assets on 1 January 2026 are above the limit ({lim}).',
        income: 'Your assessment income is above the limit ({lim}).',
        normpremie: 'The norm premium at your income is higher than the standard premium, so nothing is left.'
      },
      disc: 'This is an estimate, not an official decision. Dienst Toeslagen sets the final amount based on your actual income. Check it with the ',
      proef: 'official trial calculation'
    }
  };

  function eur(x, whole) {
    return new Intl.NumberFormat((document.documentElement.lang||'').slice(0,2)==='en'?'en-GB':'nl-NL', { style: 'currency', currency: 'EUR',
      minimumFractionDigits: whole ? 0 : 2, maximumFractionDigits: whole ? 0 : 2 }).format(x);
  }
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
  function ltr(s) { return '<span dir="ltr">' + esc(s) + '</span>'; }

  function render(res, t) {
    var h = '', how = '<details><summary>' + esc(({ar:'كيف طلع الرقم؟',nl:'Hoe komt dit bedrag tot stand?',en:'How is this amount calculated?'})[(document.documentElement.lang||'nl').slice(0,2)]) + '</summary>';
    if (res.year === 2027) t = JSON.parse(JSON.stringify(t).replace(/2026/g, '2027'));
    if (res.reasons.indexOf('income_missing') >= 0) {
      return '<p>' + esc(t.fill) + '</p>';
    }
    if (res.eligible) {
      h += '<p>' + esc(t.month) + '</p><strong dir="ltr">' + esc(eur(res.amountMonth, true)) + '</strong>';
      if (res.year === 2027) h += '<p>' + esc(t.year) + ': ' + ltr(eur(res.amountYear, true)) + '</p>' + how + '<p>' + esc(t.table) + '</p>';
      else h += '<p>' + esc(t.year) + ': ' + ltr(eur(res.amountYear)) + '</p>' + how + '<p>' + esc(t.exact) + ': ' + ltr(eur(res.amountMonthExact)) + '</p>';
      if (res.year !== 2027) h += '<p>' + esc(t.calc) + ': ' + esc(t.premie) + ' ' + ltr(eur(res.standaardpremie)) + ' − ' + esc(t.norm) + ' ' + ltr(eur(res.normpremie)) + '</p>';
      h += '</details>';
      if (res.half) h += '<p>' + esc(t.half) + '</p>';
    } else {
      h += '<p><b>' + esc(t.no) + '</b></p><p>' + esc(t.why) + '</p><ul>';
      res.reasons.forEach(function (r) {
        var lim = r === 'assets' ? res.assetLimit : res.incomeLimit;
        var parts = t.r[r].split('{lim}');
        h += '<li>' + esc(parts[0]) + (parts.length > 1 ? ltr(eur(lim, true)) + esc(parts[1]) : '') + '</li>';
      });
      h += '</ul>';
    }
    h += '<p class="tr-disc">' + esc(t.disc) + '<a href="' + PROEF + '" target="_blank" rel="noopener">' + esc(t.proef) + '</a>.</p>';
    return h;
  }

  function bind() {
    var root = document.getElementById('calc-zorgtoeslag');
    if (!root) return;
    var form = root.querySelector('form');
    var out = root.querySelector('.tool-result');
    if (!form || !out) return;
    var lang = (document.documentElement.lang || 'ar').slice(0, 2); lang = lang === 'nl' || lang === 'en' ? lang : 'ar';
    var t = T[lang];
    var q = function (n) { return form.querySelector('[name="' + n + '"]'); };
    var partnerSel = q('partner');
    var pIns = root.querySelector('.zt-partner-only');
    function syncPartner() { if (pIns) pIns.hidden = partnerSel.value !== 'yes'; }
    if (partnerSel) { partnerSel.addEventListener('change', syncPartner); syncPartner(); }
    function run() {
      var partner = partnerSel && partnerSel.value === 'yes';
      var partnerInsured = !(partner && q('partnerInsured') && !q('partnerInsured').checked);
      var res = calcZorgtoeslag({
        year: yearSel ? yearSel.value : 2026,
        partner: partner,
        partnerInsured: partnerInsured,
        income: q('income').value,
        assets: q('assets').value,
        age18: q('age18').checked,
        insured: q('insured').checked,
        legalStay: q('legalStay').checked
      });
      res.half = partner && !partnerInsured;
      var open = !!out.querySelector('details[open]');
      out.innerHTML = render(res, t);
      if (open && out.querySelector('details')) out.querySelector('details').open = true;
    }
    var yearSel = q('year');
    if (yearSel) yearSel.addEventListener('change', function () {
      root.querySelectorAll('.zt-y').forEach(function (e) { e.textContent = yearSel.value; });
    });
    form.addEventListener('submit', function (e) {
      e.preventDefault(); run();
      if (out.scrollIntoView) out.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
    });
    form.addEventListener('input', run); form.addEventListener('change', run);
    run();
  }

  if (typeof module !== 'undefined' && module.exports) module.exports = { calcZorgtoeslag: calcZorgtoeslag, P: P, P27: P27 };
  if (typeof window !== 'undefined') {
    window.calcZorgtoeslag = calcZorgtoeslag;
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', bind); else bind();
  }
})();
