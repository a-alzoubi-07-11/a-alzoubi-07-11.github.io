"""Build /koppelen.html (+nl, +en): show our guides on another site (widget, JSON) and send us vacancies (feed).
Run: python3 tools/pages/make_koppelen.py"""
import html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_page import page, tool_head  # noqa: E402

SITE = 'https://gidsnederland.nl'
API = SITE + '/api/v1/'
HEAD = ('<link rel="stylesheet" href="/assets/tools.css?v=1"><link rel="stylesheet" href="/assets/tool-app.css?v=2"><link rel="stylesheet" href="/assets/koppelen.css?v=1">'
        '<script src="/api/widget.js" defer></script><script src="/assets/koppelen.js?v=1" defer></script>')
TOPICS = [('', 'كل المواضيع', 'Alle onderwerpen', 'All topics'), ('work', 'العمل والراتب', 'Werk en salaris', 'Work and salary'), ('education', 'الدراسة والتعليم', 'Studie en onderwijs', 'Study and education'),
          ('housing', 'السكن والحياة اليومية', 'Wonen en dagelijks leven', 'Housing and daily life'), ('residence', 'الإقامة ولمّ الشمل', 'Verblijf en gezinshereniging', 'Residence and family reunification'),
          ('benefits', 'الإعانات والمرتجعات الضريبية', 'Toeslagen en uitkeringen', 'Allowances and benefits'), ('money', 'المال والضرائب', 'Geld en belastingen', 'Money and taxes')]
FEED = '''[
  {
    "title": "Medewerker schoonmaak",
    "employer": "Voorbeeld BV",
    "place": "Utrecht",
    "date": "2027-01-05",
    "url": "https://www.voorbeeld.nl/vacatures/123"
  }
]'''
FETCH = f'''const r = await fetch("{API}ar/guides.json");
const { '{ items }' } = await r.json();
// id, title, summary, url, topic, topic_label, languages, updated'''

