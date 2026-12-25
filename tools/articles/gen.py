import re, json, html
REPO = str(__import__('pathlib').Path(__file__).resolve().parents[2])
BASE="https://gidsnederland.nl"
LBL={'ar':dict(toc='في هذا الدليل',faq='أسئلة شائعة',sumdef='الخلاصة العملية',src='المصادر الرسمية',faqid='ar-faq',vf='التحقق من المصادر الرسمية ونطاق هذا الدليل:'),
     'en':dict(toc='In this guide',faq='Frequently asked questions',sumdef='In short',src='Official sources',faqid='en-faq',vf='Official sources and scope checked:'),
     'nl':dict(toc='In deze gids',faq='Veelgestelde vragen',sumdef='Kort samengevat',src='Officiële bronnen',faqid='nl-faq',vf='Officiële bronnen en reikwijdte gecontroleerd:')}
def esc(s): return html.escape(s,quote=True)
def first_published(path, fallback):
    """Date the page was first committed (git), so datePublished is never copied from a template."""
    import subprocess, os, json as _j
    # Articles already live on 1 Oct 2026 (git history starts 4 Oct) are recorded in this list.
    try:
        rec = _j.load(open(os.path.join(REPO, 'docs', 'published-articles-2026-10-01.json'), encoding='utf-8'))
        slugs = {r['path'].split('/')[-1] for r in rec}
        if os.path.basename(path) in slugs:
            return '2026-10-01'
    except Exception:
        pass
    try:
        out = subprocess.run(['git', 'log', '--diff-filter=A', '--follow', '--format=%ad', '--date=short', '--', os.path.relpath(path, REPO)],
                             cwd=REPO, capture_output=True, text=True, timeout=30).stdout.split()
        return out[-1] if out else fallback
    except Exception:
        return fallback

def refuse_loss(old,spec,name):
    """Pages are often ahead of their module: never rebuild away a section or a question that is already published."""
    old=old[max(0,old.find('<div class="summary"')):].split('<section id="sources">')[0]
    ids=[i for i in re.findall(r'<(?:h2|section)\b[^>]*\bid="([^"]+)"',old) if i!='cases' and not i.endswith('faq')]
    lost=[i for i in ids if f'id="{i}"' not in spec['body']]
    n,m=old.count('<details'),len(spec.get('faq') or [])+spec['body'].count('<details')
    if lost or m<n:
        raise SystemExit(f'refused: {name} would lose sections {lost} and {max(0,n-m)} question(s) that are on the page. '
                         'Edit the HTML pages directly, or copy those parts into the module first.')

def build(slug,lang,spec,date_iso,date_text,old=None):
    path=f"{REPO}/{'' if lang=='ar' else lang+'/'}articles/{slug}.html"
    t=open(path,encoding='utf-8').read()
    refuse_loss(t if old is None else old,spec,f'{lang}/{slug}')
    L=LBL[lang]; title=spec['title']; desc=spec['desc']; site='دليل هولندا بالعربية' if lang=='ar' else 'Gids Nederland'
    _t=spec.get('seo_title') or title; full=_t if len(_t)+len(site)>62 else f"{_t} | {site}"  # optional short SEO <title>; drop the site name when it would push past ~65 chars
    t=re.sub(r'<title>.*?</title>',lambda m:f'<title>{esc(full)}</title>',t,1,re.S)
    t=re.sub(r'(<meta name="description" content=")[^"]*"',lambda m:m.group(1)+esc(desc)+'"',t,1)
    t=re.sub(r'(<meta property="og:title" content=")[^"]*"',lambda m:m.group(1)+esc(full)+'"',t,1)
    t=re.sub(r'(<meta property="og:description" content=")[^"]*"',lambda m:m.group(1)+esc(desc)+'"',t,1)
    # JSON-LD
    m=re.search(r'<script type="application/ld\+json">(.*?)</script>',t,re.S)
    j=json.loads(m.group(1))
    for n in j['@graph']:
        if n['@type']=='Article':
            n['headline']=title; n['description']=desc; n['dateModified']=date_iso
            n['datePublished']=min(first_published(path,date_iso),date_iso)
            n['citation']=[u for _,u in spec['sources']]
        if n['@type']=='BreadcrumbList': n['itemListElement'][-1]['name']=title
    j['@graph']=[n for n in j['@graph'] if n['@type']!='FAQPage']
    if spec.get('faq'):
        j['@graph'].append({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub('<[^>]+>','',a)}} for q,a in spec['faq']]})
    t=t[:m.start(1)]+json.dumps(j,ensure_ascii=False)+t[m.end(1):]
    # h1 + breadcrumb
    from titles import apply as short_h1        # long titles: short H1 + subtitle line; headline = H1
    t=short_h1(t,title)
    t=re.sub(r'(<li aria-current="page"><span>).*?(</span></li>)',lambda m:m.group(1)+esc(spec.get('crumb',title))+m.group(2),t,1,re.S)
    # meta date
    from verified import label, verified_from_note   # 'sources checked' (from src_note) is separate from 'page edited'
    t=label(t,lang,verified_from_note(spec.get('src_note','')),date_iso)
    # body
    body=spec['body']
    ids=re.findall(r'<h2 id="([^"]+)">(.*?)</h2>',body,re.S)
    toc=''.join(f'<li><a href="#{i}">{h}</a></li>' for i,h in ids)
    if spec.get('faq'): toc+=f'<li><a href="#{L["faqid"]}">{L["faq"]}</a></li>'
    faq=''
    if spec.get('faq'):
        faq=f'<section id="{L["faqid"]}"><h2>{L["faq"]}</h2>'+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in spec['faq'])+'</section>'
    dirn='rtl' if lang=='ar' else 'ltr'
    inner=(f'<div lang="{lang}" dir="{dirn}"><div class="summary"><strong>{spec.get("summary_title",L["sumdef"])}</strong>{spec["summary"]}</div>'
           f'<nav class="toc" aria-label="{L["toc"]}"><h2>{L["toc"]}</h2><ul>{toc}</ul></nav>{body}{faq}</div>')
    srcs=''.join(f'<li id="source-{i+1}"><a href="{u}" rel="noopener noreferrer">{esc(l)}</a></li>' for i,(l,u) in enumerate(spec['sources']))
    srcsec=f'<section id="sources"><h2><span>{L["src"]}</span></h2><p class="muted"><span>{spec["src_note"]}</span></p><ul>{srcs}</ul></section>'
    pat=re.compile(r'<div lang="\w+" dir="\w+">.*?</div><section id="sources">.*?</section>',re.S)
    assert pat.search(t),slug
    t=pat.sub(lambda m:inner+srcsec,t,1)
    open(path,'w',encoding='utf-8').write(t)
    return path
