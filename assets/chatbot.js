(() => {
  const visitorLoader = document.createElement('script');
  visitorLoader.src = '/assets/visitor-counter.js?v=2';
  visitorLoader.defer = true;
  document.head.appendChild(visitorLoader);
  if (document.getElementById("gids-chat-root")) return;

  const endpoint = "https://gidsnederland.a-alzoubi-07-11.workers.dev/chat";
  const root = document.createElement("div");
  root.id = "gids-chat-root";
  root.innerHTML = `
    <button id="gids-chat-launcher" type="button" aria-expanded="false" aria-controls="gids-chat-panel">
      <span aria-hidden="true" style="display:inline-flex"><svg viewBox="0 0 24 24" width="1.15em" height="1.15em" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.4 8.4 0 0 1-12.3 7.4L3 20.5l1.7-5.2A8.4 8.4 0 1 1 21 11.5z"/></svg></span><span class="gids-chat-launch-label"></span>
    </button>
    <section id="gids-chat-panel" role="dialog" aria-label="Gids Nederland chat" hidden>
      <header class="gids-chat-head">
        <div><strong class="gids-chat-title"></strong><small class="gids-chat-subtitle"></small></div>
        <button id="gids-chat-close" type="button" aria-label="Close chat">×</button>
      </header>
      <div id="gids-chat-messages" role="log" aria-live="polite"></div>
      <div class="gids-chat-privacy"></div>
      <form id="gids-chat-form">
        <textarea id="gids-chat-input" rows="1" maxlength="1500"></textarea>
        <button id="gids-chat-send" type="submit"></button>
      </form>
    </section>`;
  document.body.appendChild(root);

  const style = document.createElement("style");
  style.textContent = `
    #gids-chat-root{--gc:#147d64;--gc-dark:#0c654f;--gc-border:#e5e7eb;--gc-text:#17202a;--gc-muted:#64748b;position:fixed;z-index:2147483000;inset-inline-end:20px;inset-block-end:calc(20px + env(safe-area-inset-bottom));font-family:var(--ap-font,system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif);color:var(--gc-text);direction:inherit}
    #gids-chat-root *{box-sizing:border-box}
    #gids-chat-launcher{display:flex;align-items:center;gap:9px;border:0;border-radius:999px;background:var(--gc);color:#fff;padding:13px 19px;font:700 15px inherit;box-shadow:0 8px 28px #0f172a33;cursor:pointer}
    #gids-chat-launcher:hover{background:var(--gc-dark)}
    #gids-chat-launcher span:first-child{font-size:19px}
    #gids-chat-panel{position:absolute;inset-inline-end:0;inset-block-end:64px;width:min(370px,calc(100vw - 28px));height:min(520px,calc(100dvh - 110px));background:#fff;border:1px solid var(--gc-border);border-radius:20px;box-shadow:0 18px 60px #0f172a30;overflow:hidden;display:flex;flex-direction:column}
    #gids-chat-panel[hidden]{display:none}
    .gids-chat-head{display:flex;align-items:center;justify-content:space-between;gap:12px;background:var(--gc);color:#fff;padding:15px 17px}
    .gids-chat-head strong,.gids-chat-head small{display:block}
    .gids-chat-head strong{font-size:15px}
    .gids-chat-head small{font-size:12px;opacity:.86;margin-top:3px}
    #gids-chat-close{background:transparent;border:0;color:#fff;font-size:28px;line-height:1;cursor:pointer}
    #gids-chat-messages{flex:1;overflow-y:auto;padding:14px;display:flex;flex-direction:column;gap:10px;background:#f8fafc}
    .gids-chat-message{max-width:88%;padding:10px 12px;border-radius:15px;white-space:pre-wrap;overflow-wrap:anywhere;font-size:14px;line-height:1.55}
    .gids-chat-message.bot{align-self:flex-start;background:#fff;border:1px solid var(--gc-border);border-end-start-radius:5px}
    .gids-chat-message.user{align-self:flex-end;background:#e4f4ee;border-end-end-radius:5px}
    .gids-chat-message a{color:#0b5e49;text-decoration:underline;overflow-wrap:anywhere}
    .gids-chat-related{margin-top:8px;padding-top:8px;border-top:1px solid var(--gc-border);white-space:normal}
    .gids-chat-related strong{display:block;font-size:12.5px;color:var(--gc-muted);margin-bottom:2px}
    .gids-chat-related ul{margin:0;padding-inline-start:18px}
    .gids-chat-related li{margin:3px 0}
    .gids-chat-privacy{padding:7px 13px 0;color:var(--gc-muted);font-size:10px;line-height:1.4;background:#fff}
    #gids-chat-form{display:flex;align-items:flex-end;gap:8px;padding:10px 12px 12px;background:#fff}
    #gids-chat-input{flex:1;resize:none;max-height:90px;border:1px solid var(--gc-border);border-radius:12px;padding:10px 11px;font:14px inherit;line-height:1.4;outline:none}
    #gids-chat-input:focus{border-color:var(--gc)}
    #gids-chat-send{border:0;border-radius:11px;background:var(--gc);color:#fff;padding:10px 13px;font:700 13px inherit;cursor:pointer;min-height:40px}
    #gids-chat-send:disabled{opacity:.55;cursor:wait}
    #gids-chat-launcher{font-family:inherit;font-weight:700;font-size:14px;min-height:48px}
    #gids-chat-close{min-width:44px;min-height:44px}
    #gids-chat-input{min-width:0}
    #gids-chat-send{font-family:inherit;font-weight:700;font-size:13px}
    @media(max-width:700px){
      #gids-chat-root{inset-inline-end:12px;inset-block-end:calc(12px + env(safe-area-inset-bottom))}
      #gids-chat-launcher{width:54px;height:54px;min-height:54px;padding:0;justify-content:center;border-radius:50%;box-shadow:0 8px 26px #0f172a40}
      #gids-chat-launcher .gids-chat-launch-label{display:none}
      #gids-chat-launcher span:first-child{font-size:23px}
      #gids-chat-root[data-open="true"] #gids-chat-launcher{visibility:hidden}
      #gids-chat-panel{position:fixed;inset:auto 0 var(--gc-keyboard,0px) 0;width:100vw;max-width:100vw;height:min(650px,calc(var(--gc-viewport-height,100dvh) - 8px));max-height:calc(var(--gc-viewport-height,100dvh) - 8px);border-radius:22px 22px 0 0;box-shadow:0 -12px 44px #0f172a30}
      .gids-chat-head{padding:12px 16px}
      #gids-chat-messages{min-height:0}
      #gids-chat-form{padding:10px 12px calc(12px + env(safe-area-inset-bottom))}
      #gids-chat-input{font-size:16px;min-height:44px}
      #gids-chat-send{min-height:44px;font-size:14px}
    }
  `;
  document.head.appendChild(style);

  const $ = (selector) => root.querySelector(selector);
  const launcher = $("#gids-chat-launcher");
  const panel = $("#gids-chat-panel");
  const feed = $("#gids-chat-messages");
  const form = $("#gids-chat-form");
  const input = $("#gids-chat-input");
  const send = $("#gids-chat-send");
  const history = [];

  function uiLang() {
    const stored = (() => { try { return localStorage.getItem("mbo_site_lang"); } catch (_) { return ""; } })();
    const l = (document.documentElement.lang || stored || "ar").slice(0, 2).toLowerCase();
    return l === "nl" || l === "en" ? l : "ar";
  }
  const t = (nl, ar, en) => ({ nl, ar, en })[uiLang()];
  const welcomeText = () => t(
    "Welkom! Stel je vraag in het Nederlands of Arabisch. Antwoorden zijn automatisch en geen juridisch of financieel advies; controleer belangrijke informatie altijd bij de officiële bron.",
    "أهلاً بك! اسأل بالعربية أو الهولندية. الردود آلية وليست استشارة قانونية أو مالية؛ تحقّق من المعلومات المهمة دائماً عبر المصدر الرسمي.",
    "Welcome! Ask your question in English, Dutch or Arabic. Answers are automated and are not legal or financial advice; always check important information with the official source.");

  function localize() {
    root.lang = uiLang();
    root.dir = t("ltr", "rtl", "ltr");
    panel.setAttribute("aria-label", t("Gids Nederland chat", "محادثة مساعد Gids Nederland", "Gids Nederland chat"));
    launcher.setAttribute("aria-label", t("Chat openen", "افتح المحادثة", "Open chat"));
    const welcome = feed.querySelector("[data-gids-welcome]");
    if (welcome) welcome.textContent = welcomeText();
    $(".gids-chat-launch-label").textContent = t("Chat met ons", "اسأل المساعد", "Ask the assistant");
    $(".gids-chat-title").textContent = t("Gids Nederland assistent", "مساعد Gids Nederland", "Gids Nederland assistant");
    $(".gids-chat-subtitle").textContent = t("Vragen over Nederland? Stel ze hier.", "اسأل عن الدراسة والحياة في هولندا", "Questions about the Netherlands? Ask here.");
    $(".gids-chat-privacy").textContent = t("De chat wordt naar Cloudflare AI gestuurd. Deel geen persoonlijke gegevens.", "تُرسل رسالتك إلى Cloudflare AI. لا ترسل بيانات شخصية.", "Your message is sent to Cloudflare AI. Do not share personal data.");
    $("#gids-chat-close").setAttribute("aria-label", t("Chat sluiten", "إغلاق المحادثة", "Close chat"));
    input.placeholder = t("Typ je vraag…", "اكتب سؤالك هنا…", "Type your question…");
    send.textContent = t("Verstuur", "إرسال", "Send");
  }

  // Replies are plain text; only real http(s) links in the reply become clickable (no generated links).
  function linkify(text) {
    const frag = document.createDocumentFragment();
    const re = /(https?:\/\/[^\s<>"'()]+[^\s<>"'().,،؛:!?])|((?:^|\s)(\/(?:(?:nl|en)\/)?(?:articles|calculators|categories)\/[a-z0-9-]+\.html|\/beroep\/|\/cv\.html|\/tools\.html))/g;
    let last = 0, m;
    while ((m = re.exec(text))) {
      const url = m[1] || m[3], start = m[1] ? m.index : m.index + m[2].indexOf(url);
      frag.append(text.slice(last, start));
      const a = document.createElement("a");
      a.href = url; a.textContent = url.replace(/^https?:\/\/(www\.)?/, "");
      if (/^https?:/.test(url) && !/^https:\/\/gidsnederland\.nl\//.test(url)) { a.target = "_blank"; a.rel = "noopener noreferrer"; }
      frag.append(a);
      last = start + url.length;
    }
    frag.append(text.slice(last));
    return frag;
  }
  function addMessage(text, who) {
    const item = document.createElement("div");
    item.className = "gids-chat-message " + who;
    if (who === "bot") item.append(linkify(text)); else item.textContent = text;
    feed.appendChild(item);
    feed.scrollTop = feed.scrollHeight;
    return item;
  }
  // Guides from the site's own search index (real pages only), shown under answers and when the assistant fails.
  function loadSearch() {
    if (window.SiteSearch) return window.SiteSearch.load();
    return new Promise((ok, fail) => { const s = document.createElement("script"); s.src = "/assets/site-search.js?v=3"; s.onload = ok; s.onerror = fail; document.head.append(s); })
      .then(() => window.SiteSearch.load());
  }
  async function related(question, box, title) {
    try {
      await loadSearch();
      const res = window.SiteSearch.search(question, uiLang(), 3).results;
      if (!res.length) return false;
      const wrap = document.createElement("div");
      wrap.className = "gids-chat-related";
      if (title) { const h = document.createElement("strong"); h.textContent = title; wrap.append(h); }
      const ul = document.createElement("ul");
      res.forEach(r => { const li = document.createElement("li"), a = document.createElement("a"); a.href = r.u; a.textContent = r.t; li.append(a); ul.append(li); });
      wrap.append(ul); box.append(wrap); feed.scrollTop = feed.scrollHeight;
      return true;
    } catch (_) { return false; }
  }
  const TIMEOUT_MS = 30000;
  async function ask(messages) {
    let lastErr;
    for (let attempt = 0; attempt < 2; attempt++) {          // one quiet retry for network errors and 5xx
      const ctl = new AbortController(), timer = setTimeout(() => ctl.abort(), TIMEOUT_MS);
      try {
        const response = await fetch(endpoint, { method: "POST", headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ messages }), signal: ctl.signal });
        let data = {}; try { data = await response.json(); } catch (_) {}
        if (response.ok && data.reply) return data.reply;
        lastErr = { code: response.status === 429 ? "busy" : response.status >= 500 ? "server" : "refused", status: response.status };
        if (response.status < 500) break;
      } catch (e) {
        lastErr = { code: e.name === "AbortError" ? "timeout" : "network" };
        if (e.name === "AbortError") break;
      } finally { clearTimeout(timer); }
    }
    // technical code only, never the message text
    console.warn("Gids chat unavailable:", lastErr.code, lastErr.status || "");
    throw lastErr;
  }

  localize();
  addMessage(welcomeText(), "bot");

  feed.firstElementChild?.setAttribute("data-gids-welcome", "");
  const langObserver = new MutationObserver(localize);
  langObserver.observe(document.documentElement, { attributes: true, attributeFilter: ["lang"] });

  launcher.addEventListener("click", () => {
    const open = panel.hidden;
    panel.hidden = !open;
    launcher.setAttribute("aria-expanded", String(open));
    root.dataset.open = String(open);
    if (open && window.innerWidth > 700) input.focus();
  });
  $("#gids-chat-close").addEventListener("click", () => {
    panel.hidden = true;
    launcher.setAttribute("aria-expanded", "false");
    root.dataset.open = "false";
    launcher.focus();
  });

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const text = input.value.trim();
    if (!text || send.disabled) return;
    input.value = "";
    input.style.height = "auto";
    history.push({ role: "user", content: text });
    addMessage(text, "user");
    send.disabled = true;
    send.textContent = "…";

    const pending = document.createElement("div");
    pending.className = "gids-chat-message bot";
    pending.textContent = t("Even zoeken…", "لحظة، أجهز الإجابة…", "One moment…");
    feed.appendChild(pending);
    feed.scrollTop = feed.scrollHeight;

    try {
      const reply = await ask(history.slice(-8));
      pending.remove();
      history.push({ role: "assistant", content: reply });
      const msg = addMessage(reply, "bot");
      const context = history.filter(m => m.role === "user").slice(-2).map(m => m.content).join(" ");
      related(context, msg, t("Gidsen op deze site:", "أدلة من الموقع:", "Guides on this site:"));
    } catch (err) {
      history.pop();   // a failed question must not stay in the history (two user turns in a row break the next request)
      const why = {
        timeout: ["De assistent reageert nu te traag.", "المساعد يتأخر في الرد الآن.", "The assistant is responding too slowly."],
        busy: ["De assistent is nu druk.", "المساعد مشغول الآن.", "The assistant is busy."],
        network: ["Geen verbinding met de assistent.", "لا يوجد اتصال بالمساعد.", "No connection to the assistant."],
      }[err && err.code] || ["De assistent kan nu niet antwoorden.", "تعذّر الحصول على رد من المساعد الآن.", "The assistant cannot answer right now."];
      pending.textContent = t(why[0] + " Probeer het later opnieuw. Misschien helpt een van deze gidsen:", why[1] + " حاول بعد قليل. قد يفيدك أحد هذه الأدلة:", why[2] + " Try again later. One of these guides may help:");
      const found = await related(text, pending, "");
      if (!found) {
        const a = document.createElement("a");
        a.href = t("/nl/articles.html", "/articles.html", "/en/articles.html");
        a.textContent = t("Alle gidsen bekijken", "تصفح كل الأدلة", "See all guides");
        pending.append(document.createElement("br"), a);
      }
    } finally {
      send.disabled = false;
      send.textContent = t("Verstuur", "إرسال", "Send");
      input.focus();
    }
  });

  function updateViewport() {
    const viewport = window.visualViewport;
    if (!viewport) return;
    const occluded = Math.max(0, Math.round(window.innerHeight - viewport.height - viewport.offsetTop));
    root.style.setProperty("--gc-keyboard", (occluded > 150 ? occluded : 0) + "px");
    root.style.setProperty("--gc-viewport-height", Math.round(viewport.height) + "px");
  }
  window.visualViewport?.addEventListener("resize", updateViewport);
  window.visualViewport?.addEventListener("scroll", updateViewport);
  updateViewport();

  document.addEventListener("keydown", e => { if (e.key === "Escape" && !panel.hidden) $("#gids-chat-close").click(); });

  input.addEventListener("input", () => {
    input.style.height = "auto";
    input.style.height = Math.min(input.scrollHeight, 90) + "px";
  });
})();
