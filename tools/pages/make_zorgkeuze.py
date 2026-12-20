"""Build the «أنسب تأمين صحي 2027 / Zorgverzekering 2027 kiezen» tool pages (AR + NL).

Run: python3 tools/pages/make_zorgkeuze.py
Logic: assets/zorgkeuze.js. Data: assets/zorg/premies-2027.json (premiums published mid-November 2026).
"""
import os, sys

sys.path.insert(0, os.path.dirname(__file__))
from build_page import page, SITE  # noqa: E402

SLUG = 'zorgverzekering-2027'
AR_PATH = f'calculators/{SLUG}.html'
NL_PATH = f'nl/calculators/{SLUG}.html'
HEAD = ('<link rel="stylesheet" href="/assets/tools.css?v=1"><link rel="stylesheet" href="/assets/zorgkeuze.css?v=8">'
        '<script src="/assets/zorgkeuze.js?v=4" defer></script>')

SOURCES = [
    ('Consumentenbond · Zorgpremies 2027: totaal premieoverzicht', 'https://www.consumentenbond.nl/zorgverzekering/premieoverzicht-basisverzekering'),
    ('Radar (AVROTROS) · Overzicht van de zorgpremies in 2027', 'https://radar.avrotros.nl/artikel/zorgverzekering-wordt-duurder-een-overzicht-van-de-zorgpremies-in-2027-63184'),
    ('Rijksoverheid · Zorgverzekering', 'https://www.rijksoverheid.nl/themas/familie-zorg-en-gezondheid/zorgverzekering'),
    ('Rijksoverheid · Premie zorgverzekering (gemiddeld 2027)', 'https://www.rijksoverheid.nl/themas/familie-zorg-en-gezondheid/zorgverzekering/vraag-en-antwoord/zorgverzekering/premie-zorgverzekering'),
    ('Rijksoverheid · Zorg op vakantie in het buitenland', 'https://www.rijksoverheid.nl/themas/familie-zorg-en-gezondheid/zorgverzekering/vraag-en-antwoord/zorgverzekering/hoe-ben-ik-voor-zorg-verzekerd-als-ik-op-vakantie-ben-in-het-buitenland'),
    ('Rijksoverheid · Fysiotherapie in het basispakket', 'https://www.rijksoverheid.nl/themas/familie-zorg-en-gezondheid/zorgverzekering/vraag-en-antwoord/zorgverzekering/is-fysiotherapie-opgenomen-in-het-basispakket'),
    ('Rijksoverheid · Tandartskosten vergoed?', 'https://www.rijksoverheid.nl/themas/familie-zorg-en-gezondheid/zorgverzekering/vraag-en-antwoord/zorgverzekering/krijg-ik-tandartskosten-vergoed'),
    ('Rijksoverheid · Eigen risico zorgverzekering', 'https://www.rijksoverheid.nl/documenten/vraag-en-antwoord/zorgverzekering/eigen-risico-zorgverzekering'),
    ('Gids Nederland · Zorgverzekering 2027 (premies, data en zorgtoeslag)', 'https://gidsnederland.nl/articles/health-insurance-2027.html'),
]


def form(L):
    return (f'<section id="zorgkeuze" class="tool-section"><h2><span>{L["form_h"]}</span></h2>'
            f'<noscript><p class="notice"><span>{L["noscript"]}</span></p></noscript>'
            '<div class="zk-app" aria-live="polite"></div></section>')


