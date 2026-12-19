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


def en_title(rel):
    """English short title of an English page (its H1), for related-guide links."""
    t = (ROOT / rel).read_text(encoding='utf-8')
    m = re.search(r'<h1><span>(.*?)</span></h1>', t, re.S)
    return re.sub(r'</?span>', '', m.group(1)).strip() if m else None


LINK = re.compile(r'<a href="(?:https://gidsnederland\.nl)?/nl/([^"#?]*)([#?][^"]*)?"([^>]*)>(.*?)</a>', re.S)


def localize_links(s):
    """English pages: point internal links at the English twin when it exists (else stay on the Dutch page).
    Related-guide link texts take the English page title."""
    def fix(m):
        path, tail, attrs, inner = m.group(1), m.group(2) or '', m.group(3), m.group(4)
        target = path if path and not path.endswith('/') else path + 'index.html'
        if not (ROOT / 'en' / target).exists():
            return m.group(0)
        if 'hreflang=' in attrs:      # language buttons are handled elsewhere
            return m.group(0)
        if path.startswith('articles/') and re.fullmatch(r'(<span>)?[^<>]*(</span>)?', inner) and 'class=' not in attrs:
            t = en_title('en/' + target)
            if t and not tail:
                inner = t
        return f'<a href="/en/{path}{tail}"{attrs}>{inner}</a>'
    return LINK.sub(fix, s)


def rewrite(rel, s):
    if lang_of(rel) == 'en':
        s = localize_links(s)
    tw = twins(rel)
    if len(tw) < 2:
        return s
    cur = lang_of(rel)
    # 1) hreflang alternates, placed right after the canonical link
    s2 = re.sub(r'\s*<link rel="alternate" hreflang="[^"]*" href="[^"]*">', '', s)
    s2, n = re.subn(r'(<link rel="canonical" href="[^"]*">)', lambda m: m.group(1) + alternates(tw), s2, count=1)
    if not n:
        return s
    # 2) header language buttons (only anchors inside the first <header>…</header>; home menus are hand-built)
    hm = re.search(r'<header\b.*?</header>', s2, re.S)
    if hm:
        head = hm.group(0)
        found = [m for m in A_RE.finditer(head) if 'lang-opt' not in m.group('attrs')]
        if found:
            cls_m = re.search(r'class="([^"]*)"', found[0].group('attrs'))
            cls = cls_m.group(1) if cls_m else ''
            new = buttons(cur, tw, cls)
            out, last = [], 0
            for i, m in enumerate(found):
                out.append(head[last:m.start()])
                out.append(new if i == 0 else '')
                last = m.end()
            out.append(head[last:])
            s2 = s2[:hm.start()] + ''.join(out) + s2[hm.end():]
    # 3) Arabic home: dropdown menu (lang-opt items) lists every language
    if rel == 'index.html':
        names = {'ar': 'العربية', 'nl': 'Nederlands', 'en': 'English'}
        items = ''.join(
            '<a class="lang-opt"%s role="menuitem" href="%s" hreflang="%s"><span>%s</span></a>\n        '
            % (' aria-current="true"' if l == cur else '', url(tw[l]), l, names[l])
            for l in LANGS if l in tw)
        s2 = re.sub(r'(<div class="lang-menu" role="menu">\s*)(?:<a class="lang-opt".*?</a>\s*)+(</div>)',
                    lambda m: m.group(1) + items.rstrip() + '\n      ' + m.group(2), s2, count=1, flags=re.S)
    return s2


def pages():
    for p in sorted(ROOT.rglob('*.html')):
        rel = p.relative_to(ROOT).as_posix()
        if SKIP.match(rel) or '/.' in rel:
            continue
        yield rel, p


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
        tw = twins(rel)
        if len(tw) < 2:
            return m.group(0)
        lm = re.search(r'<lastmod>([^<]*)</lastmod>', m.group(0))
        return blk(rel, tw, lm.group(1) if lm else '2026-12-19')
    s2 = re.sub(r'  <url>\s*<loc>([^<]*)</loc>.*?</url>\n', fix, s, flags=re.S)
    have = set(re.findall(r'<loc>' + re.escape(SITE) + r'/([^<]*)</loc>', s2))
    add = ''
    for rel, _ in pages():
        if lang_of(rel) != 'en':
            continue
        key = url(rel)[len(SITE) + 1:]
        tw = twins(rel)
        if key not in have and len(tw) >= 2:
            add += blk(rel, tw, '2026-12-19')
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
