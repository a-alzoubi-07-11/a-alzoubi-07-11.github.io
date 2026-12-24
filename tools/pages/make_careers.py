"""Build the career roadmaps (hub + one page per career), the exam-sample library and the printable PDFs, in AR/NL/EN.
Data: careers_data.py.  Run: python3 tools/pages/make_careers.py [--no-pdf]   (PDFs need Playwright for Node + Chromium)"""
import json, os, re, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(__file__))
from build_page import page, REPO, SITE  # noqa: E402
from careers_data import CAREERS, CHECKED, S, SAMPLES  # noqa: E402

LANGS = ('ar', 'nl', 'en')
PRE = {'ar': '', 'nl': '/nl', 'en': '/en'}
HEAD = '<link rel="stylesheet" href="/assets/tools.css?v=1"><link rel="stylesheet" href="/assets/careers.css?v=1">'
T = {
 'home': ('الرئيسية', 'Home', 'Home'),
 'hub': ('خرائط طريق المهن', 'Stappenplannen per beroep', 'Career roadmaps'),
 'hub_title': ('خرائط طريق المهن في هولندا: طبيب، ممرض، معلم، مدرب قيادة', 'Stappenplan per beroep: arts, verpleegkundige, leraar, rijinstructeur', 'Career roadmaps for the Netherlands: doctor, nurse, teacher, instructor'),
 'hub_desc': ('اختر مهنتك وشاهد الخطوات والمدة والتكلفة من المصادر الرسمية، مع ملف PDF للطباعة ونماذج امتحانات لكل اختصاص.',
              'Kies je beroep en zie stappen, duur en kosten uit officiële bronnen, met een pdf om te printen en oefenexamens per vak.',
              'Pick your profession and see the steps, duration and costs from official sources, with a printable PDF and practice exams.'),
 'hub_sum': ('اختر المهنة: الخطوات والمدة والتكلفة في صفحة واحدة، ومعها قائمة للطباعة.', 'Kies een beroep: stappen, duur en kosten op één pagina, met een afvinklijst om te printen.', 'Pick a profession: steps, duration and costs on one page, with a checklist to print.'),
 'mbo': ('كل مهن MBO الـ424', 'Alle 424 mbo-beroepen', 'All 424 MBO professions'),
 'open': ('افتح الخريطة', 'Bekijk het stappenplan', 'Open the roadmap'),
 'pdf': ('حمّل القائمة PDF', 'Download de afvinklijst (pdf)', 'Download the checklist (PDF)'),
 'steps': ('الخطوات بالترتيب', 'De stappen op volgorde', 'The steps in order'),
 'routes': ('الطرق الأربع', 'De vier routes', 'The four routes'),
 'costs': ('التكاليف', 'Kosten', 'Costs'), 'what': ('البند', 'Onderdeel', 'Item'), 'amount': ('المبلغ', 'Bedrag', 'Amount'), 'src': ('المصدر', 'Bron', 'Source'),
 'tips': ('انتبه إلى', 'Let op', 'Watch out for'), 'prac': ('تدرّب على الامتحان', 'Oefen voor het examen', 'Practise for the exam'),
 'sources': ('المصادر الرسمية', 'Officiële bronnen', 'Official sources'),
 'other': ('مهن أخرى', 'Andere beroepen', 'Other professions'),
 'sam': ('نماذج الامتحانات', 'Oefenexamens', 'Practice exams'),
 'sam_title': ('نماذج امتحانات رسمية في هولندا لكل اختصاص', 'Officiële oefenexamens per vak: taal, zorg, rijinstructeur', 'Official Dutch practice exams by subject'),
 'sam_desc': ('نماذج الامتحانات من الجهة الرسمية نفسها: الاندماج A2 وKNM، وNT2، ومدرب القيادة، ونظري السيارة، وامتحان BI للأطباء والتمريض، مع العدد ونوع المصدر.',
              'Oefenexamens rechtstreeks van de exameninstantie: inburgering A2, KNM, Nt2, rijinstructeur, autotheorie en BI-toets voor de zorg, met aantal en soort bron.',
              'Practice exams straight from the exam body: civic integration A2, KNM, NT2, driving instructor, car theory and the BI test for health care, with count and source type.'),
 'sam_sum': ('كل رابط يفتح النموذج عند الجهة التي تضع الامتحان أو تنفذه. نذكر العدد فقط عندما يظهر في المصدر، وما لم نستطع عدّه نقوله بصراحة.',
             'Elke link opent het materiaal bij de organisatie die het examen maakt of afneemt. We noemen een aantal alleen als de bron dat laat zien.',
             'Every link opens the material at the organisation that sets or runs the exam. We give a number only when the source shows it.'),
 'subj': ('الاختصاص', 'Vak', 'Subject'), 'n': ('العدد', 'Aantal', 'Number'), 'kind': ('نوع المصدر', 'Soort bron', 'Source type'),
 'go': ('افتح عند', 'Open bij', 'Open at'),
 'own': ('أسئلة تدريب من موقعنا', 'Onze eigen oefenvragen', 'Our own practice questions'),
 'own_t': ('كتبنا 41 سؤال KNM مع شرح كل جواب. هذه أسئلتنا للتدريب وليست أسئلة امتحان رسمية.', 'We schreven 41 KNM-vragen met uitleg bij elk antwoord. Dit zijn onze eigen oefenvragen, geen officiële examenvragen.', 'We wrote 41 KNM questions with an explanation for every answer (in Dutch and Arabic). These are our own practice questions, not official exam questions.'),
 'own_a': ('ابدأ تدريب KNM', 'Start met KNM oefenen', 'Start KNM practice'),
 'none': ('للمعلمين لم نجد نموذجاً رسمياً مجانياً لامتحانات إعداد المعلمين (WISCAT وLKT). ما يُباع أو يُرفع على مواقع الملخصات ليس مصدراً رسمياً، لذلك لم نضعه.',
          'Voor de lerarenopleiding (WISCAT en LKT) vonden we geen officieel gratis oefenexamen. Bestanden op samenvattingensites zijn geen officiële bron en staan hier daarom niet.',
          'For teacher training (WISCAT and LKT) we found no official free practice exam. Files on summary-sharing sites are not an official source, so they are not listed.'),
 'checked': ('راجعنا المصادر في', 'Bronnen bekeken op', 'Sources checked on'),
 'review': ('مراجعة الناشر أحمد الزعبي، والأرقام مأخوذة من المصادر الرسمية المذكورة في الصفحة.', 'Gecontroleerd door uitgever Ahmad Alzoubi. De cijfers komen uit de officiële bronnen op deze pagina.', 'Reviewed by publisher Ahmad Alzoubi. The figures come from the official sources on this page.'),
}


