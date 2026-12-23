/* Header "Tools" button: a gentle glow so people notice it, and a panel
   that lists every tool on the site at once (data: /assets/tools-menu.json,
   written by tools/tool_tiles.py). Without JS the link still opens the tools page. */
(function () {
  "use strict";
  if (window.__gnToolsMenu) return;
  window.__gnToolsMenu = true;

  var LG = (document.documentElement.lang || "ar").slice(0, 2), nl = LG !== "ar", en = LG === "en";
  var T = en ? {
    title: "All tools", sub: "Pick what you need now — free and without an account.",
    find: "Find a tool…", none: "Nothing found. See the full page.",
    all: "Open the page with all tools", close: "Close", isNew: "New", page: "/en/tools.html"
  } : nl ? {
    title: "Alle hulpmiddelen", sub: "Kies wat je nu nodig hebt — gratis en zonder account.",
    find: "Zoek een hulpmiddel…", none: "Niets gevonden. Bekijk de volledige pagina.",
    all: "Open de pagina met alle hulpmiddelen", close: "Sluiten", isNew: "Nieuw", page: "/nl/tools.html"
  } : {
    title: "كل الأدوات", sub: "اختار شو بدك هلّق — مجاناً وبدون حساب.",
    find: "دوّر على أداة…", none: "ما لقينا شي. شوف صفحة الأدوات كاملة.",
    all: "افتح صفحة كل الأدوات", close: "إغلاق", isNew: "جديد", page: "/tools.html"
  };

  var CSS = '' +
    /* a line of light circles the button; only transform moves, so it costs no repainting */
    '.tm-btn.tm-btn.tm-btn{position:relative;isolation:isolate;overflow:hidden!important;flex:none;font-weight:600!important;opacity:1!important;color:#0a58c2!important;' +
    'background:#bcd9ff!important;border-radius:999px!important}' +
    '.tm-btn::before{content:"";position:absolute;z-index:-2;top:50%;left:50%;width:240px;height:240px;margin:-120px 0 0 -120px;' +
    'background:conic-gradient(rgba(0,113,227,0) 0 50%,#0071e3 74%,#e05a0c 92%,#ffb072 99%,rgba(0,113,227,0));animation:tm-spin 3.2s linear infinite}' +
    '.tm-btn::after{content:"";position:absolute;z-index:-1;inset:2.5px;border-radius:inherit;background:rgba(238,245,255,.93)}' +
    '.tm-btn:hover::after{background:rgba(222,236,255,.95)}' +
    '.tm-btn .tm-spark{display:inline-flex;flex:none;margin-inline-start:.4em;animation:tm-tw 3.2s ease-in-out infinite}.tm-btn svg{width:13px;height:13px;fill:currentColor}' +
    '@keyframes tm-spin{to{transform:rotate(1turn)}}@keyframes tm-tw{0%,70%,100%{transform:none}85%{transform:scale(1.3) rotate(90deg)}}' +
    '.tm-ov{position:fixed;inset:0;z-index:2147483600;background:rgba(15,23,42,.38);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);' +
    'display:flex;align-items:flex-start;justify-content:center;padding:clamp(12px,6vh,72px) 16px 16px;opacity:0;transition:opacity .25s ease}' +
    '.tm-ov[hidden]{display:none}.tm-ov.on{opacity:1}' +
    '.tm-panel{width:100%;max-width:920px;max-height:calc(100vh - clamp(24px,10vh,110px));display:flex;flex-direction:column;background:#fff;' +
    'border-radius:24px;box-shadow:0 30px 80px rgba(15,23,42,.25);transform:translateY(18px) scale(.98);transition:transform .35s cubic-bezier(.2,.8,.2,1);overflow:hidden}' +
    '.tm-ov.on .tm-panel{transform:none}' +
    '.tm-head{padding:22px 24px 14px;display:grid;grid-template-columns:1fr auto;gap:4px 12px;align-items:start;border-bottom:1px solid #eef0f3}' +
    '.tm-head h2{margin:0;font-size:1.35rem;line-height:1.3;color:#1d1d1f}' +
    '.tm-head p{margin:0;grid-column:1;color:#6e6e73;font-size:.95rem}' +
    '.tm-x{grid-row:1/3;grid-column:2;width:40px;height:40px;border-radius:50%;border:0;background:#f2f2f5;color:#1d1d1f;font-size:20px;line-height:1;cursor:pointer}' +
    '.tm-x:hover{background:#e6e6eb}' +
    '.tm-find{grid-column:1/-1;margin-top:12px;width:100%;box-sizing:border-box;padding:.7rem 1rem;border:1px solid #dcdce1;border-radius:14px;font:inherit;font-size:1rem;background:#fafafc}' +
    '.tm-find:focus{outline:none;border-color:#0071e3;box-shadow:0 0 0 4px rgba(0,113,227,.15);background:#fff}' +
    '.tm-grid{list-style:none;margin:0;padding:18px 24px;display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));grid-auto-rows:max-content;gap:10px;overflow:auto;overscroll-behavior:contain}' +
    '.tm-grid li{margin:0;padding:0;opacity:0;transform:translateY(10px);animation:tm-in .4s cubic-bezier(.2,.8,.2,1) forwards}' +
    '@keyframes tm-in{to{opacity:1;transform:none}}' +
    '.tm-card{position:relative;display:grid;grid-template-columns:44px 1fr;gap:2px 12px;align-items:center;height:100%;box-sizing:border-box;padding:14px;border-radius:16px;' +
    'text-decoration:none!important;color:#1d1d1f!important;background:var(--s);border:1px solid transparent;transition:transform .2s ease,box-shadow .2s ease,border-color .2s ease}' +
    '.tm-card:hover,.tm-card:focus-visible{transform:translateY(-2px);box-shadow:0 10px 24px rgba(15,23,42,.10);border-color:var(--c)}' +
    '.tm-ico{grid-row:1/3;width:44px;height:44px;border-radius:12px;display:grid;place-items:center;background:#fff;color:var(--c);font-size:22px}' +
    '.tm-card strong{font-size:.98rem;line-height:1.35}' +
    '.tm-card small{color:#5b5b60;font-size:.84rem;line-height:1.4}' +
    '.tm-new{position:absolute;top:8px;inset-inline-end:8px;font-size:0;width:9px;height:9px;background:var(--c);border-radius:999px}' +
    '.tm-blue{--c:#0071e3;--s:#eef5ff}.tm-green{--c:#15803d;--s:#eaf7ef}.tm-orange{--c:#e05a0c;--s:#fff1e6}.tm-red{--c:#c2264b;--s:#fdecf0}' +
    '.tm-grid .tm-group{grid-column:1/-1;font-weight:700;font-size:1rem;margin:8px 2px 0;color:#1d1d1f}.tm-grid [hidden]{display:none!important}' +
    '.tm-none{grid-column:1/-1;text-align:center;color:#6e6e73;padding:24px}' +
    '.tm-foot{padding:14px 24px 20px;border-top:1px solid #eef0f3;text-align:center}' +
    '.tm-foot a{display:inline-block;font-weight:600;color:#0071e3!important;text-decoration:none!important;padding:.55rem 1.1rem;border-radius:999px;background:#eef5ff}' +
    '.tm-foot a:hover{background:#dcebff}' +
    'body.tm-lock{overflow:hidden}' +
    '@media(max-width:640px){.tm-ov{align-items:flex-end;padding:0}.tm-panel{max-height:88vh;border-radius:24px 24px 0 0;transform:translateY(40px)}' +
    '.tm-head{padding:18px 16px 12px}.tm-grid{padding:12px;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}.tm-foot{padding:8px 16px 14px}' +
    '.tm-panel{max-height:94vh}.tm-find{margin-top:8px;padding:.55rem .9rem}.tm-card{grid-template-columns:1fr;justify-items:center;align-content:start;text-align:center;gap:6px;padding:10px 4px}' +
    '.tm-ico{grid-row:auto;width:38px;height:38px;font-size:20px}.tm-card strong{font-size:.8rem;line-height:1.3;overflow-wrap:anywhere;hyphens:auto}.tm-card small{display:none}' +
    '.tm-new{top:4px;inset-inline-end:4px}}' +
    '@media(prefers-reduced-motion:reduce){.tm-btn::before,.tm-btn::after,.tm-btn .tm-spark,.tm-grid li{animation:none!important}.tm-grid li{opacity:1;transform:none}' +
    '.tm-ov,.tm-panel,.tm-card{transition:none!important}}' +
    '@media print{.tm-ov{display:none!important}}';

  function el(tag, cls, txt) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (txt != null) e.textContent = txt;
    return e;
  }

  var data = null, loading = null, ov = null, lastFocus = null;

  function load() {
    if (data) return Promise.resolve(data);
    if (!loading) {
      loading = fetch("/assets/tools-menu.json", { credentials: "same-origin", cache: "no-cache" })
        .then(function (r) { if (!r.ok) throw 0; return r.json(); })
        .then(function (d) { data = d; return d; })
        .catch(function () { loading = null; throw 0; });
    }
    return loading;
  }

  function norm(s) { return (s || "").toLowerCase().replace(/[ً-ْ]/g, "").replace(/[أإآ]/g, "ا").replace(/ة/g, "ه"); }

  function build(rows) {
    ov = el("div", "tm-ov");
    ov.hidden = true;
    var panel = el("div", "tm-panel");
    panel.setAttribute("role", "dialog");
    panel.setAttribute("aria-modal", "true");
    panel.setAttribute("aria-labelledby", "tmTitle");
    panel.dir = nl ? "ltr" : "rtl";

    var head = el("div", "tm-head");
    var h = el("h2", "", T.title + " (" + rows.length + ")"); h.id = "tmTitle";
    var p = el("p", "", T.sub);
    var x = el("button", "tm-x", "×"); x.type = "button"; x.setAttribute("aria-label", T.close);
    var find = el("input", "tm-find"); find.type = "search"; find.placeholder = T.find; find.setAttribute("aria-label", T.find); find.autocomplete = "off";
    head.append(h, x, p, find);

    var list = el("ul", "tm-grid");
    var none = el("li", "tm-none", T.none); none.hidden = true;
    var last = null, heads = [];
    rows.forEach(function (r, i) {
      var g = r.g[en ? 2 : nl ? 1 : 0];
      if (g !== last) { last = g; var h3 = el("li", "tm-group", g); list.append(h3); heads.push({ h: h3, items: [] }); }
      var v = en ? (r.en || r.nl) : nl ? r.nl : r.ar;
      var li = el("li");
      li.style.animationDelay = Math.min(i * 30, 420) + "ms";
      li.dataset.k = norm(v[1] + " " + v[2]);
      var a = el("a", "tm-card tm-" + r.c);
      a.href = v[0];
      var ico = el("span", "tm-ico"); ico.setAttribute("aria-hidden", "true");
      ico.append(el("i", r.i));
      a.append(ico, el("strong", "", v[1]), el("small", "", v[2]));
      if (r.new) a.append(el("span", "tm-new", T.isNew));
      li.append(a);
      list.append(li);
      heads[heads.length - 1].items.push(li);
    });
    list.append(none);

    var foot = el("div", "tm-foot");
    var all = el("a", "", T.all + (nl ? " →" : " ←")); all.href = T.page;
    foot.append(all);

    panel.append(head, list, foot);
    ov.append(panel);
    document.body.append(ov);

    find.addEventListener("input", function () {
      var q = norm(find.value.trim()), shown = 0;
      list.querySelectorAll("li[data-k]").forEach(function (li) {
        var ok = !q || li.dataset.k.indexOf(q) > -1;
        li.hidden = !ok; if (ok) shown++;
      });
      heads.forEach(function (g) { g.h.hidden = g.items.every(function (li) { return li.hidden; }); });
      none.hidden = shown > 0;
    });
    x.addEventListener("click", close);
    ov.addEventListener("click", function (e) { if (e.target === ov) close(); });
    ov.addEventListener("keydown", function (e) {
      if (e.key === "Escape") { e.preventDefault(); close(); return; }
      if (e.key !== "Tab") return;
      var f = Array.prototype.filter.call(panel.querySelectorAll("a[href],button,input"), function (n) { return n.offsetParent !== null; });
      if (!f.length) return;
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    });
  }

  function open(btn) {
    lastFocus = btn;
    load().then(function (rows) {
      if (!ov) build(rows);
      ov.hidden = false;
      document.body.classList.add("tm-lock");
      requestAnimationFrame(function () { ov.classList.add("on"); });
      var wide = matchMedia("(min-width:641px)").matches;
      (wide ? ov.querySelector(".tm-find") : ov.querySelector(".tm-x")).focus({ preventScroll: true });
      try { if (window.gtag) window.gtag("event", "tools_menu_open"); } catch (e) {}
    }).catch(function () { location.href = btn.href; });
  }

  function close() {
    if (!ov || ov.hidden) return;
    ov.classList.remove("on");
    document.body.classList.remove("tm-lock");
    setTimeout(function () { ov.hidden = true; }, 260);
    if (lastFocus) lastFocus.focus({ preventScroll: true });
  }

  function init() {
    var links = document.querySelectorAll('.site-header .nav a[href$="/tools.html"], .hm-topnav a[href$="/tools.html"]');
    if (!links.length) return;
    var st = el("style"); st.textContent = CSS; document.head.append(st);
    links.forEach(function (a) {
      if (a.classList.contains("tm-btn")) return;
      a.classList.add("tm-btn");
      a.setAttribute("aria-haspopup", "dialog");
      var sp = el("span", "tm-spark"); sp.setAttribute("aria-hidden", "true");
      sp.innerHTML = '<svg viewBox="0 0 16 16"><rect x="1" y="1" width="6" height="6" rx="1.6"/><rect x="9" y="1" width="6" height="6" rx="1.6"/><rect x="1" y="9" width="6" height="6" rx="1.6"/><rect x="9" y="9" width="6" height="6" rx="1.6"/></svg>';
      a.append(sp);
      a.addEventListener("pointerenter", function () { load().catch(function () {}); }, { once: true });
      a.addEventListener("click", function (e) {
        if (e.metaKey || e.ctrlKey || e.shiftKey || e.button === 1) return;
        e.preventDefault();
        open(a);
      });
    });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
