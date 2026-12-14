"""Build the «أنسب عقد كهربا وغاز / Energiecontract vergelijken» tool pages (AR + NL).

Run: python3 tools/pages/make_energiekeuze.py
Logic: assets/energiekeuze.js (uses assets/zorgkeuze.css). Data: assets/energie/tarieven.json.
"""
import os, sys

sys.path.insert(0, os.path.dirname(__file__))
from build_page import page, SITE  # noqa: E402

SLUG = 'energiecontract-vergelijken'
AR_PATH = f'calculators/{SLUG}.html'
NL_PATH = f'nl/calculators/{SLUG}.html'
HEAD = ('<link rel="stylesheet" href="/assets/tools.css?v=1"><link rel="stylesheet" href="/assets/zorgkeuze.css?v=8">'
        '<script src="/assets/energiekeuze.js?v=7" defer></script>')

SOURCES = [
    ('Energievergelijk.nl · Prijzen per leverancier (dagelijks bijgewerkt)', 'https://www.energievergelijk.nl/energieprijzen'),
    ('Energievergelijk.nl · Welkomstkorting per contract en looptijd (11-12-2026)', 'https://www.energievergelijk.nl/nieuws/de-10-goedkoopste-energiecontracten-als-je-de-welkomstkorting-niet-meetelt'),
    ('ACM ConsuWijzer · Tips bij het kiezen van een energieleverancier', 'https://consument.acm.nl/elektriciteit-en-gas/overstappen-vergelijken-en-verhuizen/tips-bij-het-kiezen-van-een-energieleverancier'),
    ('ACM ConsuWijzer · Opzegvergoeding en opzegtermijn', 'https://consument.acm.nl/elektriciteit-en-gas/overstappen-vergelijken-en-verhuizen/energiecontract-opzeggen-alles-over-opzegvergoeding-en-opzegtermijn'),
    ('Rijksoverheid · Salderingsregeling stopt in 2027', 'https://www.rijksoverheid.nl/themas/klimaat-milieu-en-natuur/energie-thuis/salderingsregeling'),
    ('Rijksoverheid · Opbouw energierekening', 'https://www.rijksoverheid.nl/documenten/vraag-en-antwoord/energie-thuis/opbouw-energierekening'),
]


def form(L):
    return (f'<section id="energiekeuze" class="tool-section"><h2><span>{L["form_h"]}</span></h2>'
            f'<noscript><p class="notice"><span>{L["noscript"]}</span></p></noscript>'
            '<div class="zk-app" aria-live="polite"></div></section>')


