"""Build «which allowances do I get?»: zorgtoeslag, huurtoeslag, kindgebonden budget and kinderbijslag in one check (AR, NL, EN).
Run: python3 tools/pages/make_toeslagen_check.py . Logic: assets/toeslagen-check.js, checked by tests/toeslagen-check.test.js."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_page import page, tool_head, SITE  # noqa: E402

P = 'calculators/toeslagen-check.html'
HEAD = ('<link rel="stylesheet" href="/assets/tools.css?v=1"><link rel="stylesheet" href="/assets/tool-app.css?v=2"><link rel="stylesheet" href="/assets/toeslagen-check.css?v=2">'
        '<script src="/assets/calc-zorgtoeslag.js?v=6" defer></script><script src="/assets/calc-kindgebondenbudget.js?v=5" defer></script><script src="/assets/toeslagen-check.js?v=3" defer></script>')
BD = 'https://www.belastingdienst.nl/wps/wcm/connect/nl/'
SRC = [('Dienst Toeslagen · Hoeveel zorgtoeslag krijg ik?', BD + 'zorgtoeslag/content/hoeveel-zorgtoeslag'),
       ('Dienst Toeslagen · Hoeveel huurtoeslag krijg ik?', BD + 'huurtoeslag/content/hoeveel-huurtoeslag'),
       ('Dienst Toeslagen · Berekening huurtoeslag 2026 (pdf)', 'https://download.belastingdienst.nl/toeslagen/docs/berekening_huurtoeslag_tg0831z62fd.pdf'),
       ('Staatscourant 2026, 39507 · Regeling huurtoeslaggrenzen 2027', 'https://zoek.officielebekendmakingen.nl/stcrt-2026-39507.html'),
       ('Wet op de huurtoeslag, artikel 16 tot en met 21 (2027)', 'https://wetten.overheid.nl/BWBR0008659/2027-01-01'),
       ('Ministerie van BZK · Werking en berekening huurtoeslag (2027)', 'https://www.volkshuisvestingnederland.nl/onderwerpen/huren-en-wonen/huurtoeslag/werking-en-berekening-huurtoeslag'),
       ('Staatscourant 2026, 43045 · Kindgebonden budget en minimumloon per 1 januari 2027', 'https://zoek.officielebekendmakingen.nl/stcrt-2026-43045.html'),
       ('Wet op het kindgebonden budget (2027)', 'https://wetten.overheid.nl/BWBR0022751/2027-01-01'),
       ('SVB · Bedragen kinderbijslag', 'https://www.svb.nl/nl/kinderbijslag/bedragen-betaaldagen/bedragen-kinderbijslag')]

T = {
 'ar': dict(home='/', home_t='الرئيسية', tools='/tools.html', tools_t='أدوات عملية للحياة في هولندا', pre='',
  name='كل المرتجعات الضريبية', title='شو بيطلعلك من مرتجعات ضريبية في هولندا 2027؟', h1='شو بيطلعلك من مرتجعات ضريبية في هولندا؟',
  desc='جاوب على كم سؤال واعرف فوراً كل المرتجعات الضريبية اللي بتطلعلك بسنة 2027: المرتجعات الضريبية للتأمين الصحي والمرتجعات الضريبية للإيجار والمرتجعات الضريبية للأطفال، وكم المبلغ بالشهر ومن وين تقدّم.',
  sum='غيّر الأجوبة حسب وضعك، والمبلغ بيتغيّر فوراً. ما في تسجيل، وأرقامك بتضل على جهازك.',
  form='احسب مرتجعاتك الضريبية', nojs='هذه الأداة تحتاج JavaScript.',
  how='لازم تعرف قبل ما تقدّم', rules=['<b>قدّم على دخل السنة كلها.</b> إذا كتبت دخل أقل من الحقيقي، بترجّع الفرق بعدين. تغيّر دخلك؟ <a href="/articles/toeslagen-income-update.html">بلّغهم فوراً</a>.',
   '<b>المدخرات بتنحسب بيوم واحد:</b> 1 يناير. حد المرتجعات الضريبية للإيجار <bdi>€39,480</bdi> للشخص و<bdi>€78,960</bdi> مع شريك. حد المرتجعات الضريبية للتأمين الصحي والمرتجعات الضريبية للأطفال أعلى: <bdi>€119,122</bdi> و<bdi>€158,748</bdi>.',
   '<b>شريكك بينحسب حتى لو مو متجوزين</b> بحالات كتيرة. <a href="/articles/toeslagpartner-guide.html">مين بينحسب شريك؟</a>'],
  faq_h='أسئلة شائعة', src_h='المصادر الرسمية',
  faq=[('هل النتيجة قرار رسمي؟', 'لا، هي تقدير. القرار عند Dienst Toeslagen، والمبلغ النهائي بيتحدد بعد ما ينعرف دخلك الحقيقي.'),
   ('أنا على إعانة bijstand، بيطلعلي مرتجعات ضريبية؟', 'غالباً نعم، إذا مستأجر ومدخراتك تحت الحد. اكتب المبلغ السنوي الإجمالي (bruto) للإعانة بالحاسبة، وبتلاقيه بكشف السنة jaaropgave.'),
   ('إيجاري فوق €959.71، بروح عليّ المرتجع الضريبي؟', 'لا. من 2026 ما عاد في حد أقصى للإيجار بيمنعك من الطلب، بس اللي فوق €959.71 ما بينحسب.')],
  rev='مراجعة الناشر أحمد الزعبي، والأرقام مأخوذة من المصادر الرسمية المذكورة في الصفحة. فُحصت الأرقام في 23 ديسمبر 2026.'),
 'nl': dict(home='/nl/', home_t='Home', tools='/nl/tools.html', tools_t='Praktische hulpmiddelen voor Nederland', pre='/nl',
  name='Toeslagencheck', title='Welke toeslagen krijg je in 2027? Check alles tegelijk', h1='Op welke toeslagen heb je recht?',
  desc='Beantwoord een paar vragen en zie direct welke toeslagen je in 2027 kunt krijgen: zorgtoeslag, huurtoeslag en kindgebonden budget, met het bedrag per maand.',
  sum='Pas de antwoorden aan en het bedrag verandert direct mee. Zonder account; je gegevens blijven op je eigen apparaat.',
  form='Bereken je toeslagen', nojs='Dit hulpmiddel heeft JavaScript nodig.',
  how='Goed om te weten voor je aanvraagt', rules=['<b>Ga uit van je inkomen over het hele jaar.</b> Vul je te weinig in, dan betaal je later terug. Verandert je inkomen? <a href="/nl/articles/toeslagen-income-update.html">Geef het meteen door</a>.',
   '<b>Je vermogen telt op één dag:</b> 1 januari. De grens voor huurtoeslag is € 39.480, met partner € 78.960. Voor zorgtoeslag en kindgebonden budget is dat € 119.122 en € 158.748.',
   '<b>Ook zonder huwelijk kun je een toeslagpartner hebben.</b> <a href="/nl/articles/toeslagpartner-guide.html">Wie is je toeslagpartner?</a>'],
  faq_h='Veelgestelde vragen', src_h='Officiële bronnen',
  faq=[('Is de uitkomst een officieel besluit?', 'Nee, het is een schatting. Dienst Toeslagen beslist en stelt het bedrag vast als je echte inkomen bekend is.'),
   ('Ik krijg bijstand. Heb ik recht op toeslagen?', 'Meestal wel, als je een woning huurt en je vermogen onder de grens blijft. Vul het bruto jaarbedrag van je uitkering in; dat staat op je jaaropgave.'),
   ('Mijn huur is hoger dan € 959,71. Krijg ik dan niets?', 'Jawel. Sinds 2026 sluit een hoge huur je niet meer uit, maar het deel boven € 959,71 telt niet mee.')],
  rev='Gecontroleerd door uitgever Ahmad Alzoubi. De cijfers komen uit de officiële bronnen op deze pagina en zijn gecontroleerd op 23 december 2026.'),
 'en': dict(home='/en/', home_t='Home', tools='/en/tools.html', tools_t='Tools for life in the Netherlands', pre='/en',
  name='Allowances check', title='Which Dutch allowances can you get in 2027?', h1='Which allowances can you get in the Netherlands?',
  desc='Answer a few questions and see at once which Dutch allowances you can get in 2027: healthcare, rent and child allowances, with the amount per month.',
  sum='Change the answers to match your situation and the amount changes at once. No account; your figures stay on your own device.',
  form='Calculate your allowances', nojs='This tool needs JavaScript.',
  how='Good to know before you apply', rules=['<b>Use your income for the whole year.</b> If you enter too little, you pay back later. Has your income changed? <a href="/en/articles/toeslagen-income-update.html">Report it right away</a>.',
   '<b>Your savings count on one day:</b> 1 January. The limit for rent allowance is €39,480, or €78,960 with a partner. For healthcare allowance and child-related budget it is €119,122 and €158,748.',
   '<b>You can have an allowance partner without being married.</b> <a href="/en/articles/toeslagpartner-guide.html">Who counts as your partner?</a>'],
  faq_h='Frequently asked questions', src_h='Official sources',
  faq=[('Is the result an official decision?', 'No, it is an estimate. Dienst Toeslagen decides, and sets the final amount once your actual income is known.'),
   ('I receive social assistance (bijstand). Can I get allowances?', 'Usually yes, if you rent a home and your savings are below the limit. Enter the gross yearly amount of your benefit; you find it on your annual statement (jaaropgave).'),
   ('My rent is above €959.71. Do I get nothing?', 'You can still get it. Since 2026 a high rent no longer excludes you, but the part above €959.71 does not count.')],
  rev='Reviewed by the publisher Ahmad Alzoubi. The figures come from the official sources on this page and were checked on 23 December 2026.'),
}


def build(lang):
    L = T[lang]; path = (L['pre'] + '/' + P).lstrip('/'); url = f'{SITE}/{path}'
    main = (f'<main id="content" class="wrap"><nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="{L["home"]}"><span>{L["home_t"]}</span></a></li><li><a href="{L["tools"]}"><span>{L["tools_t"]}</span></a></li>'
            f'<li aria-current="page"><span>{L["h1"]}</span></li></ol></nav><article class="reader">' + tool_head(L['name'], 'gi-euro', '#0b6b4a', L['h1'], L['sum'], [('#check', L['form']), ('#rules', L['how']), ('#faq', L['faq_h']), ('#sources', L['src_h'])]) +
            f'<section id="check" class="tool-section"><h2 class="tc-sr">{L["form"]}</h2><noscript><p class="notice">{L["nojs"]}</p></noscript><div id="tc-app"></div></section>'
            f'<section id="rules"><h2>{L["how"]}</h2><ul>{"".join(f"<li>{x}</li>" for x in L["rules"])}</ul></section>'
            f'<section id="faq"><h2>{L["faq_h"]}</h2>{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in L["faq"])}</section>'
            f'<section id="sources"><h2>{L["src_h"]}</h2><ul>{"".join(f"""<li><a href="{u}" rel="noopener" target="_blank">{x}</a></li>""" for x, u in SRC)}</ul></section>'
            f'<p class="muted"><span>{L["rev"]}</span></p></article></main>')
    ld = [{'@context': 'https://schema.org', '@type': 'WebApplication', 'name': L['h1'], 'url': url, 'description': L['desc'], 'applicationCategory': 'FinanceApplication',
           'operatingSystem': 'Any', 'inLanguage': lang, 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'EUR'}},
          {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in L['faq']]},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': n + 1, 'name': a, 'item': b} for n, (a, b) in
           enumerate([(L['home_t'], SITE + L['home']), (L['tools_t'], SITE + L['tools']), (L['h1'], url)])]}]
    return page(lang=lang, path=path, twin='nl/' + P if lang == 'ar' else P, title=L['title'], desc=L['desc'], main=main, head_extra=HEAD, jsonld=ld, en='en/' + P)


if __name__ == '__main__':
    for lang in T:
        print(build(lang))