T = {
 'ar': dict(home='/', home_t='الرئيسية', name='اربط موقعك معنا', title='اربط موقعك مع دليل هولندا: محتوى مجاني ووظايف',
  desc='للجهات والمواقع: اعرض شروحات دليل هولندا وأدواته بموقعك مجاناً بكود جاهز أو ملفات JSON، وابعتلنا وظايفك بملف JSON أو XML أو RSS لنعرضها للقادمين الجدد.',
  h1='اعرض محتوانا بموقعك، أو ابعتلنا وظايفك', sum='اختار شو بدك تعرض، وانسخ الكود، وحطّه بصفحتك. مجاني، وبدون حساب وبدون مفتاح.',
  w='كود جاهز لموقعك', lang='اللغة', show='شو بدك تعرض؟', guides='شروحات', tools='أدوات', topic='الموضوع', limit='العدد', prev='هيك بيطلع عندك', code='الكود', copy='انسخ الكود',
  wnote='القائمة بتتحدّث لحالها. ما فيها كوكيز ولا تتبّع لزوارك.', nojs='مولّد الكود يحتاج JavaScript. عناوين البيانات مكتوبة تحت.',
  d='عناوين البيانات (API)', dsum='ملفات JSON عامة، فيك تقراها من المتصفح أو من السيرفر. الحقول الموجودة ما منغيّر اسمها ولا منشيلها ضمن النسخة v1.',
  urls=[('ar/guides.json', 'الشروحات بالعربي. للهولندي والإنجليزي بدّل ar بـ nl أو en.'), ('ar/tools.json', 'الأدوات'), ('facts.json', 'مبالغ وقواعد رسمية مع رابط المصدر وتاريخ فحصها'), ('openapi.json', 'وصف OpenAPI للمبرمجين')], ex='مثال',
  j='ابعتلنا وظايفك', jsum='عندك وظايف مناسبة للقادمين الجدد؟ ابعتلنا رابط ملف وظايفك، ومنعرضها مجاناً ضمن أداة <a href="/calculators/werk-route.html">طريقك للشغل</a>، والتقديم بيضل عندك بموقعك. بس وظيفة وحدة؟ <a href="/vacature-plaatsen.html">عبّي نموذج الإعلان</a>.',
  jl=['<b>الملف:</b> JSON أو XML أو RSS على رابط https. إذا أسماء الحقول عندك غير هيك، منطابقها نحنا.', '<b>منعرض بس:</b> اسم الوظيفة وصاحب العمل والمكان ورابط صفحتك.', '<b>التحديث:</b> منقرا الملف كل 6 ساعات. الوظيفة اللي بتشيلها من ملفك بتختفي من عنا بالقراءة الجاية.', '<b>الموافقة:</b> ما منعرض شي قبل موافقتك المكتوبة، وفيك توقفها أي وقت.'],
  jbtn='ابعت رابط وظايفك', subj='Vacaturefeed voor gidsnederland.nl', body='Beste Ahmad,\n\nWij willen onze vacatures laten zien op gidsnederland.nl.\n\nOrganisatie: \nLink naar de feed (JSON, XML of RSS): \nContactpersoon: \n\nWij geven toestemming om titel, werkgever, plaats en de link naar onze pagina te tonen.\n',
  r='شروط الاستعمال', rl=['خلّي رابط المصدر لـ gidsnederland.nl ظاهر. الكود الجاهز بيحطه لحاله.', 'اعرض العنوان والملخص، ولا تنسخ الصفحة كاملة.', 'لا تكتب إنه نحنا جهة حكومية أو إنه منوصي بخدمتك.', 'المعلومات للشرح. القرار الرسمي دايماً عند الجهة الرسمية المذكورة بالصفحة.'],
  ask='سؤال أو طلب خاص؟ <a href="/contact.html">تواصل معنا</a>.'),
 'nl': dict(home='/nl/', home_t='Home', name='Koppelen', title='Koppelen met Gids Nederland: widget, API en vacatures',
  desc='Voor gemeenten, organisaties en websites: toon onze uitleg in het Arabisch, Nederlands en Engels gratis op je site met een widget of JSON, en stuur ons je vacaturefeed.',
  h1='Toon onze uitleg op je site of stuur ons je vacatures', sum='Kies wat je wilt tonen, kopieer de code en plak die in je pagina. Gratis, zonder account en zonder sleutel.',
  w='Code voor je website', lang='Taal', show='Wat wil je tonen?', guides='Uitleg', tools='Hulpmiddelen', topic='Onderwerp', limit='Aantal', prev='Zo ziet het eruit', code='De code', copy='Kopieer code',
  wnote='De lijst werkt zichzelf bij. De widget plaatst geen cookies en volgt je bezoekers niet.', nojs='De codemaker heeft JavaScript nodig. De adressen van de gegevens staan hieronder.',
  d='Gegevens ophalen (API)', dsum='Openbare JSON-bestanden, te lezen vanuit de browser en vanaf je server. Binnen v1 hernoemen of verwijderen we geen velden.',
  urls=[('ar/guides.json', 'Uitleg in het Arabisch. Vervang ar door nl of en voor Nederlands of Engels.'), ('ar/tools.json', 'Hulpmiddelen'), ('facts.json', 'Officiële bedragen en regels, met bron en controledatum'), ('openapi.json', 'OpenAPI-beschrijving voor ontwikkelaars')], ex='Voorbeeld',
  j='Stuur ons je vacatures', jsum='Heb je vacatures die passen bij nieuwkomers? Stuur ons de link naar je feed. We tonen ze gratis in onze <a href="/nl/calculators/werk-route.html">Route naar werk</a>. Solliciteren gebeurt op je eigen site. Maar één vacature? <a href="/nl/vacature-plaatsen.html">Vul het formulier in</a>.',
  jl=['<b>Bestand:</b> JSON, XML of RSS op een https-adres. Heten je velden anders, dan passen wij dat aan.', '<b>We tonen alleen:</b> functietitel, werkgever, plaats en de link naar je pagina.', '<b>Bijwerken:</b> we lezen de feed elke 6 uur. Haal je een vacature weg, dan verdwijnt die bij ons bij de volgende keer lezen.', '<b>Toestemming:</b> we tonen niets zonder je schriftelijke akkoord en je kunt altijd stoppen.'],
  jbtn='Mail de link naar je feed', subj='Vacaturefeed voor gidsnederland.nl', body='Beste Ahmad,\n\nWij willen onze vacatures laten zien op gidsnederland.nl.\n\nOrganisatie: \nLink naar de feed (JSON, XML of RSS): \nContactpersoon: \n\nWij geven toestemming om titel, werkgever, plaats en de link naar onze pagina te tonen.\n',
  r='Voorwaarden', rl=['Laat de bronlink naar gidsnederland.nl zichtbaar staan. De widget doet dat vanzelf.', 'Toon titel en samenvatting en neem geen hele pagina’s over.', 'Schrijf niet dat wij een overheidsinstantie zijn of je dienst aanbevelen.', 'Onze uitleg is informatief. De officiële instantie die op de pagina staat, beslist.'],
  ask='Een vraag of een andere wens? <a href="/nl/contact.html">Neem contact op</a>.'),
 'en': dict(home='/en/', home_t='Home', name='Connect', title='Connect with Gids Nederland: widget, API and vacancies',
  desc='For organisations and websites: show our guides in Arabic, Dutch and English on your site for free with a widget or JSON files, and send us your vacancy feed.',
  h1='Show our guides on your site, or send us your vacancies', sum='Choose what to show, copy the code and paste it into your page. Free, with no account and no key.',
  w='Code for your website', lang='Language', show='What do you want to show?', guides='Guides', tools='Tools', topic='Topic', limit='Number', prev='This is how it looks', code='The code', copy='Copy code',
  wnote='The list updates itself. The widget sets no cookies and does not track your visitors.', nojs='The code builder needs JavaScript. The data addresses are listed below.',
  d='Data addresses (API)', dsum='Public JSON files you can read from a browser or a server. Within v1 we do not rename or remove fields.',
  urls=[('ar/guides.json', 'Guides in Arabic. Replace ar with nl or en for Dutch or English.'), ('ar/tools.json', 'Tools'), ('facts.json', 'Official amounts and rules, with the source and the date checked'), ('openapi.json', 'OpenAPI description for developers')], ex='Example',
  j='Send us your vacancies', jsum='Do you have vacancies that suit newcomers? Send us the link to your feed. We show them for free in our <a href="/en/calculators/werk-route.html">Route to work</a>. People apply on your own site. Just one vacancy? <a href="/en/vacature-plaatsen.html">Fill in the form</a>.',
  jl=['<b>File:</b> JSON, XML or RSS on an https address. If your fields have other names, we match them.', '<b>We only show:</b> job title, employer, place and the link to your page.', '<b>Updates:</b> we read the feed every 6 hours. If you remove a vacancy, it disappears from our site at the next reading.', '<b>Permission:</b> we show nothing without your written approval, and you can stop at any time.'],
  jbtn='Email your feed link', subj='Vacancy feed for gidsnederland.nl', body='Dear Ahmad,\n\nWe would like to show our vacancies on gidsnederland.nl.\n\nOrganisation: \nLink to the feed (JSON, XML or RSS): \nContact person: \n\nWe give permission to show the title, employer, place and the link to our page.\n',
  r='Terms', rl=['Keep the source link to gidsnederland.nl visible. The widget adds it for you.', 'Show the title and summary; do not copy full pages.', 'Do not say that we are a government body or that we recommend your service.', 'Our guides are for information. The official body named on the page decides.'],
  ask='A question or another request? <a href="/en/contact.html">Contact us</a>.'),
}


