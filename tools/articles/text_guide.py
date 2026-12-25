"""Load a guide written as one plain text file (texts/<name>.txt) holding Arabic, Dutch and English together.

File: 'slug:' line, optional 'read: <day>' line (day in December 2026 the sources were read, default 24), '=== src' (one 'Dutch label | English label | url' per line), then '=== ar', '=== nl', '=== en'.
Each language: 'title: crumb: seo_title: desc: note:' lines, '--- sum' (list lines), '--- body', '--- faq' ('? question' then the answer).
Body markup: '## id | Heading', '### Heading', '- item', '1. item', '| cell | cell |' (first row = header), blank line = new block,
'> ' = muted note, **bold**, *Dutch sentence to say or send*, [text](a:slug) = guide and [text](t:tool) = tool and [text](p:cv) = other site page in the same language, [text](https://...).
"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
PRE = {'ar': '/', 'nl': '/nl/', 'en': '/en/'}
NOTE = {
 'ar': 'المعلومات مأخوذة من صفحات الجهات الرسمية المذكورة هنا، وقُرئت في 24 ديسمبر 2026. الأمثلة توضيحية وليست حالات أشخاص حقيقيين. قد تتغيّر الأرقام، فتأكد من الصفحة الرسمية قبل أي قرار.',
 'nl': 'De informatie komt van de officiële pagina’s hieronder, gelezen op 24 december 2026. De voorbeelden zijn illustratief, geen echte personen. Bedragen kunnen wijzigen: kijk op de officiële pagina voordat je iets beslist.',
 'en': 'The information comes from the official pages below, read on 24 December 2026. The examples are illustrative, not real people. Amounts can change: check the official page before you decide.'}


def inline(s, lang):
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'\*([^*\n]+)\*', r'<em lang="nl" dir="ltr">\1</em>', s)
    kinds = {'a': 'articles/', 't': 'calculators/', 'p': ''}
    s = re.sub(r'\[([^\]]+)\]\(([atp]):([a-z0-9-]+)(#[\w-]+)?\)',
               lambda m: f'<a href="{PRE[lang]}{kinds[m[2]]}{m[3]}.html{m[4] or ""}">{m[1]}</a>', s)
    return re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', r'<a href="\2" target="_blank" rel="noopener">\1</a>', s)


def render(text, lang):
    out, lines, i = [], text.strip().split('\n'), 0
    def run(pattern):
        nonlocal i
        got = []
        while i < len(lines) and re.match(pattern, lines[i]):
            got.append(lines[i]); i += 1
        return got
    while i < len(lines):
        l = lines[i]
        if not l.strip():
            i += 1
        elif l.startswith('## '):
            hid, head = l[3:].split('|', 1)
            out.append(f'<h2 id="{hid.strip()}">{inline(head.strip(), lang)}</h2>'); i += 1
        elif l.startswith('### '):
            out.append(f'<h3>{inline(l[4:], lang)}</h3>'); i += 1
        elif l.startswith('|'):
            rows = [[inline(c.strip(), lang) for c in r.strip().strip('|').split('|')] for r in run(r'\|')]
            n = len(rows[0]); assert all(len(r) == n for r in rows), (lang, rows[0], [len(r) for r in rows])
            head = ''.join(f'<th>{c}</th>' for c in rows[0])
            body = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows[1:])
            out.append(f'<div class="table-scroll"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>')
        elif l.startswith('- '):
            out.append('<ul>' + ''.join(f'<li>{inline(x[2:], lang)}</li>' for x in run(r'- ')) + '</ul>')
        elif re.match(r'\d+\. ', l):
            out.append('<ol>' + ''.join(f'<li>{inline(x.split(". ", 1)[1], lang)}</li>' for x in run(r'\d+\. ')) + '</ol>')
        elif l.startswith('> '):
            out.append(f'<p class="muted">{inline(l[2:], lang)}</p>'); i += 1
        else:
            out.append(f'<p>{inline(l, lang)}</p>'); i += 1
    return ''.join(out)


def load(name):
    raw = open(os.path.join(HERE, 'texts', name + '.txt'), encoding='utf-8').read()
    slug = re.match(r'slug:\s*(\S+)', raw)[1]
    day = (re.search(r'^read: (\d+)$', raw, re.M) or ['', '24'])[1]
    parts = dict(re.findall(r'^=== (\w+)\n(.*?)(?=^=== |\Z)', raw, re.S | re.M))
    src = [[c.strip() for c in l.split('|')] for l in parts['src'].strip().split('\n')]
    out = {}
    for lang in ('ar', 'nl', 'en'):
        head, summ, body, faq = re.match(r'(.*?)^--- sum\n(.*?)^--- body\n(.*?)^--- faq\n(.*)', parts[lang], re.S | re.M).groups()
        d = dict(re.findall(r'^(\w+): (.*)$', head, re.M))
        note = d.pop('note', '')
        d['src_note'] = (note + ' ' if note else '') + NOTE[lang].replace('24', day, 1)
        d['summary'] = '<ol>' + ''.join(f'<li>{inline(l[2:], lang)}</li>' for l in summ.strip().split('\n')) + '</ol>'
        d['body'] = render(body, lang)
        d['faq'] = [(q.strip(), inline(a.strip(), lang)) for q, a in re.findall(r'^\? (.*)\n((?:(?!\? ).*\n?)+)', faq, re.M)]
        out[lang] = d
    out['en']['src_labels'] = [s[1] for s in src]
    return slug, [(s[0], s[2]) for s in src], out['ar'], out['nl'], out['en']