AR = dict(
    lang='ar', home='/', home_t='الرئيسية', tools='/tools.html', tools_t='أدوات عملية للحياة في هولندا',
    title='أنسب تأمين صحي إلك بـ 2027',
    page_title='أرخص وأنسب تأمين صحي في هولندا 2027: جاوب على 10 أسئلة وشوف أي شركة بتناسبك',
    desc='قارن كل أسعار التأمين الصحي الأساسي في هولندا لسنة 2027 حسب حالتك: عدد الأولاد، الأسنان، العلاج الطبيعي، الأمراض المزمنة وحرية اختيار المستشفى. النتيجة: الشركة الأنسب وقديش بتوفّر بالسنة.',
    summary='كل الشركات بهولندا بتعطي نفس <b>التأمين الأساسي</b> بالقانون، بس الأسعار بـ 2027 بتختلف لحد <b>54 يورو بالشهر</b> للشخص. جاوب على أسئلة قصيرة بكبسة وحدة، وبتطلعلك البوليصة الأرخص اللي بتناسب حالتك فعلاً، وقديش بتوفّر، ونصايح عن الأسنان والعلاج الطبيعي والأولاد، والمواعيد المهمة.',
    form_h='افحص حالتك',
    noscript='الأداة تحتاج JavaScript.',
)
NL = dict(
    lang='nl', home='/nl/', home_t='Home', tools='/nl/tools.html', tools_t='Praktische hulpmiddelen voor Nederland',
    title='Zorgverzekering 2027 kiezen',
    page_title='Goedkoopste passende zorgverzekering 2027: beantwoord 10 vragen en zie welke verzekeraar bij je past',
    desc='Vergelijk alle basispremies 2027 op jouw situatie: kinderen, tandarts, fysio, chronische zorg en vrije ziekenhuiskeuze. Je ziet de best passende polis en wat je per jaar bespaart.',
    summary='De <b>basisverzekering</b> is bij elke verzekeraar wettelijk gelijk, maar de premies 2027 verschillen tot <b>€ 54 per maand</b> per persoon. Beantwoord een paar korte vragen en je ziet de goedkoopste polis die echt bij je past, wat je bespaart, tips over tandarts, fysio en kinderen, en de belangrijke data.',
    form_h='Check jouw situatie',
    noscript='Deze tool vraagt JavaScript.',
)
AR_BODY = '''
<section><h2>أرقام 2027 باختصار</h2>
<div class="table-scroll"><table><thead><tr><th>البند</th><th>2027</th></tr></thead><tbody>
<tr><td>التحمّل الذاتي الإلزامي (eigen risico)</td><td>400 يورو بالسنة (كان 385)</td></tr>
<tr><td>أرخص بوليصة أساسية</td><td>VinkVink: 148.40 يورو بالشهر</td></tr>
<tr><td>معدّل القسط حسب الحكومة</td><td>169.83 يورو بالشهر</td></tr>
<tr><td>أغلى بوليصة أساسية</td><td>CZ Zorgvariatiepolis: 202.50 يورو بالشهر</td></tr>
<tr><td>الأولاد تحت 18</td><td>التأمين الأساسي مجاني، وبدون eigen risico</td></tr>
<tr><td>آخر موعد للتبديل</td><td>31 ديسمبر 2026 (ولحد 1 فبراير 2027 إذا لغيت قبل 31 ديسمبر)</td></tr>
</tbody></table></div>
</section>
<section><h2>ليش هالأداة مناسبة للجالية العربية؟</h2>
<ul>
<li><b>العائلات الكبيرة:</b> بتحسب الكبار بس، لأنو الأولاد تحت 18 تأمينهم مجاني، وبتنبهك على تقويم الأسنان للأولاد.</li>
<li><b>زيارة الأهل برا أوروبا:</b> بتشرحلك شو بيدفع التأمين بالخارج، وليش بدك تأمين سفر.</li>
<li><b>الأسنان:</b> أسنان الكبار مش بالأساسي، فبتقلّك شو تضيف وكيف ما تخسر تغطيتك.</li>
<li><b>الدخل المحدود:</b> بتدلّك على تأمين البلدية (gemeentepolis) والـ zorgtoeslag.</li>
<li><b>بلغة بسيطة:</b> كل شي بالعربي، وبدون كلمات تأمين معقدة.</li>
</ul>
</section>
<section><h2>كيف بنختار إلك؟</h2>
<ul>
<li>بنرتّب كل البوليصات الأساسية لسنة 2027 حسب السعر الشهري مع eigen risico الإلزامي 400 يورو والدفع الشهري.</li>
<li>إذا عندك مرض مزمن أو بدك حرية اختيار المستشفى، بنستبعد البوليصات اللي عليها <b>تقييد إضافي</b> على الجهات المتعاقدة، لأنها ممكن ما تدفع كامل المبلغ.</li>
<li>إذا بدك موظف على التلفون، بنستبعد الشركات اللي شغلها أونلاين بس.</li>
<li>التأمين الإضافي (أسنان، علاج طبيعي، نظارات) أسعاره بتختلف كتير، فبنعطيك نصيحة شو تضيف، وإنت بتقارن السعر على موقع الشركة.</li>
</ul>
<p class="muted">بعض الأزرار ممكن تكون روابط شراكة: إذا سجّلت عن طريقها ممكن ناخد عمولة صغيرة، وهالشي ما بيغيّر سعرك ولا ترتيب النتائج. الترتيب حسب السعر وحالتك بس. اقرأ <a href="/affiliate-disclosure.html">سياسة الروابط الإعلانية</a>.</p>
</section>
'''
NL_BODY = '''
<section><h2>De cijfers van 2027</h2>
<div class="table-scroll"><table><thead><tr><th>Onderdeel</th><th>2027</th></tr></thead><tbody>
<tr><td>Verplicht eigen risico</td><td>€ 400 per jaar (was € 385)</td></tr>
<tr><td>Goedkoopste basispolis</td><td>VinkVink: € 148,40 per maand</td></tr>
<tr><td>Gemiddelde premie (Rijksoverheid)</td><td>€ 169,83 per maand</td></tr>
<tr><td>Duurste basispolis</td><td>CZ Zorgvariatiepolis: € 202,50 per maand</td></tr>
<tr><td>Kinderen onder 18</td><td>Gratis basisverzekering, geen eigen risico</td></tr>
<tr><td>Uiterste overstapdatum</td><td>31 december 2026 (tot 1 februari 2027 als je vóór 31 december opzegt)</td></tr>
</tbody></table></div>
</section>
<section><h2>Waarom deze tool?</h2>
<ul>
<li><b>Grote gezinnen:</b> alleen volwassenen betalen premie; kinderen onder 18 zijn gratis verzekerd. De tool wijst ook op de beugel.</li>
<li><b>Familiebezoek buiten Europa:</b> wat de basisverzekering daar vergoedt en waarom een reisverzekering slim is.</li>
<li><b>Tandarts:</b> zit voor volwassenen niet in het basispakket; de tool zegt wat je kunt toevoegen.</li>
<li><b>Laag inkomen:</b> verwijzing naar de gemeentepolis en zorgtoeslag.</li>
</ul>
</section>
<section><h2>Hoe kiezen we voor je?</h2>
<ul>
<li>We zetten alle basispolissen 2027 op maandpremie met het verplichte eigen risico van € 400 en maandbetaling.</li>
<li>Bij chronische zorg of als je vrije ziekenhuiskeuze wilt, laten we polissen met <b>extra beperkingen</b> weg, omdat die bij niet-gecontracteerde zorg niet alles vergoeden.</li>
<li>Wil je iemand aan de telefoon, dan laten we verzekeraars die alleen online werken weg.</li>
<li>Aanvullende verzekeringen (tandarts, fysio, bril) verschillen sterk; we zeggen wat je nodig hebt en jij vergelijkt de premie bij de verzekeraar.</li>
</ul>
<p class="muted">Sommige knoppen kunnen partnerlinks zijn: sluit je via zo’n link af, dan kunnen wij een kleine vergoeding krijgen. Dat verandert jouw prijs en de volgorde niet; die hangt alleen af van prijs en jouw situatie. Lees onze <a href="/nl/affiliate-disclosure.html">affiliate-verklaring</a>.</p>
</section>
'''
AR_FAQ = [
    ('هل التأمين الأساسي نفسه عند كل الشركات؟', 'نعم. محتوى التأمين الأساسي محدد بالقانون. الفرق بالسعر، ونوع البوليصة (natura أو combinatie أو restitutie)، والجهات اللي عندها عقد مع الشركة، والخدمة.'),
    ('شو الفرق بين natura وcombinatie؟', 'بالـ natura بتروح للجهات اللي عندها عقد مع شركتك، وإذا رحت لغيرها ممكن ما تدفعلك كامل المبلغ. الـ combinatie بتعطي حرية أوسع بأنواع معيّنة من العلاج، وبالعادة سعرها أعلى.'),
    ('أولادي لازم أدفعلهم تأمين؟', 'لا، التأمين الأساسي للأولاد تحت 18 مجاني وبدون eigen risico. بس بتسجّلهم على بوليصة واحد من الأهل. التأمين الإضافي للأولاد (مثل التقويم) ممكن يكون إله سعر.'),
    ('أسنان الكبار مشمولة؟', 'لا، من عمر 18 أسنانك مش بالأساسي. بدك تأمين أسنان إضافي، وقارن قديش بيرجعلك مقابل القسط.'),
    ('بقدر أبدّل وأنا عندي ديون عند شركة التأمين؟', 'لا، إذا عندك تأخير بدفع القسط ما بتقدر تبدّل. احكي مع شركتك عن ترتيب دفع، واطلب مساعدة البلدية بالديون.'),
    ('شو هو eigen risico؟', 'هو المبلغ اللي بتدفعه إنت أول شي من بعض تكاليف العلاج بالسنة: 400 يورو بـ 2027. زيارة طبيب العائلة والأولاد تحت 18 ما عليهم eigen risico.'),
    ('من وين جايين الأسعار؟', 'من الأسعار اللي نشرتها شركات التأمين لسنة 2027 بتاريخ 12 نوفمبر 2026، ومجمّعة بقائمة Consumentenbond. السعر شهري للتأمين الأساسي مع eigen risico 400 يورو، بدون خصومات.'),
]
NL_FAQ = [
    ('Is de basisverzekering overal hetzelfde?', 'Ja, de inhoud is wettelijk bepaald. Verschillen zitten in prijs, polisvorm (natura, combinatie, restitutie), gecontracteerde zorg en service.'),
    ('Wat is het verschil tussen natura en combinatie?', 'Bij natura ga je naar gecontracteerde zorgverleners; bij andere zorgverleners krijg je soms niet alles vergoed. Combinatie geeft voor bepaalde zorg meer vrijheid en is meestal duurder.'),
    ('Betaal ik premie voor mijn kinderen?', 'Nee, kinderen onder 18 zijn gratis verzekerd voor de basisverzekering en hebben geen eigen risico. Ze staan op de polis van een ouder. Aanvullend voor kinderen (zoals een beugel) kan wel geld kosten.'),
    ('Zit de tandarts voor volwassenen erin?', 'Nee, vanaf 18 niet in het basispakket. Neem een aanvullende tandartsverzekering en vergelijk de vergoeding met de premie.'),
    ('Kan ik overstappen met een premieachterstand?', 'Nee. Maak een betalingsregeling met je verzekeraar en vraag je gemeente om schuldhulp.'),
    ('Wat is het eigen risico?', 'Het deel van bepaalde zorgkosten dat je eerst zelf betaalt: € 400 in 2027. Huisarts en kinderen onder 18 vallen er niet onder.'),
    ('Waar komen de premies vandaan?', 'Uit de premies 2027 die verzekeraars op 12 november 2026 bekendmaakten, verzameld door de Consumentenbond: maandpremie basisverzekering met € 400 eigen risico, zonder kortingen.'),
]
AI = {
    'ar': 'راجع الناشر أحمد الزعبي هذه الأداة ومصادر بياناتها في 11 ديسمبر 2026. النتيجة إرشادية، والسعر النهائي على موقع شركة التأمين.',
    'nl': 'De uitgever Ahmad Alzoubi heeft deze tool en de databronnen gecontroleerd op 11 december 2026. De uitkomst is een richtlijn; de definitieve premie staat bij de verzekeraar.',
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
