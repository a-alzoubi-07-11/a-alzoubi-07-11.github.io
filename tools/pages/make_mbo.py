"""Build two pages in AR, NL and EN: every mbo profession (mbo-beroepen.html) and the placement finder (calculators/stage-vinden.html).

Data in tools/pages/mbo/: facts.json (figures from KiesMBO, read with tools/research/kiesmbo.py), names.txt (crebo|ar|en|family),
what.txt (family|ar|en|nl: the work in one line, our own words), leerbedrijven.json (recognised companies per crebo on Stagemarkt).
Run: python3 tools/pages/make_mbo.py . Behaviour: assets/mbo.js, checked by tests/mbo.test.js."""
import html, json, os, sys
from urllib.parse import quote
sys.path.insert(0, os.path.dirname(__file__))
from build_page import page, tool_head, REPO, SITE  # noqa: E402
from mbo_texts import EMP, HOSP, KINDS, LEVEL, SECTORS, T, WAY  # noqa: E402

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mbo')
LANGS = ('ar', 'nl', 'en'); PRE = {'ar': '', 'nl': '/nl', 'en': '/en'}
JOBS, FIND = 'mbo-beroepen.html', 'calculators/stage-vinden.html'
SM = 'https://stagemarkt.nl/'
CSS = ''.join(f'<link rel="stylesheet" href="/assets/{c}?v={v}">' for c, v in (('tools.css', 1), ('tool-app.css', 2), ('toeslagen-check.css', 1), ('werk-route.css', 2), ('mbo.css', 1))) + '<script src="/assets/mbo.js?v=1" defer></script>'
esc = html.escape


def load():
    lines = lambda f: [x.rstrip('\n').split('|') for x in open(os.path.join(D, f), encoding='utf-8') if x.strip()]
    names = {c: (ar, en, fam) for c, ar, en, fam in lines('names.txt')}
    what = {f: dict(ar=ar, en=en, nl=nl) for f, ar, en, nl in lines('what.txt')}
    comp = json.load(open(os.path.join(D, 'leerbedrijven.json'), encoding='utf-8'))
    out = json.load(open(os.path.join(D, 'facts.json'), encoding='utf-8'))
    for x in out:
        ar, en, fam = names[x['c']]
        x.update(ar=ar, en=en, nl=x['t'], what=what[fam], n=comp.get(x['c'], 0))
    return out


def ext(url, text, cls=''):
    return f'<a{f" class={cls!r}" if cls else ""} href="{esc(url)}" rel="noopener" target="_blank">{text}</a>'.replace("'", '"')


def frame(lang, path, name, icon, color, h1, summary, nav, body, src, title, desc, kind):
    t = T[lang]; url = f'{SITE}{PRE[lang]}/{path}'
    crumbs = [(t['home'], PRE[lang] + '/'), (t['tools'], PRE[lang] + '/tools.html')]
    main = ('<main id="content" class="wrap"><nav class="breadcrumbs" aria-label="Breadcrumb"><ol>' + ''.join(f'<li><a href="{u}"><span>{x}</span></a></li>' for x, u in crumbs)
            + f'<li aria-current="page"><span>{h1}</span></li></ol></nav><article class="reader">' + tool_head(name, icon, color, h1, summary, nav) + body
            + f'<section id="sources"><h2>{t["src"]}</h2><ul>{"".join(f"<li>{ext(u, x)}</li>" for x, u in src)}</ul></section><p class="muted"><span>{t["rev"]}</span></p></article></main>')
    ld = [{'@context': 'https://schema.org', '@type': kind, 'name': h1, 'url': url, 'description': desc, 'inLanguage': lang,
           **({'applicationCategory': 'EducationalApplication', 'operatingSystem': 'Web', 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'EUR'}} if kind == 'WebApplication' else {})},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': n + 1, 'name': a, 'item': b if b.startswith('http') else SITE + b} for n, (a, b) in enumerate(crumbs + [(h1, url)])]}]
    return page(lang=lang, path=(PRE[lang] + '/' + path).lstrip('/'), twin=path if lang != 'ar' else 'nl/' + path, title=title, desc=desc, main=main, head_extra=CSS, jsonld=ld, en='en/' + path)


