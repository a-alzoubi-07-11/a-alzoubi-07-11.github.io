"""Build the «حاسبة مهلة الاعتراض / Bezwaartermijn berekenen» tool pages (AR + NL).

Run: python3 tools/pages/make_bezwaartermijn.py
Logic: assets/bezwaartermijn.js (Awb art. 6:7, 6:8, 6:9 + Algemene termijnenwet).
"""
import os, sys

sys.path.insert(0, os.path.dirname(__file__))
from build_page import page, SITE  # noqa: E402

SLUG = 'bezwaartermijn'
AR_PATH = f'calculators/{SLUG}.html'
NL_PATH = f'nl/calculators/{SLUG}.html'
EN_PATH = f'en/calculators/{SLUG}.html'
HEAD = ('<link rel="stylesheet" href="/assets/tools.css?v=1"><link rel="stylesheet" href="/assets/bezwaartermijn.css?v=1">'
        '<script src="/assets/bezwaartermijn.js?v=1" defer></script>')
SOURCES = [
    ('wetten.overheid.nl · Algemene wet bestuursrecht, artikel 6:7 (termijn zes weken)', 'https://wetten.overheid.nl/jci1.3:c:BWBR0005537&hoofdstuk=6&afdeling=6.2&artikel=6:7'),
    ('wetten.overheid.nl · Awb artikel 6:8 (aanvang termijn)', 'https://wetten.overheid.nl/jci1.3:c:BWBR0005537&hoofdstuk=6&afdeling=6.2&artikel=6:8'),
    ('wetten.overheid.nl · Awb artikel 6:9 (tijdig per post)', 'https://wetten.overheid.nl/jci1.3:c:BWBR0005537&hoofdstuk=6&afdeling=6.2&artikel=6:9'),
    ('wetten.overheid.nl · Algemene termijnenwet (weekend en feestdagen)', 'https://wetten.overheid.nl/BWBR0002448/'),
]


def form(L):
    return (f'<section id="termijn" class="tool-section"><h2><span>{L["form_h"]}</span></h2>'
            f'<noscript><p class="notice"><span>{L["noscript"]}</span></p></noscript>'
            '<div class="ns-app"></div></section>')


