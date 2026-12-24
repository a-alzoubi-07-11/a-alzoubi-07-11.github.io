#!/usr/bin/env python3
"""Collect vacancies from the approved sources in data/job-sources.json into assets/jobs.json.

The site shows only title, employer, place, date and a link to the source's own page: no descriptions, no applicant data.
A source that fails keeps its previous vacancies for 48 hours, then they disappear, so the site never shows old jobs for long.
Run:  python3 .github/scripts/jobs_sync.py      Test: python3 tests/test_jobs_sync.py
"""
import datetime as dt, html, json, os, re, sys, urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONFIG, OUT, VACANCIES = ROOT / 'data' / 'job-sources.json', ROOT / 'assets' / 'jobs.json', ROOT / 'data' / 'vacancies.json'
SITE = 'https://gidsnederland.nl'
FIELDS = ('title', 'employer', 'place', 'url', 'date')
MAX_BYTES, PER_SOURCE, KEEP_HOURS = 5_000_000, 150, 48


def get(url, body=None):
    if not url.startswith('https://'):
        raise ValueError('only https feeds')
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None, headers={
        'User-Agent': 'gidsnederland-jobs/1.0', 'Accept': 'application/json, application/xml, text/xml, */*', **({'Content-Type': 'application/json'} if body else {})})
    with urllib.request.urlopen(req, timeout=40) as r:
        raw = r.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError('feed is too large')
    return raw


def clean(v, n=120):
    """Plain text: tags and double spaces out, cut to n characters."""
    v = re.sub(r'<[^>]*>', ' ', html.unescape(str(v if v is not None else '')))
    return re.sub(r'\s+', ' ', v).strip()[:n]


def iso(v):
    v = clean(v, 60)
    if not v:
        return ''
    try:
        return dt.date.fromisoformat(v[:10]).isoformat()
    except ValueError:
        pass
    try:
        return parsedate_to_datetime(v).date().isoformat()
    except (ValueError, TypeError):
        return ''


def dig(row, path):
    for k in path.split('.'):
        row = row.get(k) if isinstance(row, dict) else None
    return row


def rows_json(raw, src):
    data = json.loads(raw)
    return dig(data, src['items']) if src.get('items') else data


def rows_xml(raw, src):
    """RSS items or any repeated XML element, as {child name: text}."""
    name = src.get('items') or 'item'
    local = lambda t: t.rsplit('}', 1)[-1]
    out = []
    for e in ET.fromstring(raw).iter():
        if isinstance(e.tag, str) and local(e.tag) == name:
            out.append({local(c.tag): (c.text or c.get('href') or '') for c in e if isinstance(c.tag, str)})
    return out


def rows_jooble(src, cats, key):
    out = []
    for c in cats:
        d = json.loads(get(f'https://nl.jooble.org/api/{key}', {'keywords': c['search'], 'location': ''}))
        out += [{'title': j.get('title'), 'employer': j.get('company'), 'place': j.get('location'), 'url': j.get('link'), 'date': j.get('updated')} for j in d.get('jobs') or []]
    return out


RSS_MAP = {'url': 'link', 'date': 'pubDate'}


def normalise(rows, src, cats, today):
    names = {f: f for f in FIELDS}
    if src['type'] == 'rss':
        names.update(RSS_MAP)
    names.update(src.get('map') or {})
    out, seen = [], set()
    for r in rows if isinstance(rows, list) else []:
        j = {f: clean(dig(r, names[f])) for f in FIELDS if f != 'url'}
        url = html.unescape(str(dig(r, names['url']) or '')).strip()
        j['date'] = iso(dig(r, names['date']))
        if not j['title'] or not re.match(r'https://[^\s"<>]+$', url) or url in seen:
            continue
        if j['date'] and j['date'] < (today - dt.timedelta(days=90)).isoformat():
            continue
        seen.add(url)
        cat = next((c['id'] for c in cats if re.search(c['match'], j['title'], re.I)), '')
        out.append({k: v for k, v in {**j, 'url': url, 'cat': cat, 'src': src['id']}.items() if v})
    out.sort(key=lambda j: j.get('date', ''), reverse=True)
    return out[:PER_SOURCE]


def read(src, cats):
    if src['type'] == 'jooble':
        key = os.environ.get('JOOBLE_KEY', '').strip()
        if not key:
            raise ValueError('the GitHub secret JOOBLE_KEY is missing')
        try:
            return rows_jooble(src, cats, key)
        except Exception as e:  # the key is in the address: never print the original error
            raise ValueError(f'Jooble: {type(e).__name__} {getattr(e, "code", "")}') from None
    if not src.get('approved'):
        raise ValueError('no written approval noted in data/job-sources.json')
    return (rows_json if src['type'] == 'json' else rows_xml)(get(src['feed']), src)


def sync(cfg, old, now, reader=read):
    cats, items, sources = cfg['categories'], [], {}
    for src in (s for s in cfg['sources'] if s.get('active')):
        sid = src['id']
        try:
            jobs, ok = normalise(reader(src, cats), src, cats, now.date()), now.isoformat()
        except Exception as e:  # noqa: BLE001  one broken source must not stop the others
            print(f'{sid}: {e}')
            ok = (old.get('sources', {}).get(sid) or {}).get('ok')
            fresh = ok and now - dt.datetime.fromisoformat(ok) < dt.timedelta(hours=KEEP_HOURS)
            jobs = [j for j in old.get('items', []) if j.get('src') == sid] if fresh else []
        print(f'{sid}: {len(jobs)} vacancies')
        if jobs:
            items += jobs
            sources[sid] = {'name': src['name'], 'site': src['site'], 'ok': ok}
    used = {j.get('cat') for j in items}
    return {'updated': now.isoformat() if items else '', 'sources': sources,
            'categories': [{k: c[k] for k in ('id', 'ar', 'nl', 'en')} for c in cats if c['id'] in used], 'items': items}


def own(rows, cats, today):
    """Vacancies placed by employers (tools/vacancies.py): they link to our own page."""
    src = {'id': 'own', 'type': 'json'}
    live = [{**v, 'url': f"{SITE}/vacatures/{v['id']}.html"} for v in rows if v['until'] >= today.isoformat()]
    return normalise(live, src, cats, today)


def main():
    old = json.loads(OUT.read_text(encoding='utf-8')) if OUT.exists() else {}
    cfg, now = json.loads(CONFIG.read_text(encoding='utf-8')), dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
    new = sync(cfg, old, now)
    mine = own(json.loads(VACANCIES.read_text(encoding='utf-8')), cfg['categories'], now.date())
    if mine:
        used = {j.get('cat') for j in mine + new['items']}
        new = {'updated': now.isoformat(), 'sources': {'own': {'name': 'Gids Nederland', 'site': SITE + '/vacature-plaatsen.html', 'ok': now.isoformat()}, **new['sources']},
               'categories': [{k: c[k] for k in ('id', 'ar', 'nl', 'en')} for c in cfg['categories'] if c['id'] in used], 'items': mine + new['items']}
    OUT.write_text(json.dumps(new, ensure_ascii=False, indent=0) + '\n', encoding='utf-8')
    print(f"{len(new['items'])} vacancies from {len(new['sources'])} source(s)")


if __name__ == '__main__':
    sys.exit(main())