AR = dict(
    lang='ar', home='/', home_t='الرئيسية', tools='/tools.html', tools_t='أدوات عملية للحياة في هولندا',
    title='أنسب عقد كهربا وغاز',
    page_title='قارن عقود الكهربا والغاز بهولندا: أي شركة أرخص إلك هلق؟',
    desc='قارن أسعار 20 شركة كهربا وغاز بهولندا (عقود ثابتة لسنة أو سنتين أو 3 سنين، ومتغيّرة) حسب استهلاكك. بتشوف أرخص 6 شركات لكل مدة ملوّنة (ممتاز، متوسط، أغلى) مع الكاش باك، وقديش بتوفّر بالسنة، ونصايح عن غرامة الإلغاء والألواح الشمسية بـ 2027.',
    summary='جاوب على أسئلة قصيرة: شركتك الحالية، نوع عقدك، استهلاكك (أو عدد الأشخاص بالبيت)، وإذا عندك غاز أو ألواح شمسية. بتطلعلك <b>3 مقارنات: عقود سنة، سنتين، و3 سنين</b>، بكل وحدة أرخص 6 شركات ملوّنة بالأخضر (ممتاز) والبرتقالي (متوسط) والأحمر (أغلى)، مع <b>الكاش باك</b> لكل عرض وشروطه، و<b>قديش بتوفّر بالسنة</b>.',
    form_h='قارن عقدك',
    noscript='الأداة تحتاج JavaScript.',
)
NL = dict(
    lang='nl', home='/nl/', home_t='Home', tools='/nl/tools.html', tools_t='Praktische hulpmiddelen voor Nederland',
    title='Energiecontract vergelijken',
    page_title='Energiecontract vergelijken: welke leverancier is nu het voordeligst voor jou?',
    desc='Vergelijk de tarieven van 20 energieleveranciers (1, 2 of 3 jaar vast en variabel) op jouw verbruik. Je ziet per looptijd de 6 goedkoopste, in kleur (uitstekend, gemiddeld, duurder) en met cashback, wat je per jaar bespaart, en tips over opzegvergoeding en zonnepanelen in 2027.',
    summary='Beantwoord een paar korte vragen: je huidige leverancier, je contract, je verbruik (of het aantal bewoners), gas en zonnepanelen. Je ziet <b>3 vergelijkingen: 1, 2 en 3 jaar vast</b>, elk met de 6 goedkoopste in groen (uitstekend), oranje (gemiddeld) en rood (duurder), met de <b>cashback</b> per aanbod en de voorwaarden, en <b>wat je per jaar bespaart</b>.',
    form_h='Vergelijk je contract',
    noscript='Deze tool vraagt JavaScript.',
)
AR_BODY = '''
<section><h2>كيف بنقارن؟</h2>
<ul>
<li>بنحسب لكل عقد: <b>سعر الكيلوواط × استهلاكك من الكهربا</b> + <b>سعر متر الغاز × استهلاكك من الغاز</b>. الأسعار مع ضريبة الطاقة والـ BTW.</li>
<li><b>رسوم الشبكة وخصم الضريبة</b> نفسهم عند كل الشركات، لأنها بتعتمد على عنوانك مش على الشركة، فما بيغيّروا الترتيب.</li>
<li><b>الكاش باك (welkomstkorting)</b> محسوب: بنطرحه من السعر وبنقسمه على سنين العقد، فعقد 3 سنين مع كاش باك 600 يورو بينقص 200 يورو بالسنة. الأرقام عند استهلاك 2,300 kWh و900 m³، وهي للزبائن الجدد عادةً.</li>
<li><b>الرسوم الثابتة للشركة</b> (تقريباً 144 لـ 240 يورو بالسنة) مش محسوبة، فشوفها على موقع الشركة قبل ما تقرر.</li>
<li><b>الألوان:</b> أخضر يعني الفرق عن الأرخص بنفس المدة 30 يورو بالسنة أو أقل، برتقالي لحد 100 يورو، أحمر أكتر من هيك.</li>
<li>العقود الديناميكية مش بالجدول، لأنو سعرها بيتغيّر كل ساعة. لهيك عنا أداة <a href="/calculators/stroomprijs-vandaag.html">أرخص ساعات الكهربا اليوم</a>.</li>
</ul>
<p class="muted">الأسعار من جدول الأسعار لكل شركة على Energievergelijk.nl، وبنحدّثها بشكل دوري. الترتيب حسب السعر واستهلاكك بس.</p>
</section>
'''
NL_BODY = '''
<section><h2>Hoe vergelijken we?</h2>
<ul>
<li>Per contract: <b>stroomtarief × jouw stroomverbruik</b> + <b>gastarief × jouw gasverbruik</b>, inclusief energiebelasting en btw.</li>
<li><b>Netbeheerkosten en de belastingvermindering</b> zijn bij elke leverancier gelijk (ze hangen af van je adres), dus ze veranderen de volgorde niet.</li>
<li><b>De cashback (welkomstkorting)</b> telt mee: we trekken hem af en verdelen hem over de looptijd, dus 3 jaar vast met € 600 cashback scheelt € 200 per jaar. Bedragen bij 2.300 kWh en 900 m³, meestal alleen voor nieuwe klanten.</li>
<li><b>Vaste leveringskosten</b> (ongeveer € 144 tot € 240 per jaar) zitten er niet in; controleer ze bij de leverancier.</li>
<li><b>Kleuren:</b> groen is hooguit € 30 per jaar duurder dan de goedkoopste met dezelfde looptijd, oranje tot € 100, rood meer.</li>
<li>Dynamische contracten staan niet in de tabel omdat de prijs per uur verandert; daarvoor is <a href="/nl/calculators/stroomprijs-vandaag.html">stroomprijs vandaag</a>.</li>
</ul>
<p class="muted">Tarieven uit het overzicht per leverancier van Energievergelijk.nl, regelmatig bijgewerkt. De volgorde hangt alleen af van prijs en jouw verbruik.</p>
</section>
'''
AR_FAQ = [
    ('ليش ما فيكم تحسبوا الفاتورة كاملة؟', 'لأنو رسوم الشبكة بتعتمد على عنوانك والجهة اللي بتدير الشبكة بمنطقتك، وخصم الضريبة نفسه لكل الناس. هدول ما بيفرقوا بين الشركات، فبنقارن الجزء اللي بيفرق: سعر الكهربا والغاز.'),
    ('ثابت أو متغيّر، شو الأحسن؟', 'الثابت بيعطيك سعر ما بيتغيّر لسنة أو أكتر، ومنيح إذا بدك راحة بال. المتغيّر بتقدر تلغيه بأي وقت بدون غرامة، بس سعره ممكن يطلع. الأداة بتعطيك الأرخص حسب اختيارك.'),
    ('إذا لغيت عقدي الثابت قبل وقته، بدفع غرامة؟', 'ممكن، اسمها opzegvergoeding. اسأل شركتك قديش رح تكون، وقارنها بالتوفير. بالعقد المتغيّر ما في غرامة.'),
    ('كيف بعرف استهلاكي؟', 'على الفاتورة السنوية (jaarafrekening) أو بتطبيق شركتك. إذا ما بتعرف، الأداة بتقدّر حسب عدد الأشخاص بالبيت.'),
    ('عندي ألواح شمسية، شو بيتغيّر؟', 'من 1 يناير 2027 بتنتهي الـ salderingsregeling. الكهربا اللي بترجّعها ما عاد بتنشطب من استهلاكك، وبتاخد عليها تعويض من الشركة، فقارن التعويض والتكاليف بين الشركات.'),
    ('الكاش باك إلي إذا أنا زبون عندهم أصلاً؟', 'عادةً لا. الكاش باك (welkomstkorting) غالباً للزبائن الجدد اللي بينقلوا للشركة. بعض الشركات بتعطي شي للي بيمدّد، بس أقل. وغالباً بينحسب بآخر العقد، وإذا لغيت قبل وقته ممكن تخسره. تأكد من شروط العرض على موقع الشركة.'),
    ('التبديل صعب؟', 'لا. بتسجّل بالشركة الجديدة، وهي بتلغي القديمة. وعندك 14 يوم تتراجع إذا غيّرت رأيك.'),
]
NL_FAQ = [
    ('Waarom niet de hele rekening?', 'Netbeheerkosten hangen af van je adres en netbeheerder, de belastingvermindering is voor iedereen gelijk. Die verschillen niet per leverancier, dus we vergelijken wat wél verschilt: het stroom- en gastarief.'),
    ('Vast of variabel?', 'Vast geeft zekerheid voor 1 tot 3 jaar. Variabel is altijd opzegbaar zonder vergoeding, maar de prijs kan stijgen. De tool kiest het goedkoopste contract binnen jouw voorkeur.'),
    ('Betaal ik een opzegvergoeding als ik eerder stop?', 'Bij een vast contract kan dat. Vraag je leverancier hoe hoog die is en vergelijk met de besparing. Bij variabel betaal je geen opzegvergoeding.'),
    ('Hoe weet ik mijn verbruik?', 'Op je jaarafrekening of in de app van je leverancier. Weet je het niet, dan schat de tool het op basis van het aantal bewoners.'),
    ('Ik heb zonnepanelen. Wat verandert er?', 'Per 1 januari 2027 stopt de salderingsregeling. Teruggeleverde stroom wordt niet meer weggestreept; je krijgt een terugleververgoeding. Vergelijk die en de terugleverkosten.'),
    ('Krijg ik de cashback als ik al klant ben?', 'Meestal niet. De cashback (welkomstkorting) is vaak alleen voor nieuwe klanten die overstappen; sommige leveranciers geven bij verlengen iets, maar minder. Je krijgt hem vaak pas aan het einde van het contract en bij eerder opzeggen vervalt hij vaak. Controleer de actievoorwaarden bij de leverancier.'),
    ('Is overstappen lastig?', 'Nee. Je meldt je aan bij de nieuwe leverancier; die zegt je oude contract op. Je hebt 14 dagen bedenktijd.'),
]
AI = {
    'ar': 'راجع الناشر أحمد الزعبي هذه الأداة ومصادر بياناتها في 13 ديسمبر 2026. النتيجة تقديرية، والسعر النهائي على موقع الشركة حسب عنوانك.',
    'nl': 'De uitgever Ahmad Alzoubi heeft deze tool en de databronnen gecontroleerd op 13 december 2026. De uitkomst is een schatting; de definitieve prijs staat bij de leverancier voor jouw adres.',
}


