"""Build English guides: python3 en_build.py a_payslip [a_x ...]   (run inside tools/articles)
Skeleton = Dutch page with English chrome (tools/i18n_chrome.py); content = EN dict in tools/articles/en/<module>.py."""
import sys, os, importlib, re, json, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, 'modules'), os.path.join(HERE, 'en'), os.path.join(HERE, '..'), HERE]
from gen import build, refuse_loss, REPO      # noqa: E402
from dates import DATE_ISO, DATE_EN  # noqa: E402
from i18n_chrome import nl_to_en  # noqa: E402

from trilingual_check import check_module  # noqa: E402

for name in sys.argv[1:]:
    bad = [b for b in check_module(name) if not b[1].startswith('page not built: en/')]   # that page is what we build here
    if bad:
        raise SystemExit('refused: %s is not complete in all three languages: %s' % (name, bad))
    mod = importlib.import_module(name)
    en = importlib.import_module('en_' + name).EN
    slug = mod.SLUG
    nl = open(f'{REPO}/nl/articles/{slug}.html', encoding='utf-8').read()
    s = nl_to_en(nl).replace(f'/nl/articles/{slug}.html', f'/en/articles/{slug}.html')
    out = f'{REPO}/en/articles/{slug}.html'
    if os.path.exists(out):
        refuse_loss(open(out, encoding='utf-8').read(), en, 'en/' + slug)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(s)
    labels = en.pop('src_labels', None)
    en['sources'] = [(labels[i] if labels else l, u) for i, (l, u) in enumerate(mod.SRC)]
    build(slug, 'en', en, DATE_ISO, DATE_EN, old='')
    subprocess.run([sys.executable, os.path.join(HERE, 'dedupe_related.py'), out], check=True)
    t = open(out, encoding='utf-8').read()
    json.loads(re.search(r'ld\+json">(.*?)</script>', t, re.S).group(1))
    print('built en/articles/%s.html' % slug, len(t))
