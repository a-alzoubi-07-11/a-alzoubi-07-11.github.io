"""Build the «مخطط الميزانية الشهرية / Maandbudget planner» tool pages (AR + NL).

Run: python3 tools/pages/make_maandbudget.py
Logic: assets/maandbudget.js (everything in the browser).
"""
import os, sys

sys.path.insert(0, os.path.dirname(__file__))
from build_page import page, SITE  # noqa: E402

SLUG = 'maandbudget'
AR_PATH = f'calculators/{SLUG}.html'
NL_PATH = f'nl/calculators/{SLUG}.html'
HEAD = ('<link rel="stylesheet" href="/assets/tools.css?v=1"><link rel="stylesheet" href="/assets/maandbudget.css?v=1">'
        '<script src="/assets/maandbudget.js?v=4" defer></script>')

SOURCES = [
    ('Rijksoverheid · Schulden', 'https://www.rijksoverheid.nl/themas/recht-veiligheid-en-defensie/schulden'),
    ('Gids Nederland · Schuldhulp van de gemeente', 'https://gidsnederland.nl/articles/debt-help-schuldhulp.html'),
    ('Dienst Toeslagen · Proefberekening', 'https://www.belastingdienst.nl/wps/wcm/connect/nl/toeslagen/content/hulpmiddel-proefberekening-toeslagen'),
]


def form(L):
    return (f'<section id="maandbudget" class="tool-section"><h2><span>{L["form_h"]}</span></h2>'
            f'<noscript><p class="notice"><span>{L["noscript"]}</span></p></noscript>'
            '<div class="mb-app"></div></section>')


