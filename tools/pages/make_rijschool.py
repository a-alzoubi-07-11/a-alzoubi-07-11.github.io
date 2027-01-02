"""Build /calculators/rijschool-vinden.html (+nl, +en): find an Arabic theory course or a driving instructor, and instructor sign-up.
Data: assets/rijscholen.json. Run: python3 tools/pages/make_rijschool.py"""
import html, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_page import page, tool_head  # noqa: E402

SITE = 'https://gidsnederland.nl'
HEAD = ('<link rel="stylesheet" href="/assets/tools.css?v=1"><link rel="stylesheet" href="/assets/tool-app.css?v=2"><link rel="stylesheet" href="/assets/koppelen.css?v=1">'
        '<link rel="stylesheet" href="/assets/vacature.css?v=1"><link rel="stylesheet" href="/assets/rijschool.css?v=1"><script src="/assets/rijschool.js?v=1" defer></script>')
EXAM = 'https://cbr.nl/nl/veelgestelde-vragen/welke-soorten-theorie-examens-zijn-er'
WRM = 'https://cbr.nl/nl/veelgestelde-vragen/hoe-kies-ik-een-goede-rijschool'
CHECK = 'https://ibki.nl/support/veelgestelde-vragen/wrm/rij-instructeur-worden/Hoe-kan-ik-iemands-WRM-bevoegdheid-controleren'
A = '<a href="{}" target="_blank" rel="noopener">{}</a>'
T = {
 'ar': dict(home='/', home_t='الرئيسية', name='دوّر على مدرّب قيادة', title='مدرّب قيادة أو دورة نظري بالعربي في هولندا',
  desc='دورات امتحان النظري بالعربي (مع كود خصم إذا موجود)، ومدرّبين قيادة عملي حسب المدينة. والمدرّب بيقدر يسجّل حاله مجاناً.',
  h1='نظري أو عملي؟', sum='دورات النظري بالعربي، ومدرّبين العملي حسب مدينتك.', nav=('النظري', 'العملي', 'للمدرّبين'),
  th='دورات النظري بالعربي', ex='امتحان CBR للسيارة بالهولندي أو الإنجليزي، وبأي لغة تانية مع مترجم. المصدر: ' + A.format(EXAM, 'CBR') + ' (تحقّقنا 2 يناير 2027).',
  thn='الترتيب أبجدي. «خصم» يعني إعلان: قد ياخد الموقع عمولة. الدورات من غير خصم ما إلنا اتفاق معها وما جرّبناها.',
  pr='مدرّبين العملي المسجّلين عنّا', city='مدينتك', car='نوع السيارة', cars=('الكل', 'عادي (كلتش)', 'أوتوماتيك'), none='لسا ما في مدرّب مسجّل بهالبحث. إنت مدرّب؟ سجّل تحت.',
  warn='قبل أول درس اطلب من المدرّب بطاقة <bdi>WRM</bdi>: بس اللي معه بطاقة سارية مسموح يعلّم (' + A.format(WRM, 'CBR') + '). وفيك ' + A.format(CHECK, 'تتأكّد منها عند IBKI') + '. ونسب النجاح لكل مدرسة بـ' + A.format('https://www.cbr.nl/nl/rijschoolzoeker', 'باحث المدارس تبع CBR') + '.',
  fh='مدرّب قيادة؟ سجّل حالك مجاناً', fp='منتأكّد من بطاقة <bdi>WRM</bdi> وبعدين منضيفك. العنوان ورقم البطاقة والإيميل ما بينشروا.',
  f=dict(name='اسمك الكامل', school='اسم المدرسة (اختياري)', cities='المدن اللي بتدرّب فيها', cities_s='افصل بينها بفاصلة', address='عنوان الشغل', wrm='رقم بطاقة WRM', car='السيارة', languages='اللغات اللي بتدرّس فيها', phone='رقم الشغل', email='إيميلك', website='موقعك (اختياري)'),
  both='التنين', ok='موافق ينشر الموقع اسمي ومدرستي ومدني ونوع السيارة ولغاتي ورقم الشغل وموقعي. فيني اسحب موافقتي أي وقت.', send='سجّلني',
  j=dict(off='خصم {d} بالكود {c}', nooff='بدون كود خصم', visit='زيارة الموقع', car=dict(manual='عادي', automatic='أوتوماتيك', both='عادي وأوتوماتيك'), sent='وصل طلبك. منتحقق ومنرد على إيميلك.', fail='ما انبعت الطلب. جرّب بعد دقيقة، أو ابعت على info@gidsnederland.nl')),
 'nl': dict(home='/nl/', home_t='Home', name='Rijschool vinden', title='Theoriecursus in het Arabisch of rij-instructeur',
  desc='Theoriecursussen in het Arabisch (met kortingscode als die er is) en rij-instructeurs per plaats. Instructeurs melden zich gratis aan.',
  h1='Theorie of praktijk?', sum='Theoriecursussen met uitleg in het Arabisch en rij-instructeurs in jouw plaats.', nav=('Theorie', 'Praktijk', 'Voor instructeurs'),
  th='Theoriecursussen in het Arabisch', ex='Het theorie-examen auto is in het Nederlands of Engels, en in andere talen met een tolk. Bron: ' + A.format(EXAM, 'CBR') + ' (gecontroleerd 2 januari 2027).',
  thn='Op alfabet. “Korting” is een advertentie: de site kan commissie krijgen. Met aanbieders zonder korting hebben we geen afspraak en we hebben ze niet getest.',
  pr='Bij ons aangemelde rij-instructeurs', city='Jouw plaats', car='Auto', cars=('Alle', 'Schakel', 'Automaat'), none='Nog geen instructeur voor deze zoekopdracht. Ben jij instructeur? Meld je hieronder aan.',
  warn='Vraag vóór de eerste les naar de WRM-bevoegdheidspas: alleen met een geldige pas mag iemand rijles geven (' + A.format(WRM, 'CBR') + '). Je kunt hem ' + A.format(CHECK, 'controleren bij IBKI') + '. Slagingspercentages staan in de ' + A.format('https://www.cbr.nl/nl/rijschoolzoeker', 'Rijschoolzoeker van het CBR') + '.',
  fh='Rij-instructeur? Meld je gratis aan', fp='We controleren je WRM-pas en voegen je daarna toe. Adres, pasnummer en e-mail publiceren we niet.',
  f=dict(name='Je volledige naam', school='Naam rijschool (niet verplicht)', cities='Plaatsen waar je lesgeeft', cities_s='Scheid ze met een komma', address='Zakelijk adres', wrm='Nummer WRM-pas', car='Auto', languages='Talen waarin je lesgeeft', phone='Zakelijk telefoonnummer', email='E-mail', website='Website (niet verplicht)'),
  both='Beide', ok='De site mag mijn naam, rijschool, plaatsen, type auto, talen, zakelijke telefoon en website publiceren. Ik kan dit altijd intrekken.', send='Aanmelden',
  j=dict(off='{d} korting met code {c}', nooff='Geen kortingscode', visit='Naar de site', car=dict(manual='Schakel', automatic='Automaat', both='Schakel en automaat'), sent='Aanmelding ontvangen. We controleren en mailen je.', fail='Niet verzonden. Probeer over een minuut opnieuw of mail info@gidsnederland.nl')),
 'en': dict(home='/en/', home_t='Home', name='Find a driving school', title='Theory course in Arabic or a driving instructor',
  desc='Theory courses explained in Arabic (with a discount code where there is one) and driving instructors by town. Instructors sign up free.',
  h1='Theory or practical?', sum='Theory courses explained in Arabic, and driving instructors in your town.', nav=('Theory', 'Practical', 'For instructors'),
  th='Theory courses in Arabic', ex='The car theory test is in Dutch or English, and in other languages with an interpreter. Source: ' + A.format(EXAM, 'CBR') + ' (Dutch, checked 2 January 2027).',
  thn='In alphabetical order. “Off” marks an advertisement: the site may earn a commission. We have no agreement with providers without a discount and have not tested them.',
  pr='Instructors registered with us', city='Your town', car='Car', cars=('All', 'Manual', 'Automatic'), none='No instructor registered for this search yet. Are you an instructor? Sign up below.',
  warn='Before the first lesson ask for the WRM instructor pass: only someone with a valid pass may give driving lessons (' + A.format(WRM, 'CBR') + '). You can ' + A.format(CHECK, 'check it with IBKI') + '. Pass rates are in the ' + A.format('https://www.cbr.nl/nl/rijschoolzoeker', 'CBR school finder') + '.',
  fh='Driving instructor? Sign up free', fp='We check your WRM pass and then add you. Your address, pass number and email are not published.',
  f=dict(name='Your full name', school='School name (optional)', cities='Towns where you teach', cities_s='Separate them with commas', address='Business address', wrm='WRM pass number', car='Car', languages='Languages you teach in', phone='Business phone', email='Email', website='Website (optional)'),
  both='Both', ok='The site may publish my name, school, towns, car type, languages, business phone and website. I can withdraw this at any time.', send='Sign me up',
  j=dict(off='{d} off with code {c}', nooff='No discount code', visit='Visit site', car=dict(manual='Manual', automatic='Automatic', both='Manual and automatic'), sent='We have your sign-up. We will check it and email you.', fail='Not sent. Try again in a minute or email info@gidsnederland.nl')),
}