def src(k):
    label, url = S[k]
    return f'<a href="{url}" rel="noopener" target="_blank">{label}</a>'


def crumbs(i, lang, cur, hub=False):
    mid = f'<li><a href="{PRE[lang]}/careers.html"><span>{T["hub"][i]}</span></a></li>' if hub else ''
    return (f'<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="{PRE[lang]}/"><span>{T["home"][i]}</span></a></li>{mid}'
            f'<li aria-current="page"><span>{cur}</span></li></ol></nav>')


def foot(i):
    return f'<p class="muted">{T["review"][i]} {T["checked"][i]} {CHECKED[i]}.</p>'


def bc(lang, i, items):
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': n, 'name': name, 'item': SITE + PRE[lang] + url} for n, (name, url) in enumerate(items, 1)]}


def write(lang, i, rel, title, desc, main, items):
    page(lang=lang, path=PRE[lang].lstrip('/') + ('/' if PRE[lang] else '') + rel, twin='nl/' + rel if lang == 'ar' else rel,
         title=title, desc=desc, main=f'<main id="content" class="wrap">{main}</main>', head_extra=HEAD, jsonld=bc(lang, i, items))


def pdf_path(c, lang):
    return f'/files/roadmap-{c["id"]}-{lang}.pdf'


def career(c, lang, i):
    steps = ''.join(f'<li><h3>{h[i]}</h3><p>{d[i]} <span class="cr-src">{src(s)}</span></p></li>' for h, d, s in c['steps'])
    rows = ''.join(f'<tr><td>{a[i]}</td><td>{b[i]}</td><td>{src(s)}</td></tr>' for a, b, s in c['costs'])
    sams = ''.join(f'<li><a href="{PRE[lang]}/exam-samples.html#{x["id"]}">{x["name"][i]}</a>: {x["count"][i]}</li>' for x in SAMPLES if x['id'] in c['samples'])
    others = ' '.join(f'<a class="chip" href="{PRE[lang]}/careers/{o["id"]}.html">{o["name"][i]}</a>' for o in CAREERS if o is not c)
    main = (crumbs(i, lang, c['name'][i], True) + f'<article class="reader"><h1><span>{c["title"][i]}</span></h1><p class="summary">{c["answer"][i]}</p>'
            f'<p><a class="btn btn-primary" href="{pdf_path(c, lang)}" download>{T["pdf"][i]}</a></p>'
            f'<section class="tool-section" id="steps"><h2>{T["routes" if c["id"] == "teacher" else "steps"][i]}</h2><ol class="cr-steps{" cr-plain" if c["id"] == "teacher" else ""}">{steps}</ol></section>'
            f'<section class="tool-section" id="costs"><h2>{T["costs"][i]}</h2><div class="table-scroll"><table><thead><tr><th>{T["what"][i]}</th><th>{T["amount"][i]}</th><th>{T["src"][i]}</th></tr></thead><tbody>{rows}</tbody></table></div></section>'
            f'<section class="tool-section" id="practice"><h2>{T["prac"][i]}</h2><ul>{sams}</ul></section>'
            f'<section class="tool-section" id="tips"><h2>{T["tips"][i]}</h2><ul>{"".join(f"<li>{t[i]}</li>" for t in c["tips"])}</ul></section>'
            f'<section class="tool-section" id="sources"><h2>{T["sources"][i]}</h2><ul>{"".join(f"<li>{src(s)}</li>" for s in c["sources"])}</ul></section>'
            f'<p><strong>{T["other"][i]}:</strong> {others}</p>{foot(i)}</article>')
    write(lang, i, f'careers/{c["id"]}.html', c['title'][i], c['desc'][i], main,
          [(T['home'][i], '/'), (T['hub'][i], '/careers.html'), (c['name'][i], f'/careers/{c["id"]}.html')])