def seg(name, legend, opts, on):
    return (f'<fieldset class="tc-q"><legend>{legend}</legend><div class="tc-seg">'
            + ''.join(f'<label><input type="radio" name="{name}" value="{v}"{" checked" if v == on else ""}><span>{x}</span></label>' for v, x in opts) + '</div></fieldset>')


def jobs(lang, L):
    t = T[lang]; j = t['jobs']; secs = nav = ''
    for sid, icon, names in SECTORS:
        rows = sorted((x for x in L if x['s'] == sid), key=lambda x: -x['n']); s_name = names[LANGS.index(lang)]
        nav += f'<button type="button" data-s="{sid}" aria-pressed="false">{s_name} <small>{len(rows)}</small></button>'
        items = ''
        for x in rows:
            nl = '' if lang == 'nl' else f' <bdi lang="nl">{esc(x["nl"])}</bdi>'
            v = '|'.join(map(str, (x['l'], ','.join(x['way']), x['d'], x['w'], x['jo'], x['jb'], x['ks'], x['kl'], x['n'], x['ci'], x['a18'], x['course'])))
            items += (f'<li id="b{x["c"]}" data-v="{v}"><details><summary><b>{esc(x[lang])}</b>{nl}<small>{LEVEL[lang]} {x["l"]}</small></summary>'
                      f'<p>{esc(x["what"][lang])}</p>{ext("https://www.kiesmbo.nl" + x["p"], j["more"])}</details></li>')
        secs += f'<section class="mb-sec" id="s-{sid}"><h2><i class="{icon}" aria-hidden="true"></i> {s_name}</h2><ul>{items}</ul></section>'
    body = (f'<div id="mb-jobs" data-find="{PRE[lang]}/{FIND}"><form class="mb-form" hidden><label class="tc-sr" for="mb-q">{j["q"]}</label><input id="mb-q" type="search" autocomplete="off" placeholder="{j["ph"]}">'
            f'<div class="mb-chips" role="group" aria-label="{j["sec"]}">{nav}</div><div class="mb-row">'
            + seg('lv', LEVEL[lang], [('', t['all'])] + [(str(n), str(n)) for n in (1, 2, 3, 4)], '') + seg('way', j['way'], [('', t['all'])] + [(k, WAY[lang][k][0]) for k in ('bol', 'bbl')], '')
            + seg('sort', j['sort'], j['sorts'], '') + f'</div><p id="mb-n" aria-live="polite"></p></form><section class="mb-sec" id="mb-flat" hidden><ul></ul></section>{secs}</div>'
            f'<section id="explain"><h2>{j["ex_h"]}</h2><ul>{"".join(f"<li>{x}</li>" for x in j["ex"])}</ul></section>')
    return frame(lang, JOBS, j['name'], 'gi-briefcase', '#1d5c63', j['h1'].format(n=len(L)), j['sum'], [(f'{PRE[lang]}/{FIND}', t['find']['name']), (f'{PRE[lang]}/careers.html', j['maps']), ('#explain', j['ex_h'])],
                 body, j['src'], j['title'].format(n=len(L)), j['desc'].format(n=len(L)), 'CollectionPage')


def org(q):
    return SM + 'leerbedrijven?organisatie=' + quote(q)


