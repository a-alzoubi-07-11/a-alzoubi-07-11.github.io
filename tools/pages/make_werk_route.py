"""Build «your route to work»: next step, programmes and support for refugees who want to work (AR, NL, EN).
Run: python3 tools/pages/make_werk_route.py . Logic and texts of the result: assets/werk-route.js, checked by tests/werk-route.test.js."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_page import page, tool_head, SITE  # noqa: E402

P = 'calculators/werk-route.html'
HEAD = ('<link rel="stylesheet" href="/assets/tools.css?v=1"><link rel="stylesheet" href="/assets/tool-app.css?v=2"><link rel="stylesheet" href="/assets/toeslagen-check.css?v=1">'
        '<link rel="stylesheet" href="/assets/werk-route.css?v=2"><script src="/assets/werk-route.js?v=1" defer></script><script src="/assets/jobs.js?v=2" defer></script>')
RO = 'https://www.rijksoverheid.nl/'
SRC = [('Rijksoverheid · Mogen asielzoekers werken?', RO + 'documenten/vraag-en-antwoord/asielbeleid/mogen-asielzoekers-werken'),
       ('UWV · Werkvergunning asielzoeker', 'https://www.uwv.nl/nl/werkvergunning/asielzoeker'),
       ('Rijksoverheid · Ruim 80 gemeenten zorgen voor startbanen (30 april 2026)', RO + 'actueel/nieuws/2026/04/30/minister-aartsen-zet-eerste-stap-om-meer-nieuwkomers-aan-het-werk-te-helpen'),
       ('Rijksoverheid · Wie werkt, krijgt meer tijd om in te burgeren (5 november 2026)', RO + 'actueel/nieuws/2026/11/05/kabinet-zet-werk-centraal-in-de-inburgering-wie-werkt-krijgt-meer-tijd-om-in-te-burgeren'),
       ('Rijksoverheid · 4 dagen werken de norm in de inburgering (9 november 2026)', RO + 'actueel/nieuws/2026/11/09/minister-aartsen-vier-dagen-werken-de-norm-in-de-inburgering'),
       ('Rijksoverheid · Rechten en plichten in de bijstand', RO + 'documenten/vraag-en-antwoord/bijstand/wat-zijn-mijn-rechten-en-plichten-in-de-bijstand'),
       ('Rijksoverheid · Bijstand voor jongeren tot 27 jaar', RO + 'documenten/vraag-en-antwoord/bijstand/welke-regels-gelden-er-voor-de-bijstand-voor-jongeren'),
       ('Rijksoverheid · Waar krijg ik hulp als ik werk zoek? (Werkcentrum)', RO + 'documenten/vraag-en-antwoord/werkloos-worden/waar-krijg-ik-hulp-als-ik-werk-zoek'),
       ('UWV · Proefplaatsing', 'https://www.uwv.nl/nl/voordelen-regelingen-werkgevers/proefplaatsing'),
       ('UAF · Ik wil werken', 'https://www.uaf.nl/ondersteuning/ik-wil-werken/'),
       ('VluchtelingenWerk · Vluchtelingen en werk', 'https://www.vluchtelingenwerk.nl/feiten-en-cijfers/onze-themas/werken/vluchtelingen-en-werk')]
WSP = 'https://www.werkgeversservicepunten.nl/'

T = {
 'ar': dict(home='/', home_t='الرئيسية', tools='/tools.html', tools_t='أدوات عملية للحياة في هولندا', pre='',
  name='طريقك للشغل', title='كيف يلاقي اللاجئ شغل بهولندا؟ البرامج والدعم حسب وضعك', h1='كيف تلاقي شغل بهولندا وإنت لاجئ؟',
  desc='اختار وضعك وشوف خطوتك الجاية للشغل بهولندا، وبرامج الحكومة والبلدية والمنظمات اللي إلك، مع رسالة جاهزة بالهولندي للبلدية أو لصاحب العمل.',
  sum='اختار وضعك، وبتطلعلك خطوتك الجاية والبرامج اللي إلك ورسالة جاهزة بالهولندي. كله مجاني، وأجوبتك بتضل على جهازك.',
  form='خطوتك الجاية', jobs='وظايف متاحة هلق', nojs='هذه الأداة تحتاج JavaScript. القواعد الأساسية مكتوبة تحت.',
  how='أهم القواعد', rules=['<a href="/calculators/programmas-werk.html"><b>برامج بتنتهي بشغل: الشروط وآخر موعد للتسجيل</b></a>', '<b>معك إقامة لجوء؟</b> بتقدر تشتغل متل أي هولندي. صاحب العمل ما بدو أي تصريح، وفيك كمان تفتح شغلك.',
   '<b>ناطر قرار اللجوء؟</b> بتقدر تشتغل بعد 6 شهور من تقديم الطلب، إذا صاحب العمل طلع تصريح <bdi>TWV</bdi> من UWV.',
   '<b>اشتغلت وإنت على إعانة البلدية؟</b> خبّر البلدية فوراً، حتى لو كم ساعة. البلدية بتكمّل دخلك لحد مبلغ الإعانة، وإذا ما بلّغت بترجّع المصاري وممكن تاكل غرامة.',
   '<b>اسأل قبل ما توقّع:</b> <a href="/calculators/contract-check.html">افحص عقد الشغل</a> و<a href="/calculators/netto-salaris.html">احسب راتبك الصافي</a>.'],
  emp='لصاحب العمل', emp_p=f'بدك توظّف لاجئ؟ لصاحب الإقامة ما في داعي لتصريح. للي ناطر القرار، بتطلب <a href="https://www.uwv.nl/nl/werkvergunning/asielzoeker" rel="noopener" target="_blank">TWV من UWV</a>. وممكن يكون في دعم مالي بمنطقتك، بيخبرك عنه <a href="{WSP}" rel="noopener" target="_blank">مركز خدمة أصحاب العمل (werkgeversservicepunt)</a> مجاناً.',
  faq_h='أسئلة شائعة', src_h='المصادر الرسمية',
  faq=[('شو هي خطة الحكومة لشغل اللاجئين؟', 'الحكومة بدها 75,000 قادم جديد زيادة يشتغلوا خلال 4 سنين. الخطة اسمها Werk en Meedoen Nieuwkomers، وفيها: وظايف بداية (startbanen) ببلديات أكتر، ودروس لغة برّا أوقات الدوام، واتفاقات مع أصحاب العمل بكل قطاع.'),
   ('هل الشغل بيأخّرلي الاندماج؟', 'من 2027 بالعكس: إذا بتشتغل 28 ساعة بالأسبوع أو أكتر وما عم تعتمد على bijstand، ممكن تاخد لحد 3 سنين زيادة لتخلّص امتحاناتك.'),
   ('هولنديتي ضعيفة، بقدر اشتغل؟', 'إي. صاحب العمل بيقرر أي مستوى لغة بيلزمه. بوظايف البداية بتتعلّم اللغة وإنت عم تشتغل، ومعظم المشاركين بالتجربة أخدوا أول شي تدريب قصير.'),
   ('هل UWV أو البلدية بياخدوا مصاري ليلاقولي شغل؟', 'لا. مساعدة البلدية وUWV ومركز العمل مجانية. إذا حدا طلب منك مصاري ليشغلك، لا تدفع.')],
  rev='مراجعة الناشر أحمد الزعبي، والأرقام مأخوذة من المصادر الرسمية المذكورة في الصفحة. فُحصت في 23 ديسمبر 2026.'),
 'nl': dict(home='/nl/', home_t='Home', tools='/nl/tools.html', tools_t='Praktische hulpmiddelen voor Nederland', pre='/nl',
  name='Route naar werk', title='Werk vinden als vluchteling: programma’s en hulp', h1='Hoe vind je als vluchteling werk in Nederland?',
  desc='Kies je situatie en zie je volgende stap naar werk, de hulp van gemeente, UWV en organisaties, en een bericht dat je meteen kunt versturen.',
  sum='Kies je situatie. Je ziet je volgende stap, de programma’s die voor jou gelden en een bericht dat je kunt versturen. Gratis; je antwoorden blijven op je eigen apparaat.',
  form='Je volgende stap', jobs='Vacatures van nu', nojs='Dit hulpmiddel heeft JavaScript nodig. De belangrijkste regels staan hieronder.',
  how='De belangrijkste regels', rules=['<a href="/nl/calculators/programmas-werk.html"><b>Programma’s die eindigen in werk: voorwaarden en data</b></a>', '<b>Heb je een verblijfsvergunning asiel?</b> Dan mag je werken zoals iedere Nederlander. Je werkgever heeft geen vergunning nodig en je mag ook een eigen bedrijf beginnen.',
   '<b>Wacht je nog op een besluit?</b> Dan mag je werken als je aanvraag minstens 6 maanden loopt en je werkgever een TWV van UWV heeft.',
   '<b>Werk je naast je bijstand?</b> Geef het meteen door aan de gemeente, ook bij een paar uur. De gemeente vult je inkomen aan tot de bijstandsnorm. Geef je het niet door, dan betaal je terug en kun je een boete krijgen.',
   '<b>Controleer het voor je tekent:</b> <a href="/nl/calculators/contract-check.html">check je arbeidscontract</a> en <a href="/nl/calculators/netto-salaris.html">bereken je nettoloon</a>.'],
  emp='Voor werkgevers', emp_p=f'Wil je een vluchteling aannemen? Voor iemand met een verblijfsvergunning asiel heb je geen werkvergunning nodig. Voor een asielzoeker vraag je een <a href="https://www.uwv.nl/nl/werkvergunning/asielzoeker" rel="noopener" target="_blank">TWV aan bij UWV</a>. Soms is er regionale subsidie; het <a href="{WSP}" rel="noopener" target="_blank">werkgeversservicepunt</a> in je regio weet welke.',
  faq_h='Veelgestelde vragen', src_h='Officiële bronnen',
  faq=[('Wat is het plan van het kabinet?', 'Het kabinet wil dat over 4 jaar 75.000 nieuwkomers meer aan het werk zijn. In de aanpak Werk en Meedoen Nieuwkomers staan meer startbanen, taallessen buiten werktijd en afspraken met werkgevers per sector.'),
   ('Loop ik door werk vertraging op met mijn inburgering?', 'Vanaf 2027 kun je juist tot 3 jaar extra krijgen als je minimaal 28 uur per week werkt en niet afhankelijk bent van bijstand.'),
   ('Mijn Nederlands is nog niet goed. Kan ik al werken?', 'Ja. De werkgever bepaalt welk taalniveau nodig is. Bij een startbaan leer je de taal op de werkvloer. In de proef kregen de meeste deelnemers eerst een korte training.'),
   ('Moet ik betalen voor hulp bij het zoeken naar werk?', 'Nee. Hulp van de gemeente, UWV en het Werkcentrum is gratis. Betaal nooit iemand die geld vraagt voor een baan.')],
  rev='Gecontroleerd door uitgever Ahmad Alzoubi. De cijfers komen uit de officiële bronnen op deze pagina en zijn gecontroleerd op 23 december 2026.'),
 'en': dict(home='/en/', home_t='Home', tools='/en/tools.html', tools_t='Tools for life in the Netherlands', pre='/en',
  name='Route to work', title='Finding work as a refugee in the Netherlands', h1='How do you find work in the Netherlands as a refugee?',
  desc='Choose your situation and see your next step to work in the Netherlands, the programmes and support you can use, and a ready message in Dutch to send.',
  sum='Choose your situation. You see your next step, the programmes that apply to you and a ready message in Dutch. Free; your answers stay on your own device.',
  form='Your next step', jobs='Vacancies now', nojs='This tool needs JavaScript. The main rules are below.',
  how='The main rules', rules=['<a href="/en/calculators/programmas-werk.html"><b>Programmes that end in a job: conditions and dates</b></a>', '<b>Do you have an asylum permit?</b> You may work like any Dutch citizen. Your employer needs no permit, and you may also start your own business.',
   '<b>Still waiting for a decision?</b> You may work once your application has been in process for 6 months and your employer has a TWV from UWV.',
   '<b>Working while on social assistance?</b> Tell the municipality straight away, even for a few hours. It tops up your income to the benefit level. If you do not report it, you pay back and may be fined.',
   '<b>Check before you sign:</b> <a href="/en/calculators/contract-check.html">check your contract</a> and <a href="/en/calculators/netto-salaris.html">calculate your net pay</a>.'],
  emp='For employers', emp_p=f'Would you like to hire a refugee? You need no work permit for someone with an asylum permit. For an asylum seeker, you apply to UWV for a <a href="https://www.uwv.nl/nl/werkvergunning/asielzoeker" rel="noopener" target="_blank">TWV</a>. There may be regional subsidies; the <a href="{WSP}" rel="noopener" target="_blank">employer service point (werkgeversservicepunt)</a> in your region can tell you.',
  faq_h='Frequently asked questions', src_h='Official sources',
  faq=[('What is the government’s plan?', 'The government wants 75,000 more newcomers in work within 4 years. The plan, Werk en Meedoen Nieuwkomers, includes more starter jobs, language lessons outside working hours and agreements with employers per sector.'),
   ('Will working delay my integration exam?', 'From 2027 you can get up to 3 extra years if you work at least 28 hours a week and do not depend on social assistance.'),
   ('My Dutch is not good yet. Can I work?', 'Yes. The employer decides which language level is needed. In a starter job you learn the language at work. In the trial, most participants first had a short training.'),
   ('Do I have to pay for help finding work?', 'No. Help from the municipality, UWV and the work centre is free. Never pay anyone who asks for money in return for a job.')],
  rev='Reviewed by the publisher Ahmad Alzoubi. The figures come from the official sources on this page and were checked on 23 December 2026.'),
}


def build(lang):
    L = T[lang]; path = (L['pre'] + '/' + P).lstrip('/'); url = f'{SITE}/{path}'
    main = (f'<main id="content" class="wrap"><nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="{L["home"]}"><span>{L["home_t"]}</span></a></li><li><a href="{L["tools"]}"><span>{L["tools_t"]}</span></a></li>'
            f'<li aria-current="page"><span>{L["h1"]}</span></li></ol></nav><article class="reader">' + tool_head(L['name'], 'gi-briefcase', '#8a3b12', L['h1'], L['sum'], [('#route', L['form']), ('#jobs', L['jobs']), ('#rules', L['how']), ('#employers', L['emp']), ('#faq', L['faq_h']), ('#sources', L['src_h'])]).replace('<a href="#jobs">', '<a href="#jobs" hidden>') +
            f'<section id="route" class="tool-section"><h2 class="tc-sr">{L["form"]}</h2><noscript><p class="notice">{L["nojs"]}</p></noscript><div id="tc-app" class="wr"></div></section>'
            f'<section id="jobs" class="tool-section" hidden><h2>{L["jobs"]}</h2><div class="jb"></div></section>'  # shown by jobs.js when there are vacancies
            f'<section id="rules"><h2>{L["how"]}</h2><ul>{"".join(f"<li>{x}</li>" for x in L["rules"])}</ul></section>'
            f'<section id="employers"><h2>{L["emp"]}</h2><p>{L["emp_p"]}</p></section>'
            f'<section id="faq"><h2>{L["faq_h"]}</h2>{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in L["faq"])}</section>'
            f'<section id="sources"><h2>{L["src_h"]}</h2><ul>{"".join(f"""<li><a href="{u}" rel="noopener" target="_blank">{x}</a></li>""" for x, u in SRC)}</ul></section>'
            f'<p class="muted"><span>{L["rev"]}</span></p></article></main>')
    ld = [{'@context': 'https://schema.org', '@type': 'WebApplication', 'name': L['h1'], 'url': url, 'description': L['desc'], 'applicationCategory': 'BusinessApplication',
           'operatingSystem': 'Any', 'inLanguage': lang, 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'EUR'}},
          {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in L['faq']]},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': n + 1, 'name': a, 'item': b} for n, (a, b) in
           enumerate([(L['home_t'], SITE + L['home']), (L['tools_t'], SITE + L['tools']), (L['h1'], url)])]}]
    return page(lang=lang, path=path, twin='nl/' + P if lang == 'ar' else P, title=L['title'], desc=L['desc'], main=main, head_extra=HEAD, jsonld=ld, en='en/' + P)


if __name__ == '__main__':
    for lang in T:
        print(build(lang))
