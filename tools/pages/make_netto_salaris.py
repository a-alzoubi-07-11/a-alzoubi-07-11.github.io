"""Build the «حاسبة الراتب الصافي / Netto salaris berekenen» tool pages (AR + NL).

Run: python3 tools/pages/make_netto_salaris.py
Logic: assets/netto-salaris.js + assets/salary-model.js; rates in data/rates.json (salary = 2026, salary2027 = 2027).
"""
import os, sys

sys.path.insert(0, os.path.dirname(__file__))
from build_page import page, SITE  # noqa: E402

SLUG = 'netto-salaris'
AR_PATH = f'calculators/{SLUG}.html'
NL_PATH = f'nl/calculators/{SLUG}.html'
EN_PATH = f'en/calculators/{SLUG}.html'
HEAD = ('<link rel="stylesheet" href="/assets/tools.css?v=1"><link rel="stylesheet" href="/assets/netto-salaris.css?v=1">'
        '<script src="/assets/salary-model.js?v=2" defer></script><script src="/assets/netto-salaris.js?v=1" defer></script>')
BD = 'https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/inkomstenbelasting/heffingskortingen_boxen_tarieven/'
SOURCES = [
    ('Belastingdienst · Box 1: tarieven 2026 en 2027', BD + 'boxen_en_tarieven/box_1/box_1'),
    ('Belastingdienst · Tabel algemene heffingskorting 2027', BD + 'heffingskortingen/algemene_heffingskorting/tabel-algemene-heffingskorting-2027'),
    ('Belastingdienst · Tabel arbeidskorting 2027', BD + 'heffingskortingen/arbeidskorting/tabel-arbeidskorting-2027'),
    ('Belastingdienst · Tabel algemene heffingskorting 2026', BD + 'heffingskortingen/algemene_heffingskorting/tabel-algemene-heffingskorting-2026'),
    ('Belastingdienst · Tabel arbeidskorting 2026', BD + 'heffingskortingen/arbeidskorting/tabel-arbeidskorting-2026'),
]


def form(L):
    return (f'<section id="netto" class="tool-section"><h2><span>{L["form_h"]}</span></h2>'
            f'<noscript><p class="notice"><span>{L["noscript"]}</span></p></noscript>'
            '<div class="ns-app"></div></section>')


