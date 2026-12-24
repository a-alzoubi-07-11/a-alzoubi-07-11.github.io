"""Build /vacature-plaatsen.html (+nl, +en): employers with a KVK number send us one vacancy. How it works: docs/VACATURES.md
Run: python3 tools/pages/make_vacature.py"""
import html, json, os, sys
sys.path[:0] = [os.path.dirname(__file__), os.path.join(os.path.dirname(__file__), '..')]
from build_page import page, tool_head  # noqa: E402
from vacancies import CONTRACTS, LEVELS, MIN_WAGE  # noqa: E402

SITE, WAGE = 'https://gidsnederland.nl', 'https://www.rijksoverheid.nl/onderwerpen/minimumloon/bedragen-minimumloon/bedragen-minimumloon-2027'
HEAD = ('<link rel="stylesheet" href="/assets/tools.css?v=1"><link rel="stylesheet" href="/assets/tool-app.css?v=2"><link rel="stylesheet" href="/assets/koppelen.css?v=1"><link rel="stylesheet" href="/assets/vacature.css?v=1">'
        '<script src="/assets/vacature.js?v=1" defer></script>')
T = {
 'ar': dict(home='/', home_t='الرئيسية', name='انشر فرصة عمل', title='انشر فرصة عمل مجاناً للقادمين الجدد', wage='15.29 يورو',
  desc='لأصحاب العمل المسجّلين بـ KVK: انشر وظيفة مجاناً وبدون حساب، والمتقدّم بيتواصل معك مباشرة. منتحقق من كل إعلان قبل النشر، ومدته 30 يوم.',
  h1='عندك شغل؟ انشره مجاناً', sum='للشركات المسجّلة بـ <bdi>KVK</bdi>. بدون حساب، والمتقدّم بيتواصل معك مباشرة.', nav=('الإعلان', 'شو بيصير بعدين؟', 'أسئلة'),
  s=('1. الشركة', '2. الشغل', '3. كيف بيتواصلوا معك؟', '4. تأكيد'), employer='اسم الشركة متل ما هو بـ KVK', kvk='رقم KVK', kvk_s='8 أرقام', kind='مين إنت؟', kinds=('صاحب العمل مباشرة', 'مكتب تشغيل'),
  jt='اسم الوظيفة بالهولندي', place='المدينة', hours='الساعات بالأسبوع', hours_s='رقم واحد أو من–إلى، مثلاً 24-32', contract='العقد', pay='الأجر الإجمالي بالساعة (يورو)', pay_s='من {w} وفوق: <a href="{u}" target="_blank" rel="noopener">الحد الأدنى من عمر 21 بتاريخ 1 يناير 2027</a>.', dutch='مستوى الهولندي المطلوب', none='مو مطلوب',
  text='وصف الشغل بالهولندي', text_s='شو رح يعمل، شو لازم يعرف، وأيام الدوام. من 80 لـ 2000 حرف.', c_s='عبّي طريقة وحدة على الأقل. ما بتظهر بالإعلان، بس بعد ما يضغط الزائر زر التواصل. استعمل رقم وإيميل الشغل، مو الشخصي.', cname='اسم الشخص المسؤول (اختياري)', url='رابط التقديم بموقعكم', email='إيميل الشركة', phone='هاتف الشركة', wa='واتساب الشركة',
  ok=('معي صلاحية انشر باسم الشركة، والمعلومات صحيحة.', 'موافق تظهر معلومات التواصل للزائر اللي بيضغط الزر. فيني اسحب موافقتي أي وقت.', 'الإعلان ما بيشترط جنس أو عمر أو أصل أو دين، والمتقدّم ما بيدفع شي.'), go='جهّز الإيميل',
  o_h='إعلانك جاهز. ابعته من إيميل الشركة', o_p='برنامج الإيميل المفروض فتح لحاله. ما فتح؟ انسخ النص وابعته لـ <bdi>info@gidsnederland.nl</bdi>.', o_m='افتح الإيميل', copy='انسخ النص',
  a_h='شو بيصير بعدين؟', a=('منتأكد من رقم KVK، ومنتواصل مع الشركة على رقم أو إيميل منشور بموقعها أو بسجلها.', 'بعد الموافقة بيطلع الإعلان بصفحة خاصة فيه، وبأداة <a href="/calculators/werk-route.html">طريقك للشغل</a>.', 'بيختفي لحاله بعد 30 يوم، ومعه معلومات التواصل. بدك توقفه قبل؟ ابعت إيميل.'),
  f_h='أسئلة', f=(('ما عندي KVK، فيني انشر؟', 'لا، حالياً بس للشركات المسجّلة. بتفتح شغلك الخاص؟ اقرأ <a href="/articles/kvk-zzp-business-netherlands.html">دليل التسجيل بـ KVK</a>.'), ('فيني انشر شغل بالأسود أو كاش بدون عقد؟', 'لا. هيك إعلانات ما مننشرها أبداً.'), ('عندي وظايف كتير، لازم عبّي كل وحدة؟', 'لا. ابعت <a href="/koppelen.html#vacatures">رابط ملف وظايفك</a> ومنقراه لحاله.'), ('المتقدّم معه إقامة لجوء، بدي تصريح؟', 'اللي معه إقامة لجوء بيشتغل متل أي هولندي. طالب اللجوء بيحتاج تصريح <bdi>TWV</bdi>. التفاصيل بـ<a href="/calculators/werk-route.html#rules">أهم القواعد</a>.')),
  js='النموذج بيحتاج JavaScript. فيك تبعت الإعلان بإيميل لـ info@gidsnederland.nl.',
  e=dict(need='عبّي هالخانة.', kvk='رقم KVK لازم 8 أرقام.', hours='اكتب رقم من 1 لـ 48، أو من–إلى.', pay='اكتب الأجر بالساعة، وما يكون أقل من {w}.', text='الوصف لازم بين 80 و2000 حرف.', url='الرابط لازم يبدأ بـ https://', email='اكتب إيميل صحيح، أو عبّي طريقة تواصل تانية.', phone='اكتب رقم هولندي صحيح.', whatsapp='اكتب رقم هولندي صحيح.', tick='لازم توافق لنقدر ننشر.', copied='انتسخ ✓')),
 'nl': dict(home='/nl/', home_t='Home', name='Vacature plaatsen', title='Gratis een vacature plaatsen voor nieuwkomers', wage='€ 15,29',
  desc='Voor werkgevers met een KVK-nummer: plaats gratis en zonder account een vacature voor Arabischtalige nieuwkomers. We controleren elke vacature. Die staat 30 dagen online.',
  h1='Werk te bieden? Plaats het gratis', sum='Voor bedrijven met een KVK-nummer. Zonder account, en kandidaten nemen rechtstreeks contact met je op.', nav=('De vacature', 'Wat gebeurt er daarna?', 'Vragen'),
  s=('1. Het bedrijf', '2. Het werk', '3. Hoe bereiken kandidaten je?', '4. Akkoord'), employer='Bedrijfsnaam zoals bij KVK', kvk='KVK-nummer', kvk_s='8 cijfers', kind='Wat ben je?', kinds=('Werkgever', 'Uitzendbureau'),
  jt='Functie', place='Plaats', hours='Uren per week', hours_s='Eén getal of van-tot, bijvoorbeeld 24-32', contract='Contract', pay='Bruto uurloon in euro', pay_s='Vanaf {w}: het <a href="{u}" target="_blank" rel="noopener">minimumloon vanaf 21 jaar per 1 januari 2027</a>.', dutch='Hoeveel Nederlands is nodig?', none='Niet nodig',
  text='Omschrijving van het werk', text_s='Wat ga je doen, wat moet je kunnen en op welke dagen? 80 tot 2000 tekens. Korte zinnen helpen.', c_s='Vul minstens één manier in. We tonen die pas als een bezoeker op de contactknop drukt. Gebruik een zakelijk nummer en adres, geen privégegevens.', cname='Contactpersoon (niet verplicht)', url='Sollicitatiepagina op je site', email='Zakelijk e-mailadres', phone='Zakelijk telefoonnummer', wa='Zakelijk WhatsApp-nummer',
  ok=('Ik mag namens dit bedrijf vacatures plaatsen en de gegevens kloppen.', 'De contactgegevens mogen zichtbaar worden als een bezoeker op de knop drukt. Ik kan dit altijd intrekken.', 'De vacature stelt geen eisen aan geslacht, leeftijd, afkomst of geloof, en sollicitanten betalen niets.'), go='Maak de e-mail',
  o_h='Je vacature staat klaar. Verstuur hem vanaf je zakelijke e-mailadres', o_p='Je e-mailprogramma gaat vanzelf open. Gebeurt dat niet? Kopieer de tekst en mail die naar info@gidsnederland.nl.', o_m='Open de e-mail', copy='Kopieer de tekst',
  a_h='Wat gebeurt er daarna?', a=('We controleren het KVK-nummer en nemen contact op via een nummer of adres dat het bedrijf zelf openbaar maakt.', 'Na akkoord krijgt de vacature een eigen pagina en een plek in onze <a href="/nl/calculators/werk-route.html">Route naar werk</a>.', 'Na 30 dagen verdwijnt de vacature vanzelf, met de contactgegevens. Eerder stoppen? Eén mail is genoeg.'),
  f_h='Vragen', f=(('Kan ik plaatsen zonder KVK-nummer?', 'Nee, nu alleen voor ingeschreven bedrijven. Start je zelf? Lees de <a href="/nl/articles/kvk-zzp-business-netherlands.html">gids inschrijven bij KVK</a>.'), ('Mag ik zwart werk of werk zonder contract aanbieden?', 'Nee. Zulke vacatures plaatsen we nooit.'), ('We hebben veel vacatures. Moet ik ze allemaal invullen?', 'Nee. Stuur ons de <a href="/nl/koppelen.html#vacatures">link naar je vacaturefeed</a>, dan lezen we die automatisch.'), ('Heb ik een vergunning nodig voor een vluchteling?', 'Met een asielvergunning mag iemand werken zoals elke Nederlander. Voor een asielzoeker heb je een <b>TWV</b> nodig. Lees de <a href="/nl/calculators/werk-route.html#rules">belangrijkste regels</a>.')),
  js='Het formulier heeft JavaScript nodig. Je kunt de vacature ook mailen naar info@gidsnederland.nl.',
  e=dict(need='Vul dit veld in.', kvk='Een KVK-nummer heeft 8 cijfers.', hours='Vul een getal van 1 tot 48 in, of van-tot.', pay='Vul het uurloon in, minstens {w}.', text='De omschrijving moet 80 tot 2000 tekens lang zijn.', url='De link moet beginnen met https://', email='Vul een goed e-mailadres in, of kies een andere manier van contact.', phone='Vul een goed Nederlands nummer in.', whatsapp='Vul een goed Nederlands nummer in.', tick='Zonder dit akkoord kunnen we niet plaatsen.', copied='Gekopieerd ✓')),
 'en': dict(home='/en/', home_t='Home', name='Place a vacancy', title='Place a vacancy for newcomers, free of charge', wage='€15.29',
  desc='For employers with a KVK number: place a vacancy for Arabic-speaking newcomers for free, with no account. We check every vacancy before it goes online for 30 days.',
  h1='Offering work? Place it for free', sum='For companies with a KVK number. No account, and candidates contact you directly.', nav=('The vacancy', 'What happens next?', 'Questions'),
  s=('1. The company', '2. The job', '3. How do candidates reach you?', '4. Agreement'), employer='Company name as registered with KVK', kvk='KVK number', kvk_s='8 digits', kind='What are you?', kinds=('Employer', 'Temp agency'),
  jt='Job title in Dutch', place='Town or city', hours='Hours a week', hours_s='One number or from-to, for example 24-32', contract='Contract', pay='Gross hourly pay in euros', pay_s='From {w}: the <a href="{u}" target="_blank" rel="noopener">minimum wage from age 21 on 1 January 2027</a> (Dutch).', dutch='How much Dutch is needed?', none='Not needed',
  text='Job description in Dutch', text_s='What will they do, what must they be able to do, and on which days? 80 to 2000 characters. Short sentences help.', c_s='Fill in at least one way. We only show it after a visitor taps the contact button. Use a business number and address, not private ones.', cname='Contact person (optional)', url='Application page on your site', email='Business email address', phone='Business phone number', wa='Business WhatsApp number',
  ok=('I may place vacancies for this company and the details are correct.', 'The contact details may be shown when a visitor taps the button. I can withdraw this at any time.', 'The vacancy sets no requirements on sex, age, origin or religion, and applicants pay nothing.'), go='Prepare the email',
  o_h='Your vacancy is ready. Send it from your business email address', o_p='Your email program should open by itself. If not, copy the text and send it to info@gidsnederland.nl.', o_m='Open the email', copy='Copy the text',
  a_h='What happens next?', a=('We check the KVK number and contact the company through a number or address it publishes itself.', 'Once approved, the vacancy gets its own page and a place in our <a href="/en/calculators/werk-route.html">Route to work</a>.', 'After 30 days the vacancy disappears by itself, with the contact details. Want to stop sooner? One email is enough.'),
  f_h='Questions', f=(('Can I place a vacancy without a KVK number?', 'No, for now only registered companies can. Starting your own business? Read the <a href="/en/articles/kvk-zzp-business-netherlands.html">KVK registration guide</a>.'), ('Can I offer undeclared work or work without a contract?', 'No. We never place such vacancies.'), ('We have many vacancies. Must I fill in each one?', 'No. Send us the <a href="/en/koppelen.html#vacatures">link to your vacancy feed</a> and we read it automatically.'), ('Do I need a permit to hire a refugee?', 'With an asylum residence permit a person may work like any Dutch citizen. For an asylum seeker you need a <b>TWV</b> permit. Read the <a href="/en/calculators/werk-route.html#rules">main rules</a>.')),
  js='The form needs JavaScript. You can also email the vacancy to info@gidsnederland.nl.',
  e=dict(need='Fill in this field.', kvk='A KVK number has 8 digits.', hours='Enter a number from 1 to 48, or from-to.', pay='Enter the hourly pay, at least {w}.', text='The description must be 80 to 2000 characters.', url='The link must start with https://', email='Enter a valid email address, or use another way of contact.', phone='Enter a valid Dutch number.', whatsapp='Enter a valid Dutch number.', tick='We cannot place the vacancy without this.', copied='Copied ✓')),
}


