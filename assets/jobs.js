/* Vacancies block on the route-to-work tool. Data: assets/jobs.json (.github/scripts/jobs_sync.py). Stays hidden while there are no recent vacancies. */
(function () {
  'use strict';
  var box = document.getElementById('jobs'); if (!box || !window.fetch) return;
  var L = (document.documentElement.lang || 'ar').slice(0, 2), t = function (a, n, e) { return L === 'nl' ? n : L === 'en' ? e : a; };
  var STEP = 8, shown = STEP, cat = '', q = '', data;
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text) e.textContent = text; return e; }

  fetch('/assets/jobs.json', { cache: 'no-cache' }).then(function (r) { return r.json(); }).then(function (d) {
    if (!d.items.length || Date.now() - Date.parse(d.updated) > 72 * 36e5) return;   // the sync stopped: show nothing rather than old vacancies
    data = d; build(); draw(); box.hidden = false;
    var nav = document.querySelector('.tk-nav a[href="#jobs"]'); if (nav) nav.hidden = false;
  }).catch(function () {});

  var list, count, more;
  function build() {
    var app = box.querySelector('.jb'), find = el('input');
    find.type = 'search'; find.placeholder = t('مهنة أو مدينة: مثلاً Utrecht', 'Beroep of plaats, bijvoorbeeld Utrecht', 'Job or place, for example Utrecht');
    find.setAttribute('aria-label', find.placeholder);
    find.addEventListener('input', function () { q = find.value.trim().toLowerCase(); shown = STEP; draw(); });
    var chips = el('div', 'jb-chips');
    [{ id: '', ar: 'الكل', nl: 'Alles', en: 'All' }].concat(data.categories).forEach(function (c) {
      var b = el('button', '', c[L] || c.ar); b.type = 'button'; b.setAttribute('aria-pressed', String(c.id === cat));
      b.addEventListener('click', function () {
        cat = c.id; shown = STEP; chips.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); }); draw();
      });
      chips.appendChild(b);
    });
    count = el('p', 'jb-count'); count.setAttribute('role', 'status'); list = el('ul', 'jb-list');
    more = el('button', 'jb-more', t('ورجيني أكتر', 'Meer vacatures', 'More vacancies')); more.type = 'button';
    more.addEventListener('click', function () { var n = shown; shown += STEP; draw(); var a = list.querySelectorAll('a')[n]; if (a) a.focus(); });
    app.replaceChildren(find, chips, count, list, more, sources());
  }
  function sources() {
    var p = el('p', 'jb-src', t('المصدر: ', 'Bron: ', 'Source: '));
    Object.keys(data.sources).forEach(function (k, i) {
      if (i) p.appendChild(document.createTextNode('، '.replace('،', L === 'ar' ? '،' : ',')));
      var a = el('a', '', data.sources[k].name); a.href = k === 'own' ? (L === 'ar' ? '' : '/' + L) + '/vacature-plaatsen.html' : data.sources[k].site; a.target = '_blank'; a.rel = 'noopener'; p.appendChild(a);
    });
    p.appendChild(document.createTextNode(' · ' + t('آخر تحديث ', 'Bijgewerkt op ', 'Updated ') + new Date(data.updated).toLocaleDateString(L === 'ar' ? 'ar-u-nu-latn' : L === 'nl' ? 'nl-NL' : 'en-GB', { day: 'numeric', month: 'long' })));
    return p;
  }
  function draw() {
    var hits = data.items.filter(function (j) { return (!cat || j.cat === cat) && (!q || (j.title + ' ' + (j.place || '') + ' ' + (j.employer || '')).toLowerCase().indexOf(q) >= 0); });
    count.textContent = hits.length ? t('عدد الشواغر: ', 'Aantal vacatures: ', 'Vacancies: ') + hits.length : t('ما لقينا شاغر بهالبحث. جرّب كلمة هولندية تانية أو اختار «الكل».', 'Geen vacature gevonden. Probeer een ander woord of kies “Alles”.', 'No vacancy found. Try another Dutch word or choose “All”.');
    list.replaceChildren.apply(list, hits.slice(0, shown).map(function (j) {
      var li = el('li'), a = el('a'); if (j.src === 'own') a.href = (L === 'ar' ? '' : '/' + L) + new URL(j.url).pathname; else { a.href = j.url; a.target = '_blank'; a.rel = 'noopener nofollow'; }
      var s = el('strong', '', j.title); s.lang = 'nl'; s.dir = 'auto'; a.appendChild(s);
      var line = [j.employer, j.place].filter(Boolean).join(' · '); if (line) { var x = el('span', '', line); x.dir = 'auto'; a.appendChild(x); }
      li.appendChild(a); return li;
    }));
    more.hidden = hits.length <= shown;
  }
})();
