/* Motion and small interactions for every page (loaded by site-chrome.js).
   - gentle fade-up for sections and cards as they scroll into view (content above the fold never hides)
   - question screens and results of the tools slide in softly
   - the main number of a tool result counts up
   - thin reading-progress bar on articles (right-to-left in Arabic)
   - "your question is not here?" card under the FAQ that opens the assistant
   Everything is off for visitors who ask for reduced motion, and nothing hides content if this file fails. */
(() => {
  'use strict';
  if (window.__gnMotion) return; window.__gnMotion = 1;
  const doc = document.documentElement;
  const AR = (doc.lang || 'ar').slice(0, 2) !== 'nl';
  const RTL = (doc.dir || getComputedStyle(doc).direction) === 'rtl';
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  const css = `
@keyframes moUp{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
@keyframes moIn{from{opacity:0;transform:translateY(8px) scale(.985)}to{opacity:1;transform:none}}
.mo{opacity:0;transform:translateY(16px);transition:opacity .7s cubic-bezier(.2,.7,.2,1),transform .7s cubic-bezier(.2,.7,.2,1);transition-delay:var(--mo-d,0ms)}
.mo.mo-in{opacity:1;transform:none}
.zk-q,.prq-q,.zk-h,.prq-h{animation:moUp .45s cubic-bezier(.2,.7,.2,1) both}
.zk-opts>*,.prq-opts>*{animation:moIn .42s cubic-bezier(.2,.7,.2,1) both}
.zk-opts>*:nth-child(2),.prq-opts>*:nth-child(2){animation-delay:40ms}.zk-opts>*:nth-child(3),.prq-opts>*:nth-child(3){animation-delay:80ms}
.zk-opts>*:nth-child(4),.prq-opts>*:nth-child(4){animation-delay:120ms}.zk-opts>*:nth-child(5),.prq-opts>*:nth-child(5){animation-delay:160ms}
.zk-opts>*:nth-child(n+6),.prq-opts>*:nth-child(n+6){animation-delay:200ms}
.zk-res>*,.prq-res>*,.sv-big,.mb-adv li{animation:moUp .55s cubic-bezier(.2,.7,.2,1) both}
.zk-res>*:nth-child(2),.prq-res>*:nth-child(2){animation-delay:70ms}.zk-res>*:nth-child(3),.prq-res>*:nth-child(3){animation-delay:140ms}
.zk-res>*:nth-child(4),.prq-res>*:nth-child(4){animation-delay:210ms}.zk-res>*:nth-child(n+5),.prq-res>*:nth-child(n+5){animation-delay:260ms}
.zk-card.best{box-shadow:0 14px 40px rgba(22,128,60,.14)}
.tool-button,.zk-o,.prq-o,.sv-r,.adv-card,.hm-tool,.tt-card,.mb-seg button{transition:transform .18s ease,box-shadow .2s ease,border-color .2s ease,background-color .2s ease}
.tool-button:active,.zk-o:active,.prq-o:active,.sv-r:active,.mb-seg button:active{transform:scale(.98)}
.zk-o:hover,.prq-o:hover,.sv-r:hover{transform:translateY(-1px);box-shadow:0 6px 18px rgba(0,0,0,.06)}
.tt-card:hover,.adv-card:hover,.hm-tool:hover{transform:translateY(-3px)}
:focus-visible{outline:3px solid rgba(0,113,227,.45);outline-offset:3px;border-radius:10px}
.mo-progress{position:fixed;inset-inline:0;top:0;height:3px;z-index:400;pointer-events:none;background:transparent}
.mo-progress i{display:block;height:100%;width:100%;background:linear-gradient(90deg,#0071e3,#16a34a);transform:scaleX(0);transform-origin:${RTL ? 'right' : 'left'} center;transition:transform .12s linear}
.mo-ask{margin:1.6rem 0 .4rem;padding:1.1rem 1.2rem;border-radius:20px;background:linear-gradient(135deg,#eef4fd,#f3fbf6);border:1px solid rgba(0,0,0,.05);display:flex;gap:1rem;align-items:center;justify-content:space-between;flex-wrap:wrap}
.mo-ask b{display:block;font-size:1.08rem;margin-bottom:.15rem}
.mo-ask span{color:var(--muted,#6e6e73);font-size:.95rem}
.mo-ask button,.mo-ask a.tool-button{border:0;border-radius:999px;background:#1d1d1f;color:#fff!important;padding:.7rem 1.2rem;font:inherit;font-weight:700;cursor:pointer;text-decoration:none!important;white-space:nowrap}
.hm-hero{position:relative;isolation:isolate}
.hm-hero::before{content:"";position:absolute;inset:-10% 0 auto;height:120%;z-index:-1;pointer-events:none;background:radial-gradient(40% 45% at 75% 30%,rgba(0,113,227,.10),transparent 70%),radial-gradient(35% 40% at 25% 60%,rgba(22,163,74,.09),transparent 70%);animation:moGlow 18s ease-in-out infinite alternate}
@keyframes moGlow{from{transform:translate3d(0,0,0);opacity:1}to{transform:translate3d(0,3%,0);opacity:.75}}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]) .mo-ask{background:linear-gradient(135deg,#16243a,#132a1d);border-color:rgba(255,255,255,.08)}:root:not([data-theme=light]) .mo-ask button{background:#f5f5f7;color:#1d1d1f!important}}
@media (prefers-reduced-motion: reduce){.mo{opacity:1!important;transform:none!important;transition:none!important}.zk-q,.prq-q,.zk-h,.prq-h,.zk-opts>*,.prq-opts>*,.zk-res>*,.prq-res>*,.sv-big,.mb-adv li{animation:none!important}.hm-hero::before{animation:none}.tool-button,.zk-o,.prq-o,.sv-r,.adv-card,.hm-tool,.tt-card{transition:none}}
@media print{.mo{opacity:1!important;transform:none!important}.mo-progress,.mo-ask{display:none}}`;
  const st = document.createElement('style'); st.id = 'gn-motion-css'; st.textContent = css; document.head.appendChild(st);

  /* 1. fade-up on scroll */
  if (!reduce && 'IntersectionObserver' in window) {
    const SEL = '.reader>section,.reader>h2,.reader>.table-scroll,.reader>figure,.hm-section .hm-wrap>*,.adv-card,.tt-card,.box-rule,.box-tip,.box-open,.st-steps>li,.st-flow>div,.related-guides,.mo-ask';
    const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('mo-in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    const vh = innerHeight;
    const tag = (root) => {
      root.querySelectorAll(SEL).forEach((el) => {
        if (el.classList.contains('mo') || el.closest('.zk-app,.prq,.mb-app,.tool-result,#gids-chat-root')) return;
        const r = el.getBoundingClientRect();
        if (r.top < vh * 0.92) return;               // visible already: never hide it
        const sib = el.parentElement ? [...el.parentElement.children].indexOf(el) : 0;
        if (el.matches('.adv-card,.tt-card,.st-steps>li,.st-flow>div')) el.style.setProperty('--mo-d', Math.min(sib, 6) * 60 + 'ms');
        el.classList.add('mo'); io.observe(el);
      });
    };
    const start = () => tag(document);
    if (document.readyState === 'complete') start(); else addEventListener('load', start, { once: true });
  }

  /* 2. count up the main number of a tool result */
  if (!reduce && 'MutationObserver' in window) {
    const count = (el) => {
      if (el.dataset.moDone) return; el.dataset.moDone = '1';
      const txt = el.textContent, m = txt.match(/[\d.,]+/); if (!m) return;
      const raw = m[0], dec = /[.,]\d{1,2}$/.test(raw) ? raw.match(/[.,](\d{1,2})$/)[1].length : 0;
      const val = parseFloat(raw.replace(/[.,](?=\d{3}\b)/g, '').replace(',', '.')); if (!isFinite(val) || val <= 0) return;
      const sepT = /\d,\d{3}/.test(raw) ? ',' : /\d\.\d{3}/.test(raw) ? '.' : '', sepD = dec ? raw.slice(-dec - 1, -dec) : '';
      const fmt = (v) => { const p = v.toFixed(dec).split('.'); return p[0].replace(/\B(?=(\d{3})+(?!\d))/g, sepT) + (dec ? sepD + p[1] : ''); };
      const t0 = performance.now(), dur = 700;
      const step = (t) => { const k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 3); el.textContent = txt.replace(raw, fmt(val * e)); if (k < 1) requestAnimationFrame(step); else el.textContent = txt; };
      requestAnimationFrame(step);
    };
    new MutationObserver(() => {
      document.querySelectorAll('.zk-card.best .zk-price bdi,.sv-big .sv-c').forEach(count);
    }).observe(document.body, { childList: true, subtree: true });
  }

  /* 3. reading progress on articles */
  const reader = document.querySelector('main .reader');
  if (reader && reader.offsetHeight > innerHeight * 2.2) {
    const bar = document.createElement('div'); bar.className = 'mo-progress'; bar.setAttribute('aria-hidden', 'true'); bar.innerHTML = '<i></i>';
    document.body.appendChild(bar); const i = bar.firstChild; let raf = 0;
    const upd = () => { raf = 0; const r = reader.getBoundingClientRect(), total = r.height - innerHeight; const p = total > 0 ? Math.min(1, Math.max(0, -r.top / total)) : 0; i.style.transform = 'scaleX(' + p + ')'; };
    addEventListener('scroll', () => { if (!raf) raf = requestAnimationFrame(upd); }, { passive: true }); upd();
  }

  /* 4. "question not here?" under the FAQ of guides and tools */
  const faqH = [...document.querySelectorAll('main h2')].find((h) => /أسئلة شائعة|Veelgestelde vragen/.test(h.textContent));
  if (faqH && !document.querySelector('.mo-ask')) {
    const sec = faqH.closest('section') || faqH.parentElement;
    const box = document.createElement('div'); box.className = 'mo-ask';
    box.innerHTML = '<div><b>' + (AR ? 'سؤالك مش موجود هون؟' : 'Staat je vraag er niet bij?') + '</b><span>' + (AR ? 'اسأل المساعد، أو ابعتلنا سؤالك ومنضيفه للصفحة.' : 'Vraag het de assistent of stuur ons je vraag; we vullen de pagina aan.') + '</span></div>'
      + '<button type="button">' + (AR ? 'اسأل سؤالك ✦' : 'Stel je vraag ✦') + '</button>';
    sec.appendChild(box);
    box.querySelector('button').addEventListener('click', () => {
      const l = document.getElementById('gids-chat-launcher');
      if (l) { if (l.getAttribute('aria-expanded') !== 'true') l.click(); setTimeout(() => { const t = document.getElementById('gids-chat-input'); if (t) t.focus(); }, 250); }
      else location.href = (AR ? '' : '/nl') + '/contact.html';
      if (window.gtag) window.gtag('event', 'faq_ask_click');
    });
  }
})();
