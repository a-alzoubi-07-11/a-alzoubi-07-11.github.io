"""Build «send your application to the IND by secure mail» (AR, NL, EN): ready Dutch message, file check, steps.
Run: python3 tools/pages/make_aanvraag_versturen.py . Logic: assets/aanvraag-versturen.js, checked by tests/aanvraag-versturen.test.js.
Sources read on 24 December 2026 (IND page last updated 4 December 2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_page import page, tool_head, SITE  # noqa: E402

P = 'calculators/aanvraag-versturen.html'
HEAD = ''.join(f'<link rel="stylesheet" href="/assets/{c}?v=1">' for c in ('tools.css', 'tool-app.css', 'toeslagen-check.css', 'aanvraag-versturen.css')) + '<script src="/assets/aanvraag-versturen.js?v=1" defer></script>'
GO = 'https://app.zivver.com/portal/conversation-starter/7d07c8b4-af87-46fe-892a-cb311083945e'
IND = 'https://ind.nl/nl/na-uw-aanvraag/uw-stukken-opsturen'
F11, F09 = 'https://ind.nl/nl/formulieren/6011.pdf', 'https://ind.nl/nl/formulieren/6009.pdf'
SRC = [('IND · Uw stukken opsturen', IND), ('IND · Veilig mailen', 'https://ind.nl/nl/veilig-mailen'), ('IND · Emailing securely', 'https://ind.nl/en/emailing-securely'), ('IND · Formulier 6011', F11), ('IND · Formulier 6009', F09)]
B = lambda x: f'<bdi lang="nl">{x}</bdi>'  # Dutch words inside Arabic text
A = lambda u, x: f'<a href="{u}" rel="noopener" target="_blank">{x}</a>'
MSG = '''Geachte heer/mevrouw,

Mijn naam is [naam].
Hierbij dien ik een aanvraag in voor een EU-verblijfsvergunning voor langdurig ingezetenen.
Via dit beveiligde berichtenkanaal stuur ik u mijn aanvraag en de bijbehorende documenten.

V-nummer: [V-nummer]
Geboortedatum: [geboortedatum]

Alvast hartelijk dank voor uw tijd en medewerking.

Met vriendelijke groet,
[naam]'''

T = {
 'ar': dict(home='/', home_t='الرئيسية', tools='/tools.html', tools_t='أدوات عملية للحياة في هولندا', pre='',
  name='إرسال الطلب لـ IND', title='إرسال طلب الإقامة إلى IND بالبريد الآمن', h1='ابعت طلب الإقامة لـ IND بالبريد الآمن',
  desc='رسالة هولندية جاهزة لإرسال طلب الإقامة الدائمة أو التجديد أو لمّ الشمل إلى IND بالبريد الآمن، مع فحص حجم الملفات والخطوات. مجاني وبالعربي.',
  sum='من ديسمبر 2026 صفحة IND بتقول إنو فيك تبعت طلب جديد كامل ديجيتال. الرسالة جاهزة تحت: انسخها، وبعدها افتح صفحة الإرسال.',
  form='الرسالة والملفات', nav=[('#steps', 'الخطوات'), ('#rules', 'قبل ما تبعت'), ('#sources', 'المصادر')],
  kind=('نوع الطلب', [('eu', 'إقامة أوروبية دائمة'), ('reg', 'إقامة عادية دائمة'), ('ver', 'تجديد الإقامة'), ('gez', 'لمّ الشمل')]),
  fn='اسمك (متل ما هو على الإقامة)', fv='رقم V-nummer', fb='تاريخ ميلادك', opt='كل الخانات اختيارية. اللي بتكتبه بيضل بجهازك وما منحفظه.',
  ff='افحص ملفاتك', ff_s='الفحص بجهازك بس، والملفات ما بتنرفع لعنا.', typ='لازم يكون PDF أو JPG', siz='أكبر من 10 ميجا، صغّره أو قسّمه', one='كل الملفات بتكفيها رسالة وحدة', mail='رسالة', done='انتسخ ✓',
  sub='عنوان الرسالة', msg='نص الرسالة', copy='انسخ', go='افتح صفحة الإرسال عند IND',
  go_t=f'الزر بيفتح نفس صفحة {B("Verstuur de aanvraag")} الموجودة على {A(IND, "موقع IND")}. ما بدها حساب.',
  steps='الخطوات', st=[f'<b>اكتب اسمك وإيميلك</b> واضغط {B("Volgende")}.', f'<b>افتح الإيميل اللي وصلك</b> واضغط {B("Start conversatie")}.', f'<b>أكّد هويتك.</b> IND بتقول إن رقم الموبايل هو الخيار الأكثر أماناً: اضغط {B("Stuur mij de code")} واكتب الكود.',
    '<b>الصق العنوان والرسالة</b> من فوق.', '<b>ضيف الاستمارة والمستندات</b> بزر مشبك الورق.', f'<b>اضغط {B("Versturen")}</b> واحتفظ بالرسالة. الظرف المفتوح تحتها معناه إن حدا من IND فتحها.'],
  vid=('شوف الخطوات بالفيديو', 'https://youtu.be/SDaK07gPyV0'),
  rules='قبل ما تبعت', rl=['<b>كل ملف 10 ميجا كحد أقصى، وكل رسالة 20 ميجا.</b> إذا ملفاتك أكبر، ابعت أكتر من رسالة.', '<b>لا تكتب V-nummer أو BSN بعنوان الرسالة.</b> صفحة الإرسال بتطلب ما تحط معلومات حساسة بالعنوان. اكتبهم جوّا النص.',
    f'<b>الاستمارة لازم تكون كاملة وموقّعة.</b> إقامة لجوء: {A(F11, "6011")}. إقامة عادية: {A(F09, "6009")}.', f'<b>عندك إقامة عادية و{B("DigiD")}؟</b> فيك تقدّم 6009 أونلاين على ind.nl بعد 5 سنين بهولندا.',
    f'<b>الاستمارة 6011 لسا مكتوب فيها عنوان البريد بس</b> ({B("Postbus 9, 9560 AA Ter Apel")}). الإرسال الديجيتال مذكور بصفحة IND. إذا بدك تتأكد، اتصل بـ IND على {B("088 0430 430")}.', '<b>لا تستنى لآخر يوم.</b> ابعت قبل ما تنتهي إقامتك بوقت.'],
  rel='مرتبط:', rels=[('/calculators/permanent-residence-check.html', 'هل فيك تقدّم هلق؟'), ('/articles/eu-permanent-residence-netherlands.html', 'دليل الإقامة الأوروبية'), ('/beroep/', 'رسالة الطعن على الرفض')],
  src_h='المصادر', rev='مراجعة الناشر أحمد الزعبي، والأرقام مأخوذة من المصادر الرسمية المذكورة في الصفحة. قرأناها بـ24 ديسمبر 2026.'),
 'nl': dict(home='/nl/', home_t='Home', tools='/nl/tools.html', tools_t='Praktische tools', pre='/nl',
  name='Aanvraag naar de IND', title='Aanvraag naar de IND versturen via veilig mailen', h1='Verstuur je aanvraag naar de IND via veilig mailen',
  desc='Kant-en-klaar bericht om je aanvraag voor permanent verblijf, verlenging of gezinshereniging digitaal naar de IND te sturen, met bestandscheck en stappen.',
  sum='Sinds december 2026 staat op de site van de IND dat je een complete nieuwe aanvraag digitaal kunt sturen. Je bericht staat hieronder klaar: kopieer het en open daarna de verzendpagina.',
  form='Bericht en bestanden', nav=[('#steps', 'Stappen'), ('#rules', 'Voor je verstuurt'), ('#sources', 'Bronnen')],
  kind=('Soort aanvraag', [('eu', 'EU-langdurig ingezetene'), ('reg', 'Regulier onbepaalde tijd'), ('ver', 'Verlenging'), ('gez', 'Gezinshereniging')]),
  fn='Je naam (zoals op je verblijfsdocument)', fv='V-nummer', fb='Geboortedatum', opt='Alles is optioneel. Wat je invult blijft op je apparaat en wordt niet bewaard.',
  ff='Controleer je bestanden', ff_s='De controle gebeurt op je eigen apparaat; er wordt niets geüpload.', typ='moet pdf of jpg zijn', siz='is groter dan 10 MB; maak het kleiner of splits het', one='Alles past in één bericht', mail='Bericht', done='Gekopieerd ✓',
  sub='Onderwerp', msg='Bericht', copy='Kopieer', go='Open de verzendpagina van de IND',
  go_t=f'De knop opent dezelfde pagina als ‘Verstuur de aanvraag’ op {A(IND, "de site van de IND")}. Je hebt geen account nodig.',
  steps='Stappen', st=['<b>Vul je naam en e-mailadres in</b> en klik op Volgende.', '<b>Open de e-mail</b> die je krijgt en klik op Start conversatie.', '<b>Bevestig wie je bent.</b> Volgens de IND is je mobiele nummer de veiligste optie: klik op Stuur mij de code en vul de code in.',
    '<b>Plak het onderwerp en het bericht</b> van hierboven.', '<b>Voeg het formulier en je documenten toe</b> met de paperclip.', '<b>Klik op Versturen</b> en bewaar het bericht. Een open envelop eronder betekent dat iemand bij de IND het heeft geopend.'],
  vid=('Bekijk de stappen in de video (Arabisch, met ondertiteling)', 'https://youtu.be/SDaK07gPyV0'),
  rules='Voor je verstuurt', rl=['<b>Maximaal 10 MB per bestand en 20 MB per bericht.</b> Heb je meer, stuur dan meerdere berichten.', '<b>Zet je V-nummer of BSN niet in het onderwerp.</b> De verzendpagina vraagt om daar geen gevoelige informatie te zetten. Schrijf ze in het bericht.',
    f'<b>Het formulier moet volledig ingevuld en ondertekend zijn.</b> Asielvergunning: {A(F11, "6011")}. Reguliere vergunning: {A(F09, "6009")}.', '<b>Reguliere vergunning en DigiD?</b> Na 5 jaar in Nederland kun je 6009 ook online invullen op ind.nl.',
    '<b>In formulier 6011 staat nog alleen het postadres</b> (Postbus 9, 9560 AA Ter Apel). Dat het digitaal kan, staat op de site van de IND. Twijfel je? Bel de IND op 088 0430 430.', '<b>Wacht niet tot de laatste dag.</b> Verstuur ruim voordat je vergunning verloopt.'],
  rel='Zie ook:', rels=[('/nl/calculators/permanent-residence-check.html', 'Kun je nu aanvragen?'), ('/nl/articles/eu-permanent-residence-netherlands.html', 'Gids EU-langdurig ingezetene'), ('/nl/beroep/', 'Beroepschrift bij afwijzing')],
  src_h='Bronnen', rev='Gecontroleerd door de uitgever Ahmad Alzoubi; de cijfers komen uit de officiële bronnen op deze pagina, gelezen op 24 december 2026.'),
 'en': dict(home='/en/', home_t='Home', tools='/en/tools.html', tools_t='Practical tools', pre='/en',
  name='Application to the IND', title='Send your application to the IND by secure email', h1='Send your application to the IND by secure email',
  desc='Ready-made Dutch message to send your permanent residence, renewal or family reunification application to the IND digitally, with a file check and the steps.',
  sum='Since December 2026 the IND website says you can send a complete new application digitally. Your Dutch message is ready below: copy it, then open the sending page.',
  form='Message and files', nav=[('#steps', 'Steps'), ('#rules', 'Before you send'), ('#sources', 'Sources')],
  kind=('Type of application', [('eu', 'EU long-term resident'), ('reg', 'Regular permanent'), ('ver', 'Renewal'), ('gez', 'Family reunification')]),
  fn='Your name (as on your residence document)', fv='V-number', fb='Date of birth', opt='Everything is optional. What you enter stays on your device and is not stored.',
  ff='Check your files', ff_s='The check runs on your own device; nothing is uploaded.', typ='must be PDF or JPG', siz='is larger than 10 MB; make it smaller or split it', one='Everything fits in one message', mail='Message', done='Copied ✓',
  sub='Subject', msg='Message', copy='Copy', go='Open the IND sending page',
  go_t=f'The button opens the same page as “Verstuur de aanvraag” on {A(IND, "the IND website")}. You do not need an account.',
  steps='Steps', st=['<b>Enter your name and email</b> and click Volgende (Next).', '<b>Open the email</b> you receive and click Start conversatie.', '<b>Confirm who you are.</b> The IND says your mobile number is the safest option: click Stuur mij de code and enter the code.',
    '<b>Paste the subject and message</b> from above.', '<b>Add the form and your documents</b> with the paper clip.', '<b>Click Versturen (Send)</b> and keep the message. An open envelope below it means someone at the IND has opened it.'],
  vid=('Watch the steps on video (Arabic, with English subtitles)', 'https://youtu.be/SDaK07gPyV0'),
  rules='Before you send', rl=['<b>At most 10 MB per file and 20 MB per message.</b> If you have more, send several messages.', '<b>Do not put your V-number or BSN in the subject.</b> The sending page asks you not to put sensitive information there. Write them in the message.',
    f'<b>The form must be complete and signed.</b> Asylum permit: {A(F11, "6011")}. Regular permit: {A(F09, "6009")}.', '<b>Regular permit and DigiD?</b> After 5 years in the Netherlands you can also fill in 6009 online at ind.nl.',
    '<b>Form 6011 itself still lists only the postal address</b> (Postbus 9, 9560 AA Ter Apel). The digital option is on the IND website. Not sure? Call the IND on 088 0430 430.', '<b>Do not wait until the last day.</b> Send it well before your permit expires.'],
  rel='See also:', rels=[('/en/calculators/permanent-residence-check.html', 'Can you apply now?'), ('/en/articles/eu-permanent-residence-netherlands.html', 'EU long-term resident guide'), ('/en/beroep/', 'Appeal letter after a refusal')],
  src_h='Sources', rev='Reviewed by the publisher Ahmad Alzoubi. The figures come from the official sources on this page, read on 24 December 2026.'),
}


def build(lang):
    L = T[lang]; path = (L['pre'] + '/' + P).lstrip('/'); url = f'{SITE}/{path}'
    kinds = ''.join(f'<label><input type="radio" name="kind" value="{v}"{" checked" if v == "eu" else ""}><span>{x}</span></label>' for v, x in L['kind'][1])
    field = lambda n, t, extra: f'<div class="tc-q"><label class="tc-lab" for="zv-{n}">{t}</label><input class="zv-in" id="zv-{n}" name="{n}" autocomplete="off" {extra}></div>'
    box = lambda i, t, body: f'<div class="zv-box"><div class="zv-top"><strong>{t}</strong><button type="button" class="zv-js" data-copy="#{i}" hidden>{L["copy"]}</button></div><pre id="{i}" lang="nl" dir="ltr">{body}</pre></div>'
    main = (f'<main id="content" class="wrap"><nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="{L["home"]}"><span>{L["home_t"]}</span></a></li><li><a href="{L["tools"]}"><span>{L["tools_t"]}</span></a></li>'
            f'<li aria-current="page"><span>{L["h1"]}</span></li></ol></nav><article class="reader">'
            + tool_head(L['name'], 'gi-mail', '#0f5c4a', L['h1'], L['sum'], L['nav']) +
            f'<section class="tool-section"><h2 class="tc-sr">{L["form"]}</h2><div id="tc-app" class="zv" data-type="{L["typ"]}" data-size="{L["siz"]}" data-one="{L["one"]}" data-mail="{L["mail"]}" data-done="{L["done"]}">'
            f'<div class="tc-form zv-js" hidden><form><fieldset class="tc-q"><legend>{L["kind"][0]}</legend><div class="tc-seg zv-4">{kinds}</div></fieldset>'
            + field('name', L['fn'], 'type="text" maxlength="80"') + f'<div class="tc-row">{field("vnr", L["fv"], """type="text" inputmode="numeric" maxlength="12" dir="ltr" """)}{field("born", L["fb"], """type="date" """)}</div>'
            f'<div class="tc-q"><small>{L["opt"]}</small></div></form>'
            f'<div class="tc-q"><label class="tc-lab" for="zv-in">{L["ff"]}</label><input class="zv-in" id="zv-in" type="file" multiple accept=".pdf,.jpg,.jpeg"><small>{L["ff_s"]}</small><div id="zv-files" role="status" hidden></div></div></div>'
            f'<div class="zv-res">{box("zv-sub", L["sub"], "Aanvraag EU-langdurig ingezetene")}{box("zv-msg", L["msg"], MSG)}'
            f'<a class="tc-go" href="{GO}" rel="noopener" target="_blank">{L["go"]}</a><p>{L["go_t"]}</p></div></div></section>'
            f'<section id="steps"><h2>{L["steps"]}</h2><ol>{"".join(f"<li>{x}</li>" for x in L["st"])}</ol><p>{A(L["vid"][1], L["vid"][0])}</p></section>'
            f'<section id="rules"><h2>{L["rules"]}</h2><ul>{"".join(f"<li>{x}</li>" for x in L["rl"])}</ul><p><b>{L["rel"]}</b> {" · ".join(f"""<a href="{u}">{x}</a>""" for u, x in L["rels"])}</p></section>'
            f'<section id="sources"><h2>{L["src_h"]}</h2><ul>{"".join(f"<li>{A(u, x)}</li>" for x, u in SRC)}</ul></section>'
            f'<p class="muted"><span>{L["rev"]}</span></p></article></main>')
    ld = [{'@context': 'https://schema.org', '@type': 'WebApplication', 'name': L['h1'], 'url': url, 'description': L['desc'], 'inLanguage': lang, 'applicationCategory': 'UtilitiesApplication', 'operatingSystem': 'Any',
           'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'EUR'}},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': n + 1, 'name': a, 'item': b} for n, (a, b) in
           enumerate([(L['home_t'], SITE + L['home']), (L['tools_t'], SITE + L['tools']), (L['h1'], url)])]}]
    return page(lang=lang, path=path, twin='nl/' + P if lang == 'ar' else P, title=L['title'], desc=L['desc'], main=main, head_extra=HEAD, jsonld=ld, en='en/' + P)


if __name__ == '__main__':
    for lang in T:
        print(build(lang))
