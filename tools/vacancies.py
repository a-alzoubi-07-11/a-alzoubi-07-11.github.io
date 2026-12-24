#!/usr/bin/env python3
"""Vacancies placed by employers (docs/VACATURES.md).

  add mail.txt --checked YYYY-MM-DD   approved request -> data/vacancies.json, contact details -> Cloudflare KV only
  build                               write /vacatures/<id>.html in three languages, drop expired ones
  expire                              only drop expired ones (runs in jobs-sync.yml)
  stop <id>                           take one down now, with its contact details
"""
import datetime as dt, html, json, re, secrets, sys, unicodedata, urllib.request
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
DATA, SITE, DAYS = ROOT / 'data' / 'vacancies.json', 'https://gidsnederland.nl', 30
MIN_WAGE = 15.29  # gross per hour from age 21, 1 January 2027 (rijksoverheid.nl)
KV = 'https://api.cloudflare.com/client/v4/accounts/64de312d16b1f4581a91be17d6150ee7/storage/kv/namespaces/{ns}/values/{id}'
KV_NS = 'f3f950c2f65a4b4d81125f6835d6274a'  # gidsnederland-jobs
WORKER = 'https://gidsnederland-jobs.a-alzoubi-07-11.workers.dev/contact?id='
# label in the e-mail -> field. assets/vacature.js writes the same labels.
LABELS = {'Bedrijf': 'employer', 'KVK-nummer': 'kvk', 'Soort bedrijf': 'kind', 'Functie': 'title', 'Plaats': 'place', 'Uren per week': 'hours', 'Contract': 'contract',
          'Bruto uurloon': 'pay', 'Nederlands': 'dutch', 'Contactpersoon': 'name', 'Sollicitatiepagina': 'url', 'E-mail': 'email', 'Telefoon': 'phone', 'WhatsApp': 'whatsapp', 'Omschrijving': 'text'}
CONTACT = ('name', 'url', 'email', 'phone', 'whatsapp')
KINDS, LEVELS = ('werkgever', 'uitzendbureau'), ('geen', 'A1', 'A2', 'B1', 'B2')
CONTRACTS = {'tijdelijk': ('عقد مؤقت', 'Tijdelijk contract', 'Temporary contract', None), 'vast': ('عقد ثابت', 'Vast contract', 'Permanent contract', None),
             'oproep': ('عقد استدعاء (ساعات غير ثابتة)', 'Oproepcontract', 'On-call contract', 'PER_DIEM'), 'bbl': ('شغل ودراسة (bbl)', 'Werken en leren (bbl)', 'Work and study (bbl)', None)}


def parse(mail):
    """'Label: value' lines. The description comes last and runs until a line with ---, so words like 'Telefoon:' in it are only text."""
    out, cur = {}, None
    for line in mail.replace('\r', '').split('\n'):
        if cur == 'text':
            if line.strip() == '---':
                break
            out[cur] += '\n' + line.rstrip()
            continue
        m = re.match(r'\s*([A-Z][A-Za-z -]+):(.*)$', line)
        if m and m[1] in LABELS:
            cur = LABELS[m[1]]
            if cur in out:
                raise ValueError(f'{m[1]} is there twice')
            out[cur] = m[2].strip()
    return {k: v.strip() for k, v in out.items() if v.strip()}


def numbers(v):
    return [float(x.replace(',', '.')) for x in re.findall(r'\d+(?:[.,]\d+)?', v or '')]


def problems(v):
    p = [f'missing: {k}' for k in ('employer', 'kvk', 'kind', 'title', 'place', 'hours', 'contract', 'pay', 'dutch', 'text') if not v.get(k)]
    if p:
        return p
    pay, hours = numbers(v['pay']), numbers(v['hours'])
    if not re.fullmatch(r'\d{8}', v['kvk']): p.append('KVK number needs 8 digits')
    if v['kind'] not in KINDS: p.append('unknown kind of company')
    if v['contract'] not in CONTRACTS: p.append('unknown contract')
    if v['dutch'] not in LEVELS: p.append('unknown language level')
    if not 1 <= len(pay) <= 2 or pay != sorted(pay): p.append('pay: one amount, or from-to')
    elif pay[0] < MIN_WAGE: p.append(f'pay is below the minimum wage of {MIN_WAGE}')
    if not 1 <= len(hours) <= 2 or hours != sorted(hours) or not 1 <= hours[-1] <= 48: p.append('hours: 1 to 48, or from-to')
    if not 80 <= len(v['text']) <= 2000: p.append('description: 80 to 2000 characters')
    if not any(v.get(k) for k in CONTACT[1:]): p.append('no way to apply')
    if v.get('url') and not re.fullmatch(r'https://[^\s"<>]+', v['url']): p.append('application page must be an https address')
    if v.get('email') and not re.fullmatch(r'[^\s@<>"?&]+@[^\s@<>"?&]+\.[a-z]{2,}', v['email'], re.I): p.append('e-mail address is wrong')
    for k in ('phone', 'whatsapp'):
        if v.get(k) and not re.fullmatch(r'(\+31|0)[1-9]\d{8}', re.sub(r'[\s-]', '', v[k])): p.append(f'{k}: Dutch number expected')
    return p