def hub(lang, i):
    cards = ''.join(f'<section class="tool-section" id="{c["id"]}"><h2><i class="{c["icon"]}" aria-hidden="true"></i> {c["name"][i]}</h2><p>{c["answer"][i]}</p>'
                    f'<p><a class="btn btn-primary" href="{PRE[lang]}/careers/{c["id"]}.html">{T["open"][i]}</a> <a class="btn" href="{pdf_path(c, lang)}" download>{T["pdf"][i]}</a></p></section>' for c in CAREERS)
    chips = ' '.join(f'<a class="chip" href="{PRE[lang]}/careers/{c["id"]}.html">{c["name"][i]}</a>' for c in CAREERS)
    main = (crumbs(i, lang, T['hub'][i]) + f'<article class="reader"><h1><span>{T["hub"][i]}</span></h1><p class="summary">{T["hub_sum"][i]}</p>'
            f'<p><a class="btn btn-primary" href="{PRE[lang]}/mbo-beroepen.html">{T["mbo"][i]}</a></p><p>{chips} '
            f'<a class="chip" href="{PRE[lang]}/exam-samples.html">{T["sam"][i]}</a></p>{cards}{foot(i)}</article>')
    write(lang, i, 'careers.html', T['hub_title'][i], T['hub_desc'][i], main, [(T['home'][i], '/'), (T['hub'][i], '/careers.html')])


def samples(lang, i):
    rows = ''.join(f'<tr><td><a href="#{x["id"]}">{x["name"][i]}</a></td><td>{x["count"][i]}</td><td>{x["kind"][i]}</td></tr>' for x in SAMPLES)
    secs = ''
    for x in SAMPLES:
        links = ''.join(f'<li>{lab[i]}: ' + ' '.join(f'<a class="chip" href="{u}" rel="noopener" target="_blank" aria-label="{lab[i]} {n}">{n}</a>' for n, u in enumerate(us, 1)) + '</li>' for lab, us in x['links'])
        secs += (f'<section class="tool-section" id="{x["id"]}"><h2>{x["name"][i]}</h2><p><strong>{x["count"][i]}.</strong> {x["kind"][i]}. {x["how"][i]}</p>'
                 + (f'<ul class="cr-links">{links}</ul>' if links else '') + f'<p><a class="btn" href="{x["url"]}" rel="noopener" target="_blank">{T["go"][i]} {x["org"]}</a></p></section>')
    knm = ('/nl' if lang == 'en' else PRE[lang]) + '/knm-oefenen.html'
    main = (crumbs(i, lang, T['sam'][i]) + f'<article class="reader"><h1><span>{T["sam_title"][i]}</span></h1><p class="summary">{T["sam_sum"][i]}</p>'
            f'<div class="table-scroll"><table><thead><tr><th>{T["subj"][i]}</th><th>{T["n"][i]}</th><th>{T["kind"][i]}</th></tr></thead><tbody>{rows}</tbody></table></div>{secs}'
            f'<section class="tool-section" id="own"><h2>{T["own"][i]}</h2><p>{T["own_t"][i]}</p><p><a class="btn" href="{knm}">{T["own_a"][i]}</a></p></section>'
            f'<p>{T["none"][i]}</p>' + ('' if lang == 'en' else f'<p><a href="{PRE[lang]}/taal-oefenen.html">{("تدريب الهولندية A1 إلى C1 مع شرح كل خطأ", "Nederlands oefenen van A1 tot C1, met uitleg bij elke fout")[i]}</a></p>') + f'<p><a href="{PRE[lang]}/careers.html">{T["hub"][i]}</a></p>{foot(i)}</article>')
    write(lang, i, 'exam-samples.html', T['sam_title'][i], T['sam_desc'][i], main, [(T['home'][i], '/'), (T['sam'][i], '/exam-samples.html')])


