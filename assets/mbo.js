/* MBO professions (mbo-beroepen.html) and placement finder (calculators/stage-vinden.html). Pages: tools/pages/make_mbo.py. Nothing is stored or sent. */
(function (root) {
  'use strict';
  // One spelling for search: no accents or vowel signs, and one form of alef, ya and ta marbuta.
  function norm(s) {
    return String(s).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f\u064b-\u0655\u0640]/g, '').replace(/ٱ/g, 'ا').replace(/ى/g, 'ي').replace(/ة/g, 'ه').replace(/\s+/g, ' ').trim();
  }
  function match(text, q) { return norm(q).split(' ').every(function (w) { return text.indexOf(w) >= 0 || (w.length > 4 && w.slice(0, 2) === 'ال' && text.indexOf(w.slice(2)) >= 0); }); }
  // Stagemarkt needs both the level and the crebo; with one of them it ignores the filter.
  function link(kind, job, place, km) {
    return 'https://stagemarkt.nl/' + kind + '?opleidingsniveau=' + job.l + '&crebocode=' + job.c + near(place, km);
  }
  function near(place, km) { place = String(place || '').trim(); return place ? '&plaatsPostcode=' + encodeURIComponent(place) + '&straal=' + km : ''; }
  if (typeof module !== 'undefined') { module.exports = { norm: norm, match: match, link: link, near: near }; return; }

  var doc = root.document, L = (doc.documentElement.lang || 'ar').slice(0, 2), I = { ar: 0, nl: 1, en: 2 }[L] || 0;
  function t() { return arguments[I]; }
  function esc(s) { var d = doc.createElement('i'); d.textContent = s; return d.innerHTML; }
  function all(q, el) { return Array.prototype.slice.call((el || doc).querySelectorAll(q)); }
  function num(n) { return n.toLocaleString(L === 'nl' ? 'nl-NL' : 'en-US'); }
  function stageWords(n) { return ['', t('قليلة', 'weinig', 'few'), t('مو كتير', 'niet zoveel', 'not many'), t('كافية', 'genoeg', 'enough'), t('أكتر من كافية', 'meer dan genoeg', 'more than enough'), t('كتيرة', 'veel', 'plenty')][n]; }

  /* ---- professions ---- */
  var box = doc.getElementById('mb-jobs');
  if (box) {
    var form = box.querySelector('form'), count = doc.getElementById('mb-n'), flat = doc.getElementById('mb-flat'), secs = all('.mb-sec[id^=s-]', box), sector = '';
    var items = all('.mb-sec li', box).map(function (li) {
      var v = li.dataset.v.split('|');
      return { li: li, home: li.parentNode, sec: li.closest('section').id.slice(2), text: norm(li.querySelector('summary').textContent + ' ' + li.querySelector('p').textContent), id: li.id.slice(1), l: +v[0], way: v[1], d: v[2], w: +v[3], jo: +v[4], jb: +v[5], ks: +v[6], kl: +v[7], n: +v[8], ci: +v[9], a18: v[10] === '1', course: v[11] === '1' };
    });
    var fill = function (x) {
      if (x.done) return; x.done = true;
      var way = x.way.split(',').filter(Boolean), both = way.length > 1, rows = [];
      function add(k, v) { if (v) rows.push('<dt>' + k + '</dt><dd>' + v + '</dd>'); }
      function two(a, b, f) { return [a && f(a) + (both && a !== b ? ' (BOL)' : ''), b && b !== a && f(b) + (both ? ' (BBL)' : '')].filter(Boolean).join(t('، ', ', ', ', ')); }
      add(t('المدة', 'Duur', 'Length'), x.d === '1' ? t('سنة', '1 jaar', '1 year') : esc(x.d) + t(' سنين', ' jaar', ' years'));
      add(t('الطريقة', 'Leerweg', 'Route'), x.course ? t('هلق بس عن طريق كورس', 'nu alleen als cursus', 'now only as a course') : way.join(t(' أو ', ' of ', ' or ')).toUpperCase());
      add(t('راتب البداية', 'Startloon', 'Starting pay'), x.w && t('حوالي ' + x.w + ' يورو بالساعة (bruto)', 'ongeveer € ' + x.w + ' bruto per uur', 'about €' + x.w + ' gross per hour'));
      add(t('فرصة الشغل', 'Baankans', 'Job chance'), two(x.jo, x.jb, function (n) { return n + t(' من 10', ' van 10', ' out of 10'); }));
      add(t('أماكن الستاج (BOL)', 'Stageplaatsen (bol)', 'Placements (BOL)'), stageWords(x.ks));
      add(t('شغل مع دراسة (BBL)', 'Leerbanen (bbl)', 'Learning jobs (BBL)'), x.kl && stageWords(x.kl) + (x.a18 ? t('، من عمر 18', ', vanaf 18 jaar', ', from age 18') : ''));
      add(t('شركات معترف فيها', 'Erkende leerbedrijven', 'Recognised companies'), x.n && num(x.n) + t(' بكل هولندا', ' in heel Nederland', ' nationwide'));
      add(t('وين بتندرس', 'Te volgen in', 'Taught in'), x.ci && (x.ci === 1 ? t('مدينة وحدة', '1 plaats', '1 town') : x.ci + t(x.ci < 11 ? ' مدن' : ' مدينة', ' plaatsen', ' towns')));
      x.li.querySelector('p').insertAdjacentHTML('afterend', '<dl>' + rows.join('') + '</dl>' + (x.n ? '<a class="mb-go" href="' + box.dataset.find + '?b=' + x.id + '">' + t('لاقي ستاج بهالمهنة', 'Vind een stage', 'Find a placement') + '</a>' : ''));
    };
    items.forEach(function (x) { x.li.firstChild.addEventListener('toggle', function () { fill(x); }); });
    var val = function (n) { return form.querySelector('[name=' + n + ']:checked').value; };
    var draw = function () {
      var q = doc.getElementById('mb-q').value, lv = val('lv'), way = val('way'), sort = val('sort'), n = 0;
      items.forEach(function (x) { x.on = (!sector || x.sec === sector) && (!lv || x.l === +lv) && (!way || x.way.indexOf(way) >= 0) && match(x.text, q); x.li.hidden = !x.on; if (x.on) n++; });
      var key = function (x) { return sort === 'w' ? x.w : way === 'bol' ? x.ks : way === 'bbl' ? x.kl : Math.max(x.ks, x.kl); };
      (sort ? items.slice().sort(function (a, b) { return key(b) - key(a); }) : items).forEach(function (x) { (sort ? flat.firstChild : x.home).appendChild(x.li); });
      flat.hidden = !sort;
      secs.forEach(function (s) { s.hidden = !!sort || !items.some(function (x) { return x.on && x.sec === s.id.slice(2); }); });
      count.textContent = n ? t(n === 1 ? 'مهنة وحدة' : n === 2 ? 'مهنتين' : n < 11 ? n + ' مهن' : n + ' مهنة', n === 1 ? '1 opleiding' : n + ' opleidingen', n === 1 ? '1 programme' : n + ' programmes') : t('ما لقينا شي. جرّب كلمة أقصر أو شيل الفلتر.', 'Niets gevonden. Probeer een korter woord of haal een filter weg.', 'Nothing found. Try a shorter word or remove a filter.');
    };
    form.addEventListener('input', draw);
    form.addEventListener('submit', function (e) { e.preventDefault(); });
    form.addEventListener('click', function (e) {
      var b = e.target.closest('[data-s]'); if (!b) return;
      sector = sector === b.dataset.s ? '' : b.dataset.s;
      all('[data-s]', form).forEach(function (x) { x.setAttribute('aria-pressed', x.dataset.s === sector); }); draw();
    });
    form.hidden = false; draw();
    var open = root.location.hash && doc.getElementById(root.location.hash.slice(1)), dt = open && open.querySelector('details');
    if (dt) { dt.open = true; open.scrollIntoView(); }
  }

  /* ---- placement finder ---- */
  var app = doc.querySelector('.mb-find');
  if (app) {
    var job = doc.getElementById('mb-job'), hits = doc.getElementById('mb-hits'), place = doc.getElementById('mb-place'), res = doc.getElementById('wr-next'), list = [], cur;
    var pick = function (n) { return app.querySelector('[name=' + n + ']:checked').value; };
    var orgs = all('.mb-kinds a').map(function (a) { return { a: a, href: a.href }; });
    var show = function () {
      var bbl = pick('way') === 'bbl', n = bbl ? cur.kl : cur.ks, km = pick('km'), who = '';
      if (cur.way && cur.way.indexOf(pick('way')) < 0) who = bbl ? t('هالمهنة ما بتندرس BBL. جرّب BOL.', 'Deze opleiding is er niet als bbl. Kies bol.', 'This programme has no BBL route. Choose BOL.') : t('هالمهنة ما بتندرس BOL. جرّب BBL.', 'Deze opleiding is er niet als bol. Kies bbl.', 'This programme has no BOL route. Choose BBL.');
      else if (n) who = (bbl ? t('أماكن الشغل مع الدراسة بهولندا: ', 'Leerbanen in Nederland: ', 'Learning jobs in the Netherlands: ') : t('أماكن الستاج بهولندا: ', 'Stageplaatsen in Nederland: ', 'Placements in the Netherlands: ')) + stageWords(n) + '. '
        + (n < 3 ? t('ابدأ بكير وراسل 10 شركات أو أكتر.', 'Begin vroeg en schrijf 10 bedrijven of meer aan.', 'Start early and write to 10 companies or more.') : t('راسل 5 شركات سوا، مو وحدة وحدة.', 'Schrijf 5 bedrijven tegelijk aan.', 'Write to 5 companies at once.'));
      if (cur.n) who += ' ' + t('شركات معترف فيها بكل البلد: ', 'Erkende leerbedrijven in het hele land: ', 'Recognised companies nationwide: ') + num(cur.n) + '.';
      res.querySelector('h3').innerHTML = esc(cur.name) + (L === 'nl' ? '' : ' <bdi lang="nl">' + esc(cur.nl) + '</bdi>');
      res.querySelector('.wr-who').textContent = who;
      res.querySelector('.tc-go').href = link('leerbedrijven', cur, place.value, km); res.querySelector('.wr-src').href = link('stages', cur, place.value, km);
      orgs.forEach(function (o) { o.a.href = o.href + near(place.value, km); });
      doc.getElementById('mb-msg').textContent = (bbl
        ? 'Onderwerp: Leerbaan ' + cur.nl + '\n\nGeachte heer/mevrouw,\n\nIk ben [naam] en wil vanaf [startdatum] de bbl-opleiding ' + cur.nl + ' (mbo niveau ' + cur.l + ') volgen bij [school] in [plaats]. Ik zoek een leerbaan: [aantal] dagen per week werken bij u en 1 dag naar school.\n\n'
        : 'Onderwerp: Stage ' + cur.nl + '\n\nGeachte heer/mevrouw,\n\nIk ben [naam] en volg de opleiding ' + cur.nl + ' (mbo niveau ' + cur.l + ') bij [school] in [plaats]. Ik zoek een stage van [startdatum] tot [einddatum], [aantal] dagen per week.\n\n')
        + 'Ik kies voor uw organisatie, omdat [één reden]. Ik spreek [talen] en mijn Nederlands is niveau [A2/B1/B2]. [Eén zin over ervaring, ook uit een ander land.]\n\nOp Stagemarkt zag ik dat u een erkend leerbedrijf bent. Mag ik langskomen om kennis te maken?\n\nMet vriendelijke groet,\n[naam]\n[telefoonnummer]';
      var host = doc.getElementById('companies');
      all('div[data-s]', host).filter(function (d) { return d.dataset.s.split(' ').indexOf(cur.s) >= 0; }).reverse().forEach(function (d) { host.insertBefore(d, host.querySelector('div[data-s]')); });
    };
    var choose = function (x) { cur = x; job.value = x.name; hits.hidden = true; job.setAttribute('aria-expanded', 'false'); show(); };
    var suggest = function () {
      var q = job.value.trim(), f = q ? list.filter(function (x) { return match(x.text, q); }) : list;
      f = f.slice().sort(function (a, b) { return (norm(b.name).indexOf(norm(q)) === 0) - (norm(a.name).indexOf(norm(q)) === 0) || b.n - a.n; }).slice(0, 8);
      hits.innerHTML = f.length ? f.map(function (x) { return '<li><button type="button" data-c="' + x.c + '"><b>' + esc(x.name) + '</b>' + (L === 'nl' ? '' : ' <bdi lang="nl">' + esc(x.nl) + '</bdi>') + '<small>' + t('مستوى ', 'Niveau ', 'Level ') + x.l + '</small></button></li>'; }).join('')
        : '<li>' + t('ما لقينا هالمهنة. ', 'Niet gevonden. ', 'Not found. ') + '<a href="' + app.dataset.jobs + '">' + t('شوف كل المهن', 'Bekijk alle beroepen', 'See all professions') + '</a></li>';
      hits.hidden = false; job.setAttribute('aria-expanded', 'true');
    };
    root.fetch('/assets/mbo-jobs.json?v=1').then(function (r) { return r.json(); }).then(function (d) {
      list = d.map(function (r) { return { c: r[0], nl: r[1], name: r[{ ar: 2, nl: 1, en: 3 }[L]], l: r[4], s: r[5], ks: r[6], kl: r[7], n: r[8], way: r[9], text: norm(r[1] + ' ' + r[2] + ' ' + r[3]) }; });
      var b = new root.URLSearchParams(root.location.search).get('b');
      choose(list.filter(function (x) { return x.c === b; })[0] || list.filter(function (x) { return x.nl === 'Verzorgende IG'; })[0]);
      job.addEventListener('focus', function () { job.select(); }); job.addEventListener('input', suggest);
      job.addEventListener('keydown', function (e) { var b1 = hits.querySelector('button'); if (e.key === 'Escape') hits.hidden = true; else if ((e.key === 'Enter' || e.key === 'ArrowDown') && !hits.hidden && b1) { e.preventDefault(); if (e.key === 'Enter') b1.click(); else b1.focus(); } });
      hits.addEventListener('click', function (e) { var x = e.target.closest('[data-c]'); if (x) choose(list.filter(function (y) { return y.c === x.dataset.c; })[0]); });
      doc.addEventListener('click', function (e) { if (!e.target.closest('#mb-hits,#mb-job') && !hits.hidden) { hits.hidden = true; job.value = cur.name; } });
      app.querySelector('form').addEventListener('input', function (e) { if (e.target !== job) show(); });
    });
    app.querySelector('form').addEventListener('submit', function (e) { e.preventDefault(); });
    doc.addEventListener('click', function (e) {
      var c = e.target.closest('.wr-copy'); if (!c) return;
      var pre = c.parentNode.querySelector('pre'), old = c.textContent, say = function (s) { c.textContent = s; root.setTimeout(function () { c.textContent = old; }, 2500); };
      root.navigator.clipboard.writeText(pre.textContent).then(function () { say(t('انتسخت', 'Gekopieerd', 'Copied')); }, function () { root.getSelection().selectAllChildren(pre); say(t('حدّدناها، انسخها هلق', 'Geselecteerd, kopieer nu', 'Selected, copy it now')); });
    });
  }
})(typeof window === 'undefined' ? global : window);
