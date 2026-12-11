"""Build the «عدّة الطالب / Studentensoftware per studie» tool pages (AR + NL).

Run: python3 tools/pages/make_studentensoftware.py
Logic: assets/studentensoftware.js; data: assets/student/software.json (official routes only).
"""
import os, sys

sys.path.insert(0, os.path.dirname(__file__))
from build_page import page, SITE  # noqa: E402

SLUG = 'studentensoftware'
AR_PATH = f'calculators/{SLUG}.html'
NL_PATH = f'nl/calculators/{SLUG}.html'
HEAD = ('<link rel="stylesheet" href="/assets/tools.css?v=1"><link rel="stylesheet" href="/assets/studentensoftware.css?v=3">'
        '<script src="/assets/studentensoftware.js?v=4" defer></script>')

SOURCES = [
    ('SURFspot · Software met onderwijskorting (mbo, hbo, wo)', 'https://www.surfspot.nl/software.html'),
    ('SURFspot · Microsoft 365 via je onderwijsinstelling (sinds augustus 2025)', 'https://help.surfspot.nl/hc/en-us/articles/23140659558812-Where-is-Microsoft-Office-365-for-4-99'),
    ('SURFspot · Windows en Parallels', 'https://www.surfspot.nl/en/software/operating-systems.html'),
    ('Autodesk · Education access', 'https://www.autodesk.com/education/edu-software/overview'),
    ('JetBrains · Student Pack', 'https://www.jetbrains.com/academy/student-pack/'),
    ('GitHub · Student Developer Pack', 'https://education.github.com/pack'),
    ('Figma · Education', 'https://www.figma.com/education/'),
    ('JASP (Universiteit van Amsterdam)', 'https://jasp-stats.org/'),
    ('SOLIDWORKS · Students', 'https://www.solidworks.com/product/students'),
    ('Ansys · Student', 'https://ansys.synopsys.com/academic/students'),
    ('Graphisoft Archicad · Education', 'https://www.graphisoft.com/en-us/plans-and-products/education/'),
    ('Lumion · Students', 'https://lumion.com/product/students'),
    ('Tableau · Students', 'https://www.tableau.com/academic/students'),
    ('SAS OnDemand for Academics', 'https://www.sas.com/en_us/software/on-demand-for-academics.html'),
    ('Unity · Student plan', 'https://unity.com/products/unity-student'),
    ('Chaos (V-Ray, Enscape) · Students', 'https://www.chaos.com/education/students'),
    ('Ableton · Education', 'https://www.ableton.com/en/shop/education/'),
    ('Apple · Pro Apps Bundle for Education', 'https://support.apple.com/en-us/118586'),
]


def form(L):
    return (f'<section id="studentensoftware" class="tool-section"><h2><span>{L["form_h"]}</span></h2>'
            f'<noscript><p class="notice"><span>{L["noscript"]}</span></p></noscript>'
            '<div class="ss-app"></div></section>')