def kv(vid, contact=None, until=None):
    """Write (or, without contact, delete) the contact details. The session's proxy adds the Cloudflare key."""
    url = KV.format(ns=KV_NS, id=vid) + (f'?expiration={until}' if contact else '')
    body = json.dumps(contact, ensure_ascii=False).encode() if contact else None
    with urllib.request.urlopen(urllib.request.Request(url, data=body, method='PUT' if contact else 'DELETE'), timeout=30) as r:
        assert json.load(r)['success']


def load():
    return json.loads(DATA.read_text(encoding='utf-8'))


def save(rows):
    DATA.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')


def make(v, checked, today):
    slug = re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFKD', f"{v['title']} {v['place']}").encode('ascii', 'ignore').decode().lower()).strip('-')[:50].strip('-')
    row = {'id': f'{slug}-{secrets.token_hex(2)}', **{k: x for k, x in v.items() if k not in CONTACT}}
    return {**row, 'date': today.isoformat(), 'until': (today + dt.timedelta(days=DAYS)).isoformat(), 'checked': checked}


def money(n):
    return f'{n:.2f}'


L = {
 'ar': dict(home='/', home_t='الرئيسية', work='طريقك للشغل', emp='صاحب العمل', place='المكان', hours='الساعات بالأسبوع', contract='العقد', pay='الأجر بالساعة (إجمالي)', dutch='الهولندي المطلوب', kinds=('صاحب العمل مباشرة', 'مكتب تشغيل'),
  none='مو مطلوب', until='الإعلان فعّال حتى', text='نص الإعلان', textnote='هاد النص بالهولندي متل ما كتبه صاحب العمل.', apply='كيف تقدّم؟', btn='تواصل مع صاحب العمل', wait='لحظة…',
  fail='ما قدرنا نجيب معلومات التواصل. جرّب كمان شوي.', page='قدّم بموقع الشركة', mail='ابعت إيميل', call='اتصل', wa='واتساب', person='اسأل عن',
  js='زر التواصل بيحتاج JavaScript.', warn='انتبه', warns=['<b>لا تدفع مصاري</b> لحتى تاخد شغل. صاحب العمل الصادق ما بيطلب.', '<b>لا تبعت صورة هويتك ولا <bdi>BSN</bdi> ولا معلومات بنكك</b> وقت التقديم. بينطلبوا بس بعد ما توقّع العقد.', 'قبل التوقيع افحص عقدك بـ<a href="/calculators/contract-check.html">فاحص العقد</a>.'],
  report='بلّغ عن هالإعلان', src='الإعلان من صاحب العمل. تأكدنا من رقم KVK {kvk} ومن التواصل مع الشركة بتاريخ {d}. نحنا مو طرف بالعقد وما منشوف طلبك.', cv='ما عندك سيرة ذاتية؟ <a href="/cv.html">اعملها هون</a>', per='بالساعة'),
 'nl': dict(home='/nl/', home_t='Home', work='Route naar werk', emp='Werkgever', place='Plaats', hours='Uren per week', contract='Contract', pay='Bruto uurloon', dutch='Nederlands', kinds=('Rechtstreeks bij de werkgever', 'Via een uitzendbureau'),
  none='Niet nodig', until='Vacature open tot en met', text='Over het werk', textnote='', apply='Zo solliciteer je', btn='Neem contact op met de werkgever', wait='Even geduld…',
  fail='De contactgegevens laden niet. Probeer het zo nog eens.', page='Solliciteer op de site van het bedrijf', mail='Stuur een e-mail', call='Bel', wa='WhatsApp', person='Vraag naar',
  js='De contactknop heeft JavaScript nodig.', warn='Let op', warns=['<b>Betaal nooit</b> om werk te krijgen. Een eerlijke werkgever vraagt dat niet.', '<b>Stuur geen kopie van je ID, geen BSN en geen bankgegevens</b> bij je sollicitatie. Die zijn pas nodig als je het contract tekent.', 'Controleer je contract voor je tekent met de <a href="/nl/calculators/contract-check.html">contractcheck</a>.'],
  report='Meld deze vacature', src='Deze vacature komt van de werkgever. We controleerden KVK-nummer {kvk} en het contact met het bedrijf op {d}. We zijn geen partij bij het contract en zien je sollicitatie niet.', cv='Nog geen cv? <a href="/nl/cv.html">Maak het hier</a>', per='per uur'),
 'en': dict(home='/en/', home_t='Home', work='Route to work', emp='Employer', place='Place', hours='Hours a week', contract='Contract', pay='Gross hourly pay', dutch='Dutch needed', kinds=('Directly with the employer', 'Through a temp agency'),
  none='Not needed', until='Open until', text='About the job', textnote='This text is in Dutch, as the employer wrote it.', apply='How to apply', btn='Contact the employer', wait='One moment…',
  fail='The contact details did not load. Try again in a moment.', page='Apply on the company’s site', mail='Send an email', call='Call', wa='WhatsApp', person='Ask for',
  js='The contact button needs JavaScript.', warn='Be careful', warns=['<b>Never pay</b> to get a job. An honest employer does not ask for that.', '<b>Do not send a copy of your ID, your BSN or bank details</b> when you apply. They are only needed once you sign the contract.', 'Check your contract before you sign with the <a href="/en/calculators/contract-check.html">contract check</a>.'],
  report='Report this vacancy', src='This vacancy comes from the employer. We checked KVK number {kvk} and the contact with the company on {d}. We are not a party to the contract and do not see your application.', cv='No CV yet? <a href="/en/cv.html">Make one here</a>', per='an hour'),
}


