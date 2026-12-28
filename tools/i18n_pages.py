#!/usr/bin/env python3
"""English versions of static pages, derived from their Dutch twin with a translation memory.

  python3 tools/i18n_pages.py todo  nl/about.html [...]   list Dutch units that still need an English translation
                                                         (as JSON ready to fill in; already translated ones are skipped)
  python3 tools/i18n_pages.py build nl/about.html [...]   write en/about.html (refuses while units are untranslated)
  python3 tools/i18n_pages.py status                      which Dutch pages have an English page / missing units

Translation memory: tools/i18n/pages/*.json, each {"<Dutch unit>": "<English unit>"}; all files are merged.
A unit is the innerHTML of the outermost element whose content is only inline markup (p, li, h2, td, a ...),
plus meta/aria/alt/title attributes and the text strings of JSON-LD. Inline tags and hrefs are kept in the
translation (hrefs to /nl/... are pointed at /en/... by tools/i18n.py when the English page exists).
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MEM = ROOT / 'tools/i18n/pages'
sys.path.insert(0, str(ROOT / 'tools'))
from i18n_chrome import NODES, ARIA, CATS  # noqa: E402
from own_head import own_head, strip  # noqa: E402

INLINE = {'a', 'b', 'strong', 'em', 'i', 'span', 'code', 'br', 'small', 'time', 'sup', 'sub', 'mark', 'abbr', 'u', 'wbr', 'kbd', 's'}
VOID = {'br', 'img', 'input', 'meta', 'link', 'hr', 'wbr', 'source', 'area', 'base', 'col', 'embed', 'param', 'track'}
TOK = re.compile(r'<!--.*?-->|<script\b.*?</script>|<style\b.*?</style>|<[^>]+>|[^<]+', re.S)
ATTRS = ('aria-label', 'alt', 'title', 'placeholder')
META_NAMES = {'description', 'og:title', 'og:description', 'og:image:alt', 'twitter:title', 'twitter:description'}


def memory():
    mem = {}
    for p in sorted(MEM.glob('*.json')):
        mem.update(json.loads(p.read_text(encoding='utf-8')))
    return mem


class Node:
    def __init__(self, tag, start_open, end_open, parent):
        self.tag, self.so, self.eo, self.parent = tag, start_open, end_open, parent
        self.children, self.sc, self.ec = [], None, None   # sc/ec: start/end of closing tag


def parse(src):
    root = Node('#root', 0, 0, None)
    cur = root
    for m in TOK.finditer(src):
        t = m.group(0)
        if t.startswith('<!--') or t.startswith(('<script', '<style')):
            n = Node('#raw', m.start(), m.end(), cur); n.sc = n.ec = m.end(); n.raw = t; cur.children.append(n)
        elif t.startswith('</'):
            name = re.match(r'</\s*([a-zA-Z0-9]+)', t).group(1).lower()
            n = cur
            while n is not root and n.tag != name:
                n = n.parent
            if n is not root:
                n.sc, n.ec = m.start(), m.end(); cur = n.parent
        elif t.startswith('<'):
            if t.startswith('<!'):
                continue
            name = re.match(r'<\s*([a-zA-Z0-9]+)', t).group(1).lower()
            n = Node(name, m.start(), m.end(), cur); n.attrs = t
            cur.children.append(n)
            if name in VOID or t.endswith('/>'):
                n.sc = n.ec = m.end()
            else:
                cur = n
        else:
            n = Node('#text', m.start(), m.end(), cur); n.sc = n.ec = m.end(); n.text = t; cur.children.append(n)
    return root


def only_inline(n):
    for c in n.children:
        if c.tag == '#text':
            continue
        if c.tag == '#raw' or c.tag not in INLINE or not only_inline(c):
            return False
    return True


def has_text(n):
    return any((c.tag == '#text' and re.search(r'[^\W\d_]', c.text)) or (c.tag not in ('#text', '#raw') and has_text(c)) for c in n.children)


def units(src, root):
    """[(start, end, inner)] of translatable units (inner = source between the element's tags)."""
    out = []

    def walk(n):
        if n.tag not in ('#root', 'script', 'style') and n.tag not in ('head',) and has_text(n) and only_inline(n) and n.sc is not None:
            out.append((n.eo, n.sc, src[n.eo:n.sc])); return
        run_start = None
        for c in n.children:
            if c.tag == '#text':
                if re.search(r'[^\W\d_]', c.text) and n.tag not in ('script', 'style'):
                    out.append((c.so, c.eo, c.text))
            elif c.tag == '#raw':
                continue
            else:
                walk(c)
    walk(root)
    return out


def attr_units(src):
    out = []
    for m in re.finditer(r'<meta\b[^>]*>', src):
        t = m.group(0)
        nm = re.search(r'(?:name|property)="([^"]+)"', t)
        c = re.search(r'content="([^"]*)"', t)
        if nm and c and nm.group(1) in META_NAMES:
            out.append((m.start() + c.start(1), m.start() + c.end(1), c.group(1)))
    for m in re.finditer(r'<(?!meta\b)[a-z0-9]+\b[^>]*>', src):
        for a in ATTRS:
            am = re.search(r'\s' + a + r'="([^"]*)"', m.group(0))
            if am and re.search(r'[^\W\d_]{2}', am.group(1)):
                out.append((m.start() + am.start(1), m.start() + am.end(1), am.group(1)))
    return out


LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
LD_KEYS = {'name', 'headline', 'description', 'text', 'caption', 'alternateName'}


def ld_strings(src):
    out = []
    for m in LD.finditer(src):
        try:
            j = json.loads(m.group(2))
        except ValueError:
            continue
        def rec(x):
            if isinstance(x, dict):
                for k, v in x.items():
                    if isinstance(v, str) and k in LD_KEYS and re.search(r'[^\W\d_]{2}', v) and not v.startswith('http'):
                        out.append(v)
                    else:
                        rec(v)
            elif isinstance(x, list):
                for v in x:
                    rec(v)
        rec(j)
    return out


def lookup(mem, key):
    k = key.strip()
    if k in mem:
        return mem[k]
    if k in NODES:
        return NODES[k]
    if k[:6] == '<span>' and k[6:-7] in NODES:
        return '<span>' + NODES[k[6:-7]] + '</span>'
    if k in ('English', 'EN') or 'hreflang=' in k:
        return k  # language buttons are rewritten by tools/i18n.py
    m = re.match(r'Alle gidsen: (.+)$', k)
    if m and m.group(1) in CATS:
        return 'All guides: ' + CATS[m.group(1)]
    return None


def collect(src):
    root = parse(src)
    items = units(src, root) + attr_units(src)
    # the <title> is a plain element, caught by units(); JSON-LD handled separately
    return items


def en_of(rel):
    return 'en/' + rel[3:]


def process(rel, mem):
    src = strip((ROOT / rel).read_text(encoding='utf-8'))  # the own header is rebuilt in English
    src = re.sub(r'<nav class="guide-tools".*?</nav>', '', src, flags=re.S)  # added again by tools/guide_tools.py
    src = re.sub(r'<li data-more>.*?</li>', '', src, flags=re.S)  # also added by tools/guide_tools.py
    src = re.sub(r'<p class="legal-line">.*?</p>|<section class="guide-cases".*?</section>|<li><a href="#cases">.*?</li>', '', src, flags=re.S)  # tools/legal_line.py, tools/guide_cases.py
    items = collect(src)
    missing, edits = [], []
    for s, e, inner in items:
        key = inner.strip()
        if not key:
            continue
        en = lookup(mem, key)
        if en is None:
            if not re.search(r'[^\W\d_]{2}', re.sub(r'<[^>]+>', '', key)):
                if '€' in key:  # amounts only: 1.234,50 -> 1,234.50
                    conv = re.sub(r'\d[\d.]*(?:,\d{1,2})?', lambda m: m.group(0).replace('.', '\0').replace(',', '.').replace('\0', ','), key)
                    if conv != key:
                        lead = inner[:len(inner) - len(inner.lstrip())]
                        edits.append((s, e, lead + conv + inner[len(inner.rstrip()):]))
                continue
            missing.append(key); continue
        lead = inner[:len(inner) - len(inner.lstrip())]
        trail = inner[len(inner.rstrip()):]
        edits.append((s, e, lead + en + trail))
    ld_missing = []
    ld_map = {}
    for v in ld_strings(src):
        en = lookup(mem, v)
        if en is None:
            ld_missing.append(v)
        else:
            ld_map[v] = en
    return src, missing + ld_missing, edits, ld_map


def apply(rel, src, edits, ld_map):
    for s, e, new in sorted(edits, reverse=True):
        src = src[:s] + new + src[e:]
    def _amt(m):  # <span dir="ltr">€ 1.234,50</span> -> € 1,234.50 (amount-only cells have no letters, so they are no unit)
        return m.group(1) + re.sub(r'\d[\d.]*(?:,\d{1,2})?', lambda x: x.group(0).replace('.', '\0').replace(',', '.').replace('\0', ','), m.group(2)) + m.group(3)
    src = re.sub(r'(<span dir="ltr">)(€[\d.,\s€/–-]+)(</span>)', _amt, src)
    def fix_ld(m):
        try:
            j = json.loads(m.group(2))
        except ValueError:
            return m.group(0)
        def rec(x):
            if isinstance(x, dict):
                for k, v in list(x.items()):
                    if isinstance(v, str) and k in LD_KEYS and v in ld_map:
                        x[k] = ld_map[v]
                    else:
                        rec(v)
            elif isinstance(x, list):
                for v in x:
                    rec(v)
        rec(j)
        return m.group(1) + json.dumps(j, ensure_ascii=False) + m.group(3)
    src = LD.sub(fix_ld, src)
    for a, b in ARIA.items():
        src = src.replace(f'aria-label="{a}"', f'aria-label="{b}"')
    # English explanations for the practice bank load before taal.js
    src = re.sub(r'(?=<script src="/assets/taal\.js\?)', '<script src="/assets/taal/en.js?v=1" defer></script>', src)
    path = rel[3:] if rel.startswith('nl/') else rel
    src = src.replace('<html lang="nl" dir="ltr" data-fixed-language="nl"', '<html lang="en" dir="ltr" data-fixed-language="en"', 1)
    src = re.sub(r'<html lang="nl"', '<html lang="en"', src, 1)
    src = src.replace('content="nl_NL"', 'content="en_GB"').replace('"inLanguage": "nl"', '"inLanguage": "en"')
    nl_url = 'https://gidsnederland.nl/nl/' + path
    en_url = 'https://gidsnederland.nl/en/' + path
    if path.endswith('index.html'):
        nl_url, en_url = nl_url[:-len('index.html')], en_url[:-len('index.html')]
    src = src.replace(nl_url, en_url)
    src = src.replace('"@id": "https://gidsnederland.nl/nl/', '"@id": "https://gidsnederland.nl/en/')
    return own_head(src, 'en/' + path)


def main():
    cmd, pages = sys.argv[1], sys.argv[2:]
    mem = memory()
    if cmd == 'status':
        for p in sorted(ROOT.joinpath('nl').rglob('*.html')):
            rel = p.relative_to(ROOT).as_posix()
            if rel.startswith(('nl/articles/', 'nl/calculators/', 'nl/categories/')):
                continue
            _, miss, _, _ = process(rel, mem)
            print(('EN ' if (ROOT / en_of(rel)).exists() else '-- '), f'{rel:40s} missing units: {len(miss)}')
        return
    todo = {}
    for rel in pages:
        src, miss, edits, ld_map = process(rel, mem)
        if cmd == 'todo':
            for k in miss:
                todo.setdefault(k, '')
        elif cmd == 'build':
            if miss:
                print(f'{rel}: {len(miss)} untranslated unit(s), not built');
                for k in miss[:5]: print('   ', k[:100])
                continue
            out = ROOT / en_of(rel)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(apply(rel, src, edits, ld_map), encoding='utf-8')
            print('built', out.relative_to(ROOT))
    if cmd == 'todo':
        print(json.dumps(todo, ensure_ascii=False, indent=0))


if __name__ == '__main__':
    main()
