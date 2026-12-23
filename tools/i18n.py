#!/usr/bin/env python3
"""Three-language wiring (ar / nl / en) for every page.

For each page that exists in 2+ languages this makes sure that
  * <link rel="alternate" hreflang=...> lists every existing twin (+ x-default = Arabic),
  * the header language buttons link to every other existing twin (no dead links),
  * sitemap.xml lists every page with all its alternates.
Twin rule: ar = <path>, nl = nl/<path>, en = en/<path>.

Run:  python3 tools/i18n.py          (rewrite)
      python3 tools/i18n.py --check  (exit 1 if anything is out of date; used by site_guard)
"""
import re, sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = 'https://gidsnederland.nl'
LANGS = ('ar', 'nl', 'en')
SKIP = re.compile(r'^(docs/|reports/|cloudflare/|tests/|node_modules/|\.|google[0-9a-f]+\.html$|refresh\.html$|404\.html$|nl\.html$|links/)')
FULL = {'ar': 'العربية', 'nl': 'Nederlands', 'en': 'English'}
SHORT = {'ar': 'العربية', 'nl': 'NL', 'en': 'EN'}


def lang_of(rel):
    return 'nl' if rel.startswith('nl/') else 'en' if rel.startswith('en/') else 'ar'


def base_of(rel):
    return rel.split('/', 1)[1] if rel.startswith(('nl/', 'en/')) else rel


def path_for(base, lang):
    return base if lang == 'ar' else f'{lang}/{base}'


def twins(rel):
    b = base_of(rel)
    return {l: path_for(b, l) for l in LANGS if (ROOT / path_for(b, l)).exists()}


def url(rel):
    u = rel[:-len('index.html')] if rel.endswith('index.html') else rel
    return f'{SITE}/{u}'


def alternates(tw):
    out = ''.join(f'<link rel="alternate" hreflang="{l}" href="{url(tw[l])}">' for l in LANGS if l in tw)
    return out + f'<link rel="alternate" hreflang="x-default" href="{url(tw.get("ar") or next(iter(tw.values())))}">'


def buttons(cur, tw, cls, first_attrs=''):
    multi = len(tw) > 2
    parts = []
    for l in LANGS:
        if l == cur or l not in tw:
            continue
        label = SHORT[l] if multi else FULL[l] if l != 'ar' else SHORT['ar']
        extra = f' lang="{l}" aria-label="{FULL[l]}"' if multi else ''
        cl = f' class="{cls}"' if cls else ''
        parts.append(f'<a{cl} href="{url(tw[l])}" hreflang="{l}"{extra}>{label}</a>')
    return ''.join(parts)


A_RE = re.compile(r'<a (?P<attrs>[^>]*\bhreflang="(?:ar|nl|en)"[^>]*)>[^<]*</a>')
A_RE_SUB = A_RE
LSW_RE = re.compile(r'<details class="lsw".*?</details>', re.S)
WRAP_RE = re.compile(r'<div class="lang-wrap"[^>]*>.*?</div>\s*</div>', re.S)
GLOBE = ('<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.6" '
         'stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.7 3.9 5.7 3.9 9s-1.3 6.3-3.9 9c-2.6-2.7-3.9-5.7-3.9-9S9.4 5.7 12 3z"/></svg>')
CODE = {'ar': 'AR', 'nl': 'NL', 'en': 'EN'}


def switcher(cur, tw):
    items = ''.join(
        '<a role="menuitem" href="%s" hreflang="%s" lang="%s"%s>%s</a>'
        % (url(tw[l]), l, l, ' aria-current="true"' if l == cur else '', FULL[l])
        for l in LANGS if l in tw)
    return ('<details class="lsw" translate="no"><summary aria-label="%s">%s<span>%s</span></summary>'
            '<div class="lsw-menu" role="menu">%s</div></details>' % (FULL[cur], GLOBE, CODE[cur], items))


def en_title(rel):
    """English short title of an English page (its H1), for related-guide links."""
    t = (ROOT / rel).read_text(encoding='utf-8')
    m = re.search(r'<h1><span>(.*?)</span></h1>', t, re.S)
    return re.sub(r'</?span>', '', m.group(1)).strip() if m else None


LINK = re.compile(r'<a ([^>]*?)href="(?:https://gidsnederland\.nl)?/nl/([^"#?]*)([#?][^"]*)?"([^>]*)>(.*?)</a>', re.S)


def localize_links(s):
    """English pages: point internal links at the English twin when it exists (else stay on the Dutch page).
    Related-guide link texts take the English page title."""
    def fix(m):
        pre, path, tail, attrs, inner = m.group(1), m.group(2), m.group(3) or '', m.group(4), m.group(5)
        target = path if path and not path.endswith('/') else path + 'index.html'
        if not (ROOT / 'en' / target).exists():
            return m.group(0)
        if 'hreflang=' in pre + attrs:      # language buttons are handled elsewhere
            return m.group(0)
        if path.startswith('articles/') and re.fullmatch(r'(<span>)?[^<>]*(</span>)?', inner) and 'class=' not in pre + attrs:
            t = en_title('en/' + target)
            if t and not tail:
                inner = t
        return f'<a {pre}href="/en/{path}{tail}"{attrs}>{inner}</a>'
    return LINK.sub(fix, s)


