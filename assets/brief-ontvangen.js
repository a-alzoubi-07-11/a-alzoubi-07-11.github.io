/* «I got a letter»: recognises the letter, works out the last day, fills the Dutch reply. Everything stays in the browser. */
const BO = (() => {
  const day = 864e5, add = (d, n) => new Date(d.getFullYear(), d.getMonth(), d.getDate() + n);
  const same = (a, b) => a.getTime() === b.getTime();
  const easter = y => { const a = y % 19, b = Math.floor(y / 100), c = y % 100, d = Math.floor(b / 4), e = b % 4, f = Math.floor((b + 8) / 25), g = Math.floor((b - f + 1) / 3), h = (19 * a + b - d - g + 15) % 30, i = Math.floor(c / 4), k = c % 4, l = (32 + 2 * e + 2 * i - h - k) % 7, m = Math.floor((a + 11 * h + 22 * l) / 451), x = h + l - 7 * m + 114; return new Date(y, Math.floor(x / 31) - 1, x % 31 + 1); };
  const weekend = d => d.getDay() % 6 === 0;
  const closed = d => {
    const y = d.getFullYear(), e = easter(y), king = new Date(y, 3, new Date(y, 3, 27).getDay() ? 27 : 26);
    return weekend(d) || [new Date(y, 0, 1), add(e, 1), add(e, 39), add(e, 50), king, new Date(y, 4, 5), new Date(y, 11, 25), new Date(y, 11, 26)].some(x => same(x, d));
  };
  const parse = s => { const m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(s || ''); return m ? new Date(+m[1], m[2] - 1, +m[3]) : null; };
  const iso = d => [d.getFullYear(), String(d.getMonth() + 1).padStart(2, '0'), String(d.getDate()).padStart(2, '0')].join('-');
  // unit: d days, w weeks, m months, x working days (public holidays count as working days here, so the date is never too late)
  const last = (from, n, unit, shift) => {
    let d = from;
    if (unit === 'x') { while (n) { d = add(d, 1); if (!weekend(d)) n--; } return d; }
    if (unit === 'm') { d = new Date(from.getFullYear(), from.getMonth() + n, 1); d.setDate(Math.min(from.getDate(), new Date(d.getFullYear(), d.getMonth() + 1, 0).getDate())); }
    else d = add(from, unit === 'w' ? n * 7 : n);
    if (shift === 1) while (closed(d)) d = add(d, 1);
    if (shift === 2 && d.getDay() === 0) d = add(d, 1);
    return d;
  };
  const left = (d, today) => Math.round((d - today) / day);

  const SENDERS = { gem: /gemeente|municipality|بلدي[ةه]/, bel: /belastingdienst|inkomstenbelasting|tax office|ضرائب|ضريب/, toe: /toeslagen|dienst toeslagen|huurtoeslag|zorgtoeslag|kinderopvangtoeslag|kindgebonden|بدل/, cjib: /cjib|centraal justitieel|مخالف/,
    ind: /\bind\b|immigratie|verblijfsvergunning|v-nummer|إقام[ةه]/, uwv: /\buwv\b|ww-uitkering|ziektewet|\bwia\b/, svb: /\bsvb\b|sociale verzekeringsbank|kinderbijslag|\baow\b|\baio\b/, duo: /\bduo\b|inburger|اندماج/,
    zorg: /zorgverzeker|zorgpremie|\bcak\b|health insurance|تأمين/, inc: /incasso|deurwaarder|debt collect|bailiff|محضر/, huur: /verhuurder|huurverhoging|huurprijs|landlord|[إا]يجار/, ene: /energieleverancier|stroom|\bgas\b|elektriciteit|energierekening|كهربا/ };
  const WORDS = [
    ['gem-aanslag', /woz|gemeentelijke belasting|gemeentebelasting|afvalstoffenheffing|rioolheffing|onroerendezaakbelasting|\bozb\b/, 6], ['gem-stukken', /bijstand[^.]*(gesprek|gegevens|documenten)|uitnodiging|lever[^.]{0,40}(in|aan)\b|hersteltermijn/, 3],
    ['gem-besluit', /participatiewet|bijstand|afwijzing|afgewezen|terugvordering|رفض/, 3],
    ['bel-aangifte', /aangifte|tax return|إقرار/, 4], ['bel-aangifte-aanmaning', /aanmaning[^.]*aangifte|aangifte[^.]*aanmaning/, 8], ['bel-aanslag', /(voorlopige |definitieve )?aanslag|assessment/, 3],
    ['bel-herinnering', /betalingsherinnering|herinnering|reminder|تذكير/, 3], ['bel-aanmaning', /aanmaning|إنذار/, 4], ['bel-dwangbevel', /dwangbevel/, 9],
    ['toe-voorschot', /voorschot(beschikking)?/, 5], ['toe-terug', /definitieve berekening|terugbetalen|terug te betalen/, 5], ['toe-aanmaning', /aanmaning|إنذار/, 4],
    ['cjib-boete', /verkeersboete|verkeersvoorschrift|snelheid|wahv|wet mulder|initiële beschikking|traffic fine|مخالف|رادار/, 5], ['cjib-herinnering', /betalingsherinnering|herinnering|reminder|تذكير/, 4], ['cjib-aanmaning', /aanmaning|verhoogd|verhoging|إنذار/, 4], ['cjib-straf', /strafbeschikking|openbaar ministerie|parketnummer|verzet/, 9],
    ['ind-stukken', /ontbreken|ontbrekende|aanvullende|niet compleet|onvolledig|herstel verzuim|gegevens nodig|أوراق/, 5], ['ind-afwijzing', /afwijzing|afgewezen|wijs[^.]{0,60}af\b|voornemen|ingetrokken|refus|رفض/, 5], ['ind-goed', /ingewilligd|inwillig|verleend|goedgekeurd|approved|موافق[ةه]/, 5],
    ['uwv-besluit', /ww-uitkering|ziektewet|\bwia\b|beslissing|besluit|afgewezen|رفض/, 3], ['uwv-terug', /terugbetalen|terug te betalen|terugvorder|te veel/, 5], ['svb-besluit', /kinderbijslag|\baow\b|\baio\b|beslissing|besluit/, 3],
    ['duo-start', /kennisgeving|inburgeringsplichtig|start(datum)?/, 4], ['duo-boete', /boete|afgewezen|ontheffing|verlenging|غرام[ةه]/, 5],
    ['zorg-achterstand', /achterstand|premie[^.]*(betaal|open)|betalingsregeling/, 4], ['zorg-cakpremie', /bestuursrechtelijke premie|wanbetaler/, 9], ['zorg-onverzekerd', /niet verzekerd|onverzekerd|geen zorgverzekering|not insured/, 8],
    ['inc-brief', /incasso|vordering|debt collect/, 4], ['inc-dagvaarding', /dagvaarding|kantonrechter|summons|محكم[ةه]/, 9], ['inc-beslag', /beslag|beslagvrije voet|seizure|حجز/, 7],
    ['huur-verhoging', /huurverhoging|nieuwe huur|huurprijs|rent increase|[إا]يجار/, 7], ['ene-achterstand', /afsluit|energierekening|energieleverancier|كهربا/, 5],
    ['and-besluit', /besluit|beschikking/, 1], ['and-nep', /klik (hier|op)|https?:|bit\.ly|tikkie|sms|whatsapp|phishing|\bnep\b|fake|مزي[فّ]/, 6],
  ];
  // Returns {sender, ids}: ids = letters that fit equally well, best first
  const find = text => {
    const t = ' ' + text.toLowerCase().replace(/\s+/g, ' ') + ' ', from = Object.keys(SENDERS).filter(k => SENDERS[k].test(t));
    const hits = WORDS.map(([id, re, w]) => [id, re.test(t) ? w + (from.includes(id.split('-')[0]) ? 4 : 0) : 0]).filter(x => x[1]);
    const known = from.length ? hits.filter(([id]) => from.includes(id.split('-')[0]) || id === 'and-nep') : hits, top = Math.max(0, ...known.map(x => x[1]));
    const ids = known.filter(x => x[1] === top).map(x => x[0]);
    return { sender: ids.length ? ids[0].split('-')[0] : from[0] || '', ids };
  };
  const MON = ['jan', 'feb', 'maa', 'apr', 'mei', 'jun', 'jul', 'aug', 'sep', 'okt', 'nov', 'dec'];
  // The date printed on the letter: the one after «datum» or «dagtekening», else the first one that is not in the future
  const date = (text, today) => {
    const re = /(\d{1,2})[-/. ]\s?(\d{1,2}|jan\w*|feb\w*|maart|mrt|apr\w*|mei|jun\w*|jul\w*|aug\w*|sep\w*|okt\w*|nov\w*|dec\w*)\.?[-/. ]\s?(20\d\d)/gi, all = [];
    for (const m of text.matchAll(re)) {
      const mo = /\d/.test(m[2]) ? +m[2] - 1 : MON.indexOf(m[2].toLowerCase().replace('mrt', 'maart').slice(0, 3)), d = new Date(+m[3], mo, +m[1]);
      if (mo >= 0 && mo < 12 && d.getDate() === +m[1] && d <= today && left(today, d) < 730) all.push([/(datum|dagtekening)[^\d]{0,30}$/i.test(text.slice(0, m.index)) ? 0 : 1, d]);
    }
    return all.length ? all.sort((a, b) => a[0] - b[0])[0][1] : null;
  };
  const nl = d => d.toLocaleDateString('nl-NL', { day: 'numeric', month: 'long', year: 'numeric' });
  const fill = (t, { from, name = '', ref = '', today }) => t.split('[datum brief]').join(from ? nl(from) : '[datum brief]').split('[datum vandaag]').join(nl(today))
    .split('[naam]').join(name.trim() || '[naam]').split('[kenmerk]').join(ref.trim() || '[kenmerk]');
  const ics = (title, d) => ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//gidsnederland.nl//brief//NL', 'BEGIN:VEVENT', `UID:${iso(d)}-brief@gidsnederland.nl`, `DTSTAMP:${iso(d).replace(/-/g, '')}T000000Z`,
    `DTSTART;VALUE=DATE:${iso(d).replace(/-/g, '')}`, `SUMMARY:${title.replace(/([,;\\])/g, '\\$1')}`, 'BEGIN:VALARM', 'ACTION:DISPLAY', 'DESCRIPTION:gidsnederland.nl', 'TRIGGER:-P3D', 'END:VALARM', 'END:VEVENT', 'END:VCALENDAR', ''].join('\r\n');
  return { last, left, find, date, fill, parse, iso, ics, WORDS };
})();
if (typeof module !== 'undefined') module.exports = BO;
else (() => {
  const app = document.getElementById('tc-app'), T = JSON.parse(document.getElementById('bo-data').textContent), $ = s => app.querySelector(s);
  const lang = document.documentElement.lang.slice(0, 2), fmt = d => d.toLocaleDateString({ nl: 'nl-NL', en: 'en-GB' }[lang] || 'ar-SY-u-nu-latn', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' });
  const now = new Date(), today = new Date(now.getFullYear(), now.getMonth(), now.getDate()), letter = id => document.getElementById(id), of = s => [...document.querySelectorAll(`.bo-l[id^="${s}-"]`)];
  const el = (tag, cls, txt) => { const e = document.createElement(tag); if (cls) e.className = cls; if (txt !== undefined) e.textContent = txt; return e; };
  let cur = '', rep = 0;
  $('.bo-date').value = BO.iso(today);
  const deadlines = () => {
    $('.bo-when small').hidden = $('.bo-date').value !== BO.iso(today);
    const box = $('.bo-dl'), from = BO.parse($('.bo-date').value), list = JSON.parse(letter(cur).dataset.dl); box.replaceChildren();
    list.forEach(([kind, n, unit, shift]) => {
      const p = el('div', 'bo-d'); p.append(el('small', '', T.kind[kind]));
      if (!n) { p.append(el('b', '', T.inletter), el('span', '', T.inletter_s)); box.append(p); return; }
      if (!from) { p.append(el('b', '', T.nodate)); box.append(p); return; }
      const d = BO.last(from, n, unit, shift), k = BO.left(d, today);
      p.classList.toggle('late', k < 0); p.classList.toggle('soon', k >= 0 && k < 8);
      p.append(el('b', '', fmt(d)), el('span', '', k < 0 ? T.late : k === 0 ? T.today : k === 1 ? T.one : T.left.replace('#', k)), el('small', 'bo-why', T.basis[n + unit]));
      if (k > 0) { const b = el('button', 'bo-ics', T.ics); b.type = 'button'; b.onclick = () => { const a = el('a'); a.href = URL.createObjectURL(new Blob([BO.ics(T.kind[kind] + ': ' + letter(cur).querySelector('h3').textContent, d)], { type: 'text/calendar' })); a.download = 'brief.ics'; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 5e3); }; p.append(b); }
      box.append(p);
    });
  };
  const reply = () => {
    const ks = JSON.parse(letter(cur).dataset.rep), box = $('.bo-reply'); box.hidden = !ks.length; if (!ks.length) return;
    const tabs = $('.bo-tabs'); tabs.replaceChildren(...ks.map(([k], i) => { const b = el('button', '', T.rt[k]); b.type = 'button'; b.setAttribute('aria-pressed', i === rep); b.onclick = () => { rep = i; reply(); tabs.children[i].focus(); }; return b; }));
    $('#bo-msg').textContent = BO.fill(T.replies[ks[rep][1]], { from: BO.parse($('.bo-date').value), name: $('#bo-name').value, ref: $('#bo-ref').value, today });
  };
  const show = id => {
    cur = id; rep = 0; const L = letter(id), body = L.querySelector('.bo-b').cloneNode(true);
    $('.bo-h').textContent = L.querySelector('h3').textContent; $('.bo-nl').textContent = L.querySelector('.bo-t').textContent;
    $('.bo-body').replaceChildren(...body.childNodes);
    $('.bo-when').hidden = L.dataset.dl === '[]' && L.dataset.rep === '[]';
    $('.bo-when label').textContent = id === 'cjib-straf' ? T.d_known : T.d_letter;
    deadlines(); reply();
  };
  const types = (s, pick) => {
    const r = app.querySelector(`[name=s][value=${s}]`); r.checked = true;
    $('.bo-types').replaceChildren(...of(s).map(l => { const x = el('label'), i = el('input'); i.type = 'radio'; i.name = 't'; i.value = l.id; i.checked = l.id === pick; x.append(i, el('span', '', l.querySelector('h3').textContent)); return x; }));
    show(pick);
  };
  const go = () => { if (innerWidth < 900) $('.bo-res').scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' }); };
  app.addEventListener('change', e => {
    if (e.target.name === 's') types(e.target.value, of(e.target.value)[0].id);
    if (e.target.name === 't') { show(e.target.value); go(); }
  });
  $('#bo-text').addEventListener('input', e => {
    const v = e.target.value.trim(), out = $('.bo-found'); out.replaceChildren(); if (v.length < 3) return;
    const f = BO.find(v), d = BO.date(v, today); if (d) $('.bo-date').value = BO.iso(d);
    if (!f.ids.length && !f.sender) { out.textContent = T.unknown; return; }
    const pick = f.ids[0] || of(f.sender)[0].id; types(f.sender, pick);
    if (f.ids.length > 1 || !f.ids.length) {
      out.append(el('span', '', T.choose)); (f.ids.length ? f.ids : of(f.sender).map(l => l.id)).forEach(id => { const b = el('button', '', T.senders[id.split('-')[0]] + ' · ' + letter(id).querySelector('h3').textContent); b.type = 'button'; b.onclick = () => { types(id.split('-')[0], id); go(); }; out.append(b); });
    } else { const b = el('button', 'ok', T.found + ' ' + letter(pick).querySelector('h3').textContent); b.type = 'button'; b.onclick = go; out.append(b); }
  });
  $('.bo-date').addEventListener('input', () => { deadlines(); reply(); });
  ['#bo-name', '#bo-ref'].forEach(s => $(s).addEventListener('input', reply));
  $('.bo-copy').addEventListener('click', async e => {
    const b = e.currentTarget;
    try { await navigator.clipboard.writeText($('#bo-msg').textContent); b.textContent = T.done; setTimeout(() => { b.textContent = T.copy; }, 2000); }
    catch { getSelection().selectAllChildren($('#bo-msg')); }
  });
  // …html#brief=cjib-straf opens that letter in the tool; a plain #cjib-straf goes to the list below
  const hash = () => { const l = letter(location.hash.replace('#brief=', '') || '-'); if (!location.hash.startsWith('#brief=')) return; if (l && l.classList.contains('bo-l')) { types(l.id.split('-')[0], l.id); app.scrollIntoView(); } };
  app.hidden = false; types('gem', 'gem-aanslag'); addEventListener('hashchange', hash); hash();
})();