AR = dict(
    lang='ar', home='/', home_t='الرئيسية', tools='/tools.html', tools_t='أدوات عملية للحياة في هولندا',
    title='حاسبة مهلة الاعتراض',
    page_title='حاسبة مهلة الاعتراض (bezwaar): آخر يوم لترد على رسالة البلدية أو الضرائب أو IND',
    desc='اكتب تاريخ الرسالة وبتعرف فوراً آخر يوم لتقديم الاعتراض (bezwaar) أو الطعن (beroep)، مع حساب العطل الرسمية ونهاية الأسبوع حسب القانون الهولندي.',
    summary='اكتب <b>تاريخ الرسالة</b> وبيطلعلك فوراً <b>آخر يوم</b> لتقديم الاعتراض، وقديش باقي. المهلة العادية <b>6 أسابيع</b> بتبدأ من اليوم اللي بعد تاريخ الرسالة، وإذا آخر يوم وقع سبت أو أحد أو عطلة رسمية، بينتقل ليوم العمل الجاي.',
    form_h='احسب المهلة',
    noscript='الحاسبة تحتاج JavaScript.',
)
NL = dict(
    lang='nl', home='/nl/', home_t='Home', tools='/nl/tools.html', tools_t='Praktische hulpmiddelen voor Nederland',
    title='Bezwaartermijn berekenen',
    page_title='Bezwaartermijn berekenen: tot wanneer kun je bezwaar of beroep instellen?',
    desc='Vul de datum van de brief in en zie direct de laatste dag voor bezwaar of beroep, inclusief weekend en feestdagen volgens de Algemene termijnenwet.',
    summary='Vul de <b>datum van de brief</b> in en zie meteen de <b>laatste dag</b> om bezwaar te maken, en hoeveel dagen je nog hebt. De standaardtermijn is <b>6 weken</b> vanaf de dag na de dagtekening. Valt de laatste dag op een zaterdag, zondag of feestdag, dan schuift hij door naar de volgende werkdag.',
    form_h='Bereken de termijn',
    noscript='Deze rekenhulp vraagt JavaScript.',
)
AR_BODY = '''
<section><h2>كيف بتنحسب المهلة؟</h2>
<ol>
<li><b>6 أسابيع</b> للاعتراض (bezwaar) وللطعن بالمحكمة (beroep)، حسب المادة 6:7 من القانون الإداري العام (Awb).</li>
<li>بتبدأ <b>من اليوم اللي بعد</b> إرسال القرار، وعملياً هو التاريخ المكتوب على الرسالة (المادة 6:8).</li>
<li>إذا آخر يوم وقع <b>سبت أو أحد أو عطلة رسمية</b> (رأس السنة، اثنين الفصح، الصعود، اثنين العنصرة، يوم الملك، 5 أيار، عيد الميلاد يومين)، بتتمدد ليوم العمل الجاي (Algemene termijnenwet).</li>
<li>بالبريد: الرسالة بتنحسب بوقتها إذا انبعتت قبل نهاية المهلة ووصلت خلال أسبوع بعدها (المادة 6:9).</li>
</ol>
<p><b>انتبه:</b> بعض القرارات إلها مهلة أقصر، متل بعض قرارات اللجوء. دايماً شوف المهلة المكتوبة بآخر الرسالة واختارها بالحاسبة.</p>
<p><b>مرتبط:</b> <a href="/beroep/">رسالة طعن جاهزة</a> · <a href="/articles/legal-aid-lawyer-toevoeging.html">المساعدة القانونية والمحامي</a></p>
</section>
'''
NL_BODY = '''
<section><h2>Hoe wordt de termijn berekend?</h2>
<ol>
<li><b>6 weken</b> voor bezwaar en beroep (artikel 6:7 Awb).</li>
<li>De termijn begint <b>op de dag na</b> de bekendmaking van het besluit; in de praktijk de datum op de brief (artikel 6:8 Awb).</li>
<li>Eindigt de termijn op een <b>zaterdag, zondag of algemeen erkende feestdag</b> (Nieuwjaarsdag, tweede paasdag, Hemelvaartsdag, tweede pinksterdag, Koningsdag, 5 mei, eerste en tweede kerstdag), dan loopt hij door tot de volgende werkdag (Algemene termijnenwet).</li>
<li>Per post is je bezwaar op tijd als je het vóór het einde van de termijn verstuurt en het binnen een week daarna binnenkomt (artikel 6:9 Awb).</li>
</ol>
<p><b>Let op:</b> sommige besluiten hebben een kortere termijn, zoals een deel van de asielbesluiten. Kijk altijd naar de termijn onderaan je brief en kies die in de rekenhulp.</p>
<p><b>Zie ook:</b> <a href="/nl/beroep/">Beroepschrift</a> · <a href="/nl/articles/legal-aid-lawyer-toevoeging.html">Rechtsbijstand en toevoeging</a></p>
</section>
'''
AR_FAQ = [
    ('من إيمتى بتبلش مهلة الاعتراض؟', 'من اليوم اللي بعد تاريخ إرسال القرار، يعني عادةً التاريخ المكتوب على الرسالة، مش يوم ما وصلتك.'),
    ('شو بصير إذا آخر يوم كان عطلة؟', 'إذا وقع سبت أو أحد أو عطلة رسمية، المهلة بتتمدد ليوم العمل اللي بعده. الحاسبة بتعمل هالشي لحالها.'),
    ('فاتتني المهلة، شو بعمل؟', 'قدّم الاعتراض بأسرع وقت واشرح سبب التأخير. الجهة بتقرر إذا التأخير معذور (verschoonbaar). إذا رفضوه، ما بيدرسوا الاعتراض.'),
    ('هل بقدر أقدم الاعتراض بدون كل الأسباب؟', 'نعم، بتقدر تبعت اعتراض قصير (pro forma) قبل نهاية المهلة وتطلب وقت لتكمل الأسباب.'),
]
NL_FAQ = [
    ('Wanneer begint de bezwaartermijn?', 'Op de dag na de bekendmaking van het besluit, meestal de datum op de brief, niet de dag waarop je hem ontving.'),
    ('Wat als de laatste dag een feestdag is?', 'Valt die op een zaterdag, zondag of algemeen erkende feestdag, dan loopt de termijn door tot de eerstvolgende werkdag. De rekenhulp doet dat automatisch.'),
    ('Termijn gemist, wat nu?', 'Dien zo snel mogelijk in en leg uit waarom je te laat bent. De instantie beoordeelt of de overschrijding verschoonbaar is; zo niet, dan wordt het bezwaar niet-ontvankelijk.'),
    ('Kan ik bezwaar maken zonder alle gronden?', 'Ja, met een pro-formabezwaar vóór het einde van de termijn. Je vraagt dan om extra tijd voor de gronden.'),
]
AI = {
    'ar': 'راجع الناشر أحمد الزعبي هذه الأداة. القواعد مأخوذة من نص القانون على wetten.overheid.nl كما هو مذكور تحت المصادر. المهلة المكتوبة برسالتك هي الأساس.',
    'nl': 'De uitgever Ahmad Alzoubi heeft deze tool gecontroleerd. De regels komen uit de wettekst op wetten.overheid.nl (zie bronnen). De termijn in je eigen brief is leidend.',
}