def rewrite(rel, s):
    if lang_of(rel) == 'en':
        s = localize_links(s)
        # English text must not be tagged as Dutch (screen readers, translation, search engines).
        s = s.replace('<div lang="nl" dir="ltr">', '<div lang="en" dir="ltr">').replace('class="cv-guide" lang="nl"', 'class="cv-guide" lang="en"')
    tw = twins(rel)
    if len(tw) < 2:
        return s
    cur = lang_of(rel)
    # 1) hreflang alternates, placed right after the canonical link
    s2 = re.sub(r'\s*<link rel="alternate" hreflang="[^"]*" href="[^"]*">', '', s)
    s2, n = re.subn(r'(<link rel="canonical" href="[^"]*">)', lambda m: m.group(1) + alternates(tw), s2, count=1)
    if not n:
        return s
    # 2) ONE language switcher on every page: a <details class="lsw" translate="no"> menu in the header.
    #    It replaces the old per-page buttons and the hand-built Arabic-home dropdown.
    hm = re.search(r'<header\b.*?</header>', s2, re.S)
    if hm:
        head = hm.group(0)
        mark = '\x00LSW\x00'
        h2 = LSW_RE.sub(mark, head)
        h2 = WRAP_RE.sub(mark, h2)
        h2 = A_RE_SUB.sub(lambda m: m.group(0) if 'lang-opt' in m.group('attrs') else mark, h2)
        if mark in h2:
            first = h2.index(mark)
            h2 = h2[:first] + switcher(cur, tw) + h2[first + len(mark):].replace(mark, '')
            s2 = s2[:hm.start()] + h2 + s2[hm.end():]
    # 3) shared assets
    if 'class="lsw"' in s2:
        if 'lang-switch.css' not in s2:
            s2 = s2.replace('</head>', '<link rel="stylesheet" href="/assets/lang-switch.css?v=4"><script src="/assets/lang-switch.js?v=1" defer></script></head>', 1)
    return s2


def pages():
    for p in sorted(ROOT.rglob('*.html')):
        rel = p.relative_to(ROOT).as_posix()
        if SKIP.match(rel) or '/.' in rel:
            continue
        yield rel, p


def noindex(rel):
    p = ROOT / rel
    return p.is_file() and bool(re.search(r'<meta name="robots" content="[^"]*noindex', p.read_text(encoding='utf-8')))


def sitemap():
    p = ROOT / 'sitemap.xml'
    s = p.read_text(encoding='utf-8')
    locs = {}
    for m in re.finditer(r'<loc>' + re.escape(SITE) + r'/([^<]*)</loc>', s):
        locs[m.group(1) or 'index.html'] = 1
    def norm(r):
        return r if r else 'index.html'
    def blk(rel, tw, lastmod):
        alts = ''.join(f'    <xhtml:link rel="alternate" hreflang="{l}" href="{url(tw[l])}"/>\n' for l in LANGS if l in tw)
        alts += f'    <xhtml:link rel="alternate" hreflang="x-default" href="{url(tw.get("ar") or next(iter(tw.values())))}"/>\n'
        return f'  <url>\n    <loc>{url(rel)}</loc>\n    <lastmod>{lastmod}</lastmod>\n{alts}  </url>\n'
    def fix(m):
        loc = m.group(1)
        rel = loc[len(SITE) + 1:] or 'index.html'
        if rel.endswith('/'):
            rel += 'index.html'
        if noindex(rel):
            return ''
        tw = twins(rel)
        if len(tw) < 2:
            return m.group(0)
        lm = re.search(r'<lastmod>([^<]*)</lastmod>', m.group(0))
        return blk(rel, tw, lm.group(1) if lm else '2026-12-19')
    s2 = re.sub(r'  <url>\s*<loc>([^<]*)</loc>.*?</url>\n', fix, s, flags=re.S)
    have = set(re.findall(r'<loc>' + re.escape(SITE) + r'/([^<]*)</loc>', s2))
    add = ''
    for rel, _ in pages():
        if noindex(rel):
            continue
        key = url(rel)[len(SITE) + 1:]
        tw = twins(rel)
        if key not in have and len(tw) >= 2:
            add += blk(rel, tw, date.today().isoformat())
    s2 = s2.replace('</urlset>', add + '</urlset>')
    return s, s2


def main():
    check = '--check' in sys.argv
    bad = []
    for rel, p in pages():
        s = p.read_text(encoding='utf-8')
        s2 = rewrite(rel, s)
        if s2 != s:
            bad.append(rel)
            if not check:
                p.write_text(s2, encoding='utf-8')
    a, b = sitemap()
    if a != b:
        bad.append('sitemap.xml')
        if not check:
            (ROOT / 'sitemap.xml').write_text(b, encoding='utf-8')
    if check:
        for r in bad:
            print('i18n out of date:', r)
        sys.exit(1 if bad else 0)
    print(f'i18n: updated {len(bad)} file(s)')


if __name__ == '__main__':
    main()
