"""Read every mbo profession from KiesMBO (sitemap + one page each) into tools/pages/mbo/facts.json: figures only, no texts.

    python3 -I tools/research/kiesmbo.py /tmp/kiesmbo      # a folder for the downloads; run again to resume

Figures: SBB on behalf of the ministry of OCW. Score 1-5 for a stage or leerbaan follows the sentence on the page
(1 "weinig" ... 5 "veel"); 1-10 for the job chance is SBB's own scale. Pages are read slowly (3 at a time) and reading stops on 403/429.
"""
import json, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../pages/mbo/facts.json')
SITE = 'https://www.kiesmbo.nl'
WORDS = [('niet zoveel', 2), ('meer dan genoeg', 4), ('genoeg', 3), ('weinig', 1), ('veel', 5)]


def nuxt(html):
    """Decode the __NUXT_DATA__ payload (values refer to each other by index)."""
    d = json.loads(re.search(r'<script[^>]*__NUXT_DATA__[^>]*>(.*?)</script>', html, re.S)[1]); memo = {}

    def r(i):
        if not isinstance(i, int) or i < 0:
            return None
        if i in memo:
            return memo[i]
        v = d[i]
        if isinstance(v, dict):
            o = memo[i] = {}
            o.update({k: r(x) for k, x in v.items()})
            return o
        if isinstance(v, list):
            if v and isinstance(v[0], str):
                return r(v[1]) if v[0] in ('ShallowReactive', 'Reactive', 'Ref', 'ShallowRef', 'EmptyRef') else v
            o = memo[i] = []
            o.extend(r(x) for x in v)
            return o
        return v
    return r(0)['data']


def get(path, f):
    for wait in (3, 6, 0):
        code = subprocess.run(['curl', '-s', '--compressed', '-m', '40', '-o', f, '-w', '%{http_code}', SITE + path], capture_output=True, text=True).stdout
        if code in ('403', '429'):
            print('stopped:', code, path, flush=True); os._exit(1)
        if code in ('200', '301', '404'):
            return code == '200'
        time.sleep(wait)
    return False


def chance(remark):
    s = (remark or '').split('.')[0]
    return 0 if 'niet van toepassing' in s else next((n for w, n in WORDS if w in s), 0)


def fact(path, h, n):
    t = n.get('studyInNumbersTotal') or {}; ap = n.get('workChanceRemarkApprenticeship') or ''; st = n.get('workChanceRemarkInternship') or ''
    loc = h.get('availableAtLocations') or []
    return dict(c=h['creboCode'], t=h['title'].strip(), l=int(h['level']), s=path.split('/')[2], p=path, way=sorted(h['learningPaths'], reverse=True), d=h['studyDuration'],
                w=t.get('Startsalaris (uurloon)') or h.get('startSalary') or 0, jo=h['workChanceBol'] or 0, jb=h['workChanceBbl'] or 0,
                ks=chance(st) if 'stageplaats' in st else 0, kl=chance(ap) if 'leerba' in ap else 0, ci=len({x['city'] for x in loc if x.get('city')}),
                a18=int('18 jaar kun je' in ap), course=int('door middel van een cursus' in st))


def main(tmp):
    os.makedirs(tmp, exist_ok=True); sm = os.path.join(tmp, 'sitemap.xml')
    if not get('/sitemap.xml', sm):
        sys.exit('no sitemap')
    urls = sorted(set(re.findall(r'<loc>https?://[^/]*(/opleidingen/[^<]*)', open(sm, encoding='utf-8').read())))
    parents = {u.rsplit('/', 2)[0] + '/' for u in urls}

    def one(u):
        f = os.path.join(tmp, u.strip('/').replace('/', '__') + '.html')
        if not os.path.exists(f):
            if not get(u, f + '.part'):
                return None
            os.replace(f + '.part', f); time.sleep(.7)
        data = nuxt(open(f, encoding='utf-8').read()); h = n = None
        for k, v in data.items():
            if k.startswith('study-detail-search') and v and v.get('hits'):
                h = v['hits'][0]
            if k.startswith('study-numbers'):
                n = v
        return fact(u, h, n or {}) if h else None
    with ThreadPoolExecutor(3) as x:
        rows = [r for r in x.map(one, [u for u in urls if u not in parents]) if r]
    save(rows)


def save(rows):
    rows = sorted({r['c']: r for r in rows}.values(), key=lambda r: (r['s'], r['t']))
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write('[\n' + ',\n'.join(json.dumps(r, ensure_ascii=False, separators=(',', ':')) for r in rows) + '\n]\n')
    print(len(rows), 'professions')


if __name__ == '__main__':
    main(sys.argv[1])
