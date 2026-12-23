#!/usr/bin/env python3
"""Build the link-in-bio pages /links/, /nl/links/ and /en/links/ (the TikTok landing page).

Tools come first and are read from assets/tools-menu.json, so tools/tool_tiles.py keeps them current.
Edit LINKS below and run the script again. The page is noindex (a link list is
thin content for search) but follow, so the links still pass through.
"""
import html, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[2]
ICON = {
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
    "doc": '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>',
    "tools": '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 7h8M8 11h2M12 11h2M16 11h0M8 15h2M12 15h2M8 19h8"/>',
    "book": '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5"/>',
    "play": '<rect x="3" y="5" width="18" height="14" rx="4"/><path d="M10 9.5v5l4.5-2.5z"/>',
    "music": '<path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/>',
    "camera": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17.5 6.5h0"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0M16 4.5a3.5 3.5 0 0 1 0 7M18 14.5a6.5 6.5 0 0 1 3.5 5.5"/>',
    "work": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/>',
    "tag": '<path d="M3 12V4a1 1 0 0 1 1-1h8l9 9-9 9z"/><circle cx="8" cy="8" r="1.5"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
}
GO = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>'

# (section, icon, url (ar, nl, en), title (ar, nl, en), sub (ar, nl, en), main)
LINKS = [
    ("main", "globe", ("/", "/nl/", "/en/"), ("دليل هولندا بالعربية", "Gids Nederland", "Gids Nederland website"),
     ("أدلة عن الإقامة والعمل والبدلات بمصادر رسمية", "Gidsen over verblijf, werk en toeslagen", "Guides on residence, work and allowances"), True),
    ("site", "book", ("/articles.html", "/nl/articles.html", "/en/articles.html"), ("كل المقالات", "Alle artikelen", "All guides"),
     ("الإقامة، العمل، الدراسة، البدلات والضرائب", "Verblijf, werk, studie, toeslagen en belasting", "Residence, work, study, allowances and tax"), False),
    ("social", "play", "https://www.youtube.com/@a.alzoubi.07.11", "YouTube", ("شروحات بالفيديو خطوة بخطوة", "Stap-voor-stap uitlegvideo's (Arabisch)", "Step-by-step videos (in Arabic)"), False),
    ("social", "music", "https://www.tiktok.com/@a.alzoubi.07.11", "TikTok", "@a.alzoubi.07.11", False),
    ("social", "camera", "https://www.instagram.com/a.alzoubi.07.11/", "Instagram", "@a.alzoubi.07.11", False),
    ("social", "users", "https://www.facebook.com/a.alzzoubi.07.11", "Facebook", "Ahmad Alzoubi", False),
    ("social", "work", "https://www.linkedin.com/in/ahmad-alzoubi-5b1467149/", "LinkedIn", "Ahmad Alzoubi", False),
    ("contact", "mail", ("/contact.html", "/nl/contact.html", "/en/contact.html"), ("تواصل معنا", "Contact", "Contact us"),
     ("اقتراحات، تصحيحات وتعاون", "Suggesties, correcties en samenwerking", "Suggestions, corrections and partnerships"), False),
]
# Shown first; every other tool follows in the order of tools/tool_tiles.py.
FIRST = ["/calculators/zorgtoeslag.html", "/taal-oefenen.html", "/knm-oefenen.html", "/cv.html",
         "/calculators/permanent-residence-check.html", "/beroep/"]
TXT = {
    "ar": dict(dir="rtl", title="روابط Ahmad Alzoubi | دليل هولندا بالعربية", desc="أدوات مجانية للحياة في هولندا وكل روابط Ahmad Alzoubi في مكان واحد.",
               name="Ahmad Alzoubi — أحمد الزعبي", bio="أدوات وأدلة للحياة في هولندا، مجاناً وبدون حساب.",
               sec={"tools": "الأدوات", "offers": "عروض وأكواد خصم", "site": "المزيد من الموقع", "social": "تابعني", "contact": "تواصل"},
               foot="دليل هولندا بالعربية · gidsnederland.nl", privacy="الخصوصية", privacy_href="/privacy.html"),
    "nl": dict(dir="ltr", title="Links van Ahmad Alzoubi | Gids Nederland", desc="Gratis hulpmiddelen voor het leven in Nederland en alle links van Ahmad Alzoubi.",
               name="Ahmad Alzoubi", bio="Hulpmiddelen en gidsen voor het leven in Nederland, gratis en zonder account.",
               sec={"tools": "Hulpmiddelen", "offers": "Aanbiedingen", "site": "Meer van de site", "social": "Volg mij", "contact": "Contact"},
               foot="Gids Nederland · gidsnederland.nl", privacy="Privacy", privacy_href="/nl/privacy.html"),
    "en": dict(dir="ltr", title="Ahmad Alzoubi's links | Gids Nederland", desc="Free tools for life in the Netherlands and all of Ahmad Alzoubi's links.",
               name="Ahmad Alzoubi", bio="Tools and guides for life in the Netherlands, free and without an account.",
               sec={"tools": "Tools", "offers": "Offers and discount codes", "site": "More from the site", "social": "Follow me", "contact": "Contact"},
               foot="Gids Nederland · gidsnederland.nl", privacy="Privacy", privacy_href="/en/privacy.html"),
}
LANGS = ("ar", "nl", "en")
NAMES = {"ar": "العربية", "nl": "Nederlands", "en": "English"}
URL = {"ar": "https://gidsnederland.nl/links/", "nl": "https://gidsnederland.nl/nl/links/", "en": "https://gidsnederland.nl/en/links/"}
PATH = {"ar": "/links/", "nl": "/nl/links/", "en": "/en/links/"}