AR = dict(
    lang='ar', home='/', home_t='الرئيسية', tools='/tools.html', tools_t='أدوات عملية للحياة في هولندا',
    title='حاسبة الراتب الصافي',
    page_title='حاسبة الراتب الصافي في هولندا 2026 و2027: من bruto إلى netto',
    desc='اكتب راتبك الإجمالي وبتشوف فوراً الصافي بالشهر والسنة لعام 2026 أو 2027، مع الضريبة والخصومات وأموال العطلة، بأرقام مصلحة الضرائب الرسمية.',
    summary='اكتب راتبك <b>bruto</b> وبيطلعلك فوراً <b>الصافي بالشهر</b>، مع الضريبة والخصمين (algemene heffingskorting وarbeidskorting) وأموال العطلة. الأرقام من جداول مصلحة الضرائب لـ 2026 و2027. ما في تسجيل، والحساب كله على جهازك.',
    form_h='احسب راتبك',
    noscript='الحاسبة تحتاج JavaScript.',
)
NL = dict(
    lang='nl', home='/nl/', home_t='Home', tools='/nl/tools.html', tools_t='Praktische hulpmiddelen voor Nederland',
    title='Netto salaris berekenen',
    page_title='Bruto netto berekenen 2026 en 2027: wat houd je over van je salaris?',
    desc='Vul je brutoloon in en zie direct je netto per maand en per jaar voor 2026 of 2027, met loonheffing, heffingskortingen en vakantiegeld, op basis van de officiële tabellen.',
    summary='Vul je <b>brutoloon</b> in en zie meteen je <b>netto per maand</b>, met de loonheffing, de algemene heffingskorting, de arbeidskorting en je vakantiegeld. Op basis van de tabellen van de Belastingdienst voor 2026 en 2027. Geen account; alles rekent op je apparaat.',
    form_h='Bereken je netto',
    noscript='Deze rekenhulp vraagt JavaScript.',
)
AR_BODY = '''
<section><h2>شو بتحسب الحاسبة بالضبط؟</h2>
<ol>
<li><b>الضريبة بالشرائح:</b> 2027: حتى 39,337 يورو بالسنة 35.84%، بعدها حتى 80,819 يورو 38.02%، وفوقها 49.50%. (2026: 35.75% حتى 38,883، و37.56% حتى 78,426، و49.50% فوقها.) الشريحة الأولى فيها التأمينات الوطنية (AOW وغيرها).</li>
<li><b>الخصم العام (algemene heffingskorting):</b> حتى 3,164 يورو بالسنة في 2027، وبيقلّ كل ما زاد دخلك فوق 30,910 يورو.</li>
<li><b>خصم العمل (arbeidskorting):</b> حتى 5,791 يورو بالسنة في 2027 لمن يشتغل.</li>
<li>الصافي = الإجمالي ناقص (الضريبة ناقص الخصمين).</li>
</ol>
<p>الخصمين بياخدهم صاحب العمل الأساسي بس. إذا عندك <b>شغل تاني</b>، اختار «عمل ثاني»: الشغل التاني بينقطع منه ضريبة أكتر، وبترجع الفرق بالتصريح السنوي.</p>
</section>
<section><h2>ليش القسيمة الحقيقية ممكن تختلف شوي؟</h2>
<ul>
<li><b>التقاعد (pensioen):</b> كتير شركات بتقطع اشتراك تقاعد من الـbruto. الحاسبة ما بتعرف نسبتك، فشوفها على القسيمة.</li>
<li>الحاسبة بتحسب على <b>السنة كاملة</b>؛ صاحب العمل بيقطع كل شهر حسب جداول شهرية، فممكن يطلع فرق صغير بيتصلّح بالتصريح السنوي.</li>
<li>الحاسبة لمن هو تحت سن الـAOW، وعنده راتب واحد، وبلا خصومات تانية.</li>
</ul>
<p><b>مرتبط:</b> <a href="/articles/dutch-payslip-explained.html">شرح قسيمة الراتب سطراً سطراً</a> · <a href="/articles/ind-income-requirement-bruto-netto.html">شرط الدخل عند IND (bruto أو netto)</a> · <a href="/articles/minimum-wage-netherlands.html">الحد الأدنى للأجور</a> · <a href="/calculators/zorgtoeslag.html">حاسبة zorgtoeslag</a></p>
</section>
'''
NL_BODY = '''
<section><h2>Wat rekent de tool precies?</h2>
<ol>
<li><b>Belasting in schijven:</b> 2027: tot € 39.337 per jaar 35,84%, daarna tot € 80.819 38,02%, daarboven 49,50%. (2026: 35,75% tot € 38.883, 37,56% tot € 78.426, 49,50% daarboven.) In de eerste schijf zitten de premies volksverzekeringen.</li>
<li><b>Algemene heffingskorting:</b> maximaal € 3.164 per jaar in 2027, lager naarmate je inkomen boven € 30.910 stijgt.</li>
<li><b>Arbeidskorting:</b> maximaal € 5.791 per jaar in 2027 voor werkenden.</li>
<li>Netto = bruto min (belasting min beide kortingen).</li>
</ol>
<p>De kortingen krijg je alleen via je hoofdbaan (loonheffingskorting). Heb je een <b>tweede baan</b>? Kies «tweede baan»: daar wordt meer ingehouden, en het verschil krijg je terug via je aangifte.</p>
</section>
<section><h2>Waarom kan je loonstrook iets afwijken?</h2>
<ul>
<li><b>Pensioen:</b> veel werkgevers houden pensioenpremie in op je bruto. Die kent de tool niet; kijk op je loonstrook.</li>
<li>De tool rekent per <b>heel jaar</b>; je werkgever houdt maandelijks in volgens loonbelastingtabellen. Een klein verschil wordt verrekend in je aangifte.</li>
<li>Voor wie onder de AOW-leeftijd is, één baan heeft en geen andere aftrekposten.</li>
</ul>
<p><b>Zie ook:</b> <a href="/nl/articles/dutch-payslip-explained.html">Loonstrook uitgelegd</a> · <a href="/nl/articles/ind-income-requirement-bruto-netto.html">Inkomenseis IND (bruto of netto)</a> · <a href="/nl/articles/minimum-wage-netherlands.html">Minimumloon</a> · <a href="/nl/calculators/zorgtoeslag.html">Zorgtoeslag berekenen</a></p>
</section>
'''
AR_FAQ = [
    ('كيف بحسب الراتب الصافي من الإجمالي بهولندا؟', 'اكتب الـbruto بالحاسبة فوق. هي بتطبّق الشرائح الضريبية الرسمية والخصمين (algemene heffingskorting وarbeidskorting) لـ 2026 أو 2027.'),
    ('هل أموال العطلة (vakantiegeld) بتتحسب؟', 'نعم. 8% من الإجمالي. إذا بتاخدها بمايو، الحاسبة بتعطيك الصافي الشهري لحاله ومبلغ أموال العطلة الصافي لحاله.'),
    ('شو الفرق بين 2026 و2027؟', 'بـ 2027 الشرائح صارت أعلى شوي (39,337 و80,819 يورو)، والخصم العام صار 3,164 يورو وخصم العمل حتى 5,791 يورو.'),
    ('IND بتاخد الـbruto ولا الـnetto؟', 'الـbruto (sv-loon على القسيمة). التفاصيل والجدول بدليل شرط الدخل عند IND.'),
]
NL_FAQ = [
    ('Hoe reken ik bruto naar netto?', 'Vul je bruto in bij de rekenhulp hierboven. Die past de officiële belastingschijven en de algemene heffingskorting en arbeidskorting voor 2026 of 2027 toe.'),
    ('Telt vakantiegeld mee?', 'Ja, 8% van je bruto. Krijg je het in mei, dan zie je je maandelijkse netto en het netto vakantiegeld apart.'),
    ('Wat is het verschil tussen 2026 en 2027?', 'In 2027 zijn de schijfgrenzen iets hoger (€ 39.337 en € 80.819), de algemene heffingskorting is € 3.164 en de arbeidskorting maximaal € 5.791.'),
    ('Kijkt de IND naar bruto of netto?', 'Naar bruto (het sv-loon op je loonstrook). Zie de gids over de inkomenseis van de IND.'),
]
AI = {
    'ar': 'راجع الناشر أحمد الزعبي هذه الأداة. النتيجة تقديرية حسب الأرقام اللي بتدخلها، والأرقام مأخوذة من مصلحة الضرائب كما هو مذكور تحت المصادر.',
    'nl': 'De uitgever Ahmad Alzoubi heeft deze tool gecontroleerd. De uitkomst is een schatting op basis van je eigen bedragen; de tarieven komen van de Belastingdienst (zie bronnen).',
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
