/* Vacancy page: fetch the employer's contact details only after a tap. */
(function () {
  'use strict';
  var b = document.getElementById('vc-btn'), out = document.getElementById('vc-out'); if (!b || !window.fetch) return;
  var t = JSON.parse(b.dataset.t), label = b.textContent;
  var msg = 'Beste ' + '%n' + ',\n\nIk las uw vacature "' + b.dataset.title + '" op gidsnederland.nl. Ik heb interesse in dit werk.\n\nMijn naam: \nMijn ervaring: \nMijn niveau Nederlands: \nIk kan beginnen op: \n\nMet vriendelijke groet,\n';
  function link(href, text) { var a = document.createElement('a'); a.className = 'kp-btn'; a.href = href; a.textContent = text; if (/^https:/.test(href)) { a.target = '_blank'; a.rel = 'noopener nofollow'; } return a; }
  b.addEventListener('click', function () {
    b.disabled = true; b.textContent = t.wait;
    fetch(b.dataset.src).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (c) {
      var m = encodeURIComponent(msg.replace('%n', c.name || 'heer of mevrouw')), box = document.createElement('div'); box.className = 'vc-links';
      if (c.name) { var p = document.createElement('p'), n = document.createElement('bdi'); n.textContent = c.name; p.append(t.person + ': ', n); box.append(p); }
      if (/^https:\/\//.test(c.url || '')) box.append(link(c.url, t.page));
      if (c.email) box.append(link('mailto:' + c.email + '?subject=' + encodeURIComponent('Sollicitatie: ' + b.dataset.title) + '&body=' + m, t.mail));
      if (c.whatsapp) box.append(link('https://wa.me/' + c.whatsapp.replace(/\D/g, '').replace(/^0/, '31') + '?text=' + m, t.wa));
      if (c.phone) box.append(link('tel:' + c.phone.replace(/[^\d+]/g, ''), t.call + ' \u2066' + c.phone + '\u2069'));
      out.replaceChildren(box); b.parentNode.remove(); (box.querySelector('a') || box).focus();
    }).catch(function () { out.textContent = t.fail; b.disabled = false; b.textContent = label; });
  });
})();
