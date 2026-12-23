/* Car insurance: which cover to ask for, and which of your own quotes is cheapest over a year.
 * Page: tools/pages/make_autoverzekering.py. Test: tests/autoverzekering.test.js.
 * The plate goes to opendata.rdw.nl only; nothing is stored. */
(function (root) {
  'use strict';
  var ORDER = ['wa', 'limited', 'full'];
  // Age limits: Consumentenbond, "WA beperkt casco (WA+)", 2 November 2026: under 6 years full, 6 to 10 limited, 10 and older third-party.
  function advise(age, loan, canLose) {
    if (loan) return { c: 'full', alt: '' }; // not paid off yet: keep full cover (same source)
    var n = age < 6 ? 2 : age < 10 ? 1 : 0;
    return { c: ORDER[n], alt: ORDER[canLose ? n - 1 : n + 1] || '' };
  }
  // q: { name, month, once, risk }. year = what the first year costs; claim = the same year with one claim, null when the own risk is not filled in.
  function rank(quotes) {
    return quotes.filter(function (q) { return q.month > 0; }).map(function (q) {
      var year = Math.round((q.month * 12 + (q.once || 0)) * 100) / 100;
      return { name: q.name, year: year, claim: q.risk == null ? null : year + q.risk };
    }).sort(function (a, b) { return a.year - b.year; });
  }
  function ageOf(d8, now) {
    if (!/^\d{8}$/.test(d8 || '')) return null;
    var y = now.getFullYear() - +d8.slice(0, 4), md = (now.getMonth() + 1) * 100 + now.getDate();
    return Math.max(0, md < +d8.slice(4) ? y - 1 : y);
  }
  function norm(p) { return String(p || '').toUpperCase().replace(/[^A-Z0-9]/g, ''); }
  function money(s) { var v = parseFloat(String(s || '').replace(/[^\d.,]/g, '').replace(/\.(?=\d{3}(\D|$))/g, '').replace(',', '.')); return v > 0 ? v : 0; }
  if (typeof module !== 'undefined') { module.exports = { advise: advise, rank: rank, ageOf: ageOf, norm: norm, money: money }; return; }

  var app = root.document.getElementById('tc-app'); if (!app) return;
  var L = (root.document.documentElement.lang || 'ar').slice(0, 2);
  var W = {
    ar: { load: 'عم نجيب معلومات السيارة…', nf: 'ما لقينا هاللوحة عند RDW. اختار العمر بإيدك.', err: 'RDW ما عم يرد. اختار العمر بإيدك.', age: function (n) { return n === 0 ? 'عمرها أقل من سنة' : 'عمرها ' + (n === 1 ? 'سنة' : n === 2 ? 'سنتين' : n + (n < 11 ? ' سنين' : ' سنة')); }, ins: 'مؤمّنة هلق', noins: '<b>مو مؤمّنة هلق: لا تسوقها قبل ما تأمّنها</b>', q: 'عرض', year: 'بالسنة', claim: 'إذا صار حادث', best: 'الأرخص', save: function (n, v) { return n + ' هو الأرخص، وبيوفّرلك ' + v + ' بالسنة عن أغلى عرض كتبته.'; }, claimBest: function (n) { return 'بس إذا صار حادث ودفعت المبلغ اللي عليك، بيطلع ' + n + ' أرخص.'; }, one: 'اكتب عرض تاني لنقارن.' },
    nl: { load: 'Autogegevens ophalen…', nf: 'Dit kenteken staat niet bij de RDW. Kies zelf de leeftijd.', err: 'De RDW reageert niet. Kies zelf de leeftijd.', age: function (n) { return n === 0 ? 'jonger dan 1 jaar' : n + ' jaar oud'; }, ins: 'nu verzekerd', noins: '<b>nu niet verzekerd: rijd er pas in als dat geregeld is</b>', q: 'Offerte', year: 'per jaar', claim: 'met één schade', best: 'Goedkoopste', save: function (n, v) { return n + ' is het goedkoopst en scheelt ' + v + ' per jaar met je duurste offerte.'; }, claimBest: function (n) { return 'Claim je één keer schade en betaal je het eigen risico, dan is ' + n + ' goedkoper.'; }, one: 'Vul nog een offerte in om te vergelijken.' },
    en: { load: 'Getting the car details…', nf: 'RDW does not know this plate. Choose the age yourself.', err: 'RDW is not responding. Choose the age yourself.', age: function (n) { return n === 0 ? 'less than 1 year old' : n + (n === 1 ? ' year old' : ' years old'); }, ins: 'insured now', noins: '<b>not insured now: do not drive it before you arrange that</b>', q: 'Quote', year: 'per year', claim: 'with one claim', best: 'Cheapest', save: function (n, v) { return n + ' is the cheapest and saves ' + v + ' a year compared with your most expensive quote.'; }, claimBest: function (n) { return 'If you claim once and pay the own risk, ' + n + ' is cheaper.'; }, one: 'Add another quote to compare.' }
  }[L];
  function $(s) { return app.querySelector(s); }
  function all(s) { return Array.prototype.slice.call(root.document.querySelectorAll(s)); }
  function esc(s) { return String(s || '').replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function euro(v) { return '<bdi dir="ltr">€\u00a0' + Math.round(v).toLocaleString(L === 'en' ? 'en-GB' : 'nl-NL') + '</bdi>'; }
  var form = $('form'), car = $('#av-car'), plate = $('#av-plate'), rows = $('#av-rows'), out = $('#av-out'), last = '';
  function val(n) { return form.querySelector('[name=' + n + ']:checked').value; }

  function draw() {
    var a = advise(+val('age'), val('loan') === '1', val('lose') === '1');
    all('[data-c]').forEach(function (e) { e.hidden = e.dataset.c !== a.c; });
    all('[data-alt]').forEach(function (e) { e.hidden = e.dataset.alt !== a.c + '-' + a.alt; });
    $('#av-now').innerHTML = $('.av-cover [data-c=' + a.c + '] h3').innerHTML;
    $('#av-loan').hidden = val('loan') !== '1';
    all('[data-if]').forEach(function (e) { e.hidden = !form.querySelector('[name=' + e.dataset.if + ']').checked; });
    $('.av-mine').hidden = !form.querySelector('.tc-chk input:checked');
  }
  function lookup() {
    var p = norm(plate.value);
    if (p.length !== 6) { last = ''; car.hidden = true; return; }
    if (p === last) return;
    last = p; car.hidden = false; car.textContent = W.load;
    root.fetch('https://opendata.rdw.nl/resource/m9d7-ebf2.json?kenteken=' + p).then(function (r) { if (!r.ok) throw r; return r.json(); }).then(function (d) {
      if (p !== last) return;
      d = d[0]; var n = d && ageOf(d.datum_eerste_toelating, new Date());
      if (!d || n === null) { car.textContent = W.nf; return; }
      form.querySelector('[name=age][value="' + (n < 6 ? 0 : n < 10 ? 6 : 10) + '"]').checked = true;
      car.innerHTML = '<bdi>' + esc(d.merk + ' ' + d.handelsbenaming) + '</bdi> · ' + W.age(n) + ' · ' + (d.wam_verzekerd === 'Ja' ? W.ins : W.noins);
      draw();
    }).catch(function () { if (p === last) { last = ''; car.textContent = W.err; } });
  }
  function compare() {
    var r = rank(Array.prototype.map.call(rows.children, function (f, i) {
      var v = Array.prototype.map.call(f.querySelectorAll('input'), function (e) { return e.value; });
      return { name: v[0].trim() || W.q + ' ' + (i + 1), month: money(v[1]), once: money(v[2]), risk: v[3].trim() ? money(v[3]) : null };
    }));
    out.hidden = !r.length; if (!r.length) return;
    var c = r.filter(function (x) { return x.claim !== null; }).sort(function (a, b) { return a.claim - b.claim; })[0], top = r[r.length - 1];
    var say = r.length < 2 ? W.one : top.year > r[0].year ? W.save(esc(r[0].name), euro(top.year - r[0].year)) : '';
    if (c && r[0].claim !== null && c.claim < r[0].claim) say += ' ' + W.claimBest(esc(c.name));
    out.innerHTML = (say ? '<p><b>' + say + '</b></p>' : '') + '<ol>' + r.map(function (x, i) {
      return '<li' + (i || r.length < 2 ? '' : ' class="on"') + '><b><bdi>' + esc(x.name) + '</bdi>' + (i || r.length < 2 ? '' : ' <em>' + W.best + '</em>') + '</b><span><strong>' + euro(x.year) + '</strong> ' + W.year + '</span>' + (x.claim === null ? '' : '<small>' + W.claim + ': ' + euro(x.claim) + '</small>') + '</li>';
    }).join('') + '</ol>';
  }
  form.addEventListener('change', draw);
  form.addEventListener('submit', function (e) { e.preventDefault(); lookup(); });
  plate.addEventListener('input', lookup);
  rows.addEventListener('input', compare);
  $('#av-add').addEventListener('click', function () {
    var n = rows.children.length + 1, f = rows.lastElementChild.cloneNode(true);
    Array.prototype.forEach.call(f.querySelectorAll('input'), function (e) { e.value = ''; });
    f.querySelector('legend').textContent = W.q + ' ' + n;
    rows.appendChild(f); f.querySelector('input').focus();
    if (n > 5) this.hidden = true;
  });
  all('.av-js').forEach(function (e) { e.hidden = false; });
  draw();
}(typeof window === 'undefined' ? global : window));
