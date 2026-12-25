/* «My Dutch dates»: official payment days and deadlines for the visitor's own situation, exported as one calendar file. Everything stays in the browser. */
const MA = (() => {
  const parse = s => { const m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(s || ''); return m ? new Date(+m[1], m[2] - 1, +m[3]) : null; };
  const iso = d => [d.getFullYear(), String(d.getMonth() + 1).padStart(2, '0'), String(d.getDate()).padStart(2, '0')].join('-');
  const shift = (d, months, days) => { const e = new Date(d.getFullYear(), d.getMonth() + months, 1); e.setDate(Math.min(d.getDate(), new Date(e.getFullYear(), e.getMonth() + 1, 0).getDate()) + days); return e; };
  const left = (a, b) => Math.round((parse(a) - parse(b)) / 864e5);
  // who: chosen chips; own: {key: 'yyyy-mm-dd'}; today: 'yyyy-mm-dd'. A reminder whose day has passed moves to today while the visitor's own date is still ahead.
  const list = (data, who, own, today) => {
    const out = data.rows.filter(r => r[0] >= today && (r[1] === 'all' || who.includes(r[1]))).map(([d, , k, t, u]) => ({ d, k, t, u, id: d + '-' + k + '-' + u.replace(/.*\/|\.html/g, '') }));
    for (const [key, v] of Object.entries(own)) {
      const base = parse(v); if (!base || v < today) continue;
      (data.own[key] || []).forEach(([m, n, t, u], i) => { const d = iso(shift(base, m, n)); out.push({ d: d < today ? today : d, k: 'o', t, u, id: 'own-' + key + '-' + i }); });
    }
    return out.sort((a, b) => a.d < b.d ? -1 : a.d > b.d ? 1 : 0);
  };
  const esc = s => s.replace(/([,;\\])/g, '\\$1');
  // iCalendar lines are at most 75 bytes; longer ones continue after a line break and a space
  const fold = s => { let out = '', n = 0; for (const c of s) { const b = new TextEncoder().encode(c).length; if (n + b > 73) { out += '\r\n '; n = 1; } out += c; n += b; } return out; };
  const ALARM = { d: ['-P6DT15H', '-PT15H'], o: ['-P6DT15H', '-PT15H'], s: ['-PT15H'], p: [] }; // 9:00, a week and a day before
  const ics = (items, name, site) => ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//gidsnederland.nl//agenda//NL', 'CALSCALE:GREGORIAN', 'X-WR-CALNAME:' + esc(name),
    ...items.flatMap(x => ['BEGIN:VEVENT', `UID:${x.id}@gidsnederland.nl`, 'DTSTAMP:' + new Date().toISOString().replace(/[-:]|\.\d+/g, ''), 'DTSTART;VALUE=DATE:' + x.d.replace(/-/g, ''), 'DTEND;VALUE=DATE:' + iso(shift(parse(x.d), 0, 1)).replace(/-/g, ''),
      'SUMMARY:' + esc(x.t), 'DESCRIPTION:' + esc(site + x.u), 'URL:' + site + x.u, 'TRANSP:TRANSPARENT', ...ALARM[x.k].flatMap(a => ['BEGIN:VALARM', 'ACTION:DISPLAY', 'DESCRIPTION:' + esc(x.t), 'TRIGGER:' + a, 'END:VALARM']), 'END:VEVENT']),
    'END:VCALENDAR', ''].map(fold).join('\r\n');
  return { parse, iso, shift, left, list, ics };
})();
if (typeof module !== 'undefined') module.exports = MA;
else (() => {
  const app = document.querySelector('.ma'), T = JSON.parse(document.getElementById('ma-data').textContent), $ = s => app.querySelector(s), KEY = 'gn-agenda';
  const lang = document.documentElement.lang, week = new Intl.DateTimeFormat(lang === 'ar' ? 'ar-EG' : lang, { weekday: 'long' });
  const el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x) e.textContent = x; return e; };
  const day = d => { const x = MA.parse(d); return week.format(x) + ' ' + x.getDate() + ' ' + T.month[x.getMonth()]; };
  const until = n => n === 0 ? T.today : n === 1 ? T.tomorrow : (n === 2 && T.two || n < 11 && T.few || T.inn).replace('#', n);
  const chips = [...app.querySelectorAll('.ma-chips input')], dates = [...app.querySelectorAll('[data-own]')];
  let items = [], today;
  try { const s = JSON.parse(localStorage.getItem(KEY)); if (s) { chips.forEach(c => { c.checked = s.who.includes(c.value); }); dates.forEach(i => { i.value = s.own[i.dataset.own] || ''; }); $('.ma-own').open = dates.some(i => i.value); } } catch { /* first visit or storage off */ }
  const show = () => {
    today = MA.iso(new Date());
    const who = chips.filter(c => c.checked).map(c => c.value), own = Object.fromEntries(dates.filter(i => i.value).map(i => [i.dataset.own, i.value]));
    items = MA.list(T, who, own, today); $('.ma-ok').textContent = '';
    const first = items[0], next = $('.ma-next'), box = $('.ma-list');
    $('.ma-add').hidden = !first; $('.ma-h small').textContent = first ? '(' + items.length + ')' : '';
    if (!first) { next.replaceChildren(el('b', '', T.none)); box.replaceChildren(); return own; }
    next.replaceChildren(el('small', '', T.next), el('b', '', day(first.d) + ' · ' + until(MA.left(first.d, today))));
    items.filter(x => x.d === first.d).forEach(x => { const a = el('a', '', x.t); a.href = x.u; next.append(a); });
    let head = '', ul; box.replaceChildren();
    items.forEach(x => {
      const m = x.d.slice(0, 7); if (m !== head) { head = m; ul = el('ul'); box.append(el('h3', '', T.month[+m.slice(5) - 1] + ' ' + m.slice(0, 4)), ul); }
      const li = el('li', 'ma-' + x.k), a = el('a', '', x.t); a.href = x.u; const w = el('p', 'ma-w'); w.append(el('span', '', T[x.k]), day(x.d)); li.append(w, a); ul.append(li);
    });
    return own;
  };
  app.addEventListener('change', () => { const own = show(); try { localStorage.setItem(KEY, JSON.stringify({ who: chips.filter(c => c.checked).map(c => c.value), own })); } catch { /* storage off */ } });
  $('.ma-add').addEventListener('click', () => {
    const a = el('a'); a.href = URL.createObjectURL(new Blob([MA.ics(items, T.cal, 'https://gidsnederland.nl')], { type: 'text/calendar;charset=utf-8' })); a.download = 'gidsnederland-2027.ics'; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 5e3); $('.ma-ok').textContent = T.added;
  });
  app.hidden = false; show();
})();