def build(L, body, faq, path, twin):
    lang = L['lang']
    crumbs = (f'<nav class="breadcrumbs" aria-label="{'Breadcrumb' if lang == 'en' else 'مسار التنقل / Kruimelpad'}"><ol><li><a href="{L["home"]}"><span>{L["home_t"]}</span></a></li>'
              f'<li><a href="{L["tools"]}"><span>{L["tools_t"]}</span></a></li><li aria-current="page"><span>{L["title"]}</span></li></ol></nav>')
    faq_h = {'ar': 'أسئلة شائعة', 'nl': 'Veelgestelde vragen', 'en': 'Frequently asked questions'}[lang]
    src_h = {'ar': 'المصادر الرسمية', 'nl': 'Bronnen', 'en': 'Official sources'}[lang]
    faq_html = f'<section><h2>{faq_h}</h2>' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq) + '</section>'
    src_html = f'<section><h2>{src_h}</h2><ul>' + ''.join(f'<li><a href="{u}" rel="noopener" target="_blank">{t}</a></li>' for t, u in SOURCES) + '</ul></section>'
    main = (f'<main id="content" class="wrap">{crumbs}<article class="reader"><h1><span>{L["page_title"]}</span></h1>'
            f'<p class="summary"><span>{L["summary"]}</span></p>'
            + ('' if lang == 'en' else f'<p class="muted"><a href="/{EN_PATH}" hreflang="en" lang="en">English version</a></p>') + form(L) + body + faq_html + src_html
            + f'<p class="muted"><span>{AI[lang]}</span></p></article></main>')
    url = f'{SITE}/{path}'
    jsonld = [
        {'@context': 'https://schema.org', '@type': 'WebApplication', 'name': L['title'], 'url': url, 'description': L['desc'],
         'applicationCategory': 'UtilitiesApplication', 'operatingSystem': 'Any', 'inLanguage': lang,
         'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'EUR'}},
        {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]},
        {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': L['home_t'], 'item': SITE + L['home']},
            {'@type': 'ListItem', 'position': 2, 'name': L['tools_t'], 'item': SITE + L['tools']},
            {'@type': 'ListItem', 'position': 3, 'name': L['title'], 'item': url}]},
    ]
    return page(lang=lang, path=path, twin=twin, title=L['title'], desc=L['desc'], main=main, head_extra=HEAD, jsonld=jsonld, en=EN_PATH)


from en_text import EN_PAGES  # noqa: E402

if __name__ == '__main__':
    E = EN_PAGES[SLUG]
    AI['en'] = E['ai']
    print(build(E['L'], E['body'], E['faq'], EN_PATH, AR_PATH))
    print(build(AR, AR_BODY, AR_FAQ, AR_PATH, NL_PATH))
    print(build(NL, NL_BODY, NL_FAQ, NL_PATH, AR_PATH))
