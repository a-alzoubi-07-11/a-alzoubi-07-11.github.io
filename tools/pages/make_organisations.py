"""Build /organisations.html (+nl, +en): directory of organisations that help refugees and newcomers.
Only facts read on each organisation's own site (date in SRC_DATE). Run: python3 tools/pages/make_organisations.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_page import page  # noqa: E402

SRC_DATE = {'ar': '21 ديسمبر 2026', 'nl': '21 december 2026', 'en': '21 December 2026'}

# id, url, name, {lang: (what, how)}, needs
ORGS = [
 ('uaf', 'https://www.uaf.nl/ondersteuning', 'UAF (Stichting voor Vluchteling-Studenten)', {
   'ar': ('مؤسسة تدعم اللاجئين الراغبين بالدراسة أو بتعديل مؤهلاتهم للعمل بمستواهم الحقيقي، من MBO إلى الجامعة.',
          'تساعدك في طلب studiefinanciering أو levenlanglerenkrediet وتغطي بحسب وضعك مصاريف مثل الرسوم الدراسية والدورات اللغوية والكتب والحاسوب والمواصلات. بعد التواصل تصلك رسالة برابط ورمز لتعبئة نموذج التسجيل، ويأتيك الرد خلال أسبوعين من إرساله، ثم مقابلة تعريفية عبر بوابة MijnUAF. الدعم مكمّل لما هو متاح أصلاً.'),
   'nl': ('Stichting voor gevluchte studenten, professionals en wetenschappers die willen studeren of bij- of omscholing nodig hebben om op eigen niveau te werken.',
          'Ze helpen bij het aanvragen van studiefinanciering of levenlanglerenkrediet en vullen, afhankelijk van je situatie, kosten aan zoals collegegeld, taalcursussen, boeken, computers en reiskosten. Na contact krijg je een e-mail met link en code voor het aanmeldformulier; binnen twee weken na het insturen volgt een reactie en daarna een intake via MijnUAF. De steun is aanvullend op bestaande voorzieningen.'),
   'en': ('A foundation for refugee students, professionals and scientists who want to study, or need extra or new training to work at their own level.',
          'They help you apply for study finance or the lifelong learning credit and, depending on your situation, top up costs such as tuition, language courses, books, computers and travel. After contact you receive an email with a link and code for the application form; you get a reply within two weeks of sending it, then an intake through the MijnUAF portal. The support is on top of existing provisions.')},
   ['study', 'work']),
 ('vw', 'https://www.vluchtelingenwerk.nl/over-ons/locaties', 'VluchtelingenWerk Nederland', {
   'ar': ('منظمة تساعد اللاجئين منذ اليوم الأول: إجراءات اللجوء، والاندماج، وتعلم الهولندية، والبحث عن عمل، ولم الشمل، والأطفال، ورفض اللجوء.',
          'تعمل في معظم البلديات الهولندية. اكتب مدينتك أو رمزك البريدي في صفحة المواقع لتجد العنوان والهاتف وأوقات الاستقبال. للشركات التي تريد توظيف أو دعم: werk@vluchtelingenwerk.nl.'),
   'nl': ('Organisatie die vluchtelingen vanaf dag één ondersteunt: asielprocedure, integratie, Nederlands leren, werk, gezinshereniging, kinderen en afgewezen asielzoekers.',
          'Actief in bijna alle Nederlandse gemeenten. Zoek op woonplaats of postcode voor adres, telefoon en openingstijden. Bedrijven die willen samenwerken kunnen mailen naar werk@vluchtelingenwerk.nl.'),
   'en': ('An organisation that supports refugees from day one: the asylum procedure, integration, learning Dutch, work, family reunification, children and rejected asylum seekers.',
          'Active in almost all Dutch municipalities. Search by town or postcode for the address, phone and opening hours. Employers who want to cooperate can write to werk@vluchtelingenwerk.nl.')},
   ['asylum', 'language', 'work', 'family']),
 ('jl', 'https://www.juridischloket.nl/', 'Juridisch Loket', {
   'ar': ('جهة قانونية تموّلها وزارة العدل والأمن. الإجابات الأساسية على الإنترنت للجميع.',
          'أصحاب الدخل المنخفض يحصلون على نصيحة شخصية من حقوقيين مجاناً بالهاتف أو بالزيارة. نستخدمها مصدراً في أدلة الديون والاعتراض.'),
   'nl': ('Juridische organisatie, gefinancierd door het ministerie van Justitie en Veiligheid. Online antwoorden voor iedereen.',
          'Mensen met een laag inkomen krijgen gratis persoonlijk advies van juristen, telefonisch of op locatie. Wij gebruiken het als bron in onze gidsen over schulden en bezwaar.'),
   'en': ('A legal organisation funded by the Ministry of Justice and Security. Online answers for everyone.',
          'People on a low income get free personal advice from lawyers by phone or in person. We use it as a source in our guides on debts and objections.')},
   ['legal', 'money']),
 ('ind', 'https://ind.nl/nl/verblijfsvergunningen/asiel/gezinshereniging-asiel', 'IND', {
   'ar': ('دائرة الهجرة والتجنيس: قرارات الإقامة ولم الشمل (nareis) والجنسية.',
          'تتابع طلبك في Mijn IND. شرحنا الخطوات في دليل لم الشمل بعد اللجوء.'),
   'nl': ('Immigratie- en Naturalisatiedienst: besluiten over verblijf, gezinshereniging (nareis) en naturalisatie.',
          'Je volgt je aanvraag in Mijn IND. De stappen staan in onze gids over nareis.'),
   'en': ('The Immigration and Naturalisation Service: decisions on residence, family reunification (nareis) and naturalisation.',
          'You follow your application in Mijn IND. We explain the steps in our nareis guide.')},
   ['asylum', 'family']),
 ('duo', 'https://www.duo.nl/particulier/staatsexamen-nt2/hoe-het-staatsexamen-nt2-werkt.jsp', 'DUO', {
   'ar': ('جهة التعليم الحكومية: امتحان NT2 وقروض الاندماج والدبلومات.',
          'تسجّل في Mijn DUO. التفاصيل والرسوم في دليل امتحان NT2.'),
   'nl': ('Dienst Uitvoering Onderwijs: staatsexamen Nt2, inburgeringsleningen en diploma’s.',
          'Aanmelden gaat via Mijn DUO. Details en kosten staan in onze Nt2-gids.'),
   'en': ('The education executive agency: the NT2 state exam, integration loans and diplomas.',
          'You register in Mijn DUO. Details and costs are in our NT2 guide.')},
   ['language', 'study']),
 ('uwv', 'https://www.uwv.nl/nl/ww/hoogte-ww', 'UWV', {
   'ar': ('الجهة المسؤولة عن إعانة البطالة WW وعن التوظيف.',
          'شرحنا الحساب والمدة وواجب البحث عن عمل في دليل WW.'),
   'nl': ('Uitvoerder van de WW-uitkering en van re-integratie naar werk.',
          'Berekening, duur en sollicitatieplicht staan in onze WW-gids.'),
   'en': ('Pays the WW unemployment benefit and supports the return to work.',
          'Calculation, duration and the duty to apply for jobs are in our WW guide.')},
   ['work', 'money']),
]
GUIDES = {  # org id -> (ar link text, nl, en, path)
 'ind': [('دليل لم الشمل بعد اللجوء', 'Gids nareis', 'Nareis guide', 'articles/asylum-family-reunification.html')],
 'duo': [('دليل امتحان NT2', 'Nt2-gids', 'NT2 guide', 'articles/nt2-b1-exam-guide.html')],
 'uwv': [('دليل WW', 'WW-gids', 'WW guide', 'articles/unemployment-benefit-ww.html')],
 'uaf': [('برامج UAF للدراسة والعمل', 'UAF-programma’s', 'UAF programmes', 'articles/uaf-study-work-programmes-refugees.html')],
 'vw': [('دليل لم الشمل', 'Gids nareis', 'Nareis guide', 'articles/asylum-family-reunification.html')],
 'jl': [('دليل الديون', 'Gids schulden', 'Debt guide', 'articles/debt-help-schuldhulp.html')],
}
NEEDS = {
 'study': ('دراسة', 'Studie', 'Study'), 'work': ('عمل', 'Werk', 'Work'), 'asylum': ('لجوء', 'Asiel', 'Asylum'),
 'language': ('لغة', 'Taal', 'Language'), 'family': ('عائلة', 'Gezin', 'Family'), 'legal': ('قانون', 'Juridisch', 'Legal'),
 'money': ('مال وديون', 'Geld', 'Money')}
T = {
 'ar': dict(title='دليل المنظمات التي تساعد اللاجئين والقادمين الجدد في هولندا', h1='منظمات تساعدك على الاندماج والعمل',
   desc='منظمات حقيقية في هولندا تساعد اللاجئين والقادمين الجدد: الدراسة والعمل واللغة واللجوء والقانون. معلومات مأخوذة من مواقعها الرسمية مع الرابط المباشر.',
   sum='هذه جهات فعلية في هولندا، والمعلومات مأخوذة من موقع كل جهة بتاريخ {d}. لا نتقاضى مقابلاً على هذه الصفحة ولا يتغير الترتيب بسبب أي علاقة تجارية. الخدمة مجانية في أغلبها، وتأكد من شروطك في موقع كل جهة.',
   pick='اختر حاجتك', what='ما هي', how='كيف تستفيد', go='موقع الجهة الرسمي', guide='دليلنا', home='الرئيسية', cur='دليل المنظمات',
   foot='هل تمثل منظمة وتريد التعاون أو تصحيح معلومة؟ راسلنا عبر <a href="/collaborate.html">صفحة التعاون</a>.'),
 'nl': dict(title='Organisaties die vluchtelingen en nieuwkomers helpen', h1='Organisaties die je helpen met integratie en werk',
   desc='Echte organisaties in Nederland die vluchtelingen en nieuwkomers helpen met studie, werk, taal, asiel en juridische vragen. Informatie van hun eigen websites, met directe link.',
   sum='Dit zijn bestaande organisaties. De informatie komt van de eigen site van elke organisatie, bekeken op {d}. Op deze pagina ontvangen we geen vergoeding en geen commerciële relatie verandert de volgorde. De hulp is meestal gratis; controleer de voorwaarden op de site van de organisatie.',
   pick='Kies wat je nodig hebt', what='Wat is het', how='Hoe krijg je hulp', go='Officiële website', guide='Onze gids', home='Home', cur='Organisaties',
   foot='Vertegenwoordig je een organisatie en wil je samenwerken of iets corrigeren? Schrijf via de <a href="/nl/collaborate.html">samenwerkingspagina</a>.'),
 'en': dict(title='Organisations that help refugees and newcomers in the Netherlands', h1='Organisations that help you integrate and find work',
   desc='Real organisations in the Netherlands that help refugees and newcomers with study, work, language, asylum and legal questions. Information from their own websites, with a direct link.',
   sum='These are existing organisations. The information comes from each organisation’s own website, checked on {d}. We receive no payment on this page and no commercial relationship changes the order. Help is mostly free; check the conditions on each site.',
   pick='Pick what you need', what='What it is', how='How to get help', go='Official website', guide='Our guide', home='Home', cur='Organisations',
   foot='Do you represent an organisation and want to cooperate or correct something? Write via the <a href="/en/collaborate.html">cooperation page</a>.'),
}

def build(lang):
    L = T[lang]; i = {'ar': 0, 'nl': 1, 'en': 2}[lang]
    pre = {'ar': '', 'nl': '/nl', 'en': '/nl'}[lang]  # guides have no English version yet: link the Dutch one
    chips = ''.join(f'<a class="chip" href="#need-{k}">{v[i]}</a> ' for k, v in NEEDS.items())
    cards = ''
    for oid, url, name, tx, needs in ORGS:
        what, how = tx[lang]
        gl = ''.join(f' · <a href="{pre}/{g[3]}">{L["guide"]}: {g[i]}</a>' for g in GUIDES.get(oid, []))
        anchors = ''.join(f'<span id="need-{n}"></span>' for n in needs if oid == next(o[0] for o in ORGS if n in o[4]))
        cards += (f'<section class="tool-section" id="{oid}">{anchors}<h2>{name}</h2><p><strong>{L["what"]}:</strong> {what}</p>'
                  f'<p><strong>{L["how"]}:</strong> {how}</p><p><a class="btn" href="{url}" rel="noopener" target="_blank">{L["go"]}</a>{gl}</p></section>')
    home = {'ar': '/', 'nl': '/nl/', 'en': '/en/'}[lang]
    main = (f'<main id="content" class="wrap"><nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="{home}"><span>{L["home"]}</span></a></li>'
            f'<li aria-current="page"><span>{L["cur"]}</span></li></ol></nav><article class="reader"><h1><span>{L["h1"]}</span></h1>'
            f'<p class="summary"><span>{L["sum"].format(d=SRC_DATE[lang])}</span></p><p><strong>{L["pick"]}:</strong> {chips}</p>{cards}<p>{L["foot"]}</p></article></main>')
    return L, main

if __name__ == '__main__':
    for lang, path, twin in (('ar', 'organisations.html', 'nl/organisations.html'), ('nl', 'nl/organisations.html', 'organisations.html'), ('en', 'en/organisations.html', 'organisations.html')):
        L, main = build(lang)
        print(page(lang=lang, path=path, twin=twin, title=L['title'], desc=L['desc'], main=main,
                   head_extra='<link rel="stylesheet" href="/assets/tools.css?v=1">'))
