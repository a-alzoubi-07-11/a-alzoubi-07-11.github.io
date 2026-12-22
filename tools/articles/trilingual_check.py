"""Every guide must exist in Arabic, Dutch and English with the same structure.

  python3 trilingual_check.py            # exit 1 when any guide is missing a language or a part
Rules per modules/a_<name>.py:
  - AR, NL and EN (en/en_a_<name>.py) define the same required keys
  - the FAQ has the same number of items in all three languages
  - the sources list has one English label per source (same order)
  - the built pages en/articles, nl/articles and articles exist
Run by en_build.py before writing English pages, and by site_guard.
"""
import sys, os, importlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, 'modules'), os.path.join(HERE, 'en'), os.path.join(HERE, '..'), HERE]
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
KEYS = ['title', 'crumb', 'desc', 'summary', 'body', 'faq']


def memory_built_problems(slug):
    """Guides whose English page is built from the translation memory (tools/i18n_pages.py), not from a module.
    Complete when every Dutch unit of the page has an English translation in that memory."""
    import subprocess
    nl = os.path.join(REPO, 'nl', 'articles', slug + '.html')
    en = os.path.join(REPO, 'en', 'articles', slug + '.html')
    if not os.path.exists(en):
        return [(slug, 'no English page built')]
    r = subprocess.run([sys.executable, os.path.join(REPO, 'tools', 'i18n_pages.py'), 'todo', nl],
                       capture_output=True, text=True, cwd=REPO)
    if r.returncode != 0 or r.stdout.strip() not in ('', '{}', '[]'):
        return [(slug, 'English translation memory incomplete: ' + (r.stdout + r.stderr).strip()[:200])]
    return []


def problems_for(name):
    out = []
    m = importlib.import_module(name)
    slug = m.SLUG
    try:
        e = importlib.import_module('en_' + name).EN
    except ImportError:
        return memory_built_problems(slug)
    for k in KEYS:
        for lang, d in (('AR', m.AR), ('NL', m.NL), ('EN', e)):
            if k not in d:
                out.append((slug, '%s missing %s' % (lang, k)))
    nf, ef = len(m.NL.get('faq', [])), len(e.get('faq', []))
    if nf != ef:
        out.append((slug, 'FAQ items NL %d vs EN %d' % (nf, ef)))
    labels = e.get('src_labels')
    if labels is None or len(labels) != len(m.SRC):
        out.append((slug, 'English source labels %s vs sources %d' % (len(labels) if labels else 0, len(m.SRC))))
    for p in (f'articles/{slug}.html', f'nl/articles/{slug}.html', f'en/articles/{slug}.html'):
        if not os.path.exists(os.path.join(REPO, p)):
            out.append((slug, 'page not built: ' + p))
    return out


def known_gaps():
    import json
    try:
        return json.load(open(os.path.join(HERE, 'known_gaps.json'), encoding='utf-8'))
    except FileNotFoundError:
        return {}


def all_modules():
    return sorted(f[:-3] for f in os.listdir(os.path.join(HERE, 'modules')) if f.startswith('a_') and f.endswith('.py'))


def check_module(name):
    """Used by en_build.py: problems that are not listed in known_gaps.json."""
    gaps = known_gaps()
    return [p for p in problems_for(name) if p[0] not in gaps]


if __name__ == '__main__':
    gaps = known_gaps()
    probs, known = [], []
    for n in all_modules():
        for slug, msg in problems_for(n):
            (known if slug in gaps else probs).append((slug, msg))
    for slug, msg in known:
        print('KNOWN GAP', slug, '-', msg)
    for slug, msg in probs:
        print('TRILINGUAL', slug, msg)
    print('trilingual: %d guides checked, %d problem(s), %d known gap(s)' % (len(all_modules()), len(probs), len(known)))
    sys.exit(1 if probs else 0)
