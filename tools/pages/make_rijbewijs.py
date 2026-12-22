"""Build the «exchange or exam?» driving licence tool (AR, NL, EN).
Run: python3 tools/pages/make_rijbewijs.py . Logic: assets/rijbewijs-omwisselen.js, rules checked by tests/rijbewijs.test.js."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_page import page, tool_head, SITE  # noqa: E402

P = 'calculators/rijbewijs-omwisselen.html'
HEAD = ('<link rel="stylesheet" href="/assets/tools.css?v=1"><link rel="stylesheet" href="/assets/tool-app.css?v=1"><link rel="stylesheet" href="/assets/bezwaartermijn.css?v=1">'
        '<link rel="stylesheet" href="/assets/rijbewijs-omwisselen.css?v=1"><script src="/assets/rijbewijs-omwisselen.js?v=1" defer></script>')
RDW = 'https://www.rdw.nl/'
SRC = [('RDW · Rijden met een buitenlands rijbewijs', RDW + 'het-rijbewijs/buitenlands-rijbewijs/rijden-met-een-buitenlands-rijbewijs'),
       ('RDW · Buitenlands rijbewijs omwisselen', RDW + 'het-rijbewijs/buitenlands-rijbewijs/buitenlands-rijbewijs-omwisselen'),
       ('RDW · Exchanging a foreign driving licence', RDW + 'en/driving-licence/foreign-driving-licence/exchanging-a-foreign-driving-licence')]
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'articles', 'modules'))
from a_cbr import SRC as CBR_SRC  # noqa: E402
SRC += [s for s in CBR_SRC if '2027' in s[0]]

T = {
 'ar': dict(home='/', home_t='الرئيسية', tools='/tools.html', tools_t='أدوات عملية للحياة في هولندا', pre='',
  name='فاحص الرخصة', title='هل أبدّل رخصتي أم أقدّم الامتحان في هولندا؟', h1='رخصة القيادة الأجنبية: تبديل أم امتحان؟',
  desc='اختر بلد رخصتك وتاريخ سكنك في هولندا، واعرف فوراً هل تبدّل رخصتك أم تقدّم امتحان CBR، وآخر يوم تقود فيه بها، والتكلفة والخطوات.',
  sum='اختر بلد الرخصة وتاريخ تسجيلك في البلدية. يظهر فوراً هل تبدّل أم تقدّم الامتحان، وآخر يوم تقود فيه برخصتك.',
  form='افحص رخصتك', nojs='هذه الأداة تحتاج JavaScript.',
  how='القواعد باختصار', rules=['رخصة من خارج الاتحاد الأوروبي وEFTA: تقود بها <b>185 يوماً</b> بعد سكنك في هولندا، ثم تتوقف حتى لو كان طلبك قيد المعالجة.',
   'رخصة أوروبية للسيارة: <b>15 سنة</b> من تاريخ الإصدار، وللشاحنة والباص <b>5 سنوات</b>. إن كانت أقدم، فلك سنتان من يوم سكنك هنا.',
   'التبديل بلا امتحان: رخصة أوروبية، أو من دولة في قائمة RDW، أو مع قرار الـ30% من الضرائب.',
   'كانت عندك رخصة هولندية صالحة بعد 30 يونيو 1985؟ يمكنك التبديل أيضاً. اسأل بلديتك.'],
  see='مرتبط', links=[('/articles/foreign-driving-license-exchange.html', 'دليل تبديل الرخصة وقائمة الدول'), ('/articles/cbr-exam-booking.html', 'حجز امتحان CBR'), ('/articles/cbr-driving-license-netherlands.html', 'أسعار الامتحانات ولغاتها')],
  faq_h='أسئلة شائعة', src_h='المصادر الرسمية',
  faq=[('هل أبدّل الرخصة السورية أو العراقية؟', 'لا. البلدان ليسا في قائمة RDW، فتقدّم امتحان CBR. الاستثناء هو قرار الـ30% للوافدين (expatregeling).'),
   ('من أي يوم أحسب 185 يوماً؟', 'من يوم سكنك في هولندا. تستعمل الأداة تاريخ تسجيلك في البلدية.'),
   ('هل أقود أثناء معالجة طلب التبديل؟', 'فقط ما دامت مهلتك لم تنتهِ ورخصتك سارية. بعد المهلة لا، حتى لو كان الطلب قيد المعالجة.')],
  rev='مراجعة الناشر أحمد الزعبي، والأرقام مأخوذة من المصادر الرسمية المذكورة في الصفحة. فُحصت القواعد في 22 ديسمبر 2026. القرار النهائي عند RDW.'),
 'nl': dict(home='/nl/', home_t='Home', tools='/nl/tools.html', tools_t='Praktische hulpmiddelen voor Nederland', pre='/nl',
  name='Rijbewijscheck', title='Buitenlands rijbewijs: omwisselen of examen?', h1='Buitenlands rijbewijs: omwisselen of examen doen?',
  desc='Kies het land van je rijbewijs en sinds wanneer je in Nederland woont. Je ziet direct of je kunt omwisselen, tot welke dag je mag rijden en wat het kost.',
  sum='Kies het land van afgifte en je inschrijfdatum. Je ziet meteen of je kunt omwisselen of examen moet doen, en tot welke dag je met je rijbewijs mag rijden.',
  form='Check je rijbewijs', nojs='Dit hulpmiddel heeft JavaScript nodig.',
  how='De regels in het kort', rules=['Rijbewijs van buiten de EU/EVA: je mag er <b>185 dagen</b> mee rijden nadat je in Nederland bent komen wonen. Daarna niet meer, ook niet als je aanvraag nog loopt.',
   'EU/EVA-rijbewijs voor auto of motor: tot <b>15 jaar</b> na afgifte, voor vrachtwagen en bus <b>5 jaar</b>. Is het ouder, dan heb je 2 jaar vanaf de dag dat je hier woont.',
   'Omwisselen zonder examen kan met een EU/EVA-rijbewijs, een rijbewijs uit een land op de RDW-lijst of een beschikking expatregeling (30%).',
   'Had je eerder een Nederlands rijbewijs dat na 30 juni 1985 geldig was? Dan kun je ook omwisselen. Vraag het je gemeente.'],
  see='Zie ook', links=[('/nl/articles/foreign-driving-license-exchange.html', 'Rijbewijs omwisselen en de landenlijst'), ('/nl/articles/cbr-exam-booking.html', 'CBR-examen reserveren'), ('/nl/articles/cbr-driving-license-netherlands.html', 'Tarieven en examentalen')],
  faq_h='Veelgestelde vragen', src_h='Officiële bronnen',
  faq=[('Kan ik mijn Syrische of Iraakse rijbewijs omwisselen?', 'Nee. Die landen staan niet op de RDW-lijst, dus je doet examen bij het CBR. De uitzondering is een beschikking expatregeling (30%).'),
   ('Vanaf welke dag tellen de 185 dagen?', 'Vanaf de dag dat je in Nederland woont. Deze check gebruikt je inschrijfdatum bij de gemeente.'),
   ('Mag ik rijden terwijl mijn aanvraag loopt?', 'Alleen zolang je termijn nog loopt en je rijbewijs geldig is. Daarna niet, ook niet als de aanvraag in behandeling is.')],
  rev='Gecontroleerd door uitgever Ahmad Alzoubi. De cijfers komen uit de officiële bronnen op deze pagina. Regels gecontroleerd op 22 december 2026. RDW beslist over je aanvraag.'),
 'en': dict(home='/en/', home_t='Home', tools='/en/tools.html', tools_t='Tools for life in the Netherlands', pre='/en',
  name='Licence check', title='Foreign driving licence: exchange or exam?', h1='Foreign driving licence in the Netherlands: exchange or exam?',
  desc='Choose the country of your licence and when you moved to the Netherlands. See at once whether you can exchange it, your last driving day and the cost.',
  sum='Choose the issuing country and your registration date. You see at once whether you can exchange or must take the exam, and the last day you may drive on your licence.',
  form='Check your licence', nojs='This tool needs JavaScript.',
  how='The rules in short', rules=['Licence from outside the EU/EFTA: you may drive on it for <b>185 days</b> after you move to the Netherlands. After that you must stop, even if your application is still being processed.',
   'EU/EFTA licence for a car or motorcycle: until <b>15 years</b> after issue, for a lorry or bus <b>5 years</b>. If it is older, you have 2 years from the day you moved here.',
   'You can exchange without an exam if you have an EU/EFTA licence, a licence from a country on the RDW list, or an expat scheme (30% ruling) decision.',
   'Did you have a Dutch licence that was valid after 30 June 1985? Then you can exchange too. Ask your municipality.'],
  see='See also', links=[('/en/articles/foreign-driving-license-exchange.html', 'Exchange guide and country list'), ('/en/articles/cbr-exam-booking.html', 'Booking your CBR exam'), ('/en/articles/cbr-driving-license-netherlands.html', 'Fees and exam languages')],
  faq_h='Frequently asked questions', src_h='Official sources',
  faq=[('Can I exchange a Syrian or Iraqi licence?', 'No. These countries are not on the RDW list, so you take the CBR exams. The exception is an expat scheme (30% ruling) decision.'),
   ('When do the 185 days start?', 'On the day you start living in the Netherlands. This check uses your registration date at the municipality.'),
   ('May I drive while my application is being processed?', 'Only while your period is still running and your licence is valid. After that you may not, even if the application is pending.')],
  rev='Reviewed by the publisher Ahmad Alzoubi. The figures come from the official sources on this page. Rules checked on 22 December 2026. RDW decides on your application.'),
}


def build(lang):
    L = T[lang]; path = (L['pre'] + '/' + P).lstrip('/'); url = f'{SITE}/{path}'
    main = (f'<main id="content" class="wrap"><nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="{L["home"]}"><span>{L["home_t"]}</span></a></li><li><a href="{L["tools"]}"><span>{L["tools_t"]}</span></a></li>'
            f'<li aria-current="page"><span>{L["h1"]}</span></li></ol></nav><article class="reader">' + tool_head(L['name'], 'gi-car', '#a34a00', L['h1'], L['sum'], [('#check', L['form']), ('#rules', L['how']), ('#faq', L['faq_h']), ('#sources', L['src_h'])] + L['links'][1:2]) +
            f'<section id="check" class="tool-section"><h2><span>{L["form"]}</span></h2><noscript><p class="notice">{L["nojs"]}</p></noscript><div class="ns-app"></div></section>'
            f'<section id="rules"><h2>{L["how"]}</h2><ul>{"".join(f"<li>{x}</li>" for x in L["rules"])}</ul><p><b>{L["see"]}:</b> {" · ".join(f"""<a href="{h}">{x}</a>""" for h, x in L["links"])}</p></section>'
            f'<section id="faq"><h2>{L["faq_h"]}</h2>{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in L["faq"])}</section>'
            f'<section id="sources"><h2>{L["src_h"]}</h2><ul>{"".join(f"""<li><a href="{u}" rel="noopener" target="_blank">{x}</a></li>""" for x, u in SRC)}</ul></section>'
            f'<p class="muted"><span>{L["rev"]}</span></p></article></main>')
    ld = [{'@context': 'https://schema.org', '@type': 'WebApplication', 'name': L['h1'], 'url': url, 'description': L['desc'], 'applicationCategory': 'UtilitiesApplication',
           'operatingSystem': 'Any', 'inLanguage': lang, 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'EUR'}},
          {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in L['faq']]},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': n + 1, 'name': a, 'item': b} for n, (a, b) in
           enumerate([(L['home_t'], SITE + L['home']), (L['tools_t'], SITE + L['tools']), (L['h1'], url)])]}]
    return page(lang=lang, path=path, twin='nl/' + P if lang == 'ar' else P, title=L['title'], desc=L['desc'], main=main, head_extra=HEAD, jsonld=ld, en='en/' + P)


if __name__ == '__main__':
    for lang in T:
        print(build(lang))