def pdfs():
    strip = lambda h: re.sub(r'</?a\b[^>]*>', '', h)
    fonts = os.path.join(REPO, 'tools/pages/fonts')
    css = ''.join(f"@font-face{{font-family:NA;font-weight:{w};src:url(file://{fonts}/noto-sans-arabic-arabic-{w}-normal.woff2)}}" for w in (400, 700))
    css += ('body{font:10.5pt/1.5 NA,"DejaVu Sans",Arial,sans-serif;color:#1d252c;margin:0}h1{font-size:17pt;line-height:1.3;margin:0 0 6pt}h2{font-size:12.5pt;margin:12pt 0 4pt}'
            '.a{background:#edf7f3;padding:8pt 10pt;border-radius:6pt}ol{list-style:none;padding:0;margin:0}li.s{display:flex;gap:8pt;margin:7pt 0;break-inside:avoid}'
            '.b{flex:none;width:11pt;height:11pt;border:1.2pt solid #15803d;border-radius:2pt;margin-top:3pt}li p{margin:0}table{width:100%;border-collapse:collapse}td{border-bottom:.6pt solid #cbd3da;padding:3pt 0}'
            '.f{font-size:8.5pt;color:#4d5b66;margin-top:10pt}.u{direction:ltr;unicode-bidi:isolate;word-break:break-all}')
    jobs = []; tmp = tempfile.mkdtemp()
    os.makedirs(os.path.join(REPO, 'files'), exist_ok=True)
    for c in CAREERS:
        for i, lang in enumerate(LANGS):
            steps = ''.join(f'<li class="s"><span class="b"></span><p><strong>{h[i]}</strong><br>{strip(d[i])}</p></li>' for h, d, _ in c['steps'])
            rows = ''.join(f'<tr><td>{a[i]}</td><td>{b[i]}</td></tr>' for a, b, _ in c['costs'])
            srcs = ''.join(f'<div>{S[k][0]}: <span class="u">{S[k][1]}</span></div>' for k in c['sources'])
            url = f'{SITE}{PRE[lang]}/careers/{c["id"]}.html'
            h = (f'<!doctype html><html lang="{lang}" dir="{"rtl" if lang == "ar" else "ltr"}"><meta charset="utf-8"><title>{c["title"][i]}</title><style>{css}</style>'
                 f'<h1>{c["title"][i]}</h1><p class="a">{c["answer"][i]}</p><h2>{T["routes" if c["id"] == "teacher" else "steps"][i]}</h2><ol>{steps}</ol>'
                 f'<h2>{T["costs"][i]}</h2><table>{rows}</table><div class="f"><strong>{T["sources"][i]}</strong> ({T["checked"][i]} {CHECKED[i]}){srcs}<p><span class="u">{url}</span></p></div></html>')
            f = os.path.join(tmp, f'{c["id"]}-{lang}.html'); open(f, 'w', encoding='utf-8').write(h)
            jobs.append([f, os.path.join(REPO, pdf_path(c, lang).lstrip('/'))])
    js = ("const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();await Promise.all(JSON.parse(process.argv[1]).map(async([f,o])=>{"
          "const p=await b.newPage();await p.goto('file://'+f);await p.evaluate(()=>document.fonts.ready);"
          "await p.pdf({path:o,format:'A4',tagged:true,margin:{top:'14mm',bottom:'14mm',left:'15mm',right:'15mm'}})}));await b.close()})()")
    subprocess.run(['node', '-e', js, json.dumps(jobs)], check=True)
    print(len(jobs), 'PDFs')


def add_to_sitemap():
    p = os.path.join(REPO, 'sitemap.xml'); s = open(p, encoding='utf-8').read()
    rels = ['careers.html', 'exam-samples.html'] + [f'careers/{c["id"]}.html' for c in CAREERS]
    new = ''.join(f'  <url>\n    <loc>{SITE}{pre}/{r}</loc>\n    <lastmod>2026-12-22</lastmod>\n  </url>\n' for r in rels for pre in ('', '/nl') if f'<loc>{SITE}{pre}/{r}</loc>' not in s)
    if new:
        open(p, 'w', encoding='utf-8').write(s.replace('</urlset>', new + '</urlset>'))


if __name__ == '__main__':
    add_to_sitemap()
    for i, lang in enumerate(LANGS):
        hub(lang, i); samples(lang, i)
        for c in CAREERS:
            career(c, lang, i)
    if '--no-pdf' not in sys.argv:
        pdfs()