def finder(lang, L):
    t = T[lang]; f = t['find']; i = LANGS.index(lang)
    kinds = ''.join(ext(org(q), n[i], 'mb-o') for q, n in KINDS)
    hosp = ''.join(f'<h3>{p[i]}</h3><p class="mb-orgs">{"".join(ext(org(q), f"<bdi>{esc(n)}</bdi>", "mb-o") for n, q in xs)}</p>' for p, xs in HOSP)
    emp = ''.join(f'<div data-s="{" ".join(ss)}"><h3>{n[i]}</h3><p class="mb-orgs">{"".join(ext(org(q), f"<bdi>{esc(q)}</bdi>", "mb-o") for q in xs)}</p></div>' for ss, n, xs in EMP)
    d = next(x for x in L if x['nl'] == 'Verzorgende IG')
    body = (f'<section class="tool-section"><h2 class="tc-sr">{f["h1"]}</h2><div id="tc-app" class="wr mb-find" data-jobs="{PRE[lang]}/{JOBS}"><form class="tc-form" autocomplete="off">'
            f'<div class="tc-q"><label class="tc-lab" for="mb-job">1. {f["job"]}</label><input id="mb-job" type="search" placeholder="{f["job_ph"]}" value="{esc(d[lang])}" aria-controls="mb-hits"><ul id="mb-hits" hidden></ul></div>'
            f'<div class="tc-q"><label class="tc-lab" for="mb-place">2. {f["place"]}</label><input id="mb-place" type="text" placeholder="{f["place_ph"]}"></div>'
            + seg('km', f'3. {f["km"]}', [(k, f'{k} km') for k in ('10', '25', '50')], '25') + seg('way', f'4. {f["way"]}', [(k, WAY[lang][k][1]) for k in ('bol', 'bbl')], 'bol')
            + f'</form><div class="tc-cards"><section class="wr-next" id="wr-next" aria-live="polite"><p>{f["res"]}</p><h3>{esc(d[lang])}</h3><p class="wr-who"></p>'
            f'{ext(SM + f"leerbedrijven?opleidingsniveau={d["l"]}&crebocode={d["c"]}", f["b_comp"], "tc-go")}{ext(SM + f"stages?opleidingsniveau={d["l"]}&crebocode={d["c"]}", f["b_open"], "wr-src")}</section>'
            f'<section class="wr-msg" id="message"><h3>{f["msg_h"]}</h3><p>{f["msg_p"]}</p><pre lang="nl" dir="ltr" tabindex="0" id="mb-msg"></pre><button type="button" class="wr-copy">{f["copy"]}</button></section></div></div></section>'
            f'<section class="tool-section" id="care"><h2>{f["care_h"]}</h2><p>{f["care_p"]}</p><p class="mb-orgs mb-kinds">{kinds}</p>{hosp}</section>'
            f'<section class="tool-section" id="companies"><h2>{f["emp_h"]}</h2><p>{f["emp_p"]}</p>{emp}</section>'
            f'<section class="tool-section" id="stuck"><h2>{f["stuck_h"]}</h2><ol>{"".join(f"<li>{x}</li>" for x in f["stuck"])}</ol></section>'
            f'<section class="tool-section wr" id="new-company"><h2>{f["new_h"]}</h2><p>{f["new_p"]}</p><div class="wr-msg"><pre lang="nl" dir="ltr" tabindex="0">{esc(f["new_msg"])}</pre><button type="button" class="wr-copy">{f["copy"]}</button></div></section>'
            f'<section class="tool-section" id="rights"><h2>{f["right_h"]}</h2><ul>{"".join(f"<li>{x}</li>" for x in f["right"])}</ul></section>')
    return frame(lang, FIND, f['name'], 'gi-target', '#9a3412', f['h1'], f['sum'], [('#care', f['care_n']), ('#companies', f['emp_n']), ('#stuck', f['stuck_h']), ('#message', f['msg_n'])],
                 body, f['src'], f['title'], f['desc'], 'WebApplication')


if __name__ == '__main__':
    L = load()
    with open(os.path.join(REPO, 'assets/mbo-jobs.json'), 'w', encoding='utf-8') as o:  # the finder's list
        json.dump([[x['c'], x['nl'], x['ar'], x['en'], x['l'], x['s'], x['ks'], x['kl'], x['n'], ','.join(x['way'])] for x in L], o, ensure_ascii=False, separators=(',', ':'))
    for lang in LANGS:
        print(jobs(lang, L)); print(finder(lang, L))
