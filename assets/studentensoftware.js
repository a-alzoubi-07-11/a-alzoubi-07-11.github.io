/* «عدّة الطالب / Studentensoftware per studie»
   One tap on a study field shows every program needed and the legal way to get it.
   Data: /assets/student/software.json. Selection lives in the URL hash (#it, #design…)
   so a link opens the answer directly. */
(function () {
  "use strict";
  var root = document.querySelector("#studentensoftware .ss-app");
  if (!root) return;
  var nl = (document.documentElement.lang || "").slice(0, 2) === "nl";
  var T = nl ? {
    q1: "Wat studeer je?", q2: "Je laptop", win: "Windows", mac: "Mac",
    free: "gratis", disc: "met korting", need: "programma's voor jouw studie",
    g: { school: "Gratis via je school", edu: "Gratis voor studenten (verificatie met schoolmail)", surf: "Met studentenkorting via SURFspot", free: "Gratis voor iedereen" },
    open: "Officiële pagina", macNote: "Dit programma draait alleen op Windows.",
    tipH: "Eerst dit", tip: "Kijk eerst op de IT-pagina van je school (zoek op «software studenten»): veel programma's krijg je daar gratis. Wat je school niet geeft, haal je met korting via SURFspot met je schoolaccount.",
    warnH: "Let op", warn: "Goedkope licentiesleutels of activatietools (cracks) zijn illegaal en bevatten vaak malware die je wachtwoorden en bankgegevens steelt. Gebruik alleen de officiële routes hierboven.",
    helpH: "Hulp nodig bij installeren?", help: "Laat het ons weten: we helpen je met installeren en activeren via je eigen schoolaccount.", helpBtn: "Stuur een bericht", helpUrl: "/nl/contact.html",
    share: "Kopieer link", copied: "Link gekopieerd"
  } : {
    q1: "شو بتدرس؟", q2: "لابتوبك", win: "ويندوز", mac: "ماك",
    free: "ببلاش", disc: "بخصم", need: "برنامج لاختصاصك",
    g: { school: "ببلاش من مدرستك أو جامعتك", edu: "ببلاش للطلاب (تحقّق بإيميل المدرسة)", surf: "بخصم طلابي من SURFspot", free: "مجاني للكل" },
    open: "الصفحة الرسمية", macNote: "هالبرنامج بيشتغل على ويندوز بس.",
    tipH: "أول خطوة", tip: "فوت على صفحة الـ IT بمدرستك (دوّر على «software studenten»): كتير برامج بتاخدها من هونيك ببلاش. واللي ما بتعطيك ياه مدرستك، بتاخده بخصم من SURFspot بحساب المدرسة.",
    warnH: "انتبه", warn: "المفاتيح الرخيصة وبرامج التفعيل (الكراك) غير قانونية، وكتير منها فيها فيروسات بتسرق كلمات السر وحساب البنك. استعمل بس الطرق الرسمية اللي فوق.",
    helpH: "بدك مساعدة بالتركيب؟", help: "راسلنا، ومنساعدك تركّب البرامج وتفعّلها بحساب مدرستك الرسمي.", helpBtn: "ابعتلنا رسالة", helpUrl: "/contact.html",
    share: "انسخ الرابط", copied: "انتسخ الرابط"
  };
  var ORDER = ["school", "edu", "surf", "free"];
  var KEY = "gn-ss-v1";
  var data = null;
  var st = { f: "all", os: "win" };
  try { var s = JSON.parse(localStorage.getItem(KEY) || "{}"); if (s.f) st.f = s.f; if (s.os) st.os = s.os; } catch (e) {}
  var h = (location.hash || "").slice(1);

  function el(tag, cls, txt) { var e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; }
  function save() {
    try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {}
    if (history.replaceState) history.replaceState(null, "", st.f === "all" ? location.pathname : "#" + st.f);
  }

  function render() {
    var fld = data.fields.filter(function (f) { return f.id === st.f; })[0] || data.fields[0];
    var ids = data.fields[0].sw.slice();
    if (fld.id !== "all") fld.sw.forEach(function (x) { if (ids.indexOf(x) < 0) ids.push(x); });
    var winOnly = ids.some(function (x) { return data.software[x].win; });
    if (st.os === "mac" && winOnly && ids.indexOf("parallels") < 0) ids.push("parallels");
    if (st.os === "mac") ids = ids.filter(function (x) { return x !== "windows" || winOnly; });

    root.querySelectorAll(".ss-chip").forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.f === fld.id ? "true" : "false"); });
    root.querySelectorAll(".ss-os button").forEach(function (b) { b.classList.toggle("on", b.dataset.os === st.os); b.setAttribute("aria-pressed", b.dataset.os === st.os ? "true" : "false"); });

    var nFree = ids.filter(function (x) { return data.software[x].r !== "surf"; }).length;
    var out = root.querySelector(".ss-out");
    out.textContent = "";
    var sum = el("div", "ss-sum");
    var big = el("p", "ss-big");
    var needTxt = nl ? T.need : ((ids.length >= 3 && ids.length <= 10 ? "برامج" : "برنامج") + " لاختصاصك");
    big.append(el("b", "", String(ids.length)), document.createTextNode(" " + needTxt + " — "),
      el("strong", "ss-free", nFree + " " + T.free), document.createTextNode(" · "),
      el("strong", "ss-disc", (ids.length - nFree) + " " + T.disc));
    sum.append(big);
    out.append(sum);

    ORDER.forEach(function (r) {
      var list = ids.filter(function (x) { return data.software[x].r === r; });
      if (!list.length) return;
      var g = el("section", "ss-g ss-r-" + r);
      g.append(el("h3", "", T.g[r]));
      var ul = el("ul", "ss-list");
      list.forEach(function (x) {
        var s = data.software[x], txt = nl ? s.nl : s.ar;
        var li = el("li", "ss-item");
        var head = el("div", "ss-ih");
        head.append(el("strong", "", s.n));
        var a = el("a", "ss-open", T.open + " ↗"); a.href = s.u; a.target = "_blank"; a.rel = "noopener";
        head.append(a);
        li.append(head, el("span", "ss-what", txt[0]), el("p", "ss-how", txt[1]));
        if (s.win && st.os === "mac") li.append(el("p", "ss-warn-s", T.macNote));
        ul.append(li);
      });
      g.append(ul);
      out.append(g);
    });

    var tip = el("div", "ss-box ss-tip"); tip.append(el("h3", "", T.tipH), el("p", "", T.tip));
    var warn = el("div", "ss-box ss-warnb"); warn.append(el("h3", "", T.warnH), el("p", "", T.warn));
    var help = el("div", "ss-box ss-help");
    var hb = el("a", "ss-btn", T.helpBtn); hb.href = T.helpUrl;
    help.append(el("h3", "", T.helpH), el("p", "", T.help), hb);
    out.append(tip, warn, help);
  }

  function build() {
    var f1 = el("div", "ss-q");
    f1.append(el("p", "ss-ql", T.q1));
    var chips = el("div", "ss-chips");
    data.fields.forEach(function (f) {
      var b = el("button", "ss-chip"); b.type = "button"; b.dataset.f = f.id;
      var i = el("i", f.i); i.setAttribute("aria-hidden", "true");
      b.append(i, el("span", "", nl ? f.nl : f.ar));
      b.addEventListener("click", function () { st.f = f.id; save(); render(); });
      chips.append(b);
    });
    f1.append(chips);
    var f2 = el("div", "ss-q ss-qos");
    f2.append(el("p", "ss-ql", T.q2));
    var seg = el("div", "ss-os");
    [["win", T.win], ["mac", T.mac]].forEach(function (o) {
      var b = el("button", "", o[1]); b.type = "button"; b.dataset.os = o[0];
      b.addEventListener("click", function () { st.os = o[0]; save(); render(); });
      seg.append(b);
    });
    f2.append(seg);
    var out = el("div", "ss-out"); out.setAttribute("aria-live", "polite");
    root.append(f1, f2, out);
    render();
  }

  fetch("/assets/student/software.json?v=1").then(function (r) { return r.json(); }).then(function (d) {
    data = d;
    if (h && d.fields.some(function (f) { return f.id === h; })) st.f = h;
    build();
  }).catch(function () {
    root.append(el("p", "notice", nl ? "De gegevens konden niet laden. Probeer het opnieuw." : "ما قدرنا نحمّل البيانات. جرّب كمان مرة."));
  });
  window.addEventListener("hashchange", function () {
    var x = (location.hash || "").slice(1);
    if (data && data.fields.some(function (f) { return f.id === x; })) { st.f = x; render(); }
  });
})();