def build(lang):
    from urllib.parse import quote
    L, i = T[lang], ('ar', 'nl', 'en').index(lang) + 1
    path = ('' if lang == 'ar' else lang + '/') + 'koppelen.html'
    opt = lambda rows, sel: ''.join(f'<option value="{v}"{" selected" if v == sel else ""}>{x}</option>' for v, x in rows)
    form = (f'<form class="kp-form" id="kp-form"><label>{L["lang"]}<select name="lang">{opt([("ar", "العربية"), ("nl", "Nederlands"), ("en", "English")], "ar")}</select></label>'
            f'<label>{L["show"]}<select name="show">{opt([("guides", L["guides"]), ("tools", L["tools"])], "guides")}</select></label>'
            f'<label>{L["topic"]}<select name="topic">{opt([(t[0], t[i]) for t in TOPICS], "work")}</select></label>'
            f'<label>{L["limit"]}<select name="limit">{opt([(n, n) for n in ("3", "5", "10")], "3")}</select></label></form>')
    mail = f'mailto:info@gidsnederland.nl?subject={quote(L["subj"])}&amp;body={quote(L["body"])}'
    urls = ''.join(f'<li><a href="{API}{u}">{API}{u}</a><span>{x}</span></li>' for u, x in L['urls'])
    li = lambda rows: ''.join(f'<li>{x}</li>' for x in rows)
    pre = lambda s: f'<pre class="kp-code" tabindex="0">{html.escape(s, quote=False)}</pre>'
    main = (f'<main id="content" class="wrap"><nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="{L["home"]}"><span>{L["home_t"]}</span></a></li><li aria-current="page"><span>{L["name"]}</span></li></ol></nav>'
            f'<article class="reader">' + tool_head(L['name'], 'gi-refresh', '#1f4e79', L['h1'], L['sum'], [('#widget', L['w']), ('#vacatures', L['j']), ('#api', L['d']), ('#terms', L['r'])]) +
            f'<section id="widget"><h2>{L["w"]}</h2><noscript><p class="notice">{L["nojs"]}</p></noscript><div class="kp">{form}<div><h3>{L["prev"]}</h3><div id="kp-prev"></div></div>'
            f'<div class="kp-out"><h3>{L["code"]}</h3><pre class="kp-code" id="kp-code" tabindex="0"></pre><button type="button" class="kp-btn" id="kp-copy">{L["copy"]}</button></div></div><p>{L["wnote"]}</p></section>'
            f'<section id="vacatures"><h2>{L["j"]}</h2><p>{L["jsum"]}</p><p><a class="kp-btn" href="{mail}">{L["jbtn"]}</a></p><ul>{li(L["jl"])}</ul>{pre(FEED)}</section>'
            f'<section id="api"><h2>{L["d"]}</h2><p>{L["dsum"]}</p><ul class="kp-urls">{urls}</ul><h3>{L["ex"]}</h3>{pre(FETCH)}</section>'
            f'<section id="terms"><h2>{L["r"]}</h2><ul>{li(L["rl"])}</ul><p>{L["ask"]}</p></section></article></main>')
    ld = {'@context': 'https://schema.org', '@type': 'WebAPI', 'name': 'Gids Nederland API', 'url': f'{SITE}/{path}', 'description': L['desc'], 'documentation': f'{SITE}/{path}',
          'provider': {'@type': 'Organization', 'name': 'Gids Nederland', 'url': SITE + '/'}, 'inLanguage': lang}
    return page(lang=lang, path=path, twin='nl/koppelen.html' if lang == 'ar' else 'koppelen.html', title=L['title'], desc=L['desc'], main=main, head_extra=HEAD, jsonld=ld, en='en/koppelen.html')


if __name__ == '__main__':
    for lang in T:
        print(build(lang))
