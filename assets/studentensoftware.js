/* «عدّة الطالب / Studentensoftware per studie»
   One tap on a study field (or a search) shows every program needed and the legal way to get it.
   Students can add programs to a request ("اطلب") that reaches the site owner by e-mail or WhatsApp.
   Data: /assets/student/software.json. Field lives in the URL hash (#it, #design…). */
(function () {
  "use strict";
  var root = document.querySelector("#studentensoftware .ss-app");
  if (!root) return;
  var lg = (document.documentElement.lang || "").slice(0, 2), nl = lg === "nl", en = lg === "en";
  var T = nl ? {
    find: "Zoek een programma (bijv. SolidWorks, SPSS, Photoshop)…", q1: "Of kies je studie", q2: "Je laptop", win: "Windows", mac: "Mac",
    free: "gratis", disc: "met korting", need: "programma's voor jouw studie", found: "gevonden",
    g: { school: "Via je school", edu: "Gratis voor studenten (verificatie met schoolmail)", disc: "Studentenkorting bij de maker", surf: "Met studentenkorting via SURFspot", free: "Gratis voor iedereen" },
    open: "Officiële pagina", macNote: "Draait alleen op Windows.", winNote: "Alleen voor Mac.",
    add: "+ Hulp vragen", added: "✓ In je aanvraag",
    none: "Staat je programma er niet bij? Vraag het aan, dan zoeken we de beste legale route voor je.", askThis: "Vraag dit programma aan",
    tipH: "Eerst dit", tip: "Kijk eerst op de IT-pagina van je school (zoek op «software studenten»): veel programma's krijg je daar gratis. Wat je school niet geeft, haal je met korting via SURFspot met je schoolaccount.",
    warnH: "Let op", warn: "Goedkope licentiesleutels of activatietools (cracks) zijn illegaal en bevatten vaak malware die je wachtwoorden en bankgegevens steelt. Gebruik alleen de officiële routes.",
    bar: function (n) { return n + (n === 1 ? " programma" : " programma's") + " in je aanvraag"; }, barGo: "Aanvraag versturen",
    reqH: "Je aanvraag", reqSub: "We helpen je met installeren, activeren via je schoolaccount of het vinden van een legale licentie. We reageren zo snel mogelijk.",
    name: "Je naam", contact: "Telefoon (WhatsApp) of e-mail", school: "School of opleiding (optioneel)",
    needL: "Wat heb je nodig?", needs: ["Installeren en instellen", "Een licentie", "Allebei"], note: "Opmerking (optioneel)",
    other: "Ander programma (optioneel)", progs: "Programma's", empty: "Kies minstens één programma met «+ Hulp vragen» of typ het hieronder.",
    sendMail: "Verstuur per e-mail", sendWa: "Verstuur via WhatsApp", copy: "Kopieer aanvraag", copied: "Gekopieerd", clear: "Leegmaken",
    missing: "Vul je naam en telefoon of e-mail in.", privacy: "Je gegevens gaan alleen naar ons, via je eigen mail- of WhatsApp-app. We slaan niets op de website op.",
    subj: "Aanvraag studentensoftware", hello: "Hallo Gids Nederland, ik wil graag hulp met:"
  } : en ? {
    find: "Search for a program (e.g. SolidWorks, SPSS, Photoshop)…", q1: "Or choose your study", q2: "Your laptop", win: "Windows", mac: "Mac",
    free: "free", disc: "discounted", need: "programs for your study", found: "found",
    g: { school: "Through your school", edu: "Free for students (verify with your school email)", disc: "Student discount from the maker", surf: "With student discount via SURFspot", free: "Free for everyone" },
    open: "Official page", macNote: "Runs on Windows only.", winNote: "Mac only.",
    add: "+ Ask for help", added: "✓ In your request",
    none: "Your program is not listed? Ask for it and we will find the best legal route for you.", askThis: "Request this program",
    tipH: "First this", tip: "First check your school's IT page (search for \"software studenten\"): you get many programs there for free. What your school does not provide, you get at a discount via SURFspot with your school account.",
    warnH: "Careful", warn: "Cheap licence keys or activation tools (cracks) are illegal and often contain malware that steals your passwords and bank details. Use only the official routes.",
    bar: function (n) { return n + (n === 1 ? " program" : " programs") + " in your request"; }, barGo: "Send request",
    reqH: "Your request", reqSub: "We help you install, activate through your school account or find a legal licence. We reply as soon as possible.",
    name: "Your name", contact: "Phone (WhatsApp) or email", school: "School or course (optional)",
    needL: "What do you need?", needs: ["Install and set up", "A licence", "Both"], note: "Note (optional)",
    other: "Other program (optional)", progs: "Programs", empty: "Choose at least one program with \"+ Ask for help\" or type it below.",
    sendMail: "Send by email", sendWa: "Send via WhatsApp", copy: "Copy request", copied: "Copied", clear: "Clear",
    missing: "Enter your name and phone or email.", privacy: "Your details go only to us, through your own email or WhatsApp app. We store nothing on the website.",
    subj: "Student software request", hello: "Hello Gids Nederland, I would like help with:"
  } : {
    find: "دوّر على برنامج (متل SolidWorks أو SPSS أو Photoshop)…", q1: "أو اختار اختصاصك", q2: "لابتوبك", win: "ويندوز", mac: "ماك",
    free: "ببلاش", disc: "بخصم", need: "", found: "لقيناهم",
    g: { school: "عن طريق مدرستك أو جامعتك", edu: "ببلاش للطلاب (تحقّق بإيميل المدرسة)", disc: "بخصم طلابي من الشركة نفسها", surf: "بخصم طلابي من SURFspot", free: "مجاني للكل" },
    open: "الصفحة الرسمية", macNote: "بيشتغل على ويندوز بس.", winNote: "للماك بس.",
    add: "+ اطلب مساعدة", added: "✓ بطلبك",
    none: "برنامجك مش موجود؟ اطلبه ومنلاقيلك أحسن طريقة قانونية تاخده فيها.", askThis: "اطلب هالبرنامج",
    tipH: "أول خطوة", tip: "فوت على صفحة الـ IT بمدرستك (دوّر على «software studenten»): كتير برامج بتاخدها من هونيك ببلاش. واللي ما بتعطيك ياه مدرستك، بتاخده بخصم من SURFspot بحساب المدرسة.",
    warnH: "انتبه", warn: "المفاتيح الرخيصة وبرامج التفعيل (الكراك) غير قانونية، وكتير منها فيها فيروسات بتسرق كلمات السر وحساب البنك. استعمل بس الطرق الرسمية.",
    bar: function (n) { return n === 1 ? "برنامج واحد بطلبك" : n === 2 ? "برنامجين بطلبك" : n + (n <= 10 ? " برامج" : " برنامج") + " بطلبك"; }, barGo: "ابعت الطلب",
    reqH: "طلبك", reqSub: "منساعدك تركّب البرامج، أو تفعّلها بحساب مدرستك، أو تلاقي رخصة قانونية. منرد عليك بأسرع وقت.",
    name: "اسمك", contact: "رقمك (واتساب) أو إيميلك", school: "مدرستك أو اختصاصك (اختياري)",
    needL: "شو بدك؟", needs: ["تركيب وتجهيز", "رخصة", "الاتنين"], note: "ملاحظة (اختياري)",
    other: "برنامج تاني (اختياري)", progs: "البرامج", empty: "اختار برنامج واحد على الأقل بزر «+ اطلب مساعدة» أو اكتبه تحت.",
    sendMail: "ابعت بالإيميل", sendWa: "ابعت بواتساب", copy: "انسخ الطلب", copied: "انتسخ", clear: "فضّي الطلب",
    missing: "اكتب اسمك ورقمك أو إيميلك.", privacy: "معلوماتك بتوصلنا إحنا بس، من تطبيق الإيميل أو الواتساب تبعك. الموقع ما بيحفظ شي.",
    subj: "طلب برامج طالب", hello: "مرحبا دليل هولندا، بدي مساعدة بـ:"
  };
  var ORDER = ["school", "edu", "disc", "surf", "free"];
  var KEY = "gn-ss-v2";
  var data = null;
  var st = { f: "all", os: "win", q: "", cart: [] };
  try { var s = JSON.parse(localStorage.getItem(KEY) || "{}"); if (s.f) st.f = s.f; if (s.os) st.os = s.os; if (Array.isArray(s.cart)) st.cart = s.cart; } catch (e) {}
  var h = (location.hash || "").slice(1);

  function el(tag, cls, txt) { var e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; }
  function norm(x) { return (x || "").toLowerCase().replace(/[ً-ْ]/g, "").replace(/[أإآ]/g, "ا").replace(/ة/g, "ه").replace(/[^a-z0-9؀-ۿ]+/g, " ").trim(); }
  function save() {
    try { localStorage.setItem(KEY, JSON.stringify({ f: st.f, os: st.os, cart: st.cart })); } catch (e) {}
  }
  function setHash() { if (history.replaceState) history.replaceState(null, "", st.f === "all" ? location.pathname : "#" + st.f); }
  function inCart(id) { return st.cart.indexOf(id) > -1; }
  function toggle(id) { if (inCart(id)) st.cart.splice(st.cart.indexOf(id), 1); else st.cart.push(id); save(); render(); renderReq(); }

  function card(x) {
    var s = data.software[x], txt = nl ? s.nl : en ? s.en : s.ar;
    var li = el("li", "ss-item");
    var head = el("div", "ss-ih");
    head.append(el("strong", "", s.n));
    var a = el("a", "ss-open", T.open + " ↗"); a.href = s.u; a.target = "_blank"; a.rel = "noopener";
    head.append(a);
    li.append(head, el("span", "ss-what", txt[0]), el("p", "ss-how", txt[1]));
    if (s.win && st.os === "mac") li.append(el("p", "ss-warn-s", T.macNote));
    if (s.mac && st.os === "win") li.append(el("p", "ss-warn-s", T.winNote));
    var b = el("button", "ss-add" + (inCart(x) ? " on" : ""), inCart(x) ? T.added : T.add);
    b.type = "button"; b.setAttribute("aria-pressed", inCart(x) ? "true" : "false");
    b.addEventListener("click", function () { toggle(x); });
    li.append(b);
    return li;
  }

  function groups(out, ids) {
    ORDER.forEach(function (r) {
      var list = ids.filter(function (x) { return data.software[x].r === r; });
      if (!list.length) return;
      var g = el("section", "ss-g ss-r-" + r);
      g.append(el("h3", "", T.g[r]));
      var ul = el("ul", "ss-list");
      list.forEach(function (x) { ul.append(card(x)); });
      g.append(ul);
      out.append(g);
    });
  }

  function summary(out, ids, label) {
    var nFree = ids.filter(function (x) { var r = data.software[x].r; return r === "school" || r === "edu" || r === "free"; }).length;
    var sum = el("div", "ss-sum"), big = el("p", "ss-big");
    big.append(el("b", "", String(ids.length)), document.createTextNode(" " + label + " — "),
      el("strong", "ss-free", nFree + " " + T.free), document.createTextNode(" · "),
      el("strong", "ss-disc", (ids.length - nFree) + " " + T.disc));
    sum.append(big);
    out.append(sum);
  }

  function render() {
    var out = root.querySelector(".ss-out");
    out.textContent = "";
    var q = norm(st.q);
    root.querySelectorAll(".ss-os button").forEach(function (b) { var on = b.dataset.os === st.os; b.classList.toggle("on", on); b.setAttribute("aria-pressed", on ? "true" : "false"); });
    if (q) {
      root.querySelectorAll(".ss-chip").forEach(function (b) { b.setAttribute("aria-pressed", "false"); });
      var hits = Object.keys(data.software).filter(function (x) {
        var s = data.software[x];
        return norm(s.n + " " + s.ar.join(" ") + " " + s.nl.join(" ") + " " + (s.en || []).join(" ")).indexOf(q) > -1;
      });
      if (hits.length) { summary(out, hits, T.found); groups(out, hits); }
      var none = el("div", "ss-box ss-none");
      none.append(el("p", "", T.none));
      var ask = el("button", "ss-btn", T.askThis); ask.type = "button";
      ask.addEventListener("click", function () {
        var o = root.querySelector("#ssOther"); if (o) o.value = st.q;
        root.querySelector(".ss-req").scrollIntoView({ behavior: "smooth", block: "start" });
      });
      none.append(ask);
      out.append(none);
      bar();
      return;
    }
    var fld = data.fields.filter(function (f) { return f.id === st.f; })[0] || data.fields[0];
    var ids = data.fields[0].sw.slice();
    if (fld.id !== "all") fld.sw.forEach(function (x) { if (ids.indexOf(x) < 0) ids.push(x); });
    var winOnly = ids.some(function (x) { return data.software[x].win; });
    if (st.os === "mac" && winOnly && ids.indexOf("parallels") < 0) ids.push("parallels");
    root.querySelectorAll(".ss-chip").forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.f === fld.id ? "true" : "false"); });
    var label = nl || en ? T.need : ((ids.length >= 3 && ids.length <= 10 ? "برامج" : "برنامج") + " لاختصاصك");
    summary(out, ids, label);
    groups(out, ids);
    var tip = el("div", "ss-box ss-tip"); tip.append(el("h3", "", T.tipH), el("p", "", T.tip));
    var warn = el("div", "ss-box ss-warnb"); warn.append(el("h3", "", T.warnH), el("p", "", T.warn));
    out.append(tip, warn);
    bar();
  }

  function bar() {
    var b = root.querySelector(".ss-bar");
    var n = st.cart.length;
    b.hidden = !n;
    if (n) b.querySelector("span").textContent = T.bar(n);
  }

  function message() {
    var f = root.querySelector(".ss-req form");
    var names = st.cart.map(function (x) { return data.software[x].n; });
    var other = f.other.value.trim(); if (other) names.push(other);
    var lines = [T.hello, ""];
    names.forEach(function (n) { lines.push("• " + n); });
    lines.push("", T.needL + " " + T.needs[+f.need.value], T.name + ": " + f.nm.value.trim(), T.contact + ": " + f.ct.value.trim());
    if (f.sc.value.trim()) lines.push(T.school + ": " + f.sc.value.trim());
    lines.push((nl || en ? "Laptop: " : "اللابتوب: ") + (st.os === "mac" ? T.mac : T.win));
    if (f.nt.value.trim()) lines.push(T.note + ": " + f.nt.value.trim());
    return { ok: names.length > 0, text: lines.join("\n") };
  }

  function renderReq() {
    var list = root.querySelector(".ss-picked");
    if (!list) return;
    list.textContent = "";
    if (!st.cart.length) { list.append(el("li", "ss-empty", T.empty)); return; }
    st.cart.forEach(function (x) {
      var li = el("li", "ss-pick"); li.append(el("span", "", data.software[x].n));
      var rm = el("button", "", "×"); rm.type = "button"; rm.setAttribute("aria-label", "remove " + data.software[x].n);
      rm.addEventListener("click", function () { toggle(x); });
      li.append(rm); list.append(li);
    });
  }

  function buildReq() {
    var sec = el("section", "ss-req"); sec.id = "ss-request";
    sec.append(el("h3", "", T.reqH), el("p", "ss-reqsub", T.reqSub));
    sec.append(el("p", "ss-ql", T.progs));
    sec.append(el("ul", "ss-picked"));
    var f = document.createElement("form"); f.noValidate = true;
    function field(label, name, type, req) {
      var l = el("label", "ss-f"); l.append(el("span", "", label));
      var i = type === "area" ? document.createElement("textarea") : document.createElement("input");
      if (type !== "area") i.type = type; i.name = name; if (name === "other") i.id = "ssOther";
      if (type === "area") i.rows = 2;
      if (name !== "ct" && type !== "area") i.dir = "auto";
      if (req) i.required = true;
      l.append(i); return l;
    }
    f.append(field(T.other, "other", "text"));
    var row = el("div", "ss-frow");
    row.append(field(T.name, "nm", "text", true), field(T.contact, "ct", "text", true));
    f.append(row, field(T.school, "sc", "text"));
    var fs = el("fieldset", "ss-need"); fs.append(el("legend", "", T.needL));
    T.needs.forEach(function (t, i) {
      var l = el("label"); var r = document.createElement("input"); r.type = "radio"; r.name = "need"; r.value = String(i); if (i === 0) r.checked = true;
      l.append(r, el("span", "", t)); fs.append(l);
    });
    f.append(fs, field(T.note, "nt", "area"));
    var err = el("p", "ss-err"); err.hidden = true; err.setAttribute("role", "alert");
    var acts = el("div", "ss-acts");
    var c = data.contact || {};
    function go(kind) {
      var m = message();
      if (!m.ok) { err.textContent = T.empty; err.hidden = false; return; }
      if (!f.nm.value.trim() || !f.ct.value.trim()) { err.textContent = T.missing; err.hidden = false; return; }
      err.hidden = true;
      try { if (window.gtag) window.gtag("event", "student_software_request", { items: st.cart.length, via: kind }); } catch (e) {}
      if (kind === "mail") location.href = "mailto:" + c.email + "?subject=" + encodeURIComponent(T.subj) + "&body=" + encodeURIComponent(m.text);
      else if (kind === "wa") window.open("https://wa.me/" + c.whatsapp + "?text=" + encodeURIComponent(m.text), "_blank", "noopener");
      else if (navigator.clipboard) navigator.clipboard.writeText(m.text).then(function () { cp.textContent = T.copied; setTimeout(function () { cp.textContent = T.copy; }, 1800); });
    }
    if (c.whatsapp) { var wa = el("button", "ss-btn ss-wa", T.sendWa); wa.type = "button"; wa.addEventListener("click", function () { go("wa"); }); acts.append(wa); }
    var ml = el("button", "ss-btn", T.sendMail); ml.type = "button"; ml.addEventListener("click", function () { go("mail"); });
    var cp = el("button", "ss-btn2", T.copy); cp.type = "button"; cp.addEventListener("click", function () { go("copy"); });
    var cl = el("button", "ss-btn2", T.clear); cl.type = "button"; cl.addEventListener("click", function () { st.cart = []; save(); render(); renderReq(); });
    acts.append(ml, cp, cl);
    f.append(err, acts, el("p", "ss-privacy", T.privacy));
    sec.append(f);
    return sec;
  }

  function build() {
    var search = el("div", "ss-search");
    var inp = el("input", "ss-find"); inp.type = "search"; inp.placeholder = T.find; inp.setAttribute("aria-label", T.find); inp.autocomplete = "off";
    inp.addEventListener("input", function () { st.q = inp.value; render(); });
    search.append(inp);
    var f1 = el("div", "ss-q");
    f1.append(el("p", "ss-ql", T.q1));
    var chips = el("div", "ss-chips");
    data.fields.forEach(function (f) {
      var b = el("button", "ss-chip"); b.type = "button"; b.dataset.f = f.id;
      var i = el("i", f.i); i.setAttribute("aria-hidden", "true");
      b.append(i, el("span", "", nl ? f.nl : en ? f.en : f.ar));
      b.addEventListener("click", function () { st.f = f.id; st.q = ""; inp.value = ""; save(); setHash(); render(); });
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
    var br = el("div", "ss-bar"); br.hidden = true;
    var go = el("a", "ss-btn", T.barGo); go.href = "#ss-request";
    br.append(el("span"), go);
    var req = buildReq();
    root.append(search, f1, f2, out, req, br);
    if ("IntersectionObserver" in window) new IntersectionObserver(function (e) { br.classList.toggle("ss-off", e[0].isIntersecting); }).observe(req);
    render(); renderReq();
  }

  fetch("/assets/student/software.json?v=4").then(function (r) { return r.json(); }).then(function (d) {
    data = d;
    st.cart = st.cart.filter(function (x) { return d.software[x]; });
    if (h && d.fields.some(function (f) { return f.id === h; })) st.f = h;
    build();
  }).catch(function () {
    root.append(el("p", "notice", nl ? "De gegevens konden niet laden. Probeer het opnieuw." : en ? "The data could not be loaded. Please try again." : "ما قدرنا نحمّل البيانات. جرّب كمان مرة."));
  });
  window.addEventListener("hashchange", function () {
    var x = (location.hash || "").slice(1);
    if (data && data.fields.some(function (f) { return f.id === x; })) { st.f = x; st.q = ""; var i = root.querySelector(".ss-find"); if (i) i.value = ""; render(); }
  });
})();
