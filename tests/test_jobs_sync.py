"""Vacancy sync: feed formats, cleaning, approval rule and what happens when a source is down."""
import datetime as dt, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / '.github' / 'scripts'))
import jobs_sync as J  # noqa: E402

CFG = json.loads(J.CONFIG.read_text(encoding='utf-8'))
CATS, NOW = CFG['categories'], dt.datetime(2027, 1, 5, 9, tzinfo=dt.timezone.utc)
RSS = b'''<?xml version="1.0"?><rss><channel><title>x</title>
<item><title>Schoonmaker &lt;b&gt;Utrecht&lt;/b&gt;</title><link>https://a.nl/1?x=1&amp;y=2</link><pubDate>Mon, 04 Jan 2027 08:00:00 +0100</pubDate></item>
<item><title>Oud</title><link>https://a.nl/2</link><pubDate>Mon, 05 Jan 2026 08:00:00 +0100</pubDate></item>
<item><title>Fout</title><link>javascript:alert(1)</link></item><item><title>Dubbel</title><link>https://a.nl/1?x=1&amp;y=2</link></item></channel></rss>'''
rss = {'id': 'a', 'type': 'rss', 'active': True, 'name': 'A', 'site': 'https://a.nl/'}
got = J.normalise(J.rows_xml(RSS, rss), rss, CATS, NOW.date())
assert got == [{'title': 'Schoonmaker Utrecht', 'date': '2027-01-04', 'url': 'https://a.nl/1?x=1&y=2', 'cat': 'clean', 'src': 'a'}], got

js = {'id': 'b', 'type': 'json', 'items': 'data.vacatures', 'map': {'title': 'titel', 'place': 'adres.plaats', 'url': 'link'}}
raw = json.dumps({'data': {'vacatures': [{'titel': 'Buschauffeur', 'adres': {'plaats': 'Zwolle'}, 'link': 'https://b.nl/9'}]}})
assert J.normalise(J.rows_json(raw, js), js, CATS, NOW.date()) == [{'title': 'Buschauffeur', 'place': 'Zwolle', 'url': 'https://b.nl/9', 'cat': 'driver', 'src': 'b'}]

xml = {'id': 'c', 'type': 'xml', 'items': 'vacature', 'map': {'title': 'functie', 'url': 'link'}}
assert J.normalise(J.rows_xml(b'<v><vacature><functie>Kok</functie><link>https://c.nl/1</link></vacature></v>', xml), xml, CATS, NOW.date())[0]['cat'] == 'food'


def no_approval():
    try:
        J.read({**rss, 'feed': 'https://a.nl/rss'}, CATS)
    except ValueError as e:
        return 'approval' in str(e)
assert no_approval(), 'a partner feed without written approval must not be read'


def down(src, cats):
    raise OSError('down')
cfg = {'categories': CATS, 'sources': [rss]}
first = J.sync(cfg, {}, NOW, lambda s, c: J.rows_xml(RSS, rss))
assert len(first['items']) == 1 and [c['id'] for c in first['categories']] == ['clean']
assert J.sync(cfg, first, NOW + dt.timedelta(hours=47), down)['items'] == first['items'], 'keep while the source is briefly down'
assert J.sync(cfg, first, NOW + dt.timedelta(hours=49), down)['items'] == [], 'old vacancies must disappear'
assert J.sync({**cfg, 'sources': [{**rss, 'active': False}]}, first, NOW, down)['items'] == [], 'switching a source off removes its vacancies'
row = {'id': 'kok-den-haag-ab12', 'title': 'Kok', 'employer': 'A BV', 'place': 'Den Haag', 'date': '2027-01-04', 'until': NOW.date().isoformat(), 'kvk': '12345678'}
assert J.own([row, {**row, 'id': 'oud', 'until': '2020-01-01'}], CATS, NOW.date()) == [{'title': 'Kok', 'employer': 'A BV', 'place': 'Den Haag', 'date': '2027-01-04', 'url': 'https://gidsnederland.nl/vacatures/kok-den-haag-ab12.html', 'cat': 'food', 'src': 'own'}]
for s in CFG['sources']:
    assert not s.get('active') or s['type'] == 'jooble' or s.get('approved'), f"{s['id']} is active without approval"
print('jobs sync: rss, json, xml, cleaning, approval and outage rules match')