def jsonld(v):
    pay, hours = numbers(v['pay']), numbers(v['hours'])
    kinds = [k for k in ('FULL_TIME' if hours[-1] >= 36 else 'PART_TIME', 'TEMPORARY' if v['contract'] == 'tijdelijk' else CONTRACTS[v['contract']][3]) if k]
    val = {'@type': 'QuantitativeValue', 'unitText': 'HOUR', **({'value': pay[0]} if len(pay) == 1 else {'minValue': pay[0], 'maxValue': pay[1]})}
    return {'@context': 'https://schema.org', '@type': 'JobPosting', 'title': v['title'], 'description': ''.join(f'<p>{html.escape(x)}</p>' for x in v['text'].split('\n') if x.strip()),
            'datePosted': v['date'], 'validThrough': v['until'] + 'T23:59:59+01:00', 'employmentType': kinds, 'identifier': {'@type': 'PropertyValue', 'name': 'Gids Nederland', 'value': v['id']},
            'hiringOrganization': {'@type': 'Organization', 'name': v['employer']}, 'directApply': False,
            'jobLocation': {'@type': 'Place', 'address': {'@type': 'PostalAddress', 'addressLocality': v['place'], 'addressCountry': 'NL'}},
            'baseSalary': {'@type': 'MonetaryAmount', 'currency': 'EUR', 'value': val}}


def body(v, lang):
    from build_page import tool_head
    t, i, e = L[lang], ('ar', 'nl', 'en').index(lang), {k: html.escape(str(x)) for k, x in v.items()}
    pay = ' – '.join('€ ' + (money(n).replace('.', ',') if lang == 'nl' else money(n)) for n in numbers(v['pay']))
    ltr = lambda x: f'<bdi dir="ltr">{x}</bdi>'
    rows = [(t['emp'], f'<bdi>{e["employer"]}</bdi><br>{t["kinds"][KINDS.index(v["kind"])]}'), (t['place'], f'<bdi>{e["place"]}</bdi>'), (t['hours'], ltr(' – '.join(f'{n:g}' for n in numbers(v['hours'])))),
            (t['contract'], CONTRACTS[v['contract']][i]), (t['pay'], ltr(pay)), (t['dutch'], t['none'] if v['dutch'] == 'geen' else v['dutch']), (t['until'], ltr('-'.join(reversed(v['until'].split('-')))))]
    text = ''.join(f'<p>{x}</p>' for x in e['text'].split('\n') if x.strip())
    own = f'<p>{html.escape(v[lang])}</p>' if lang != 'nl' and v.get(lang) else ''   # optional short translation, written when approving
    mail = f'mailto:info@gidsnederland.nl?subject={quote("Melding vacature " + v["id"])}'
    words = {k: t[k] for k in ('wait', 'fail', 'page', 'mail', 'call', 'wa', 'person')}
    return (f'<main id="content" class="wrap"><nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="{t["home"]}"><span>{t["home_t"]}</span></a></li><li><a href="{t["home"]}calculators/werk-route.html#jobs"><span>{t["work"]}</span></a></li>'
            f'<li aria-current="page"><span><bdi>{e["title"]}</bdi></span></li></ol></nav><article class="reader">' +
            tool_head(f'<bdi>{e["employer"]}</bdi>', 'gi-briefcase', '#7a3e00', f'<bdi lang="nl">{e["title"]}</bdi>', f'<bdi>{e["place"]}</bdi> · {ltr(pay)} {t["per"]}', [('#apply', t['apply']), ('#work', t['text'])]) +
            f'<section id="apply"><h2>{t["apply"]}</h2><p><button type="button" class="kp-btn" id="vc-btn" data-src="{WORKER}{v["id"]}" data-title="{e["title"]}" data-t="{html.escape(json.dumps(words, ensure_ascii=False))}">{t["btn"]}</button></p>'
            f'<div id="vc-out" role="status"></div><noscript><p>{t["js"]}</p></noscript><p>{t["cv"]}</p><div class="notice"><strong>{t["warn"]}</strong><ul>' + ''.join(f'<li>{x}</li>' for x in t['warns']) + '</ul></div></section>'
            f'<section id="work"><h2>{t["text"]}</h2>{own}<dl class="vc-facts">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in rows) + f'</dl>{"<p class=muted>" + t["textnote"] + "</p>" if t["textnote"] else ""}<div lang="nl" dir="ltr">{text}</div></section>'
            f'<p class="muted">{t["src"].format(kvk=ltr(v["kvk"]), d=ltr("-".join(reversed(v["checked"].split("-")))))}</p><p><a class="chip" href="{mail}">{t["report"]}</a></p></article></main>')


