#!/usr/bin/env python3
"""Public, free API of the site: static JSON under /api/v1/ (GitHub Pages sends Access-Control-Allow-Origin: *).

Everything comes from files that already exist (search index, tools menu, sitemap, data/facts.json), so nothing is maintained twice.
Run after build_search_index.py and tool_tiles.py:  python3 tools/build_api.py
Contract: v1 fields are never renamed or removed; new fields may be added. Documentation page: /nl/koppelen.html
"""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = 'https://gidsnederland.nl'
OUT = ROOT / 'api' / 'v1'
LANGS = ('ar', 'nl', 'en')
TERMS = 'Free to show, also on commercial sites, with a visible link to gidsnederland.nl. Show titles and summaries only; do not copy full pages.'


def load(p):
    return json.loads((ROOT / p).read_text(encoding='utf-8'))


def base(u):
    return re.sub(r'^/(nl|en)/', '/', u)


def slug(u):
    return re.sub(r'\.html$', '', base(u).rstrip('/').rsplit('/', 1)[-1])


def write(rel, data):
    p = OUT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')


def openapi():
    def get(summary, ref):
        return {'get': {'summary': summary, 'responses': {'200': {'description': 'OK', 'content': {'application/json': {'schema': {'$ref': f'#/components/schemas/{ref}'}}}}}}}
    s = {'type': 'string'}
    lang = {'name': 'lang', 'in': 'path', 'required': True, 'schema': {'type': 'string', 'enum': list(LANGS)}}
    item = {'id': s, 'title': s, 'summary': s, 'url': {'type': 'string', 'format': 'uri'}, 'languages': {'type': 'object', 'additionalProperties': s}}

    def listing(props):
        return {'type': 'object', 'properties': {'language': s, 'count': {'type': 'integer'}, 'terms': s, 'items': {'type': 'array', 'items': {'type': 'object', 'properties': props}}}}
    paths = {'/{lang}/guides.json': get('All guides in one language', 'Guides'), '/{lang}/tools.json': get('All tools in one language', 'Tools')}
    for p in paths.values():
        p['parameters'] = [lang]
    paths['/facts.json'] = get('Official figures with source and the date they were checked', 'Facts')
    return {'openapi': '3.0.3', 'info': {'title': 'Gids Nederland API', 'version': '1', 'description': 'Guides and tools for newcomers in the Netherlands, in Arabic, Dutch and English. ' + TERMS, 'contact': {'url': SITE + '/nl/contact.html'}},
            'servers': [{'url': SITE + '/api/v1'}], 'paths': paths,
            'components': {'schemas': {'Guides': listing({**item, 'topic': s, 'topic_label': s, 'updated': {'type': 'string', 'format': 'date'}}),
                                       'Tools': listing({**item, 'group': s}),
                                       'Facts': {'type': 'object', 'properties': {'facts': {'type': 'object', 'additionalProperties': {'type': 'object'}}}}}}}


def main():
    index = load('assets/search-index.json')['items']
    lastmod = dict(re.findall(r'<loc>https://gidsnederland\.nl([^<]*)</loc>.*?<lastmod>([\d-]{10})', (ROOT / 'sitemap.xml').read_text(encoding='utf-8'), re.S))
    guides = [x for x in index if x['y'] == 'guide']
    urls = {(slug(x['u']), x['l']): SITE + x['u'] for x in guides}
    menu = load('assets/tools-menu.json')
    counts = {}
    for i, lang in enumerate(LANGS):
        topics = {x['t']: slug(x['u']) for x in index if x['y'] == 'topic' and x['l'] == lang}
        items = []
        for x in sorted((x for x in guides if x['l'] == lang), key=lambda x: slug(x['u'])):
            s = slug(x['u'])
            row = {'id': s, 'title': x['t'], 'summary': x['d'], 'url': SITE + x['u'], 'topic': topics.get(x['c'], 'other'), 'topic_label': x['c'],
                   'languages': {l: urls[(s, l)] for l in LANGS if (s, l) in urls}}
            if lastmod.get(x['u']):
                row['updated'] = lastmod[x['u']]
            items.append(row)
        write(f'{lang}/guides.json', {'language': lang, 'count': len(items), 'terms': TERMS, 'topics': {v: k for k, v in topics.items()}, 'items': items})
        tools = [{'id': slug(r['nl'][0]), 'title': r[lang][1], 'summary': r[lang][2], 'url': SITE + r[lang][0], 'group': r['g'][i],
                  'languages': {l: SITE + r[l][0] for l in LANGS}} for r in menu]
        write(f'{lang}/tools.json', {'language': lang, 'count': len(tools), 'terms': TERMS, 'items': tools})
        counts[lang] = (len(items), len(tools))
    facts = {k: {f: v[f] for f in ('year', 'verifiedAt', 'source', 'values') if f in v} for k, v in load('data/facts.json')['facts'].items()}
    write('facts.json', {'terms': TERMS, 'facts': facts})
    write('openapi.json', openapi())
    write('index.json', {'name': 'Gids Nederland API', 'version': 1, 'documentation': SITE + '/nl/koppelen.html', 'openapi': SITE + '/api/v1/openapi.json', 'widget': SITE + '/api/widget.js',
                         'terms': TERMS, 'endpoints': [f'{SITE}/api/v1/{l}/{n}.json' for l in LANGS for n in ('guides', 'tools')] + [SITE + '/api/v1/facts.json']})
    print('api/v1:', ', '.join(f'{l}: {g} guides, {t} tools' for l, (g, t) in counts.items()), f'{len(facts)} facts')


if __name__ == '__main__':
    main()
