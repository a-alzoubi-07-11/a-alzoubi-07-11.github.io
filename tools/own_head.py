"""Own header for every tool page (assets/tool-app.css), built from the page's own h1, summary and h2 headings.

build_page.page() and tools/i18n_pages.py call own_head(); `python3 tools/own_head.py` (run by tool_tiles.py) applies it to all
pages. strip() undoes it, so running twice gives the same page. New tools that call tool_head() themselves are left alone.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSS = '<link rel="stylesheet" href="/assets/tool-app.css?v=2">'
C = 'calculators/'
# page -> (icon, colour). White text on every colour is at least 5:1.
HEADS = {
    'careers.html': ('gi-briefcase', '#1f4e79'), 'exam-samples.html': ('gi-pen', '#8a3b12'), 'organisations.html': ('gi-home', '#0f5c4a'),
    'knm-oefenen.html': ('gi-check', '#0b5cad'), 'templates.html': ('gi-mail', '#5b3a9e'), 'cv.html': ('gi-doc', '#1f4e79'),
    C + 'netto-salaris.html': ('gi-calc', '#0b6b4a'), C + 'bezwaartermijn.html': ('gi-calendar', '#9b1c31'),
    C + 'energiecontract-vergelijken.html': ('gi-bolt', '#94480a'), C + 'zorgverzekering-2027.html': ('gi-health', '#0f6b6b'),
    C + 'maandbudget.html': ('gi-euro', '#0b5cad'), C + 'studentensoftware.html': ('gi-grad', '#5b3a9e'),
    C + 'schoolvakanties.html': ('gi-calendar', '#0f5c7a'), C + 'stroomprijs-vandaag.html': ('gi-bolt', '#7a5200'),
    C + 'mijn-gemeente.html': ('gi-home', '#2f6b1f'), C + 'kenteken-check.html': ('gi-car', '#1f4e79'),
    C + 'ov-reiskosten.html': ('gi-calc', '#a34a00'), C + 'contract-check.html': ('gi-doc', '#0f5c4a'),
    C + 'permanent-residence-check.html': ('gi-id', '#6b2f7a'), C + 'zorgtoeslag.html': ('gi-health', '#0b6b4a'),
    C + 'kindgebonden-budget.html': ('gi-child', '#0b5cad'), 'beroep/index.html': ('gi-mail', '#9b1c31'),
}
# First menu link where the tool itself has no heading of its own (or one that changes with the chosen year).
CALC = ('احسب', 'Berekenen', 'Calculate')
FIRST = {
    C + 'contract-check.html': ('cc-form', ('افحص عقدك', 'Check je contract', 'Check your contract')),
    C + 'zorgtoeslag.html': ('calc-zorgtoeslag', CALC), C + 'kindgebonden-budget.html': ('calc-kindgebondenbudget', CALC),
    'knm-oefenen.html': ('knm', ('ابدأ التدريب', 'Oefenen', 'Practise')),
    C + 'studentensoftware.html': ('studentensoftware', ('اختر اختصاصك', 'Kies je studie', 'Choose your study')),
    'cv.html': ('wizard', ('ابدأ', 'Begin', 'Start')),
}
RAW = [
    r'(?P<a><article class="reader">)(?P<h><h1>.*?</h1>)(?P<sub><p class="article-sub">.*?</p>)?<p class="summary">(?P<sum>.*?)</p>(?P<chips><p>(?:<a class="chip"[^>]*>[^<]*</a>\s*)+</p>)?',
    r'(?P<a><main class="layout">)<section class="intro">(?P<h><h1 id="title">.*?</h1>)(?P<sub>)<p id="intro">(?P<sum>.*?)</p>(?P<chips>)(?P<note><p id="privacy" class="note">.*?</p>)</section>',
]
# The appeal letter has its own layout; its three steps become the menu.
BT = re.compile(r'<div class="bt-head">\s*<span class="ex">(.*?)</span>\s*(<h1>.*?</h1>)\s*<p class="lead">(.*?)</p>\s*<div class="steps">(.*?)</div>\s*</div>', re.S)
BT_TO = ('h-data', 'h-letter', 'h-send')
DONE = re.compile(r'<header class="tk-head" data-own.*?</header>', re.S)


def _split(rel):
    lang = rel[:2] if rel[:3] in ('nl/', 'en/') else 'ar'
    return lang, rel if lang == 'ar' else rel[3:]


def strip(s):
    def back(m):
        h = m.group(0)
        if 'tk-badge' in h:
            g = re.search(r'(<h1>.*?</h1>)<p class="tk-sum">(.*?)</p><p class="tk-badge">(.*?)</p><nav[^>]*>(.*?)</nav>', h, re.S)
            steps = re.sub(r'<a href="[^"]*">(.*?)</a>', r'<span class="step">\1</span>', g[4])
            return f'<div class="bt-head">\n    <span class="ex">{g[3]}</span>\n    {g[1]}\n    <p class="lead">{g[2]}</p>\n    <div class="steps">{steps}</div>\n  </div>'
        get = lambda rx: (re.search(rx, h, re.S) or [''])[0]
        h1 = re.sub(r'<span class="tk-c">: </span>', ': ', re.sub(r'</?small>', '', get(r'<h1.*?</h1>')))
        summ = get(r'<p (?:id="intro" )?class="tk-sum">.*?</p>')
        if 'id="intro"' in summ:
            return f'<section class="intro">{h1}{summ.replace(" class=" + chr(34) + "tk-sum" + chr(34), "")}{get(r"<p id=.privacy.*?</p>")}</section>'
        chips = get(r'(?:<a class="chip".*)(?=</nav>)')
        return h1 + get(r'<p class="article-sub">.*?</p>') + summ.replace('tk-sum', 'summary') + (f'<p>{chips}</p>' if chips else '')
    return DONE.sub(back, s)


def own_head(s, rel):
    lang, base = _split(rel)
    career = re.match(r'careers/[^/]+\.html$', base)
    if base not in HEADS and not career:
        return s
    import tool_tiles as T
    i = T.LANG.index(lang)
    s = strip(s)
    if base.startswith('beroep/'):
        def bt(m):
            to = iter(BT_TO)
            steps = re.sub(r'<span class="step">(.*?)</span>', lambda x: f'<a href="#{next(to)}">{x[1]}</a>', m[4])
            name = T.tile_texts(lang, T.BY['/nl/beroep/'])[1]
            return (f'<header class="tk-head" data-own style="--c:{HEADS[base][1]}"><p class="tk-name"><i class="{HEADS[base][0]}" aria-hidden="true"></i>{name}</p>{m[2]}'
                    f'<p class="tk-sum">{m[3]}</p><p class="tk-badge">{m[1]}</p><nav class="tk-nav" aria-label="{name}">{steps}</nav></header>')
        s = BT.sub(bt, s, count=1)
        return s if 'tool-app.css' in s else s.replace('</head>', CSS + '</head>', 1)
    m = next((x for x in (re.search(r, s, re.S) for r in RAW) if x), None)
    if not m:
        return s
    icon, color = HEADS['careers.html' if career else base]
    key = '/nl/' + ('careers.html' if career else base)
    name = T.tile_texts(lang, T.BY[key])[1]
    h = m['h']
    text = lambda x: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', x)).strip()
    if text(h).startswith(name):  # do not say the same twice: show the group instead
        name = next(g[2][i] for g in T.GROUPS if key in g[3])
    h = re.sub(r'(<h1><span>[^<:]{3,60})(: )([^<]+)(</span></h1>)', r'\1<span class="tk-c">\2</span><small>\3</small>\4', h)
    # Every section heading gets an anchor; short headings become the menu.
    links, n = [], 0
    a, z = m.end(), s.index('</main>')
    body = s[a:z]
    first = FIRST.get(base)
    out, pos = [], 0
    for x in re.finditer(r'<h2([^>]*)>(.*?)</h2>', body, re.S):
        n += 1
        own = re.search(r'\bid="([^"]+)"', x[1])
        sect = re.search(r'<section[^>]*\bid="([^"]+)"[^>]*>\s*$', body[:x.start()])
        ident = own[1] if own else sect[1] if sect else f's{n}'
        if not own and not sect:
            out.append(body[pos:x.start()] + f'<h2{x[1]} id="{ident}">'); pos = x.start(2)
        if not (first and ident == first[0]):
            links.append((ident, re.sub(r' \([^)]*\)$', '', text(x[2])) if len(text(x[2])) > 38 else text(x[2])))
    body = ''.join(out) + body[pos:]
    short = [l for l in links if len(l[1]) <= 38]
    links = short if len(short) > 1 else [l for l in links if len(l[1]) <= 60]
    if first:
        links.insert(0, (first[0], first[1][i]))
    links = links if len(links) <= 6 or base[:4] != C[:4] else links[:4] + links[-2:]
    if m['chips']:
        nav = m['chips'][3:-4]
    else:
        nav = ''.join(f'<a href="#{k}">{v}</a>' for k, v in links) if len(links) > 1 else ''
    intro = 'note' in m.groupdict()
    head = (f'<header class="tk-head" data-own style="--c:{color}"><p class="tk-name"><i class="{icon}" aria-hidden="true"></i>{name}</p>{h}{m["sub"] or ""}'
            f'<p {"id=" + chr(34) + "intro" + chr(34) + " " if intro else ""}class="tk-sum">{m["sum"]}</p>{m["note"] if intro else ""}'
            + (f'<nav class="tk-nav" aria-label="{name}">{nav}</nav>' if nav else '') + '</header>')
    s = s[:m.start()] + m['a'] + head + body + s[z:]
    if 'tool-app.css' not in s:
        s = s.replace('</head>', CSS + '</head>', 1)
    return s


def main():
    n = 0
    for pre in ('', 'nl/', 'en/'):
        for rel in [pre + b for b in HEADS] + [p.relative_to(ROOT).as_posix() for p in sorted((ROOT / pre / 'careers').glob('*.html'))]:
            p = ROOT / rel
            s = p.read_text(encoding='utf-8')
            t = own_head(s, rel)
            assert 'tk-head' in t, f'no heading found for the own header in {rel}'
            if t != s:
                p.write_text(t, encoding='utf-8'); n += 1
    print('own headers: updated', n)


if __name__ == '__main__':
    main()