def build(lang):
    L = T[lang]
    path = ('' if lang == 'ar' else lang + '/') + 'calculators/rijschool-vinden.html'
    f = L['f']
    inp = lambda n, attrs, s='': f'<label><span>{f[n]}</span>{"<small>" + s + "</small>" if s else ""}<input name="{n}" {attrs}></label>'
    opts = lambda rows: ''.join(f'<option value="{v}">{x}</option>' for v, x in rows)
    form = ('<form id="rs-form" class="vf"><fieldset><div class="vf-2">'
            + inp('name', 'required maxlength=80 dir=auto autocomplete=name') + inp('school', 'maxlength=80 dir=auto')
            + inp('cities', 'required maxlength=200 dir=auto', f['cities_s']) + inp('address', 'required maxlength=120 dir=auto')
            + inp('wrm', 'required maxlength=20 dir=ltr')
            + f'<label><span>{f["car"]}</span><select name="car">' + opts(zip(('manual', 'automatic', 'both'), (L['cars'][1], L['cars'][2], L['both']))) + '</select></label>'
            + inp('languages', 'required maxlength=80 dir=auto') + inp('phone', 'required type=tel maxlength=20 dir=ltr') + inp('email', 'required type=email maxlength=120 dir=ltr') + inp('website', 'type=url maxlength=120 dir=ltr placeholder=https://')
            + '</div><input class="rs-trap" name="url2" tabindex="-1" autocomplete="off" aria-hidden="true">'
            + f'<label class="vf-ok"><input type="checkbox" required><span>{L["ok"]}</span></label></fieldset><button class="kp-btn">{L["send"]}</button><p id="rs-st" role="status"></p></form>')
    t = html.escape(json.dumps(L['j'], ensure_ascii=False))
    main = (f'<main id="content" class="wrap"><nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="{L["home"]}"><span>{L["home_t"]}</span></a></li><li aria-current="page"><span>{L["name"]}</span></li></ol></nav><article class="reader">'
            + tool_head(L['name'], 'gi-car', '#1f4e79', L['h1'], L['sum'], zip(('#nazari', '#amali', '#aanmelden'), L['nav']))
            + f'<div id="rs" data-t="{t}"><section id="nazari"><h2>{L["th"]}</h2><ul class="rs-list" id="rs-theory"></ul><p>{L["ex"]}</p><p class="rs-muted">{L["thn"]}</p></section>'
            + f'<section id="amali"><h2>{L["pr"]}</h2><div class="rs-find vf"><label><span>{L["city"]}</span><input id="rs-city" dir="auto" autocomplete="address-level2"></label>'
            + f'<label><span>{L["car"]}</span><select id="rs-car">' + opts(zip(('', 'manual', 'automatic'), L['cars'])) + '</select></label></div>'
            + f'<ul class="rs-list" id="rs-list"></ul><p id="rs-none" hidden>{L["none"]}</p><p class="notice">{L["warn"]}</p></section>'
            + f'<section id="aanmelden"><h2>{L["fh"]}</h2><p>{L["fp"]}</p>{form}<p><a href="{L["home"]}privacy.html">Privacy</a></p></section></div></article></main>')
    ld = {'@context': 'https://schema.org', '@type': 'WebPage', 'name': L['title'], 'url': f'{SITE}/{path}', 'description': L['desc'], 'inLanguage': lang}
    ar = 'calculators/rijschool-vinden.html'
    return page(lang=lang, path=path, twin='nl/' + ar if lang == 'ar' else ar, title=L['title'], desc=L['desc'], main=main, head_extra=HEAD, jsonld=ld, en='en/' + ar)


if __name__ == '__main__':
    for lang in T:
        print(build(lang))
