/* Work programmes for newcomers: shows which programmes fit, and what is missing for the others.
   The cards and their conditions are in the page (tools/pages/make_programmas.py). Nothing is stored or sent. */
(function (root) {
  'use strict';
  // p = conditions of a programme, s = visitor. Returns what is missing: [] means it fits.
  function missing(p, s) {
    var m = [];
    if (p.st.indexOf(s.st) < 0) m.push('st');
    if (p.or) { if (s.nl < p.nl && !s.en) m.push('or'); } // Dutch or English is enough
    else {
      if (s.nl < p.nl) m.push('nl' + p.nl);
      if (p.en && !s.en) m.push('en');
    }
    if (p.uni && !s.uni) m.push('uni');
    return m;
  }
  function closed(until, now) { return !!until && now > new Date(until + 'T23:59:59'); }
  if (typeof module !== 'undefined') { module.exports = { missing: missing, closed: closed }; return; }

  var app = root.document.getElementById('tc-app'); if (!app) return;
  var L = (root.document.documentElement.lang || 'ar').slice(0, 2);
  var W = {
    ar: { st: 'مو لوضعك الحالي', or: 'هولندي أو إنكليزي A2', nl1: 'هولندي A2', nl2: 'هولندي B1', nl3: 'هولندي B2', en: 'إنكليزي B2', uni: 'شهادة جامعية', miss: 'ناقصك: ', n: function (n) { return n === 0 ? 'ما في برنامج بيناسبك هلق' : n === 1 ? 'برنامج واحد بيناسبك هلق' : n === 2 ? 'برنامجين بيناسبوك هلق' : n + ' برامج بتناسبك هلق'; } },
    nl: { st: 'niet voor jouw situatie', or: 'Nederlands of Engels A2', nl1: 'Nederlands A2', nl2: 'Nederlands B1', nl3: 'Nederlands B2', en: 'Engels B2', uni: 'een hbo- of universitair diploma', miss: 'Je mist nog: ', n: function (n) { return n === 0 ? 'Nu past er geen programma' : n === 1 ? '1 programma past nu bij jou' : n + ' programma’s passen nu bij jou'; } },
    en: { st: 'not for your situation', or: 'Dutch or English A2', nl1: 'Dutch A2', nl2: 'Dutch B1', nl3: 'Dutch B2', en: 'English B2', uni: 'a university degree', miss: 'You still need: ', n: function (n) { return n === 0 ? 'No programme fits you yet' : n === 1 ? '1 programme fits you now' : n + ' programmes fit you now'; } }
  }[L] || {};
  var form = app.querySelector('form'), list = app.querySelector('.pg-list'), count = app.querySelector('#pg-count');
  var rest = app.querySelector('.pg-rest'), restList = rest.querySelector('ul');
  var cards = Array.prototype.slice.call(list.children);
  function val(n) { return form.querySelector('[name=' + n + ']:checked').value; }
  function draw() {
    var s = { st: val('st'), nl: +val('nl'), en: val('en') === '1', uni: val('uni') === '1' }, fit = 0, other = 0, now = new Date();
    cards.forEach(function (c) {
      var d = c.dataset, m = missing({ st: d.st, nl: +d.nl, en: d.en === '1', uni: d.uni === '1', or: d.or === '1' }, s), out = closed(d.until, now);
      var note = c.querySelector('.pg-miss');
      c.hidden = out;
      note.hidden = !m.length;
      note.textContent = m.length ? W.miss + m.map(function (k) { return W[k]; }).join(L === 'ar' ? '، ' : ', ') : '';
      if (m[0] === 'st') note.textContent = W.st;
      (m.length ? restList : list).appendChild(c);
      if (!out) { if (m.length) other++; else fit++; }
    });
    rest.hidden = !other;
    count.textContent = W.n(fit);
  }
  form.addEventListener('change', draw);
  form.addEventListener('submit', function (e) { e.preventDefault(); });
  form.hidden = false; count.parentNode.hidden = false; draw();
})(typeof window === 'undefined' ? global : window);