def build(L, body, faq, path, twin):
    lang = L['lang']
    crumbs = (f'<nav class="breadcrumbs" aria-label="مسار التنقل / Kruimelpad"><ol><li><a href="{L["home"]}"><span>{L["home_t"]}</span></a></li>'
              f'<li><a href="{L["tools"]}"><span>{L["tools_t"]}</span></a></li><li aria-current="page"><span>{L["title"]}</span></li></ol></nav>')
    faq_h = 'أسئلة شائعة' if lang == 'ar' else 'Veelgestelde vragen'
    src_h = 'المصادر الرسمية' if lang == 'ar' else 'Bronnen'
    faq_html = f'<section><h2>{faq_h}</h2>' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq) + '</section>'
    src_html = f'<section><h2>{src_h}</h2><ul>' + ''.join(f'<li><a href="{u}" rel="noopener" target="_blank">{t}</a></li>' for t, u in SOURCES) + '</ul></section>'
    main = (f'<main id="content" class="wrap">{crumbs}<article class="reader"><h1><span>{L["page_title"]}</span></h1>'
            f'<p class="summary"><span>{L["summary"]}</span></p>' + form(L) + body + faq_html + src_html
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
    return page(lang=lang, path=path, twin=twin, title=L['title'], desc=L['desc'], main=main, head_extra=HEAD, jsonld=jsonld)


if __name__ == '__main__':
    print(build(AR, AR_BODY, AR_FAQ, AR_PATH, NL_PATH))
    print(build(NL, NL_BODY, NL_FAQ, NL_PATH, AR_PATH))