HEAD = ('<link rel="stylesheet" href="/assets/tools.css?v=1"><link rel="stylesheet" href="/assets/tool-app.css?v=2"><link rel="stylesheet" href="/assets/koppelen.css?v=1"><link rel="stylesheet" href="/assets/vacature.css?v=1">'
        '<script src="/assets/vacature-contact.js?v=1" defer></script>')


def expire(today):
    """Forget expired vacancies: data, pages and sitemap lines."""
    rows = [v for v in load() if v['until'] >= today.isoformat()]
    if rows != load():
        save(rows)
    live = {v['id'] for v in rows}
    gone = [f for d in ('', 'nl/', 'en/') for f in (ROOT / d / 'vacatures').glob('*.html') if f.stem not in live]
    if gone:
        p = ROOT / 'sitemap.xml'; s = p.read_text(encoding='utf-8')
        for f in gone:
            loc = re.escape(f'{SITE}/{f.relative_to(ROOT).as_posix()}')
            s = re.sub(rf'  <url>\n\s*<loc>{loc}</loc>.*?</url>\n', '', s, flags=re.S)
            f.unlink(); print('removed', f.relative_to(ROOT))
        p.write_text(s, encoding='utf-8')
    return rows


def build(today):
    sys.path.insert(0, str(ROOT / 'tools' / 'pages'))
    from build_page import page
    for v in expire(today):
        path = f'vacatures/{v["id"]}.html'
        for lang in L:
            title = f'{v["title"]} in {v["place"]}' if lang != 'ar' else f'{v["title"]} · {v["place"]}'
            desc = f'{v["title"]}, {v["employer"]}, {v["place"]}. {L[lang]["hours"]}: {v["hours"]}. {L[lang]["pay"]}: € {v["pay"]}. {L[lang]["until"]} {v["until"]}.'
            print(page(lang=lang, path=path if lang == 'ar' else f'{lang}/{path}', twin='nl/' + path if lang == 'ar' else path, title=title, desc=desc, main=body(v, lang), head_extra=HEAD, jsonld=jsonld(v), en='en/' + path))


def main(a):
    today = dt.date.today()
    if a[:1] == ['add'] and len(a) == 4 and a[2] == '--checked':
        dt.date.fromisoformat(a[3])
        v = parse(Path(a[1]).read_text(encoding='utf-8')); bad = problems(v)
        if bad:
            sys.exit('not added:\n- ' + '\n- '.join(bad))
        row = make(v, a[3], today)
        kv(row['id'], {k: v[k] for k in CONTACT if v.get(k)}, int(dt.datetime.fromisoformat(row['until'] + 'T23:59:59+00:00').timestamp()))
        save(load() + [row]); print('added', row['id'])
    elif a == ['build']:
        build(today)
    elif a == ['expire']:
        expire(today)
    elif a[:1] == ['stop'] and len(a) == 2:
        rows = load(); assert any(v['id'] == a[1] for v in rows), 'unknown id'
        kv(a[1]); save([v for v in rows if v['id'] != a[1]]); expire(today)
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])