AR = dict(
    lang='ar', home='/', home_t='الرئيسية', tools='/tools.html', tools_t='أدوات عملية للحياة في هولندا',
    title='مخطط الميزانية الشهرية',
    page_title='مخطط الميزانية الشهرية في هولندا: شوف وين بتروح مصاريك ووين فيك توفّر',
    desc='اكتب دخلك وعدد الأولاد والإيجار والفواتير والتأمين، وبتشوف فوراً الفائض أو العجز ونسبة الادخار، مع نصايح عملية: مرتجعات ضريبية ممكن تستحقها، تأمين صحي أرخص لـ 2027، توفير بالطاقة والمواصلات.',
    summary='حرّك الأرقام أو اكتبها، وبتشوف بنفس اللحظة <b>مجموع مصاريفك</b> و<b>الفائض أو العجز</b> بالشهر و<b>نسبة الادخار</b>. وتحت بتطلعلك نصايح على قد حالتك: إذا الإيجار عالي، أو التأمين الصحي أغلى من اللازم، أو في مرتجعات ضريبية ممكن تستحقها. ما في تسجيل، والأرقام بتضل على جهازك.',
    form_h='ميزانيتك',
    noscript='الأداة تحتاج JavaScript.',
)
NL = dict(
    lang='nl', home='/nl/', home_t='Home', tools='/nl/tools.html', tools_t='Praktische hulpmiddelen voor Nederland',
    title='Maandbudget planner',
    page_title='Maandbudget planner: zie waar je geld heen gaat en waar je kunt besparen',
    desc='Vul je inkomen, kinderen, huur, vaste lasten en verzekeringen in en zie direct je overschot of tekort en spaarpercentage, met concrete tips: toeslagen, een goedkopere zorgverzekering 2027, besparen op energie en vervoer.',
    summary='Schuif of typ de bedragen en je ziet meteen je <b>totale uitgaven</b>, je <b>overschot of tekort</b> per maand en je <b>spaarpercentage</b>. Daaronder krijg je tips voor jouw situatie: hoge huur, een te dure zorgverzekering of toeslagen waar je misschien recht op hebt. Geen account; je bedragen blijven op je apparaat.',
    form_h='Jouw budget',
    noscript='Deze tool vraagt JavaScript.',
)
AR_BODY = '''
<section><h2>كيف تستعمل الأداة؟</h2>
<ol>
<li>اكتب <b>صافي دخل البيت</b> بالشهر: الراتب الصافي لكل الكبار، مع المرتجعات الضريبية (zorgtoeslag، huurtoeslag، kinderbijslag مقسوم على الأشهر).</li>
<li>اختار عدد الكبار والأولاد.</li>
<li>حط مصاريفك الشهرية. للفواتير السنوية (مثل ضرائب البلدية) اقسم المبلغ على 12.</li>
<li>اقرأ النصايح تحت: كل نصيحة فيها رابط للأداة أو الدليل اللي بيساعدك.</li>
</ol>
</section>
<section><h2>وين الناس بتوفّر أكتر؟</h2>
<ul>
<li><b>التأمين الصحي:</b> الفرق بين أرخص وأغلى بوليصة أساسية بـ 2027 أكتر من 54 يورو بالشهر للشخص. جرّب <a href="/calculators/zorgverzekering-2027.html">أنسب تأمين صحي 2027</a>.</li>
<li><b>المرتجعات الضريبية:</b> كتير ناس بيستحقوا zorgtoeslag أو huurtoeslag أو kindgebonden budget وما بيطلبوهم.</li>
<li><b>الطاقة:</b> العقد المناسب وتشغيل الأجهزة بالأوقات الأرخص.</li>
<li><b>الاشتراكات:</b> راجعها كل كم شهر.</li>
</ul>
</section>
'''
NL_BODY = '''
<section><h2>Zo gebruik je de tool</h2>
<ol>
<li>Vul het <b>netto huishoudinkomen</b> per maand in: netto loon van alle volwassenen plus toeslagen (zorgtoeslag, huurtoeslag, kinderbijslag gedeeld door de maanden).</li>
<li>Kies het aantal volwassenen en kinderen.</li>
<li>Vul je maandelijkse uitgaven in. Jaarbedragen (zoals gemeentelijke belastingen) deel je door 12.</li>
<li>Lees de tips: elke tip linkt naar de tool of gids die je verder helpt.</li>
</ol>
</section>
<section><h2>Waar besparen mensen het meest?</h2>
<ul>
<li><b>Zorgverzekering:</b> het verschil tussen de goedkoopste en duurste basispolis 2027 is meer dan € 54 per maand per persoon. Probeer <a href="/nl/calculators/zorgverzekering-2027.html">zorgverzekering 2027 kiezen</a>.</li>
<li><b>Toeslagen:</b> veel mensen hebben recht op zorgtoeslag, huurtoeslag of kindgebonden budget zonder het aan te vragen.</li>
<li><b>Energie:</b> het juiste contract en apparaten op goedkope uren.</li>
<li><b>Abonnementen:</b> loop ze regelmatig na.</li>
</ul>
</section>
'''
AR_FAQ = [
    ('الأرقام اللي بكتبها بتنحفظ عندكم؟', 'لا. الحساب كله على جهازك، والأرقام بتضل محفوظة بمتصفحك بس حتى ما تضطر تكتبها مرة تانية. فيك تمسحها بزر «امسح الأرقام».'),
    ('شو بكتب بخانة الدخل؟', 'صافي الدخل اللي بيوصل لحسابك بالشهر لكل الكبار بالبيت، مع المرتجعات الضريبية اللي بتاخدها. الـ vakantiegeld والمرتجعات الضريبية اللي بتجي كل 3 أشهر اقسمهم على 12.'),
    ('مصاريفي أكتر من دخلي، شو أعمل؟', 'ابدأ بالمصاريف اللي فيك تغيّرها، وشوف إذا بتستحق مرتجعات ضريبية، وإذا في ديون اطلب مساعدة البلدية المجانية بكير. كل ما بكّرت، كل ما كان الحل أسهل.'),
    ('قديش لازم يكون عندي احتياطي؟', 'نصيحة شائعة: احتياطي بحدود 3 أشهر من مصاريفك الثابتة. ابدأ بمبلغ صغير ثابت كل شهر.'),
    ('الأداة بتحسبلي المرتجعات الضريبية؟', 'لا، هي بتدلّك عليها. لحساب zorgtoeslag أو kindgebonden budget استعمل أدواتنا أو الحاسبة الرسمية لـ Dienst Toeslagen.'),
]
NL_FAQ = [
    ('Worden mijn bedragen opgeslagen?', 'Nee. De berekening gebeurt op je apparaat; de bedragen blijven alleen in je browser bewaard zodat je ze niet opnieuw hoeft in te vullen. Wis ze met «Bedragen wissen».'),
    ('Wat vul ik in bij inkomen?', 'Het netto bedrag dat per maand binnenkomt voor alle volwassenen, plus toeslagen. Vakantiegeld en kwartaalbedragen deel je door 12.'),
    ('Ik geef meer uit dan ik verdien. Wat nu?', 'Begin bij kosten die je kunt veranderen, kijk of je recht hebt op toeslagen en vraag bij schulden op tijd gratis schuldhulp van de gemeente.'),
    ('Hoe groot moet mijn buffer zijn?', 'Een veelgebruikte vuistregel: ongeveer 3 maanden vaste lasten. Begin met een klein vast bedrag per maand.'),
    ('Berekent de tool mijn toeslagen?', 'Nee, de tool wijst je erop. Bereken zorgtoeslag of kindgebonden budget met onze tools of de proefberekening van Dienst Toeslagen.'),
]
AI = {
    'ar': 'راجع الناشر أحمد الزعبي هذه الأداة. النتيجة تقديرية حسب الأرقام اللي بتدخلها، والنصايح عامة ومش استشارة مالية.',
    'nl': 'De uitgever Ahmad Alzoubi heeft deze tool gecontroleerd. De uitkomst hangt af van je eigen bedragen; de tips zijn algemeen en geen financieel advies.',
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
