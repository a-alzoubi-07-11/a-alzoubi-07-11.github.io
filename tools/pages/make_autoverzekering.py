"""Build «cheapest car insurance» (AR, NL, EN): which cover fits the car, where to see prices, and which quote is cheapest over a year.
Run: python3 tools/pages/make_autoverzekering.py . Logic: assets/autoverzekering.js, checked by tests/autoverzekering.test.js.
No premiums on this page: insurers price per person and publish no open price list. Sources read on 23 December 2026 (the fine on 1 January 2027)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_page import page, tool_head, SITE  # noqa: E402

P = 'calculators/autoverzekering.html'
HEAD = ''.join(f'<link rel="stylesheet" href="/assets/{c}?v=1">' for c in ('tools.css', 'tool-app.css', 'toeslagen-check.css', 'autoverzekering.css')) + '<script src="/assets/autoverzekering.js?v=1" defer></script>'
CB = 'https://www.consumentenbond.nl/autoverzekering'
RABO, PROMO = 'https://www.rabobank.nl/particulieren/verzekering/autoverzekering', 'https://www.promovendum.nl/autoverzekering'
SRC = [('Consumentenbond · Goedkoopste autoverzekering vinden', CB + '/zo-vind-je-de-goedkoopste-autoverzekering'), ('Consumentenbond · WA beperkt casco (WA+)', CB + '/wa-beperkt-casco'),
       ('Consumentenbond · WA-autoverzekering', CB + '/wa-verzekering-auto'), ('Consumentenbond · Allrisk-autoverzekering', CB + '/allrisk'), ('Consumentenbond · Schadevrije jaren', CB + '/schadevrije-jaren'),
       ('Consumentenbond · Terugval schadevrije jaren', CB + '/terugval-schadevrije-jaren'), ('Consumentenbond · Kilometers', CB + '/kilometers-en-autoverzekering'),
       ('Consumentenbond · Eigen risico', CB + '/eigen-risico'), ('Consumentenbond · Opzeggen', CB + '/opzeggen'), ('Consumentenbond · Verzekering geweigerd', CB + '/afwijzing-verzekering'),
       ('Consumentenbond · Over de vergelijker', CB + '/over-onze-autoverzekeringtest'),
       ('Verbond van Verzekeraars · Schadevrije jaren uit het buitenland', 'https://www.verzekeraars.nl/publicaties/actueel/schadevrije-jaren-autoverzekering-per-11-overdraagbaar-na-overlijden-en-echtscheiding'),
       ('Tweede Kamer · Antwoord minister van Financiën, 17 december 2019', 'https://zoek.officielebekendmakingen.nl/ah-tk-20192020-1122.html'),
       ('RDW · Boetebedragen verzekering en APK', 'https://www.rdw.nl/paginas/boetebedragen'), ('RDW · Voertuig schorsen', 'https://www.rdw.nl/schorsen/schorsing-aanvragen'),
       ('RDW · Rijden met een buitenlands rijbewijs', 'https://www.rdw.nl/het-rijbewijs/buitenlands-rijbewijs/rijden-met-een-buitenlands-rijbewijs')]
B = lambda x: f'<bdi>{x}</bdi>'  # Dutch words inside Arabic text

T = {
 'ar': dict(home='/', home_t='الرئيسية', tools='/tools.html', tools_t='أدوات عملية للحياة في هولندا', pre='',
  name='تأمين السيارة', title='أرخص تأمين سيارة بهولندا: شو بتختار ووين بتلاقيه', h1='أرخص تأمين لسيارتك بهولندا',
  desc='اعرف أي تأمين بيناسب سيارتك (WA أو WA+ أو Allrisk)، ووين تشوف الأسعار، وقارن عروضك لتعرف الأرخص فعلاً بالسنة. مجاني وبالعربي.',
  sum='اكتب رقم اللوحة أو اختار عمر السيارة، وبتشوف أرخص تأمين منطقي إلها ووين تجيب سعره. بعدها قارن العروض اللي وصلتك.',
  form='سيارتك ووضعك', bar='شوف ليش ووين السعر', nav=[('#compare', 'قارن عروضك'), ('#cover', 'الفرق بين التغطيات'), ('#tips', 'كيف بتوفّر'), ('#sources', 'المصادر')],
  plate='رقم اللوحة (اختياري)', plate_s='منجيب عمر السيارة من سجل RDW الرسمي. اللوحة ما منحفظها.',
  age=('عمر السيارة', [('0', 'أقل من 6 سنين'), ('6', '6 لـ 9 سنين'), ('10', '10 سنين أو أكتر')]),
  loan=('عليها قرض لسا ما خلص؟', [('0', 'لا'), ('1', 'نعم')]),
  lose=('إذا راحت السيارة بحادث، فيك تجيب غيرها من مصرياتك؟', [('1', 'نعم'), ('0', 'لا')]),
  chk_h='شو بينطبق عليك؟', mine='نصايح لوضعك',
  chk=[('abroad', 'كنت مأمّن سيارة برا هولندا', f'<b>جيب سنينك بدون حوادث معك.</b> اطلب من شركة التأمين القديمة ورقة بالإنكليزي فيها عدد السنين بدون حوادث، وابعتها للشركة الهولندية قبل ما توقّع. كل شركة بتقرر لحالها إذا بتقبلها، فاسأل أكتر من شركة.'),
       ('foreign', 'شهادة السواقة من برا أوروبا', f'<b>فيك تسوق فيها 185 يوم بس</b> من وقت سكنت بهولندا. بعدها لازم شهادة هولندية، وبدونها ممكن التأمين ما يغطيك أو يطالبك بالمصاري. <a href="/calculators/rijbewijs-omwisselen.html">شوف كيف بتبدّلها</a>.'),
       ('young', 'عمري أقل من 24', '<b>السعر عليك أعلى عادةً</b>، والمبلغ اللي بتدفعه بالحادث كمان. في شركات ما بتقبل الشباب، فقارن أكتر من عرض وانتبه لخانة المبلغ عليك.'),
       ('partner', 'ساكن مع شريكي', '<b>جرّب السعر مرتين:</b> مرة باسمك ومرة باسم شريكك. فيك تأمّن باسم اللي سعره أقل إذا ساكنين بنفس العنوان. قول الحقيقة عن مين بيسوق السيارة أكتر.'),
       ('second', 'عنا سيارة تانية', f'<b>اسأل عن {B("tweede gezinsautoregeling")}.</b> كتير شركات بتعطي السيارة التانية نفس خصم الأولى، ومو كل الشركات عندها هالنظام.'),
       ('few', 'بسوق أقل من 7500 كم بالسنة', '<b>اختار أقل فئة كيلومترات.</b> كل ما سقت أقل، السعر عادةً أقل. إذا رح توصل تقريباً لـ7500 اختار الفئة اللي فوقها، لأن الرقم الغلط بيعملك مشكلة وقت الحادث.'),
       ('refused', 'شركة رفضتني', f'<b>اطلب سبب الرفض مكتوب، هاد حقك.</b> بعدها جرّب شركة تانية. آخر حل هو {B("De Vereende")}، بتأمّن الناس اللي رفضوهم غيرها بس بسعر أعلى، والطلب عن طريق مستشار تأمين.')],
  cov=dict(wa=('خد WA', 'هاد أرخص تأمين وأقل شي مطلوب بالقانون. من عمر 10 سنين، التأمين الأكبر عادةً ما بيحرز لأن قيمة السيارة نزلت.', '<b>بيدفع:</b> ضرر غيرك. <b>ما بيدفع:</b> ضرر سيارتك إذا الحق عليك، ولا السرقة ولا الزجاج.'),
           limited=(f'خد {B("WA+")} (beperkt casco)', 'هاد التأمين المعتاد لسيارة عمرها بين 6 و10 سنين، وأرخص من Allrisk.', '<b>بيدفع:</b> ضرر غيرك، والسرقة والزجاج والعواصف والحريق. <b>ما بيدفع:</b> ضرر سيارتك إذا الحق عليك.'),
           full=('خد Allrisk (volledig casco)', 'السيارة لسا غالية، فالتأمين الكامل منطقي لحد عمر 6 سنين تقريباً.', '<b>بيدفع:</b> ضرر غيرك وضرر سيارتك، حتى لو الحق عليك.')),
  loan_t='السيارة عليها قرض، فخلّي التأمين الكامل لحد ما تخلّصه. هيك ما بتضل تدفع قرض سيارة ما عادت موجودة.',
  alt={'full-limited': f'<b>بدك أرخص؟</b> اطلب سعر {B("WA+")} كمان. بتوفّر، بس ضرر سيارتك عليك إذا الحق عليك.', 'limited-wa': f'<b>بدك أرخص؟</b> اطلب سعر {B("WA")} كمان. بتوفّر، بس السرقة والزجاج بيصيروا عليك.',
       'limited-full': '<b>لأن تبديلها صعب عليك:</b> اطلب سعر Allrisk كمان. إذا الفرق صغير، بيحميك إذا الحق عليك.', 'wa-limited': f'<b>لأن تبديلها صعب عليك:</b> اطلب سعر {B("WA+")} كمان. إذا الفرق صغير، بيحميك من السرقة والعواصف.'},
  go='شوف الأسعار لسيارتك', go_t=f'بيفتح مقارنة Consumentenbond (جمعية المستهلك)، فيها حوالي 20 شركة. بدها اللوحة وتاريخ ميلادك وعنوانك وعدد السنين بدون حوادث.',
  miss=f'<b>في شركات مو موجودة بهالمقارنة</b>، منها Interpolis وPromovendum. خد سعرها لحالها: <a href="{RABO}" rel="noopener" target="_blank">Interpolis عبر Rabobank</a> و<a href="{PROMO}" rel="noopener" target="_blank">Promovendum</a>.',
  cmp='قارن عروضك', cmp_t='اكتب الأسعار اللي وصلتك، وبيطلعلك مين الأرخص فعلاً بالسنة. تأكد إن العروض لنفس التغطية.', q='عرض', add='+ ضيف عرض',
  f=('اسم الشركة', 'السعر بالشهر €', 'رسوم لمرة وحدة €', 'المبلغ عليك بالحادث €'),
  cover_h='شو الفرق بين التغطيات؟', cover=['الضرر', 'WA', 'WA+', 'Allrisk'], cr=['ضرر غيرك', 'سرقة وكسر', 'كسر الزجاج', 'عاصفة وحريق', 'ضرر سيارتك والحق عليك', 'تخريب متعمّد'], yes='نعم', no='لا',
  tips='كيف بتوفّر أكتر', tip=['<b>قارن كل سنة.</b> الأسعار بتتغير، وسعر WA عند شركة ممكن يكون ضعف شركة تانية.', '<b>إلغاء التأمين سهل بعد أول سنة.</b> فيك تلغي بأي يوم، وأطول مدة إشعار شهر. ألغِ القديم بس بعد ما الجديد يقبلك نهائياً.',
        '<b>لا تبدّل قبل نص السنة بشوي.</b> أغلب الشركات بتحسبلك سنة بدون حوادث بعد 180 لـ185 يوم. إذا بدّلت قبلها ممكن تخسرها.', '<b>ضرر صغير والحق عليك؟ احسبها قبل ما تطالب.</b> كل مطالبة عادةً بتخسّرك 5 سنين بدون حوادث، وبيغلى السعر، حتى لو المبلغ صغير.',
        '<b>ادفع سنوي إذا قدرت.</b> في شركات بتعطي خصم على الدفع السنوي.', '<b>اسأل عن مبلغ أعلى عليك بالحادث.</b> السعر الشهري عادةً بينزل، بس خليه مبلغ بتقدر تدفعه.', '<b>وقفت سيارتك من زمان؟</b> سنينك بدون حوادث بتضل صالحة 3 سنين عند أغلب الشركات، و5 سنين عند بعضها.'],
  law='القانون باختصار', laws=['كل سيارة مسجّلة باسمك لازم يكون إلها تأمين WA، حتى لو واقفة وما عم تسوقها.', 'RDW بتفحص السجلات كل يوم. الغرامة على سيارة بدون تأمين <b>550 يورو</b>.', 'ما رح تستعملها فترة طويلة؟ فيك توقّفها رسمياً (<a href="https://www.rdw.nl/schorsen/schorsing-aanvragen" rel="noopener" target="_blank">schorsen</a>)، وما بتحتاج تأمين. بس ممنوع توقف بالشارع.', 'عم تشتري سيارة مستعملة؟ <a href="/calculators/kenteken-check.html">افحصها من رقم اللوحة</a> قبل ما تأمّنها.'],
  src_h='المصادر', note='هالصفحة ما فيها أسعار جاهزة، لأن كل شركة بتحسب السعر حسب عمرك وعنوانك وسيارتك. ما مناخد عمولة على الروابط الموجودة هون.',
  rev='مراجعة الناشر أحمد الزعبي، والأرقام مأخوذة من المصادر الرسمية المذكورة في الصفحة. قرأناها بـ23 ديسمبر 2026 (الغرامة بـ1 يناير 2027).'),
 'nl': dict(home='/nl/', home_t='Home', tools='/nl/tools.html', tools_t='Praktische tools', pre='/nl',
  name='Autoverzekering', title='Goedkoopste autoverzekering vinden: dekking en prijs', h1='De goedkoopste autoverzekering voor jouw auto',
  desc='Zie welke dekking bij je auto past (WA, WA+ of allrisk), waar je prijzen vindt en welke van je offertes over een heel jaar het goedkoopst is. Gratis.',
  sum='Vul je kenteken in of kies de leeftijd van je auto. Je ziet meteen de goedkoopste dekking die nog verstandig is en waar je de prijs vindt. Vergelijk daarna je offertes.',
  form='Je auto en je situatie', bar='Bekijk waarom en waar je de prijs vindt', nav=[('#compare', 'Offertes vergelijken'), ('#cover', 'Dekkingen'), ('#tips', 'Besparen'), ('#sources', 'Bronnen')],
  plate='Kenteken (niet verplicht)', plate_s='We halen de leeftijd op bij de RDW. Je kenteken wordt niet bewaard.',
  age=('Leeftijd van de auto', [('0', 'Jonger dan 6 jaar'), ('6', '6 tot en met 9 jaar'), ('10', '10 jaar of ouder')]),
  loan=('Loopt er nog een lening voor de auto?', [('0', 'Nee'), ('1', 'Ja')]),
  lose=('Kun je zelf een andere auto betalen als deze total loss is?', [('1', 'Ja'), ('0', 'Nee')]),
  chk_h='Wat geldt voor jou?', mine='Tips voor jouw situatie',
  chk=[('abroad', 'Ik had een autoverzekering in het buitenland', '<b>Neem je schadevrije jaren mee.</b> Vraag je oude verzekeraar om een Engelstalige verklaring en stuur die op voordat je tekent. Elke verzekeraar beslist zelf of de jaren meetellen, dus vraag het bij meer dan één.'),
       ('foreign', 'Mijn rijbewijs komt van buiten de EU/EVA', '<b>Je mag er 185 dagen mee rijden</b> nadat je in Nederland bent komen wonen. Daarna heb je een Nederlands rijbewijs nodig. Zonder geldig rijbewijs ben je mogelijk niet verzekerd en kan de verzekeraar geld terugvragen. <a href="/nl/calculators/rijbewijs-omwisselen.html">Bekijk het omwisselen</a>.'),
       ('young', 'Ik ben jonger dan 24', '<b>Je premie en eigen risico zijn vaak hoger.</b> Sommige verzekeraars accepteren geen jongeren. Vergelijk dus meer offertes en let op het eigen risico.'),
       ('partner', 'Ik woon samen met mijn partner', '<b>Bereken de premie twee keer:</b> op jouw naam en op die van je partner. Je mag de goedkoopste naam kiezen als jullie op hetzelfde adres wonen. Geef wel eerlijk op wie het meest rijdt.'),
       ('second', 'We hebben een tweede auto', '<b>Vraag naar de tweedegezinsautoregeling.</b> Bij veel verzekeraars krijgt de tweede auto dezelfde korting als de eerste, maar niet bij allemaal.'),
       ('few', 'Ik rijd minder dan 7.500 km per jaar', '<b>Kies de laagste kilometergroep.</b> Minder kilometers betekent meestal minder premie. Kom je rond de 7.500 uit, kies dan een groep hoger; een te laag getal geeft problemen bij schade.'),
       ('refused', 'Een verzekeraar heeft me geweigerd', '<b>Vraag de reden schriftelijk; daar heb je recht op.</b> Probeer daarna een andere verzekeraar. De laatste stap is de Vereende: die verzekert mensen die elders geweigerd zijn, tegen een hogere premie en via een adviseur.')],
  cov=dict(wa=('Kies WA', 'De goedkoopste verzekering en het wettelijke minimum. Vanaf 10 jaar oud weegt een ruimere dekking meestal niet meer op tegen de waarde van de auto.', '<b>Wel verzekerd:</b> schade aan anderen. <b>Niet verzekerd:</b> schade aan je eigen auto door je eigen schuld, diefstal en ruitschade.'),
           limited=('Kies WA+ (beperkt casco)', 'De gebruikelijke keuze voor een auto van 6 tot 10 jaar, en goedkoper dan allrisk.', '<b>Wel verzekerd:</b> schade aan anderen, diefstal, ruitschade, storm en brand. <b>Niet verzekerd:</b> schade aan je eigen auto door je eigen schuld.'),
           full=('Kies allrisk (volledig casco)', 'Je auto is nog veel waard. Tot ongeveer 6 jaar oud is volledige dekking verstandig.', '<b>Wel verzekerd:</b> schade aan anderen en aan je eigen auto, ook door je eigen schuld.')),
  loan_t='Er loopt nog een lening. Houd volledige dekking tot die is afbetaald, zodat je niet aflost op een auto die je niet meer hebt.',
  alt={'full-limited': '<b>Goedkoper?</b> Vraag ook de prijs van WA+. Je betaalt dan zelf de schade aan je auto als het jouw schuld is.', 'limited-wa': '<b>Goedkoper?</b> Vraag ook de prijs van WA. Diefstal en ruitschade betaal je dan zelf.',
       'limited-full': '<b>Een andere auto betalen is lastig voor je.</b> Vraag ook de prijs van allrisk. Is het verschil klein, dan ben je ook bij eigen schuld verzekerd.', 'wa-limited': '<b>Een andere auto betalen is lastig voor je.</b> Vraag ook de prijs van WA+. Is het verschil klein, dan ben je ook tegen diefstal en storm verzekerd.'},
  go='Bekijk prijzen voor jouw auto', go_t='Opent de vergelijker van de Consumentenbond met ongeveer 20 aanbieders. Houd je kenteken, geboortedatum, adres en schadevrije jaren bij de hand.',
  miss=f'<b>Niet elke verzekeraar staat erin.</b> Interpolis en Promovendum ontbreken bijvoorbeeld. Vraag die prijs apart op: <a href="{RABO}" rel="noopener" target="_blank">Interpolis via Rabobank</a> en <a href="{PROMO}" rel="noopener" target="_blank">Promovendum</a>.',
  cmp='Vergelijk je offertes', cmp_t='Vul de prijzen in die je hebt gekregen en zie welke over een heel jaar het goedkoopst is. Vergelijk wel dezelfde dekking.', q='Offerte', add='+ Offerte toevoegen',
  f=('Verzekeraar', 'Premie per maand €', 'Eenmalige kosten €', 'Eigen risico €'),
  cover_h='Wat is het verschil in dekking?', cover=['Schade', 'WA', 'WA+', 'Allrisk'], cr=['Schade aan anderen', 'Diefstal en inbraak', 'Ruitschade', 'Storm en brand', 'Eigen auto, eigen schuld', 'Vandalisme'], yes='Ja', no='Nee',
  tips='Zo bespaar je meer', tip=['<b>Vergelijk elk jaar.</b> Premies veranderen, en voor WA betaal je bij de ene verzekeraar soms twee keer zoveel als bij de andere.', '<b>Na het eerste jaar kun je elke dag opzeggen</b>, met hoogstens een maand opzegtermijn. Zeg pas op als de nieuwe verzekeraar je definitief accepteert.',
        '<b>Stap niet net voor de helft van het jaar over.</b> Bij de meeste verzekeraars krijg je na 180 tot 185 dagen een schadevrij jaar erbij. Ga je eerder weg, dan kun je dat mislopen.', '<b>Kleine schade door je eigen schuld? Reken eerst.</b> Eén claim kost je meestal 5 schadevrije jaren en je premie stijgt, ook bij een klein bedrag.',
        '<b>Betaal per jaar als dat lukt.</b> Sommige verzekeraars geven daar korting voor.', '<b>Vraag naar een hoger eigen risico.</b> Je premie daalt vaak, maar kies een bedrag dat je kunt betalen.', '<b>Een tijd geen auto gehad?</b> Schadevrije jaren blijven bij de meeste verzekeraars 3 jaar geldig en bij sommige 5 jaar.'],
  law='De regels in het kort', laws=['Elke auto op jouw naam moet minstens WA verzekerd zijn, ook als hij stilstaat.', 'De RDW controleert de registers elke dag. De boete voor een onverzekerde auto is <b>€ 550</b>.', 'Gebruik je de auto lang niet? Dan kun je hem <a href="https://www.rdw.nl/schorsen/schorsing-aanvragen" rel="noopener" target="_blank">schorsen</a>. Een verzekering is dan niet nodig, maar hij mag niet op de openbare weg staan.', 'Koop je een tweedehands auto? <a href="/nl/calculators/kenteken-check.html">Controleer eerst het kenteken</a>.'],
  src_h='Bronnen', note='Op deze pagina staan geen premies, omdat elke verzekeraar die berekent op basis van je leeftijd, adres en auto. We krijgen geen commissie voor de links hier.',
  rev='Gecontroleerd door de uitgever Ahmad Alzoubi; de cijfers komen uit de officiële bronnen op deze pagina, gelezen op 23 december 2026 (de boete op 1 januari 2027).'),
 'en': dict(home='/en/', home_t='Home', tools='/en/tools.html', tools_t='Practical tools', pre='/en',
  name='Car insurance', title='Cheapest car insurance in the Netherlands: how to find it', h1='The cheapest insurance for your car in the Netherlands',
  desc='See which cover fits your car (WA, WA+ or all-risk), where to find prices, and which of your quotes is really cheapest over a full year. Free, in English.',
  sum='Enter your licence plate or choose the age of your car. You see at once the cheapest cover that still makes sense and where to get its price. Then compare your quotes.',
  form='Your car and situation', bar='See why and where to get the price', nav=[('#compare', 'Compare quotes'), ('#cover', 'Types of cover'), ('#tips', 'Save money'), ('#sources', 'Sources')],
  plate='Licence plate (optional)', plate_s='We get the age from the official RDW register. Your plate is not stored.',
  age=('Age of the car', [('0', 'Under 6 years'), ('6', '6 to 9 years'), ('10', '10 years or older')]),
  loan=('Is there still a loan on the car?', [('0', 'No'), ('1', 'Yes')]),
  lose=('Could you pay for another car if this one is written off?', [('1', 'Yes'), ('0', 'No')]),
  chk_h='What applies to you?', mine='Tips for your situation',
  chk=[('abroad', 'I had car insurance in another country', '<b>Bring your claim-free years with you.</b> Ask your old insurer for a statement in English and send it before you sign. Each insurer decides whether the years count, so ask more than one.'),
       ('foreign', 'My driving licence is from outside the EU/EFTA', '<b>You may use it for 185 days</b> after you start living in the Netherlands. After that you need a Dutch licence. Without a valid licence you may not be covered, and the insurer can claim money back from you. <a href="/en/calculators/rijbewijs-omwisselen.html">See how to exchange it</a>.'),
       ('young', 'I am under 24', '<b>Your premium and own risk are often higher.</b> Some insurers do not accept young drivers, so compare more quotes and check the own risk.'),
       ('partner', 'I live with my partner', '<b>Work out the price twice:</b> in your name and in your partner’s. You may use the cheaper name if you live at the same address. Be honest about who drives most.'),
       ('second', 'We have a second car', '<b>Ask about the “tweede gezinsautoregeling”.</b> Many insurers give the second car the same discount as the first, but not all do.'),
       ('few', 'I drive less than 7,500 km a year', '<b>Choose the lowest mileage group.</b> Fewer kilometres usually means a lower premium. If you will be close to 7,500, choose one group higher; a number that is too low causes trouble when you claim.'),
       ('refused', 'An insurer refused me', '<b>Ask for the reason in writing; you have a right to it.</b> Then try another insurer. The last resort is de Vereende, which insures people refused elsewhere, at a higher premium and through an adviser.')],
  cov=dict(wa=('Choose WA (third-party)', 'The cheapest insurance and the legal minimum. From 10 years old, wider cover is usually not worth it for the value of the car.', '<b>Covered:</b> damage to others. <b>Not covered:</b> damage to your own car that is your fault, theft and broken windows.'),
           limited=('Choose WA+ (limited casco)', 'The usual choice for a car of 6 to 10 years old, and cheaper than all-risk.', '<b>Covered:</b> damage to others, theft, broken windows, storm and fire. <b>Not covered:</b> damage to your own car that is your fault.'),
           full=('Choose all-risk (full casco)', 'Your car is still worth a lot. Up to about 6 years old, full cover makes sense.', '<b>Covered:</b> damage to others and to your own car, even if it is your fault.')),
  loan_t='There is still a loan on the car. Keep full cover until it is paid off, so you do not end up paying for a car you no longer have.',
  alt={'full-limited': '<b>Want it cheaper?</b> Ask for the WA+ price too. You then pay for damage to your own car if it is your fault.', 'limited-wa': '<b>Want it cheaper?</b> Ask for the WA price too. You then pay for theft and broken windows yourself.',
       'limited-full': '<b>Replacing the car would be hard for you.</b> Ask for the all-risk price too. If the difference is small, you are also covered when it is your fault.', 'wa-limited': '<b>Replacing the car would be hard for you.</b> Ask for the WA+ price too. If the difference is small, you are also covered for theft and storm.'},
  go='See prices for your car', go_t='Opens the comparison of the Consumentenbond (the Dutch consumers’ association), in Dutch, with about 20 insurers. Have your plate, date of birth, address and claim-free years ready.',
  miss=f'<b>Not every insurer is in it.</b> Interpolis and Promovendum are missing, for example. Get their prices separately: <a href="{RABO}" rel="noopener" target="_blank">Interpolis through Rabobank</a> and <a href="{PROMO}" rel="noopener" target="_blank">Promovendum</a>.',
  cmp='Compare your quotes', cmp_t='Enter the prices you received and see which one is cheapest over a full year. Make sure they are for the same cover.', q='Quote', add='+ Add a quote',
  f=('Insurer', 'Premium per month €', 'One-off costs €', 'Own risk €'),
  cover_h='What does each cover pay for?', cover=['Damage', 'WA', 'WA+', 'All-risk'], cr=['Damage to others', 'Theft and break-in', 'Broken windows', 'Storm and fire', 'Own car, your fault', 'Vandalism'], yes='Yes', no='No',
  tips='How to save more', tip=['<b>Compare every year.</b> Premiums change, and for WA one insurer can charge twice as much as another.', '<b>After the first year you can cancel on any day</b>, with at most one month’s notice. Cancel only once the new insurer has definitely accepted you.',
        '<b>Do not switch just before the middle of the year.</b> Most insurers add a claim-free year after 180 to 185 days. If you leave earlier you can miss it.', '<b>Small damage that is your fault? Do the sums first.</b> One claim usually costs you 5 claim-free years and raises your premium, even for a small amount.',
        '<b>Pay once a year if you can.</b> Some insurers give a discount for it.', '<b>Ask about a higher own risk (eigen risico).</b> Your premium often drops, but choose an amount you can afford.', '<b>No car for a while?</b> Claim-free years stay valid for 3 years with most insurers and 5 years with some.'],
  law='The rules in short', laws=['Every car in your name must have at least WA insurance, even if you do not drive it.', 'RDW checks the registers every day. The fine for an uninsured car is <b>€550</b>.', 'Not using the car for a long time? You can <a href="https://www.rdw.nl/schorsen/schorsing-aanvragen" rel="noopener" target="_blank">suspend it (schorsen)</a>. It then needs no insurance, but it may not stand on a public road.', 'Buying a used car? <a href="/en/calculators/kenteken-check.html">Check the licence plate first</a>.'],
  src_h='Sources', note='There are no premiums on this page, because each insurer works them out from your age, address and car. We receive no commission for the links here.',
  rev='Reviewed by the publisher Ahmad Alzoubi. The figures come from the official sources on this page, read on 23 December 2026 (the fine on 1 January 2027).'),
}
DEFAULT = dict(age='10', loan='0', lose='1')
COVERS = ['111', '011', '011', '011', '001', '001']  # rows of the table: WA, WA+, all-risk


def seg(name, q):
    return (f'<fieldset class="tc-q"><legend>{q[0]}</legend><div class="tc-seg{" av-3" if len(q[1]) == 3 else ""}">'
            + ''.join(f'<label><input type="radio" name="{name}" value="{v}"{" checked" if DEFAULT[name] == v else ""}><span>{x}</span></label>' for v, x in q[1]) + '</div></fieldset>')


def quote(n, L):
    f = L['f']
    return (f'<fieldset><legend>{L["q"]} {n}</legend><label>{f[0]}<input type="text" autocomplete="off" maxlength="40"></label>'
            + ''.join(f'<label>{x}<input type="text" inputmode="decimal" autocomplete="off" maxlength="9" dir="ltr"></label>' for x in f[1:]) + '</fieldset>')


def build(lang):
    L = T[lang]; path = (L['pre'] + '/' + P).lstrip('/'); url = f'{SITE}/{path}'
    covers = ''.join(f'<div data-c="{k}"{"" if k == "wa" else " hidden"}><h3>{h}</h3><p>{why}</p><p>{what}</p></div>' for k, (h, why, what) in L['cov'].items())
    alts = ''.join(f'<p data-alt="{k}" hidden>{x}</p>' for k, x in L['alt'].items())
    checks = ''.join(f'<label class="tc-chk"><input type="checkbox" name="{k}"><span>{x}</span></label>' for k, x, _ in L['chk'])
    table = ('<table class="av-tab"><thead><tr>' + ''.join(f'<th scope="col">{x}</th>' for x in L['cover']) + '</tr></thead><tbody>'
             + ''.join(f'<tr><th scope="row">{r}</th>' + ''.join(f'<td>{"<b>" + L["yes"] + "</b>" if c == "1" else L["no"]}</td>' for c in cs) + '</tr>' for r, cs in zip(L['cr'], COVERS)) + '</tbody></table>')
    main = (f'<main id="content" class="wrap"><nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="{L["home"]}"><span>{L["home_t"]}</span></a></li><li><a href="{L["tools"]}"><span>{L["tools_t"]}</span></a></li>'
            f'<li aria-current="page"><span>{L["h1"]}</span></li></ol></nav><article class="reader">'
            + tool_head(L['name'], 'gi-shield', '#8a3b12', L['h1'], L['sum'], L['nav']) +
            f'<section class="tool-section"><h2 class="tc-sr">{L["form"]}</h2><div id="tc-app" class="av">'
            f'<div class="tc-form av-js" hidden><a class="av-bar" href="#answer"><strong id="av-now"></strong><small>{L["bar"]}</small></a><form><div class="tc-q"><label class="tc-lab" for="av-plate">{L["plate"]}</label><input id="av-plate" class="av-plate" type="text" autocomplete="off" autocapitalize="characters" spellcheck="false" maxlength="8" placeholder="XX-000-X">'
            f'<p id="av-car" role="status" hidden></p><small>{L["plate_s"]}</small></div>'
            f'{seg("age", L["age"])}{seg("loan", L["loan"])}{seg("lose", L["lose"])}<fieldset class="tc-q"><legend>{L["chk_h"]}</legend>{checks}</fieldset></form></div>'
            f'<div class="av-res" id="answer"><div class="av-cover" aria-live="polite">{covers}<p id="av-loan" hidden>{L["loan_t"]}</p>{alts}</div>'
            f'<div class="av-get"><a class="tc-go" href="{CB}" rel="noopener" target="_blank">{L["go"]}</a><p>{L["go_t"]}</p><p>{L["miss"]}</p></div>'
            f'<div class="av-mine" hidden><h3>{L["mine"]}</h3><ul>{"".join(f"""<li data-if="{k}">{x}</li>""" for k, _, x in L["chk"])}</ul></div></div>'
            f'<div class="av-cmp av-js" id="compare" hidden><h3>{L["cmp"]}</h3><p>{L["cmp_t"]}</p><div class="av-rows" id="av-rows">{quote(1, L)}{quote(2, L)}</div><button type="button" id="av-add">{L["add"]}</button><div id="av-out" aria-live="polite" hidden></div></div>'
            f'</div></section>'
            f'<section id="cover"><h2>{L["cover_h"]}</h2>{table}</section>'
            f'<section id="tips"><h2>{L["tips"]}</h2><ul>{"".join(f"<li>{x}</li>" for x in L["tip"])}</ul></section>'
            f'<section id="law"><h2>{L["law"]}</h2><ul>{"".join(f"<li>{x}</li>" for x in L["laws"])}</ul></section>'
            f'<section id="sources"><h2>{L["src_h"]}</h2><p>{L["note"]}</p><ul>{"".join(f"""<li><a href="{u}" rel="noopener" target="_blank">{x}</a></li>""" for x, u in SRC)}</ul></section>'
            f'<p class="muted"><span>{L["rev"]}</span></p></article></main>')
    ld = [{'@context': 'https://schema.org', '@type': 'WebApplication', 'name': L['h1'], 'url': url, 'description': L['desc'], 'inLanguage': lang, 'applicationCategory': 'FinanceApplication', 'operatingSystem': 'Any',
           'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'EUR'}},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': n + 1, 'name': a, 'item': b} for n, (a, b) in
           enumerate([(L['home_t'], SITE + L['home']), (L['tools_t'], SITE + L['tools']), (L['h1'], url)])]}]
    return page(lang=lang, path=path, twin='nl/' + P if lang == 'ar' else P, title=L['title'], desc=L['desc'], main=main, head_extra=HEAD, jsonld=ld, en='en/' + P)


if __name__ == '__main__':
    for lang in T:
        print(build(lang))
