"""Build «work programmes for newcomers» (AR, NL, EN): programmes that end in a job, with conditions, dates and sign-up link.
Run: python3 tools/pages/make_programmas.py . Filter: assets/programmas.js, checked by tests/programmas.test.js.
Conditions were read on the programmes' own pages on 23 December 2026. st: a = asylum permit, u = Ukraine protection, w = waiting for a decision."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_page import page, tool_head, SITE  # noqa: E402

P = 'calculators/programmas-werk.html'
HEAD = ''.join(f'<link rel="stylesheet" href="/assets/{c}?v={v}">' for c, v in (('tools.css', 1), ('tool-app.css', 1), ('toeslagen-check.css', 1), ('werk-route.css', 2), ('programmas.css', 1))) + '<script src="/assets/programmas.js?v=1" defer></script>'
RTH = 'https://talent.refugeetalenthub.com/'
ACC = RTH + 'activiteiten'

# id, conditions, last day to sign up, sign-up link, then per language: name, what you get, [(label key, text)], button
PROG = [
 ('energy', dict(st='a', nl=1), '', 'https://www.energyskills.nl/statushouders/', {
  'ar': ('Energy Skills: شغل بالكهربا والطاقة', 'دورة مجانية 13 أسبوع، وبعدها شغل براتب عند شركة طاقة أو تقنية. ما بدك خبرة تقنية.',
         [('need', 'إقامة لجوء، وهولندي A2 أو أعلى، وخلصت الاندماج، وفاضي 5 أيام بالأسبوع'), ('pay', 'الدورة عادةً بدون راتب. فيك تخلّي مساعدتك إذا البلدية أو UWV وافقوا قبل ما تبلّش'), ('where', 'روتردام وأوتريخت. أمستردام وآرنهم متوقعين بـ2027'), ('when', 'مجموعة جديدة كل 4 لـ 5 أسابيع')], 'سجّل بدقيقة'),
  'nl': ('Energy Skills: werken in energie en techniek', 'Gratis traject van 13 weken en daarna kans op een betaalde baan bij een energie- of techniekbedrijf. Technische ervaring is niet nodig.',
         [('need', 'Verblijfsvergunning asiel, Nederlands A2 of hoger, klaar met inburgeren en 5 dagen per week beschikbaar'), ('pay', 'Meestal geen loon tijdens het traject. Je kunt je uitkering houden als gemeente of UWV vooraf akkoord geeft'), ('where', 'Rotterdam en Utrecht. Amsterdam en Arnhem verwacht in 2027'), ('when', 'Elke 4 of 5 weken een nieuwe groep')], 'Aanmelden in 1 minuut'),
  'en': ('Energy Skills: work in energy and technology', 'Free 13-week course, then a chance of a paid job at an energy or technology company. No technical experience needed.',
         [('need', 'Asylum permit, Dutch A2 or higher, civic integration finished and available 5 days a week'), ('pay', 'Usually no pay during the course. You can keep your benefit if the municipality or UWV agrees in advance'), ('where', 'Rotterdam and Utrecht. Amsterdam and Arnhem expected in 2027'), ('when', 'A new group every 4 to 5 weeks')], 'Sign up in 1 minute')}),
 ('accenture', dict(st='au', nl=0, en=1, uni=1), '2027-01-05', ACC, {
  'ar': ('Accenture: تدريب 6 شهور بشركة استشارات', 'تدريب دوام كامل بالتقنية والهندسة، أو بالأعمال والتسويق والاستشارات.',
         [('need', 'إقامة لجوء أو حماية أوكرانيا، وبكالوريوس أو ماستر، وإنكليزي B2. الهولندي B1 ميزة'), ('pay', '500 يورو بالشهر وبطاقة قطار NS'), ('where', 'أمستردام'), ('when', 'سجّل لحد <b>5 يناير 2027</b>، وممكن يسكّر قبل. التدريب من 1 أبريل لـ1 سبتمبر 2027')], 'سجّل قبل 5 يناير'),
  'nl': ('Accenture Talent Track: 6 maanden stage', 'Fulltime stage in technologie en engineering, of in business, marketing en consultancy.',
         [('need', 'Vergunning als vluchteling of tijdelijke bescherming, bachelor of master en Engels B2. Nederlands B1 is een pluspunt'), ('pay', '€ 500 per maand en een NS-Business Card'), ('where', 'Amsterdam'), ('when', 'Aanmelden tot en met <b>5 januari 2027</b>, sluit soms eerder. Stage van 1 april tot 1 september 2027')], 'Meld je aan vóór 5 januari'),
  'en': ('Accenture Talent Track: 6-month internship', 'Full-time internship in technology and engineering, or in business, marketing and consultancy.',
         [('need', 'Refugee permit or temporary protection, a bachelor’s or master’s degree and English B2. Dutch B1 is a plus'), ('pay', '€500 per month and an NS Business Card'), ('where', 'Amsterdam'), ('when', 'Sign up by <b>5 January 2027</b>; it may close earlier. Internship from 1 April to 1 September 2027')], 'Sign up before 5 January')}),
 ('hyf', dict(st='au', nl=0, en=1), '', 'https://hackyourfuture.net/apply', {
  'ar': ('HackYourFuture: تعلّم البرمجة واشتغل فيها', 'برنامج مجاني 9 شهور، وبعده مساعدة 12 شهر لتلاقي شغل. حسب أرقامهم حوالي 85% بيلاقوا شغل تقني خلال 6 شهور، وما في ضمان.',
         [('need', 'إقامة لجوء أو حماية أوكرانيا، وإنكليزي B2، ومستوى قريب من البكالوريوس. في مهمة تقنية ومقابلة'), ('pay', 'بدون راتب. بيعطوك لابتوب إذا بدك وبيدفعوا مواصلاتك'), ('where', 'يوم بالأسبوع بأمستردام، والباقي أونلاين'), ('when', 'التقديم للمجموعة الجاية بيفتح بيناير 2027')], 'شوف التقديم'),
  'nl': ('HackYourFuture: leer programmeren voor een baan', 'Gratis programma van 9 maanden en daarna 12 maanden hulp bij het vinden van werk. Volgens hun eigen cijfers vindt ongeveer 85% binnen 6 maanden werk in tech; er is geen baangarantie.',
         [('need', 'Vluchtelingenstatus of tijdelijke bescherming, Engels B2 en meestal bachelorniveau. Er is een technische opdracht en een gesprek'), ('pay', 'Geen loon. Laptop als je die nodig hebt en reiskosten vergoed'), ('where', 'Eén dag per week in Amsterdam, de rest online'), ('when', 'Aanmelden voor de volgende groep opent in januari 2027')], 'Bekijk de aanmelding'),
  'en': ('HackYourFuture: learn to code for a job', 'Free 9-month programme, then 12 months of help finding work. By their own figures about 85% find tech work within 6 months; there is no job guarantee.',
         [('need', 'Refugee status or temporary protection, English B2 and typically bachelor level. There is a technical assignment and an interview'), ('pay', 'No pay. Laptop if you need one, and travel costs covered'), ('where', 'One day a week in Amsterdam, the rest online'), ('when', 'Applications for the next group open in January 2027')], 'See how to apply')}),
 ('makeit', dict(st='a', nl=3), '', 'https://it-omscholing.nl/', {
  'ar': ('Make IT Work: إعادة تأهيل لشغل IT', '5 شهور دراسة، وبعدها 6 شهور شغل براتب عالأقل عند شركة مشاركة. لازم شركة تختارك قبل ما تبلّش. البرنامج لكل الناس، مو بس للاجئين.',
         [('need', 'هولندي B2 وإنكليزي منيح، و40 ساعة بالأسبوع، وتنجح باختبار القبول'), ('pay', 'بتدفع <b>1,000 يورو</b> مساهمة، وبدون راتب بفترة الدراسة. إذا تركت بعد 6 أسابيع بتدفع كمان 8,000 يورو. بعدها راتب عادي من الشركة'), ('where', 'أمستردام وخرونينغن'), ('when', 'يوم تعريفي أونلاين 14 يناير، وسوق الشركات 28 يناير. البداية 6 سبتمبر 2027')], 'شوف المواعيد'),
  'nl': ('Make IT Work: omscholen naar IT', '5 maanden opleiding en daarna minimaal 6 maanden betaald werk bij een deelnemende werkgever. Een werkgever moet je vooraf kiezen. Voor iedereen, niet alleen voor vluchtelingen.',
         [('need', 'Nederlands B2, goed Engels, 40 uur per week beschikbaar en geslaagd voor het assessment'), ('pay', 'Je betaalt <b>€ 1.000</b> eigen bijdrage en krijgt geen loon tijdens de opleiding. Stop je na 6 weken, dan betaal je ook € 8.000. Daarna een marktconform salaris'), ('where', 'Amsterdam en Groningen'), ('when', 'Online infosessie 14 januari, werkgeversmarkt 28 januari. Start 6 september 2027')], 'Bekijk de data'),
  'en': ('Make IT Work: retrain for IT', '5 months of training, then at least 6 months of paid work at a participating employer. An employer must choose you first. Open to everyone, not only refugees.',
         [('need', 'Dutch B2, good English, available 40 hours a week and pass the assessment'), ('pay', 'You pay a <b>€1,000</b> contribution and get no pay during the training. If you stop after 6 weeks you also pay €8,000. After that, a market salary'), ('where', 'Amsterdam and Groningen'), ('when', 'Online info session 14 January, employer market 28 January. Starts 6 September 2027')], 'See the dates')}),
 ('rth', dict(st='au', nl=0), '', RTH, {
  'ar': ('Refugee Talent Hub: تعرّف على شركات بتوظّف', 'حساب مجاني بيفتحلك لقاءات مع شركات، ومرشد يساعدك، ووظايف مخصصة للاجئين.',
         [('need', 'خلفية لجوء. شروط اللغة والشهادة بتختلف حسب النشاط'), ('pay', 'مجاني'), ('where', 'بكل هولندا وأونلاين'), ('when', 'أنشطة جديدة كل شهر')], 'افتح حساب مجاني'),
  'nl': ('Refugee Talent Hub: ontmoet werkgevers', 'Met een gratis account kun je naar bijeenkomsten met bedrijven, een mentor krijgen en vacatures voor vluchtelingen zien.',
         [('need', 'Een vluchtelingenachtergrond. Taal- en diploma-eisen verschillen per activiteit'), ('pay', 'Gratis'), ('where', 'In heel Nederland en online'), ('when', 'Elke maand nieuwe activiteiten')], 'Maak een gratis account'),
  'en': ('Refugee Talent Hub: meet employers', 'With a free account you can join meetings with companies, get a mentor and see vacancies for refugees.',
         [('need', 'A refugee background. Language and degree conditions differ per activity'), ('pay', 'Free'), ('where', 'Across the Netherlands and online'), ('when', 'New activities every month')], 'Create a free account')}),
 ('academy', dict(st='auw', nl=1, **{'or': 1}), '', 'https://www.uaf.nl/ondersteuning/ik-wil-studeren/uafacademy/', {
  'ar': ('UAF Academy: دورات أونلاين مجانية', 'إلك وإنت ناطر الإقامة، أو معك إقامة ودروس الاندماج لسا ما بلّشت، أو معك حماية أوكرانيا. بتحضّرك للدراسة والشغل.',
         [('need', '10 سنين دراسة عالأقل، وهولندي أو إنكليزي A2'), ('pay', 'مجاني'), ('where', 'أونلاين، من الكامب كمان'), ('when', 'سجّل بأي وقت. الجواب بياخد 2 لـ 3 أسابيع')], 'سجّل بالـ Academy'),
  'nl': ('UAF Academy: gratis online cursussen', 'Voor wie wacht op een vergunning, een vergunning heeft maar nog niet begonnen is met inburgeren, of tijdelijke bescherming heeft. Je bereidt je voor op studie en werk.',
         [('need', 'Minstens 10 jaar onderwijs en Nederlands of Engels op A2'), ('pay', 'Gratis'), ('where', 'Online, ook vanuit het azc'), ('when', 'Altijd aanmelden. Antwoord duurt 2 tot 3 weken')], 'Meld je aan bij de Academy'),
  'en': ('UAF Academy: free online courses', 'For people waiting for a permit, with a permit but not yet started civic integration, or with temporary protection. It prepares you for study and work.',
         [('need', 'At least 10 years of schooling and Dutch or English at A2'), ('pay', 'Free'), ('where', 'Online, also from a reception centre'), ('when', 'Sign up any time. A reply takes 2 to 3 weeks')], 'Sign up for the Academy')}),
 ('twv', dict(st='w', nl=0), '', {'ar': '/calculators/werk-route.html', 'nl': '/nl/calculators/werk-route.html', 'en': '/en/calculators/werk-route.html'}, {
  'ar': ('شغل عادي وإنت بالكامب', 'صار لطلب لجوئك 6 شهور؟ فيك تشتغل براتب إذا صاحب العمل أخد تصريح TWV من UWV.',
         [('need', 'طلب لجوء عمره 6 شهور أو أكتر، وصاحب عمل بيقدّم على TWV'), ('pay', 'راتب متل أي موظف'), ('where', 'بكل هولندا')], 'خطواتك ورسالة جاهزة لصاحب العمل'),
  'nl': ('Gewoon werk terwijl je in het azc woont', 'Loopt je asielaanvraag 6 maanden? Dan mag je betaald werken als je werkgever een TWV van UWV heeft.',
         [('need', 'Een asielaanvraag van minstens 6 maanden en een werkgever die een TWV aanvraagt'), ('pay', 'Loon zoals elke werknemer'), ('where', 'In heel Nederland')], 'Je stappen en een bericht voor de werkgever'),
  'en': ('A regular job while you live in a reception centre', 'Has your asylum application been running for 6 months? Then you may do paid work if your employer has a TWV from UWV.',
         [('need', 'An asylum application of at least 6 months and an employer who applies for a TWV'), ('pay', 'Wages like any employee'), ('where', 'Across the Netherlands')], 'Your steps and a message for the employer')}),
]
SRC = [('Energy Skills · Statushouders', 'https://www.energyskills.nl/statushouders/'), ('Energy Skills · Veelgestelde vragen', 'https://www.energyskills.nl/veelgestelde-vragen/'),
       ('Refugee Talent Hub · Activiteiten (Accenture Talent Track)', ACC), ('HackYourFuture · Program', 'https://hackyourfuture.net/program'),
       ('HackYourFuture · Apply', 'https://hackyourfuture.net/apply'), ('Make IT Work · Voor kandidaten', 'https://it-omscholing.nl/kandidaat/'),
       ('UAF · UAF Academy', 'https://www.uaf.nl/ondersteuning/ik-wil-studeren/uafacademy/'), ('RefugeeHelp · Werk (asielzoeker)', 'https://www.refugeehelp.nl/nl/asylum-seeker/125-werk'),
       ('UWV · Werkvergunning asielzoeker', 'https://www.uwv.nl/nl/werkvergunning/asielzoeker')]

T = {
 'ar': dict(home='/', home_t='الرئيسية', tools='/tools.html', tools_t='أدوات عملية للحياة في هولندا', pre='',
  name='برامج الشغل', title='برامج شغل للاجئين بهولندا: دورات بتنتهي بوظيفة 2027', h1='برامج بتوصلك للشغل بهولندا',
  desc='برامج للاجئين والقادمين الجدد بهولندا بتنتهي بشغل: الكهربا والبرمجة والشركات الكبيرة. شوف شو بيناسبك وشروطه وآخر موعد للتسجيل.',
  sum='جاوب على 4 أسئلة، وبتشوف البرامج اللي بتناسبك هلق وآخر موعد للتسجيل. أجوبتك بتضل على جهازك.',
  form='شو وضعك؟', res='البرامج', rest='برامج لسا ناقصك إلها شي', bar='شوف البرامج تحت',
  st=('وضعك بهولندا', [('a', 'معي إقامة لجوء'), ('u', 'حماية أوكرانيا'), ('w', 'ناطر القرار')]), nl=('مستواك بالهولندي', [('0', 'تحت A2'), ('1', 'A2'), ('2', 'B1'), ('3', 'B2+')]),
  en=('إنكليزيتك B2 أو أعلى؟', [('0', 'لا'), ('1', 'نعم')]), uni=('معك شهادة جامعية؟', [('0', 'لا'), ('1', 'نعم')]),
  lab=dict(need='الشروط', pay='المصاري', where='المكان', when='الموعد'),
  tips='قبل ما تسجّل', tip=['<b>عندك مساعدة من البلدية؟</b> خد موافقتها مكتوبة قبل ما تبلّش أي برنامج، حتى ما توقف مساعدتك.', '<b>لا تدفع لحدا مشان يسجّلك.</b> كل البرامج هون مجانية، إلا Make IT Work بياخد مساهمة.', '<b>جهّز سيرتك الذاتية.</b> <a href="/cv.html">اعملها بالهولندي من هون</a>.',
        '<b>بدك ترجع تدرس أو ترجع لمهنتك؟</b> شوف <a href="/articles/uaf-study-work-programmes-refugees.html">برامج UAF</a>.', '<b>بدك شغل بسرعة بدون دورة؟</b> شوف <a href="/calculators/werk-route.html">طريقك للشغل</a>.'],
  src_h='المصادر الرسمية', rev='مراجعة الناشر أحمد الزعبي، والأرقام مأخوذة من المصادر الرسمية المذكورة في الصفحة. قرأنا الشروط والمواعيد بـ23 ديسمبر 2026، والبرنامج نفسه هو اللي بيقرر القبول.'),
 'nl': dict(home='/nl/', home_t='Home', tools='/nl/tools.html', tools_t='Praktische tools', pre='/nl',
  name='Werkprogramma’s', title='Werkprogramma’s voor statushouders en nieuwkomers 2027', h1='Programma’s die leiden naar werk in Nederland',
  desc='Programma’s voor vluchtelingen en nieuwkomers die eindigen in werk: techniek, programmeren en grote bedrijven. Met voorwaarden, data en aanmeldlink.',
  sum='Beantwoord 4 vragen en zie welke programma’s nu bij je passen en tot wanneer je je kunt aanmelden. Je antwoorden blijven op je apparaat.',
  form='Wat is jouw situatie?', res='De programma’s', rest='Hiervoor mis je nog iets', bar='Bekijk de programma’s',
  st=('Je situatie', [('a', 'Asielvergunning'), ('u', 'Bescherming Oekraïne'), ('w', 'Ik wacht nog')]), nl=('Je Nederlands', [('0', 'Onder A2'), ('1', 'A2'), ('2', 'B1'), ('3', 'B2+')]),
  en=('Engels op B2 of hoger?', [('0', 'Nee'), ('1', 'Ja')]), uni=('Heb je een hbo- of universitair diploma?', [('0', 'Nee'), ('1', 'Ja')]),
  lab=dict(need='Voorwaarden', pay='Geld', where='Plaats', when='Data'),
  tips='Voordat je je aanmeldt', tip=['<b>Heb je bijstand?</b> Vraag de gemeente eerst om schriftelijk akkoord, zodat je uitkering doorloopt.', '<b>Betaal niemand om je aan te melden.</b> Alle programma’s hier zijn gratis, behalve Make IT Work: dat vraagt een eigen bijdrage.', '<b>Zorg voor een goed cv.</b> <a href="/nl/cv.html">Maak het hier</a>.',
        '<b>Wil je studeren of terug naar je beroep?</b> Bekijk de <a href="/nl/articles/uaf-study-work-programmes-refugees.html">programma’s van UAF</a>.', '<b>Snel werk zonder traject?</b> Bekijk je <a href="/nl/calculators/werk-route.html">route naar werk</a>.'],
  src_h='Officiële bronnen', rev='Gecontroleerd door de uitgever Ahmad Alzoubi; de cijfers komen uit de officiële bronnen op deze pagina. Voorwaarden en data gelezen op 23 december 2026. Het programma beslist zelf over toelating.'),
 'en': dict(home='/en/', home_t='Home', tools='/en/tools.html', tools_t='Practical tools', pre='/en',
  name='Work programmes', title='Work programmes for refugees in the Netherlands 2027', h1='Programmes that lead to work in the Netherlands',
  desc='Programmes for refugees and newcomers in the Netherlands that end in a job: technology, coding and large companies. With conditions, dates and sign-up links.',
  sum='Answer 4 questions to see which programmes fit you now and until when you can sign up. Your answers stay on your device.',
  form='What is your situation?', res='The programmes', rest='You still need something for these', bar='See the programmes',
  st=('Your situation', [('a', 'Asylum permit'), ('u', 'Ukraine protection'), ('w', 'Still waiting')]), nl=('Your Dutch', [('0', 'Below A2'), ('1', 'A2'), ('2', 'B1'), ('3', 'B2+')]),
  en=('English at B2 or higher?', [('0', 'No'), ('1', 'Yes')]), uni=('Do you have a university degree?', [('0', 'No'), ('1', 'Yes')]),
  lab=dict(need='Conditions', pay='Money', where='Place', when='Dates'),
  tips='Before you sign up', tip=['<b>Do you get social assistance?</b> Ask the municipality for written approval first, so your benefit continues.', '<b>Pay no one to sign you up.</b> All programmes here are free, except Make IT Work, which asks for a contribution.', '<b>Have a good CV ready.</b> <a href="/en/cv.html">Make it here</a>.',
        '<b>Want to study or return to your profession?</b> See the <a href="/en/articles/uaf-study-work-programmes-refugees.html">UAF programmes</a>.', '<b>Need work soon without a course?</b> See your <a href="/en/calculators/werk-route.html">route to work</a>.'],
  src_h='Official sources', rev='Reviewed by the publisher Ahmad Alzoubi. The figures come from the official sources on this page. Conditions and dates were read on 23 December 2026. Each programme decides on admission itself.'),
}
DEFAULT = dict(st='a', nl='1', en='0', uni='0')


def seg(name, q):
    return (f'<fieldset class="tc-q"><legend>{q[0]}</legend><div class="tc-seg{" pg-4" if len(q[1]) == 4 else ""}">'
            + ''.join(f'<label><input type="radio" name="{name}" value="{v}"{" checked" if DEFAULT[name] == v else ""}><span>{x}</span></label>' for v, x in q[1]) + '</div></fieldset>')


def card(p, lang, L):
    pid, c, until, url, texts = p; name, get, facts, btn = texts[lang]
    url = url if isinstance(url, str) else url[lang]
    ext = ' rel="noopener" target="_blank"' if url.startswith('http') else ''
    data = f'data-st="{c["st"]}" data-nl="{c["nl"]}"' + ''.join(f' data-{k}="1"' for k in ('en', 'uni', 'or') if c.get(k)) + (f' data-until="{until}"' if until else '')
    return (f'<li class="pg-card" id="p-{pid}" {data}><h3>{name}</h3><p class="pg-miss" hidden></p><p>{get}</p><dl>' + ''.join(f'<dt>{L["lab"][k]}</dt><dd>{x}</dd>' for k, x in facts)
            + f'</dl><a class="tc-go" href="{url}"{ext}>{btn}</a></li>')


def build(lang):
    L = T[lang]; path = (L['pre'] + '/' + P).lstrip('/'); url = f'{SITE}/{path}'
    main = (f'<main id="content" class="wrap"><nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="{L["home"]}"><span>{L["home_t"]}</span></a></li><li><a href="{L["tools"]}"><span>{L["tools_t"]}</span></a></li>'
            f'<li aria-current="page"><span>{L["h1"]}</span></li></ol></nav><article class="reader">'
            + tool_head(L['name'], 'gi-target', '#0f5c7a', L['h1'], L['sum'], [('#programmes', L['res']), ('#tips', L['tips']), ('#sources', L['src_h'])]) +
            f'<section class="tool-section"><h2 class="tc-sr">{L["form"]}</h2><div id="tc-app" class="wr pg">'
            f'<div class="tc-form"><a class="wr-bar" href="#programmes" hidden><strong id="pg-count" aria-live="polite"></strong><small>{L["bar"]}</small></a>'
            f'<form hidden>{seg("st", L["st"])}{seg("nl", L["nl"])}{seg("en", L["en"])}{seg("uni", L["uni"])}</form></div>'
            f'<div class="pg-res" id="programmes"><ul class="pg-list">{"".join(card(p, lang, L) for p in PROG)}</ul><div class="pg-rest" hidden><h3 class="pg-h">{L["rest"]}</h3><ul></ul></div></div></div></section>'
            f'<section id="tips"><h2>{L["tips"]}</h2><ul>{"".join(f"<li>{x}</li>" for x in L["tip"])}</ul></section>'
            f'<section id="sources"><h2>{L["src_h"]}</h2><ul>{"".join(f"""<li><a href="{u}" rel="noopener" target="_blank">{x}</a></li>""" for x, u in SRC)}</ul></section>'
            f'<p class="muted"><span>{L["rev"]}</span></p></article></main>')
    ld = [{'@context': 'https://schema.org', '@type': 'ItemList', 'name': L['h1'], 'url': url, 'description': L['desc'], 'inLanguage': lang,
           'itemListElement': [{'@type': 'ListItem', 'position': n + 1, 'name': p[4][lang][0], 'url': f'{url}#p-{p[0]}'} for n, p in enumerate(PROG)]},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': n + 1, 'name': a, 'item': b} for n, (a, b) in
           enumerate([(L['home_t'], SITE + L['home']), (L['tools_t'], SITE + L['tools']), (L['h1'], url)])]}]
    return page(lang=lang, path=path, twin='nl/' + P if lang == 'ar' else P, title=L['title'], desc=L['desc'], main=main, head_extra=HEAD, jsonld=ld, en='en/' + P)


if __name__ == '__main__':
    for lang in T:
        print(build(lang))