def build(lang):
    L, i = T[lang], ('ar', 'nl', 'en').index(lang)
    assert '15' in L['wage'] and f'{MIN_WAGE:.2f}' in L['wage'].replace(',', '.'), 'minimum wage text'
    path = ('' if lang == 'ar' else lang + '/') + 'vacature-plaatsen.html'
    small = lambda x: f'<small>{x}</small>' if x else ''
    inp = lambda n, label, attrs='', s='': f'<label><span>{label}</span>{small(s)}<input name="{n}" {attrs}></label>'
    sel = lambda n, label, rows, d: f'<label><span>{label}</span><select name="{n}">' + ''.join(f'<option value="{v}"{" selected" if v == d else ""}>{x}</option>' for v, x in rows) + '</select></label>'
    ltr = 'dir="ltr" autocomplete="off"'
    errs = html.escape(json.dumps({k: v.replace('{w}', L['wage']) for k, v in L['e'].items()}, ensure_ascii=False))
    form = (f'<form id="vf" class="vf" novalidate data-min="{MIN_WAGE}" data-t="{errs}">'
            f'<fieldset><legend>{L["s"][0]}</legend>{inp("employer", L["employer"], "autocomplete=organization maxlength=100 dir=auto")}<div class="vf-2">{inp("kvk", L["kvk"], ltr + " inputmode=numeric maxlength=10", L["kvk_s"])}{sel("kind", L["kind"], zip(("werkgever", "uitzendbureau"), L["kinds"]), "werkgever")}</div></fieldset>'
            f'<fieldset><legend>{L["s"][1]}</legend><div class="vf-2">{inp("title", L["jt"], ltr + " maxlength=80")}{inp("place", L["place"], ltr + " maxlength=60")}'
            f'{inp("hours", L["hours"], ltr + " maxlength=12", L["hours_s"])}{inp("pay", L["pay"], ltr + " maxlength=14", L["pay_s"].format(w=L["wage"], u=WAGE))}'
            f'{sel("contract", L["contract"], [(k, v[i]) for k, v in CONTRACTS.items()], "tijdelijk")}{sel("dutch", L["dutch"], [(x, L["none"] if x == "geen" else x) for x in LEVELS], "A2")}</div>'
            f'<label><span>{L["text"]}</span>{small(L["text_s"])}<textarea name="text" dir="ltr" lang="nl" maxlength="2000"></textarea></label></fieldset>'
            f'<fieldset><legend>{L["s"][2]}</legend><p>{L["c_s"]}</p><div class="vf-2">{inp("email", L["email"], "type=email " + ltr)}{inp("url", L["url"], "type=url placeholder=https:// " + ltr)}{inp("phone", L["phone"], "type=tel " + ltr)}{inp("whatsapp", L["wa"], "type=tel " + ltr)}{inp("name", L["cname"], "maxlength=60 dir=auto autocomplete=off")}</div></fieldset>'
            f'<fieldset><legend>{L["s"][3]}</legend>' + ''.join(f'<label class="vf-ok"><input type="checkbox" name="ok{n}"><span>{x}</span></label>' for n, x in enumerate(L['ok'], 1)) + f'</fieldset><button class="kp-btn">{L["go"]}</button></form>'
            f'<div id="vf-out" tabindex="-1" hidden><h2>{L["o_h"]}</h2><p>{L["o_p"]}</p><p><a class="kp-btn" id="vf-mail" href="mailto:info@gidsnederland.nl">{L["o_m"]}</a></p><pre class="kp-code" id="vf-text" tabindex="0"></pre><p><button type="button" class="kp-btn vf-second" id="vf-copy">{L["copy"]}</button></p></div>')
    main = (f'<main id="content" class="wrap"><nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="{L["home"]}"><span>{L["home_t"]}</span></a></li><li aria-current="page"><span>{L["name"]}</span></li></ol></nav><article class="reader">' +
            tool_head(L['name'], 'gi-briefcase', '#7a3e00', L['h1'], L['sum'], zip(('#vacature', '#daarna', '#vragen'), L['nav'])) +
            f'<section id="vacature" aria-label="{L["nav"][0]}"><noscript><p class="notice">{L["js"]}</p></noscript>{form}</section>'
            f'<section id="daarna"><h2>{L["a_h"]}</h2><ol>' + ''.join(f'<li>{x}</li>' for x in L['a']) + '</ol></section>'
            f'<section id="vragen"><h2>{L["f_h"]}</h2>' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in L['f']) + f'<p><a href="{L["home"]}privacy.html#vacancies">Privacy</a></p></section></article></main>')
    ld = {'@context': 'https://schema.org', '@type': 'WebPage', 'name': L['title'], 'url': f'{SITE}/{path}', 'description': L['desc'], 'inLanguage': lang}
    return page(lang=lang, path=path, twin='nl/vacature-plaatsen.html' if lang == 'ar' else 'vacature-plaatsen.html', title=L['title'], desc=L['desc'], main=main, head_extra=HEAD, jsonld=ld, en='en/vacature-plaatsen.html')


if __name__ == '__main__':
    for lang in T:
        print(build(lang))