AR = dict(
    lang='ar', home='/', home_t='الرئيسية', tools='/tools.html', tools_t='أدوات عملية للحياة في هولندا',
    title='عدّة الطالب',
    page_title='عدّة الطالب: كل البرامج اللي بتحتاجها لاختصاصك، ومن وين تاخدها ببلاش أو بخصم',
    desc='اختار اختصاصك (IT، هندسة، تصميم، اقتصاد، علم نفس…) وبتشوف فوراً كل البرامج اللي بتلزمك: شو بتاخد ببلاش من مدرستك، وشو ببلاش للطلاب، وشو بخصم من SURFspot، وشو البدائل المجانية. بطرق رسمية بس.',
    summary='أكتر من 60 برنامج لـ 21 اختصاص. كبسة وحدة على اختصاصك (أو دوّر على اسم البرنامج)، وبتطلعلك <b>قائمة البرامج</b> و<b>من وين تاخد كل واحد</b>: ببلاش من مدرستك، أو ببلاش للطلاب، أو بخصم من SURFspot، أو بديل مجاني. كل رابط بيروح عالصفحة الرسمية. وإذا بدك مساعدة بالتركيب أو برخصة، كبّس <b>«+ اطلب مساعدة»</b> وابعتلنا طلبك من نفس الصفحة.',
    form_h='دوّر على برنامجك أو اختار اختصاصك',
    noscript='الأداة تحتاج JavaScript.',
)
NL = dict(
    lang='nl', home='/nl/', home_t='Home', tools='/nl/tools.html', tools_t='Praktische hulpmiddelen voor Nederland',
    title='Studentensoftware per studie',
    page_title='Studentensoftware per studie: welke programma\'s heb je nodig en waar krijg je ze gratis of met korting?',
    desc='Kies je studie (ICT, techniek, design, economie, psychologie…) en zie direct welke software je nodig hebt: gratis via je school, gratis voor studenten, met korting via SURFspot of een gratis alternatief. Alleen officiële routes.',
    summary='Meer dan 60 programma\'s voor 21 studierichtingen. Eén tik op je studie (of zoek op naam) en je ziet <b>de programma\'s die je nodig hebt</b> en <b>waar je elk programma haalt</b>: gratis via je school, gratis voor studenten, met korting via SURFspot of een gratis alternatief. Elke link gaat naar de officiële pagina. Hulp nodig bij installeren of een licentie? Tik op <b>«+ Hulp vragen»</b> en stuur je aanvraag vanaf deze pagina.',
    form_h='Zoek je programma of kies je studie',
    noscript='Deze tool vraagt JavaScript.',
)
AR_BODY = '''
<section><h2>من وين بياخد الطالب بهولندا برامجه؟</h2>
<ol>
<li><b>من مدرسته أو جامعته:</b> كل مؤسسة إلها صفحة IT فيها برامج ببلاش لطلابها، أولها Microsoft 365. من آب 2025 صارت المدارس هي اللي بتعطي Office بدل SURFspot.</li>
<li><b>من الشركة نفسها للطلاب:</b> متل Autodesk وJetBrains وGitHub وFigma، ببلاش بعد ما تتحقق إنك طالب بإيميل المدرسة.</li>
<li><b>من SURFspot:</b> متجر رسمي غير ربحي لطلاب الـ MBO والـ HBO والجامعات، فيه برامج بخصم متل Windows وAdobe وSPSS وSketchUp. بتدخل عليه بحساب مدرستك.</li>
<li><b>بدائل مجانية:</b> برامج مفتوحة المصدر بتعمل نفس الشغل، متل LibreOffice وJASP وBlender.</li>
</ol>
</section>
<section><h2>ليش ما لازم تشتري مفاتيح رخيصة أو تستعمل كراك؟</h2>
<p>لأنها غير قانونية، ولأن كتير من برامج التفعيل المنتشرة فيها برامج خبيثة بتسرق كلمات السر وحساب البنك. والطرق الرسمية للطلاب أغلبها ببلاش أصلاً.</p>
</section>
'''
NL_BODY = '''
<section><h2>Waar haal je als student in Nederland je software?</h2>
<ol>
<li><b>Via je school:</b> elke instelling heeft een IT-pagina met gratis software, te beginnen met Microsoft 365. Sinds augustus 2025 regelt je instelling Office, niet meer SURFspot.</li>
<li><b>Direct bij de maker:</b> Autodesk, JetBrains, GitHub en Figma zijn gratis na verificatie met je schoolmail.</li>
<li><b>Via SURFspot:</b> de non-profit webshop voor mbo, hbo en wo met onderwijskorting op onder meer Windows, Adobe, SPSS en SketchUp. Je logt in met je schoolaccount.</li>
<li><b>Gratis alternatieven:</b> open-sourceprogramma's zoals LibreOffice, JASP en Blender.</li>
</ol>
</section>
<section><h2>Waarom geen goedkope sleutels of cracks?</h2>
<p>Ze zijn illegaal, en veel activatietools bevatten malware die wachtwoorden en bankgegevens steelt. De officiële studentenroutes zijn meestal gewoon gratis.</p>
</section>
'''
AR_FAQ = [
    ('هل Microsoft Office ببلاش للطلاب بهولندا؟', 'غالباً إيه: أغلب المدارس والجامعات بتعطي Microsoft 365 ببلاش لطلابها. سجّل دخول على office.com بإيميل المدرسة. عرض SURFspot القديم انوقف من آب 2025.'),
    ('شو هو SURFspot؟', 'متجر رسمي غير ربحي لطلاب وموظفي الـ MBO والـ HBO والجامعات بهولندا. بيبيع برامج بخصم تعليمي، وبتدخل عليه بحساب مدرستك.'),
    ('كيف بحصل على Windows بسعر طلابي؟', 'من SURFspot في Windows 11 Home وPro بخصم للطلاب. لا تشتري مفاتيح رخيصة من مواقع مجهولة.'),
    ('عندي ماك وبرنامجي بيشتغل على ويندوز بس، شو أعمل؟', 'في SURFspot برنامج Parallels Desktop بخصم، بيشغّل ويندوز على الماك، وبتحتاج معه رخصة Windows. أو اسأل مدرستك إذا عندها أجهزة أو نسخة أونلاين.'),
    ('في بديل مجاني لـ SPSS؟', 'إيه، JASP: برنامج إحصاء مجاني ومفتوح المصدر من جامعة أمستردام، وسهل الاستعمال. وفي كمان R مع RStudio.'),
    ('بتساعدوني بالتركيب أو برخصة؟', 'إيه. كبّس «+ اطلب مساعدة» جنب كل برنامج بدك ياه، وعبّي اسمك ورقمك أو إيميلك تحت، وابعت الطلب. منساعدك تركّب البرامج وتفعّلها بحساب مدرستك الرسمي، أو منلاقيلك رخصة قانونية.'),
    ('برنامجي مش موجود بالقائمة، شو أعمل؟', 'اكتب اسمه بخانة البحث، وإذا ما طلع كبّس «اطلب هالبرنامج». منلاقيلك أحسن طريقة قانونية تاخده فيها.'),
]
NL_FAQ = [
    ('Is Microsoft Office gratis voor studenten in Nederland?', 'Meestal wel: de meeste scholen geven Microsoft 365 gratis aan hun studenten. Log in op office.com met je schoolmail. Het oude SURFspot-aanbod is sinds augustus 2025 gestopt.'),
    ('Wat is SURFspot?', 'De non-profit webshop voor studenten en medewerkers van mbo, hbo en wo, met onderwijskorting op software. Je logt in met je schoolaccount.'),
    ('Hoe krijg ik Windows met studentenkorting?', 'Via SURFspot: Windows 11 Home en Pro met korting voor studenten. Koop geen goedkope sleutels op onbekende sites.'),
    ('Ik heb een Mac en mijn programma draait alleen op Windows. Wat nu?', 'SURFspot heeft Parallels Desktop met korting om Windows op je Mac te draaien; je hebt er een Windows-licentie bij nodig. Of vraag je school naar computerlokalen of een online versie.'),
    ('Is er een gratis alternatief voor SPSS?', 'Ja, JASP: gratis open-source statistiek van de Universiteit van Amsterdam. Ook R met RStudio is gratis.'),
    ('Helpen jullie met installeren of een licentie?', 'Ja. Tik op «+ Hulp vragen» bij elk programma dat je nodig hebt, vul je naam en telefoon of e-mail in en verstuur de aanvraag. We helpen je installeren en activeren via je eigen schoolaccount, of zoeken een legale licentie.'),
    ('Mijn programma staat er niet bij. Wat nu?', 'Typ de naam in het zoekveld; staat het er niet bij, tik dan op «Vraag dit programma aan». We zoeken de beste legale route voor je.'),
]
AI = {
    'ar': 'مراجعة الناشر أحمد الزعبي، والمعلومات مأخوذة من الصفحات الرسمية المذكورة بتاريخ 11-12-2026. العروض بتختلف حسب المدرسة، فتأكد دايماً من صفحة مدرستك.',
    'nl': 'Gecontroleerd door de uitgever Ahmad Alzoubi; de informatie komt van de vermelde officiële pagina\'s (11-12-2026). Het aanbod verschilt per school, dus check altijd de pagina van je eigen instelling.',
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
         'applicationCategory': 'EducationalApplication', 'operatingSystem': 'Any', 'inLanguage': lang,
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
