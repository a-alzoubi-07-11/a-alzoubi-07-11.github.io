/* Gids Nederland widget: a list of guides or tools on someone else's site. No cookies, no tracking, no dependencies.
 * <div data-gidsnederland data-lang="ar" data-show="guides" data-topic="work" data-limit="5"></div>
 * <script src="https://gidsnederland.nl/api/widget.js" async></script>
 * Documentation: https://gidsnederland.nl/nl/koppelen.html */
(function () {
  'use strict';
  var me = document.currentScript, ROOT = me && me.src ? new URL(me.src).origin : 'https://gidsnederland.nl';
  /* ASCII only: the host page may use another character set */
  var FROM = { ar: '\u0627\u0644\u0645\u0635\u062f\u0631: \u062f\u0644\u064a\u0644 \u0647\u0648\u0644\u0646\u062f\u0627', nl: 'Bron: Gids Nederland', en: 'Source: Gids Nederland' };
  var CSS = ':host{display:block}*{box-sizing:border-box}nav{font:16px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif;color:#1d1d1f;background:#fff;border:1px solid #d8d8dc;border-radius:14px;overflow:hidden}'
    + 'ul{list-style:none;margin:0;padding:0}li+li{border-top:1px solid #e8e8ea}li a{display:block;padding:12px 16px;color:inherit;text-decoration:none;overflow-wrap:anywhere}'
    + 'a strong{display:block;color:#0b5cad}a span{display:block;font-size:14px;color:#55555a}li a:hover strong{text-decoration:underline}a:focus-visible{outline:3px solid #0b5cad;outline-offset:-3px}'
    + '.src{display:block;padding:10px 16px;background:#f3f3f5;font-size:14px;color:#0b5cad}';

  function el(tag, text) { var e = document.createElement(tag); if (text) e.textContent = text; return e; }
  function anchor(href) { var a = el('a'); a.href = href; a.target = '_blank'; a.rel = 'noopener'; return a; }

  function draw(box) {
    var d = box.dataset, lang = FROM[d.lang] ? d.lang : 'ar', show = d.show === 'tools' ? 'tools' : 'guides', limit = Math.min(Math.max(parseInt(d.limit, 10) || 5, 1), 20);
    return fetch(ROOT + '/api/v1/' + lang + '/' + show + '.json').then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }).then(function (data) {
      var items = data.items.filter(function (x) { return show === 'tools' || !d.topic || x.topic === d.topic; });
      if (show === 'guides') items.sort(function (a, b) { return (b.updated || '').localeCompare(a.updated || ''); });
      var root = box.shadowRoot || box.attachShadow({ mode: 'open' }), nav = el('nav'), ul = el('ul'), src = anchor('https://gidsnederland.nl' + (lang === 'ar' ? '/' : '/' + lang + '/'));
      nav.lang = lang; nav.dir = lang === 'ar' ? 'rtl' : 'ltr'; nav.setAttribute('aria-label', 'Gids Nederland');
      items.slice(0, limit).forEach(function (x) {
        var li = el('li'), a = anchor(x.url); a.appendChild(el('strong', x.title)); a.appendChild(el('span', x.summary)); li.appendChild(a); ul.appendChild(li);
      });
      src.className = 'src'; src.textContent = FROM[lang];
      nav.appendChild(ul); nav.appendChild(src); root.replaceChildren(el('style', CSS), nav);
    }).catch(function () { /* the host page stays as it was */ });
  }
  function all() { document.querySelectorAll('[data-gidsnederland]').forEach(draw); }
  window.GidsNederland = { draw: draw };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', all); else all();
})();
