"""Build /taal-oefenen.html and /nl/taal-oefenen.html: Dutch practice A1-C1 plus study plan and exam tips.
Bank: assets/taal/*.js (checked by tests/taal.test.js). Run: python3 tools/pages/make_taal.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_page import page, SITE  # noqa: E402
HEAD = ('<link rel="stylesheet" href="/assets/tools.css?v=1"><link rel="stylesheet" href="/assets/taal.css?v=2"><script src="/assets/taal/a.js?v=1" defer></script>'
        '<script src="/assets/taal/b.js?v=1" defer></script><script src="/assets/taal/a2b1.js?v=1" defer></script><script src="/assets/taal.js?v=2" defer></script>')
DUO = 'https://www.inburgeren.nl/examen-doen/inhoud-taalexamens-a2-b1-b2.jsp'
OEF = 'https://www.inburgeren.nl/examen-doen/oefenen.jsp'
COE = 'https://www.coe.int/en/web/common-european-framework-reference-languages/level-descriptions'
BIG = 'https://english.bigregister.nl/foreign-diploma/procedures/certificate-of-competence/dutch-language-proficiency'
# (id, label, exam, reading, listening, writing, speaking, grammar) ; each text (ar, nl)
PLAN = [
 ('a1', 'A1', ('بداية الطريق. لا امتحان لغة A1 في قائمة DUO داخل هولندا.', 'Het begin. DUO heeft in Nederland geen taalexamen A1.'),
  ('رسالة قصيرة، لافتة، موعد', 'Een briefje, een bord, een afspraak'), ('أسعار وأوقات وجمل بطيئة', 'Prijzen, tijden en langzame zinnen'),
  ('استمارة ودعوة قصيرة', 'Een formulier en een korte uitnodiging'), ('تعرّف بنفسك وتطلب شيئاً', 'Jezelf voorstellen en iets vragen'),
  ('تصريف المضارع، الفعل في المكان الثاني، de وhet، geen وniet، الجمع', 'Tegenwoordige tijd, werkwoord op plaats 2, de en het, geen en niet, meervoud')),
 ('a2', 'A2', ('امتحانات DUO للغة على مستوى A2.', 'Taalexamens van DUO op niveau A2.'),
  ('بريد من المدرسة أو البلدية', 'Een mail van school of gemeente'), ('مكالمة لتحديد موعد', 'Een telefoongesprek over een afspraak'),
  ('بريد قصير مع سبب وطلب', 'Een korte mail met reden en verzoek'), ('تجيب عن سؤالين وتذكر السبب', 'Twee vragen beantwoorden en een reden geven'),
  ('الماضي التام، omdat وwant، الأفعال المنفصلة، المقارنة، صفة مع e وبدونها', 'Voltooide tijd, omdat en want, scheidbare werkwoorden, vergelijken, -e of geen -e')),
 ('b1', 'B1', ('امتحان الدولة NT2 على مستوى B1.', 'Staatsexamen Nt2 op niveau B1.'),
  ('مقال قصير: الفكرة والهدف', 'Een kort artikel: hoofdzaak en doel'), ('حوار عمل واتفاق', 'Overleg op het werk en de afspraak'),
  ('شكوى ورأي مع سببين', 'Een klacht en een mening met twee redenen'), ('نصيحة وقصة مرتبة زمنياً', 'Advies geven en een verhaal vertellen'),
  ('die وdat، الجملة الفرعية، te + مصدر، المجهول، حروف الجر الثابتة، zou', 'Die en dat, bijzinnen, te + infinitief, lijdende vorm, vaste voorzetsels, zou')),
 ('b2', 'B2', ('امتحان الدولة NT2 على مستوى B2.', 'Staatsexamen Nt2 op niveau B2.'),
  ('نص رأي: الحجج وموقف الكاتب', 'Een betoog: argumenten en houding'), ('مقابلة إذاعية ورأي مرفوض', 'Een radiogesprek met een weerlegde mening'),
  ('مقترح ونص يوازن بين رأيين', 'Een voorstel en een afweging'), ('ميزة وعيب وموقف', 'Voor- en nadeel en een standpunt'),
  ('waar + حرف جر، ondanks وhoewel، شرط غير واقع، التراكيب الثابتة، er', 'Waar + voorzetsel, ondanks en hoewel, niet-werkelijke voorwaarde, vaste combinaties, er')),
 ('b2p', 'B2+', ('مستوى يطلبه سجل BIG من أطباء بشهادة أجنبية. تدريبنا هنا مهني عن الرعاية.', 'Niveau dat het BIG-register vraagt van artsen met een buitenlands diploma. Deze oefeningen gaan over de zorg.'),
  ('توجيه مهني وشروطه', 'Een richtlijn met voorwaarden'), ('حوار مع مريض: تفاصيل صغيرة مهمة', 'Een gesprek met een patiënt: kleine details'),
  ('تسليم مناوبة وشرح بلغة بسيطة', 'Een overdracht en uitleg in eenvoudige taal'), ('استشارة طبيب وتهدئة مريض', 'Overleg met een arts en omgaan met boosheid'),
  ('mocht، na te hebben، الأسلوب الرسمي، المصطلحات الثابتة', 'Mocht, na te hebben, formeel register, vaste vaktermen')),
 ('c1', 'C1', ('أعلى من امتحانات DUO للغة. للدراسة والمهن التي تطلب لغة عالية.', 'Hoger dan de taalexamens van DUO. Voor studie en beroepen met hoge taaleisen.'),
  ('مقال فكري: ما بين السطور', 'Een essay: tussen de regels lezen'), ('محاضرة وموقف ضمني', 'Een lezing met een impliciet standpunt'),
  ('تلخيص نقدي ورد دبلوماسي', 'Kritische samenvatting en diplomatieke brief'), ('موقف مدعوم وشرح لغير المختص', 'Onderbouwd standpunt en uitleg aan een leek'),
  ('zou للادعاء، tenzij وmits، nauwelijks … of، التعابير، hen وhun', 'Zou bij beweringen, tenzij en mits, nauwelijks … of, uitdrukkingen, hen en hun')),
]
EXAM = [(('المحادثة', 'Spreken'), '35', '30', '30'), (('الاستماع', 'Luisteren'), '45', '90', '90'), (('القراءة', 'Lezen'), '65', '110', '100'), (('الكتابة', 'Schrijven'), '40', '100', '100')]
TIPS = [
 (('القراءة', 'Lezen'), [('اقرأ السؤال قبل النص، ثم ابحث عن المعنى لا عن الكلمة نفسها.', 'Lees eerst de vraag en zoek dan de betekenis, niet hetzelfde woord.'), ('الجواب المنطقي غير المكتوب في النص خطأ.', 'Een logisch antwoord dat niet in de tekst staat, is fout.'), ('انتبه إلى maar, toch, behalve, pas: تقلب المعنى.', 'Let op maar, toch, behalve en pas: ze draaien de betekenis om.')]),
 (('الاستماع', 'Luisteren'), [('اقرأ الخيارات قبل أن يبدأ الصوت.', 'Lees de antwoorden voordat het geluid begint.'), ('أول موعد أو سعر يُذكر كثيراً ما يتغير. انتظر الاتفاق.', 'De eerste tijd of prijs verandert vaak. Wacht op de afspraak.'), ('فاتتك جملة؟ اتركها وركّز على التالية.', 'Iets gemist? Laat het los en luister verder.')]),
 (('الكتابة', 'Schrijven'), [('امتحان A2 بالقلم والورق وفيه 4 مهام، فتدرّب بخط يدك أيضاً.', 'Het A2-examen maak je met pen en papier, met 4 opdrachten. Oefen dus ook met de hand.'), ('ضع علامة على كل نقطة مطلوبة بعد أن تكتبها.', 'Vink elk gevraagd punt af als je het hebt geschreven.'), ('اترك آخر دقائق لثلاثة أشياء: مكان الفعل، الحرف الكبير، النقطة.', 'Bewaar de laatste minuten voor drie dingen: plaats van het werkwoord, hoofdletters, punten.')]),
 (('المحادثة', 'Spreken'), [('امتحان A2 على الكمبيوتر: تشاهد مقاطع وتجيب. تعوّد أن تكلم شاشة.', 'Het A2-examen is op de computer, met filmpjes en vragen. Wen aan praten tegen een scherm.'), ('إن كان في السؤال جزءان، أجب عن الاثنين.', 'Bestaat de vraag uit twee delen, beantwoord ze dan allebei.'), ('جملة بسيطة صحيحة خير من جملة طويلة تضيع فيها.', 'Een eenvoudige goede zin is beter dan een lange zin waarin je vastloopt.')]),
]
X = {
 'title': ('تدريب اللغة الهولندية A1 إلى C1: أسئلة مع شرح كل خطأ', 'Nederlands oefenen A1 tot C1: vragen met uitleg bij elke fout'),
 'h1': ('تدريب الهولندية من A1 إلى C1', 'Nederlands oefenen van A1 tot C1'),
 'desc': ('تدرّب مجاناً على القراءة والاستماع والكتابة والمحادثة والقواعد من A1 إلى C1. بعد كل جواب ترى القاعدة، ولماذا اختيارك خطأ، ولماذا الصحيح صحيح.',
          'Oefen gratis lezen, luisteren, schrijven, spreken en grammatica van A1 tot C1. Bij elk antwoord zie je de regel, waarom jouw keuze fout is en waarom het goede antwoord klopt.'),
 'sum': ('أجب، وسترى تحت كل سؤال القاعدة وسبب الخطأ وسبب الصواب. لا تعرف مستواك؟ اضغط «حدد مستواي». ولتجرّب ضغط الوقت اختر «امتحان بمؤقت».', 'Geef antwoord en zie direct de regel, waarom een keuze fout is en waarom het andere antwoord klopt. Weet je je niveau niet? Kies Bepaal mijn niveau. Oefenen onder tijdsdruk? Kies Proefexamen.'),
 'own': ('هذه أسئلة تدريب كتبها الموقع، وليست أسئلة امتحان رسمية.', 'Deze oefenvragen zijn door deze site geschreven. Het zijn geen officiële examenvragen.'),
}


def build(i):
    lang, pre = ('ar', '') if i == 0 else ('nl', '/nl')
    t = lambda ar, nl: (ar, nl)[i]
    bdi = lambda s: f'<bdi dir="ltr">{s}</bdi>'
    plan = ''
    for lid, lab, exam, *skills, gram in PLAN:
        rows = ''.join(f'<li><a href="#{lid}-{k}">{n}</a>: {s[i]}</li>' for (k, n), s in zip([('r', t('القراءة', 'Lezen')), ('l', t('الاستماع', 'Luisteren')), ('w', t('الكتابة', 'Schrijven')), ('s', t('المحادثة', 'Spreken'))], skills))
        plan += f'<h3 id="plan-{lid}">{bdi(lab)}</h3><p>{exam[i]}</p><ul>{rows}<li><a href="#{lid}-g">{t("القواعد", "Grammatica")}</a>: {gram[i]}</li></ul>'
    exam = ''.join(f'<tr><td>{n[i]}</td><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for n, a, b, c in EXAM)
    tips = ''.join(f'<h3>{h[i]}</h3><ul>{"".join(f"<li>{x[i]}</li>" for x in l)}</ul>' for h, l in TIPS)
    main = (f'<main id="content" class="wrap"><nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="{pre}/"><span>{t("الرئيسية", "Home")}</span></a></li><li><a href="{pre}/tools.html"><span>{t("الأدوات", "Hulpmiddelen")}</span></a></li>'
      f'<li aria-current="page"><span>{X["h1"][i]}</span></li></ol></nav><article class="reader"><h1><span>{X["h1"][i]}</span></h1><p class="summary">{X["sum"][i]}</p>'
      f'<div id="taal"><noscript><p>{t("هذه الأداة تحتاج JavaScript.", "Dit hulpmiddel heeft JavaScript nodig.")}</p></noscript></div><p class="muted">{X["own"][i]}</p>'
      f'<section class="tool-section" id="exam"><h2>{t("مدة امتحانات اللغة عند DUO (بالدقائق)", "Hoe lang duren de taalexamens van DUO? (minuten)")}</h2><div class="table-scroll"><table><thead><tr><th>{t("المهارة", "Onderdeel")}</th><th>A2</th><th>B1</th><th>B2</th></tr></thead><tbody>{exam}</tbody></table></div>'
      f'<p>{t("مدة المحادثة في B1 وB2 تقريبية. المصدر:", "De duur van spreken op B1 en B2 is bij benadering. Bron:")} <a href="{DUO}" rel="noopener" target="_blank">DUO, inburgeren.nl</a>. {t("تدرّب أيضاً على", "Oefen ook met de")} <a href="{pre}/exam-samples.html">{t("النماذج الرسمية", "officiële oefenexamens")}</a>.</p></section>'
      f'<section class="tool-section" id="tips"><h2>{t("كيف تنجح في كل مهارة", "Zo haal je elk onderdeel")}</h2>{tips}</section>'
      f'<section class="tool-section" id="plan"><h2>{t("المنهج: ماذا تتقن في كل مستوى", "Leerplan: wat moet je per niveau kunnen?")}</h2><p>{t("التقسيم من وضعنا، مبني على مستويات الإطار الأوروبي. اضغط المهارة لتبدأ تدريبها.", "De indeling is van ons en volgt de niveaus van het Europees Referentiekader. Klik op een vaardigheid om te oefenen.")}</p>{plan}</section>'
      f'<section class="tool-section" id="sources"><h2>{t("المصادر الرسمية", "Officiële bronnen")}</h2><ul><li><a href="{DUO}" rel="noopener" target="_blank">DUO: Taalexamens A2, B1, B2</a></li><li><a href="{OEF}" rel="noopener" target="_blank">DUO: Oefenen</a></li><li><a href="{COE}" rel="noopener" target="_blank">Council of Europe: The CEFR Levels</a></li><li><a href="{BIG}" rel="noopener" target="_blank">BIG-register: Dutch language proficiency</a></li></ul></section>'
      f'<p><a href="{pre}/knm-oefenen.html">{t("تدريب KNM", "KNM oefenen")}</a> · <a href="{pre}/articles/nt2-b1-exam-guide.html">{t("دليل امتحان NT2", "Gids Staatsexamen Nt2")}</a> · <a href="{pre}/careers.html">{t("خرائط طريق المهن", "Stappenplan per beroep")}</a></p>'
      f'<p class="muted">{t("مراجعة الناشر أحمد الزعبي، والأرقام مأخوذة من المصادر الرسمية المذكورة في الصفحة.", "Gecontroleerd door uitgever Ahmad Alzoubi. De cijfers komen uit de officiële bronnen op deze pagina.")}</p></article></main>')
    rel = 'taal-oefenen.html'
    ld = {'@context': 'https://schema.org', '@type': 'LearningResource', 'name': X['h1'][i], 'description': X['desc'][i], 'inLanguage': [lang, 'nl'], 'isAccessibleForFree': True,
          'educationalLevel': 'A1, A2, B1, B2, C1', 'learningResourceType': 'Practice problem', 'url': f'{SITE}{pre}/{rel}'}
    page(lang=lang, path=rel if i == 0 else 'nl/' + rel, twin='nl/' + rel if i == 0 else rel, title=X['title'][i], desc=X['desc'][i], main=main, head_extra=HEAD, jsonld=ld)


if __name__ == '__main__':
    build(0); build(1)
