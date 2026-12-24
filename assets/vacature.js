/* Vacancy form for employers: checks the fields and prepares an e-mail. Nothing is sent or stored by this page.
   Labels and rules match tools/vacancies.py (tests/vacature.test.js compares them). */
(function (root) {
  'use strict';
  var LABELS = [['employer', 'Bedrijf'], ['kvk', 'KVK-nummer'], ['kind', 'Soort bedrijf'], ['title', 'Functie'], ['place', 'Plaats'], ['hours', 'Uren per week'], ['contract', 'Contract'], ['pay', 'Bruto uurloon'], ['dutch', 'Nederlands'],
    ['name', 'Contactpersoon'], ['url', 'Sollicitatiepagina'], ['email', 'E-mail'], ['phone', 'Telefoon'], ['whatsapp', 'WhatsApp'], ['text', 'Omschrijving']];
  function nums(v) { return (String(v || '').match(/\d+(?:[.,]\d+)?/g) || []).map(function (x) { return parseFloat(x.replace(',', '.')); }); }
  function sorted(a) { return a.length < 2 || a[0] <= a[1]; }
  /* returns the names of the fields that need attention */
  function check(v, min) {
    var bad = [], pay = nums(v.pay), hours = nums(v.hours), phone = /^(\+31|0)[1-9]\d{8}$/;
    ['employer', 'title', 'place'].forEach(function (k) { if (!v[k]) bad.push(k); });
    if (!/^\d{8}$/.test(v.kvk)) bad.push('kvk');
    if (!(hours.length === 1 || hours.length === 2) || !sorted(hours) || hours[hours.length - 1] < 1 || hours[hours.length - 1] > 48) bad.push('hours');
    if (!(pay.length === 1 || pay.length === 2) || !sorted(pay) || pay[0] < min) bad.push('pay');
    if (v.text.length < 80 || v.text.length > 2000) bad.push('text');
    if (v.url && !/^https:\/\/[^\s"<>]+$/.test(v.url)) bad.push('url');
    if (v.email && !/^[^\s@<>"?&]+@[^\s@<>"?&]+\.[a-z]{2,}$/i.test(v.email)) bad.push('email');
    ['phone', 'whatsapp'].forEach(function (k) { if (v[k] && !phone.test(v[k].replace(/[\s-]/g, ''))) bad.push(k); });
    if (!v.url && !v.email && !v.phone && !v.whatsapp) bad.push('email');
    return bad;
  }
  function mail(v) {
    return 'Beste Ahmad,\n\nWij willen deze vacature gratis plaatsen op gidsnederland.nl.\n\n' +
      LABELS.filter(function (l) { return v[l[0]]; }).map(function (l) { return l[1] + ': ' + (l[0] === 'text' ? v.text.replace(/^\s*---\s*$/gm, '') : v[l[0]].replace(/\s+/g, ' ')); }).join('\n') +
      '\n---\nIk mag namens dit bedrijf vacatures plaatsen en de gegevens kloppen.\nDe contactgegevens hierboven mogen bij de vacature zichtbaar worden als een bezoeker op de contactknop drukt.\nDe vacature stelt geen eisen aan geslacht, leeftijd, afkomst of geloof en sollicitanten betalen niets.\n';
  }
  if (typeof module !== 'undefined') { module.exports = { check: check, mail: mail, LABELS: LABELS }; return; }

  var form = document.getElementById('vf'); if (!form) return;
  var t = JSON.parse(form.dataset.t), min = parseFloat(form.dataset.min), out = document.getElementById('vf-out'), code = document.getElementById('vf-text'), copy = document.getElementById('vf-copy'), LABEL = copy.textContent;
  function values() { var v = {}; LABELS.forEach(function (l) { v[l[0]] = form.elements[l[0]].value.trim(); }); v.kvk = v.kvk.replace(/\s/g, ''); return v; }
  function mark(el, msg) {
    var id = 'err-' + el.name, e = document.getElementById(id);
    if (!msg) { if (e) e.remove(); el.removeAttribute('aria-invalid'); el.removeAttribute('aria-describedby'); return; }
    if (!e) { e = document.createElement('span'); e.className = 'vf-err'; e.id = id; (el.type === 'checkbox' ? el.nextElementSibling : el.parentNode).appendChild(e); }
    e.textContent = msg; el.setAttribute('aria-invalid', 'true'); el.setAttribute('aria-describedby', id);
  }
  form.addEventListener('input', function (e) { mark(e.target, ''); out.hidden = true; });
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var v = values(), bad = check(v, min), first = null;
    LABELS.forEach(function (l) { var el = form.elements[l[0]], b = bad.indexOf(l[0]) >= 0; mark(el, b ? t[l[0]] || t.need : ''); if (b && !first) first = el; });
    ['ok1', 'ok2', 'ok3'].forEach(function (k) { var el = form.elements[k]; mark(el, el.checked ? '' : t.tick); if (!el.checked && !first) first = el; });
    if (first) { first.focus(); return; }
    var body = mail(v), href = 'mailto:info@gidsnederland.nl?subject=' + encodeURIComponent('Vacature: ' + v.title + ' - ' + v.employer) + '&body=' + encodeURIComponent(body);
    code.textContent = body; copy.textContent = LABEL; document.getElementById('vf-mail').href = href; out.hidden = false; out.focus(); out.scrollIntoView(); location.href = href;
  });
  copy.addEventListener('click', function () {
    var select = function () { var r = document.createRange(); r.selectNodeContents(code); var g = getSelection(); g.removeAllRanges(); g.addRange(r); };
    if (navigator.clipboard) navigator.clipboard.writeText(code.textContent).then(function () { copy.textContent = t.copied; }, select); else select();
  });
})(this);