def icon_css(names):
    """The site's icon rules (assets/apple.css), only the ones this page uses."""
    css = (ROOT / "assets/apple.css").read_text(encoding="utf-8")
    base = re.search(r"\.gi,i\[class\^=gi-\]\{[^}]*\}", css).group(0)
    return base + "".join(re.search(r"\.%s\{--gi:url\(\"[^\"]*\"\)\}" % n, css).group(0) for n in sorted(names))


def page(lang):
    t = TXT[lang]
    i = LANGS.index(lang)
    e = lambda s: html.escape(s, quote=True)
    pick = lambda v: v[i] if isinstance(v, tuple) else v
    groups = {}
    for sec, ic, url, title, sub, main in LINKS:
        url, title, sub = pick(url), pick(title), pick(sub)
        attrs = ' target="_blank" rel="noopener me"' if url.startswith("http") else ""
        groups.setdefault(sec, []).append(
            f'<li><a class="lk-a{" lk-main" if main else ""}" href="{e(url)}"{attrs}>'
            f'<span class="lk-ic"><svg viewBox="0 0 24 24" aria-hidden="true">{ICON[ic]}</svg></span>'
            f'<span class="lk-t"><strong>{e(title)}</strong><span><bdi>{e(sub)}</bdi></span></span><span class="lk-go">{GO}</span></a></li>')
    rows = json.loads((ROOT / "assets/tools-menu.json").read_text(encoding="utf-8"))
    rows.sort(key=lambda r: FIRST.index(r["ar"][0]) if r["ar"][0] in FIRST else len(FIRST))
    tools = "".join(f'<li><a class="lk-tool lk-{r["c"]}" href="{e(r[lang][0])}"><i class="{r["i"]}" aria-hidden="true"></i>'
                    f'<strong>{e(r[lang][1])}</strong></a></li>' for r in rows)
    lst = lambda sec: f'<h2 class="lk-sec">{t["sec"][sec]}</h2><ul class="lk-list">{"".join(groups[sec])}</ul>'
    icons = icon_css({r["i"] for r in rows})
    other = "".join(f'<a href="{PATH[l]}" hreflang="{l}" lang="{l}">{NAMES[l]}</a>' for l in LANGS if l != lang)
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{URL[l]}">' for l in LANGS) + f'<link rel="alternate" hreflang="x-default" href="{URL["ar"]}">'
    return f"""<!doctype html>
<html lang="{lang}" dir="{t['dir']}" data-fixed-language="{lang}">
<head>
<script>
window.dataLayer=window.dataLayer||[];
window.gtag=function(){{window.dataLayer.push(arguments)}};
window.gtag('consent','default',{{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',wait_for_update:500}});
</script>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['desc'])}">
<meta name="robots" content="noindex,follow">
<meta name="theme-color" content="#f5f5f7" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">
<link rel="canonical" href="{URL[lang]}">
{alts}
<meta property="og:type" content="profile"><meta property="og:title" content="{e(t['title'])}"><meta property="og:description" content="{e(t['desc'])}"><meta property="og:url" content="{URL[lang]}"><meta property="og:image" content="https://gidsnederland.nl/assets/og-home.png">
<link rel="icon" href="/assets/favicon.svg?v=2" type="image/svg+xml"><link rel="icon" type="image/png" sizes="192x192" href="/assets/icon-192.png"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v=2">
{'<link rel="preload" href="/assets/fonts/cairo-arabic-wght-normal.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/assets/fonts/cairo-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>' if lang == 'ar' else ''}<link rel="stylesheet" href="/assets/links.css?v=4">
<style>{icons}</style>
<script src="/assets/site-config.js?v=2" defer></script>
<script src="/assets/consent.js?v=8" defer></script>
<script src="/assets/links-offers.js?v=3" defer></script>
</head>
<body>
<main class="lk">
<p class="lk-lang">{other}</p>
<header class="lk-head">
<img class="lk-avatar" src="/assets/links-avatar.svg" width="72" height="72" alt="">
<h1>{e(t['name'])}</h1>
<p class="lk-handle">@a.alzoubi.07.11</p>
<p class="lk-bio">{e(t['bio'])}</p>
</header>
<nav aria-label="{e(t['title'])}">
<h2 class="lk-sec">{t['sec']['tools']}</h2><ul class="lk-grid">{tools}</ul>
<ul class="lk-list lk-after">{''.join(groups['main'])}</ul>
{lst('site')}
</nav>
<section id="lk-offers" aria-label="{e(t['sec']['offers'])}" hidden></section>
<nav aria-label="{e(t['sec']['social'])}">{lst('social')}{lst('contact')}</nav>
<p class="lk-foot">{e(t['foot'])} · <a href="{t['privacy_href']}">{t['privacy']}</a></p>
</main>
</body>
</html>
"""


for lang in LANGS:
    out = ROOT / PATH[lang].strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page(lang), encoding="utf-8")
    print("wrote", out.relative_to(ROOT))
