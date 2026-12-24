"""Texts and employer lists for make_mbo.py. Lists and tuples of three are always (ar, nl, en).
Every organisation below was found in SBB's register on stagemarkt.nl on 24 December 2026; the link repeats that search."""
RO = 'https://www.rijksoverheid.nl/'
STAGE = RO + 'themas/onderwijs/middelbaar-beroepsonderwijs/plannen-sterk-mbo/stage'
MUST = RO + 'documenten/vraag-en-antwoord/middelbaar-beroepsonderwijs/moet-ik-stage-lopen-als-ik-een-mbo-opleiding-volg'
SBB = 'https://www.s-bb.nl/'
ERK, COND, BARO = SBB + 'bedrijven/erkenning-aanvragen-of-uitbreiden/', SBB + 'bedrijven/voorwaarden-erkenning/', SBB + 'nieuws/stagebarometer-tekort-aan-stageplaatsen-stijgt-met-40/'
DISC, COMPL = SBB + 'studenten/stagediscriminatie-melden/', SBB + 'studenten/klacht-over-mijn-stage-of-leerbaan/'
BAAN = SBB + 'nieuws/baankansen-voor-mbo-gediplomeerden-gunstig'
a = lambda u, x: f'<a href="{u}"' + (' rel="noopener" target="_blank"' if u.startswith('http') else '') + f'>{x}</a>'

LEVEL = {'ar': 'مستوى', 'nl': 'Niveau', 'en': 'Level'}
WAY = {'ar': {'bol': ('مدرسة + ستاج', 'مدرسة + ستاج (BOL)'), 'bbl': ('شغل + مدرسة', 'شغل + مدرسة (BBL)')},
       'nl': {'bol': ('School (bol)', 'Stage (bol)'), 'bbl': ('Werk (bbl)', 'Leerbaan (bbl)')},
       'en': {'bol': ('School (BOL)', 'Placement (BOL)'), 'bbl': ('Work (BBL)', 'Job + school (BBL)')}}
SECTORS = [
 ('zorg-en-welzijn', 'gi-health', ('الصحة والتجميل والأمن والرياضة', 'Zorg, uiterlijk, veiligheid en sport', 'Health, beauty, security and sport')),
 ('bouwen-wonen-en-interieur', 'gi-home', ('البناء والبيت', 'Bouwen, wonen en interieur', 'Building and interior')),
 ('produceren-installeren-en-energie-techniek', 'gi-bolt', ('الكهربا والتمديدات والتقنية', 'Techniek, installatie en energie', 'Technology, installation and energy')),
 ('mobiliteit-en-transport', 'gi-car', ('السيارات والنقل', 'Mobiliteit en transport', 'Vehicles and transport')),
 ('maritiem-en-techniek', 'gi-anchor', ('السفن والميناء والطيران والتقنية', 'Maritiem, haven en techniek', 'Ships, ports and technology')),
 ('media-vormgeving-en-ict', 'gi-laptop', ('البرمجة والإعلام والتصميم', 'Media, vormgeving en ict', 'IT, media and design')),
 ('economie-en-ondernemen', 'gi-chart', ('التجارة والمكتب', 'Economie en ondernemen', 'Business, office and trade')),
 ('horeca-bakkerij-en-recreatie', 'gi-cup', ('المطاعم والمخابز والسياحة', 'Horeca, bakkerij en recreatie', 'Food, hospitality and leisure')),
 ('groen', 'gi-leaf', ('الزراعة والحيوانات والطبيعة', 'Groen, dieren en natuur', 'Farming, animals and nature')),
 ('entree', 'gi-star', ('Entree: البداية بدون شهادة', 'Entree: starten zonder diploma', 'Entree: start without a diploma')),
 ('algemeen', 'gi-users', ('لكل المجالات', 'Voor alle sectoren', 'For every sector')),
]

# care: (search word on Stagemarkt, name)
KINDS = [('ziekenhuis', ('مستشفى', 'Ziekenhuis', 'Hospital')), ('huisarts', ('طبيب عام', 'Huisarts', 'GP practice')), ('apotheek', ('صيدلية', 'Apotheek', 'Pharmacy')), ('tandarts', ('طبيب أسنان', 'Tandarts', 'Dentist')),
         ('verpleeghuis', ('دار رعاية', 'Verpleeghuis', 'Nursing home')), ('thuiszorg', ('رعاية بالبيت', 'Thuiszorg', 'Home care')), ('ggz', ('صحة نفسية', 'Ggz', 'Mental health care')), ('fysiotherapie', ('علاج فيزيائي', 'Fysiotherapie', 'Physiotherapy')),
         ('revalidatie', ('إعادة تأهيل', 'Revalidatie', 'Rehabilitation')), ('verloskundige', ('قابلة', 'Verloskundige', 'Midwife')), ('opticien', ('نظارات', 'Opticien', 'Optician')), ('audicien', ('سماعات', 'Audicien', 'Hearing care')), ('dierenkliniek', ('عيادة بيطرية', 'Dierenkliniek', 'Animal clinic'))]
P = lambda *n: n
HOSP = [
 (P('شمال هولندا (Noord-Holland)', 'Noord-Holland', 'Noord-Holland'), [('Amsterdam UMC', 'Amsterdam UMC'), ('OLVG (Amsterdam)', 'OLVG'), ('Amstelland (Amstelveen)', 'Ziekenhuis Amstelland'), ('Spaarne Gasthuis (Haarlem, Hoofddorp)', 'Spaarne Gasthuis'), ('Noordwest (Alkmaar, Den Helder)', 'Noordwest Ziekenhuisgroep'), ('Dijklander (Hoorn, Purmerend)', 'Dijklander'), ('Zaans Medisch Centrum (Zaandam)', 'Zaans Medisch Centrum'), ('Rode Kruis Ziekenhuis (Beverwijk)', 'Rode Kruis Ziekenhuis'), ('Tergooi MC (Hilversum)', 'Tergooi')]),
 (P('جنوب هولندا (Zuid-Holland)', 'Zuid-Holland', 'Zuid-Holland'), [('Erasmus MC (Rotterdam)', 'Erasmus MC'), ('Maasstad Ziekenhuis (Rotterdam)', 'Maasstad Ziekenhuis'), ('Ikazia (Rotterdam)', 'Ikazia'), ('Franciscus (Rotterdam, Schiedam)', 'Franciscus Gasthuis'), ('IJsselland (Capelle a/d IJssel)', 'IJsselland Ziekenhuis'), ('HMC (Den Haag)', 'HMC'), ('HagaZiekenhuis (Den Haag, Zoetermeer)', 'HagaZiekenhuis'), ('LUMC (Leiden)', 'LUMC'), ('Alrijne (Leiderdorp)', 'Alrijne'), ('Reinier de Graaf (Delft)', 'Reinier de Graaf'), ('Groene Hart Ziekenhuis (Gouda)', 'Groene Hart Ziekenhuis'), ('Beatrixziekenhuis (Gorinchem)', 'Beatrixziekenhuis')]),
 (P('أوتريخت وفليفولاند', 'Utrecht en Flevoland', 'Utrecht and Flevoland'), [('UMC Utrecht', 'UMC Utrecht'), ('St. Antonius (Utrecht, Nieuwegein)', 'Antonius Ziekenhuis'), ('Diakonessenhuis (Utrecht, Zeist)', 'Diakonessenhuis'), ('Meander MC (Amersfoort)', 'Meander Medisch Centrum'), ('Flevoziekenhuis (Almere)', 'Flevoziekenhuis')]),
 (P('خيلدرلاند وأوفرآيسل', 'Gelderland en Overijssel', 'Gelderland and Overijssel'), [('Radboudumc (Nijmegen)', 'Radboudumc'), ('Canisius Wilhelmina (Nijmegen)', 'Canisius Wilhelmina Ziekenhuis'), ('Rijnstate (Arnhem)', 'Rijnstate'), ('Gelderse Vallei (Ede)', 'Ziekenhuis Gelderse Vallei'), ('Slingeland (Doetinchem)', 'Slingeland Ziekenhuis'), ('Gelre (Apeldoorn)', 'Gelre Ziekenhuizen'), ('St Jansdal (Harderwijk)', 'St Jansdal'), ('Isala (Zwolle, Meppel)', 'Isala'), ('Deventer Ziekenhuis', 'Deventer Ziekenhuis'), ('Medisch Spectrum Twente (Enschede)', 'Medisch Spectrum Twente'), ('ZGT (Almelo, Hengelo)', 'Ziekenhuisgroep Twente')]),
 (P('خرونينغن وفريزلاند ودرينته', 'Groningen, Friesland en Drenthe', 'Groningen, Friesland and Drenthe'), [('UMCG (Groningen)', 'UMCG'), ('Martini Ziekenhuis (Groningen)', 'Martini Ziekenhuis'), ('Ommelander (Scheemda)', 'Ommelander Ziekenhuis'), ('Frisius MC (Leeuwarden, Heerenveen)', 'Frisius MC'), ('Antonius (Sneek)', 'Antonius Sneek'), ('Nij Smellinghe (Drachten)', 'Nij Smellinghe'), ('Treant (Emmen, Hoogeveen)', 'Treant')]),
 (P('برابنت وليمبورغ وزيلاند', 'Noord-Brabant, Limburg en Zeeland', 'Noord-Brabant, Limburg and Zeeland'), [('ETZ (Tilburg)', 'ETZ'), ('Amphia (Breda)', 'Amphia'), ('Bravis (Roosendaal, Bergen op Zoom)', 'Bravis'), ('Jeroen Bosch (Den Bosch)', 'Jeroen Bosch Ziekenhuis'), ('Bernhoven (Uden)', 'Bernhoven'), ('Maasziekenhuis Pantein (Boxmeer)', 'Maasziekenhuis'), ('Catharina (Eindhoven)', 'Catharina Ziekenhuis'), ('Máxima MC (Veldhoven)', 'Máxima MC'), ('Anna (Geldrop)', 'Anna Ziekenhuis'), ('Elkerliek (Helmond)', 'Elkerliek'), ('Maastricht UMC+', 'Maastricht UMC'), ('Zuyderland (Heerlen, Sittard)', 'Zuyderland'), ('VieCuri (Venlo)', 'VieCuri'), ('Laurentius (Roermond)', 'Laurentius Ziekenhuis'), ('St. Jans Gasthuis (Weert)', 'Jans Gasthuis'), ('Adrz (Goes)', 'Adrz')]),
]
# employers: (KiesMBO sectors, name, searches)
EMP = [
 (('zorg-en-welzijn', 'entree'), P('رعاية كبار السن والمساعدة', 'Ouderenzorg en ondersteuning', 'Elderly care and support'), ['Laurens', 'Cordaan', 'Careyn', 'Philadelphia', 'Leger des Heils', 'Sensire', 'Icare', 'Thebe', 'Carintreggeland', 'Omring', 'Evean', 'Parnassia', 'GGD', 'BENU', 'Dental Clinics', 'Sanquin']),
 (('zorg-en-welzijn',), P('حضانات الأطفال', 'Kinderopvang', 'Childcare'), ['Kindergarden', 'CompaNanny', 'Korein', 'Norlandia', 'Humanitas']),
 (('bouwen-wonen-en-interieur', 'entree'), P('البناء', 'Bouw', 'Building'), ['BAM', 'Heijmans', 'VolkerWessels', 'Dura Vermeer']),
 (('produceren-installeren-en-energie-techniek', 'maritiem-en-techniek'), P('الكهربا والطاقة والمصانع', 'Techniek en energie', 'Technology and energy'), ['Unica', 'Feenstra', 'Equans', 'Croonwolter', 'Hoppenbrouwers', 'Kemkens', 'Alliander', 'Stedin', 'Enexis', 'Eneco', 'Vattenfall', 'ASML', 'VDL', 'Philips', 'Tata Steel', 'Damen']),
 (('mobiliteit-en-transport', 'maritiem-en-techniek'), P('السيارات والنقل والبريد', 'Auto, ov en logistiek', 'Vehicles, transport and post'), ['Kwik-Fit', 'Broekhuis', 'Pon Center', 'Scania', 'NS', 'ProRail', 'GVB', 'HTM', 'Arriva', 'Connexxion', 'Qbuzz', 'PostNL', 'DHL', 'KLM', 'Schiphol']),
 (('media-vormgeving-en-ict', 'economie-en-ondernemen'), P('ICT والبنوك والدولة', 'Ict, banken en overheid', 'IT, banks and government'), ['KPN', 'Vodafone Ziggo', 'Capgemini', 'Centric', 'Coolblue', 'Rabobank', 'ABN AMRO', 'Politie', 'Belastingdienst', 'Rijkswaterstaat', 'Gemeente Amsterdam', 'Gemeente Rotterdam', 'Gemeente Den Haag', 'Gemeente Utrecht']),
 (('economie-en-ondernemen', 'entree'), P('المحلات', 'Winkels', 'Shops'), ['Albert Heijn', 'Jumbo', 'Lidl', 'ALDI', 'HEMA', 'Action', 'Kruidvat', 'Etos', 'IKEA', 'MediaMarkt', 'Gamma']),
 (('horeca-bakkerij-en-recreatie', 'entree'), P('المطاعم والفنادق والمنتجعات', 'Horeca en recreatie', 'Hospitality and leisure'), ['Van der Valk', "McDonald's", 'Hilton', 'Center Parcs', 'Landal']),
]

NEW_MSG = '''Onderwerp: Mag ik bij u stage lopen?

Geachte heer/mevrouw,

Ik ben [naam] en volg de mbo-opleiding [opleiding] (niveau [1/2/3/4]) bij [school]. Ik zoek een stage van [startdatum] tot [einddatum], [aantal] dagen per week. Ik wil graag bij u leren, omdat [één reden].

Voor een mbo-stage moet een bedrijf een erkend leerbedrijf zijn. U vraagt de erkenning online aan bij SBB:
https://www.s-bb.nl/bedrijven/erkenning-aanvragen-of-uitbreiden/
Daarna neemt een adviseur van SBB contact met u op. Nodig zijn onder meer een veilige werkplek, werk dat past bij mijn opleiding en een collega die mij begeleidt.

Wilt u dit samen met mij proberen? Mijn stagebegeleider op school helpt graag mee: [naam en telefoonnummer van je begeleider].

Met vriendelijke groet,
[naam]
[telefoonnummer]'''

REV = {'ar': 'مراجعة الناشر أحمد الزعبي، والأرقام مأخوذة من المصادر الرسمية المذكورة في الصفحة. قرأنا البيانات بـ23 و24 ديسمبر 2026.',
       'nl': 'Gecontroleerd door de uitgever Ahmad Alzoubi; de cijfers komen uit de officiële bronnen op deze pagina. Gegevens gelezen op 23 en 24 december 2026.',
       'en': 'Reviewed by the publisher Ahmad Alzoubi. The figures come from the official sources on this page. Data read on 23 and 24 December 2026.'}
KSRC = [('KiesMBO (OCW en SBB)', 'https://www.kiesmbo.nl/'), ('SBB · Baankansen mbo', BAAN), ('Stagemarkt (SBB)', 'https://stagemarkt.nl/leerbedrijven')]
FSRC = [('Stagemarkt (SBB)', 'https://stagemarkt.nl/leerbedrijven'), ('Rijksoverheid · Stage in het mbo', STAGE), ('Rijksoverheid · Moet ik stage lopen?', MUST), ('SBB · Stagebarometer november 2026', BARO), ('SBB · Erkenning aanvragen', ERK),
        ('SBB · Voorwaarden erkenning', COND), ('SBB · Stagediscriminatie melden', DISC), ('KiesMBO · Kans op stage per opleiding', 'https://www.kiesmbo.nl/')]

T = {
'ar': dict(home='الرئيسية', tools='أدوات عملية للحياة في هولندا', src='المصادر الرسمية', rev=REV['ar'], all='الكل',
 jobs=dict(name='مهن MBO', h1='كل مهن MBO بهولندا: {n} مهنة', title='كل مهن MBO بهولندا بالعربي: {n} مهنة وراتبها',
  desc='{n} مهنة من KiesMBO بالعربي والهولندي: شو بتشتغل، المستوى، المدة، راتب البداية، وفرصتك بالستاج والشغل. ومن كل مهنة رابط لأماكن الستاج.',
  sum='اكتب اسم المهنة أو اختار المجال، واضغط عليها: المدة والراتب وفرصة الشغل، وزر بيوديك لأماكن الستاج.',
  q='دوّر على مهنة', ph='مثلاً: كهربائي، تمريض، kapper', sec='المجال', way='طريقة الدراسة', sort='الترتيب', sorts=[('', 'المجال'), ('w', 'الراتب'), ('k', 'الستاج')], more='المهنة عند KiesMBO', maps='خرائط طريق مفصّلة',
  ex_h='شو معنى الأرقام؟', ex=['<b>المستوى:</b> من 1 (Entree، بدون شهادة) لـ 4. المستوى 4 بيفتح باب الـ hbo.', '<b>BOL:</b> مدرسة ومعها ستاج. <b>BBL:</b> عادةً 4 أيام شغل بعقد وراتب، ويوم مدرسة.',
   '<b>راتب البداية:</b> متوسط أجر الساعة الإجمالي (bruto) بكل هولندا بعد التخرّج.', f'<b>فرصة الشغل من 10:</b> 1 يعني خريجين أكتر بكتير من الوظايف، و10 يعني وظايف أكتر بكتير من الخريجين ({a(BAAN, "SBB")}).',
   '<b>فرصة الستاج:</b> رأي SBB عن كل هولندا. ببلدتك ممكن تكون أحسن أو أصعب.', '<b>معك شهادة من بلدك؟</b> اسأل المدرسة عن القبول قبل ما تسجّل. وللقبول المضمون بدوام كامل سجّل قبل 1 أبريل.'], src=KSRC),
 find=dict(name='لاقي ستاج', h1='لاقي ستاج أو Leerbedrijf قريب منك', title='لاقي ستاج MBO وleerbedrijf قريب منك بهولندا',
  desc='اختار مهنتك ومدينتك وشوف الشركات والمشافي المعترف فيها للستاج بهولندا، مع رسالة جاهزة بالهولندي وشو تعمل إذا ما لقيت مكان.',
  sum='اختار مهنتك ومدينتك، والزر الأخضر بيفتحلك كل الشركات المعترف فيها قريب منك. وتحته رسالة جاهزة بالهولندي.',
  job='المهنة', job_ph='مثلاً: كهربائي', place='المدينة أو الكود البريدي (بالهولندي)', place_ph='Rotterdam', km='المسافة', way='شو بدك؟', res='نتيجتك', b_comp='شوف الشركات المعترف فيها', b_open='أو شوف الأماكن المفتوحة هلق',
  msg_h='رسالتك للشركة', msg_n='رسالة جاهزة', msg_p='بتقول مين إنت وشو بتدرس وليش اخترت الشركة. انسخها وعبّي اللي بين القوسين [ ].', copy='انسخ الرسالة',
  care_h='مشافي وعيادات بتاخد متدربين', care_n='مشافي وعيادات', care_p='كل رابط بيفتح الأقسام المعترف فيها للستاج عند SBB. اللي بالمربعات الأولى بيدوّر حوالين المدينة اللي كتبتها فوق.',
  emp_h='شركات كبيرة معترف فيها', emp_n='شركات كبيرة', emp_p='الاعتراف بيكون لمهن محددة بكل فرع. افتح الشركة وشوف إذا مهنتك موجودة. وجود الاسم هون ما بيعني إنه في مكان فاضي هلق.',
  stuck_h='ما لقيت مكان؟', stuck=[f'<b>خبّر المدرسة اليوم.</b> المدرسة هي المسؤولة عن دراستك كلها، ومنها الستاج ({a(MUST, "Rijksoverheid")}). اطلب مساعدة مكتوبة من الـ stagebegeleider، واسأل إذا عندهم «stagematching» يعني المدرسة بتلاقيلك المكان.',
   'كبّر المسافة لـ 50 كم، وجرّب المستوى أو المهنة القريبة.', 'اتصل بالتلفون أو مرّ عالمحل بعد يومين من الرسالة. كتير شركات معترف فيها ما بتنزّل إعلان.',
   f'<b>بتعرف محل أو كراج أو مطعم؟</b> ممكن يصير معترف فيه: {a("#new-company", "الرسالة الجاهزة تحت")}.', f'<b>رفضوك بسبب اسمك أو أصلك أو حجابك؟</b> بلّغ المدرسة أو discriminatie.nl. {a(DISC, "كل الأماكن عند SBB")}.',
   f'إنت مو لحالك: بنوفمبر 2026 كان في 6,252 طالب بدون مكان، وأكتر النقص بالرعاية والتعليم والتقنية ({a(BARO, "SBB")}).'],
  new_h='خلّي شركة بتعرفها تصير Leerbedrijf', new_p=f'الشركة بتقدّم أونلاين عند SBB: فحص سريع، اختيار المهن، الطلب، وبعدها مستشار بيتواصل معها. لازم مكان آمن وشغل بيناسب دراستك وشخص بيشرف عليك ({a(COND, "الشروط")}). ابعت لها هالرسالة:', new_msg=NEW_MSG,
  right_h='حقوقك بالستاج', right=['الستاج ما لازم يكلّفك مصاري: المواصلات وورقة VOG وتياب الشغل على الشركة.', 'لازم عقد ستاج (POK) توقّعه إنت والشركة والمدرسة.', 'المدرسة بتتواصل معك 3 مرات عالأقل بكل ستاج، ومنها مرة بمكان الستاج.', 'بـ BBL إلك عقد شغل وراتب. بـ BOL المكافأة حسب الـ cao تبع القطاع.', f'المصدر: {a(STAGE, "Rijksoverheid")}. عندك شكوى على الشركة؟ {a(COMPL, "SBB")}.'], src=FSRC)),
'nl': dict(home='Home', tools='Praktische tools', src='Officiële bronnen', rev=REV['nl'], all='Alles',
 jobs=dict(name='Mbo-beroepen', h1='Alle mbo-beroepen: {n} opleidingen', title='Alle {n} mbo-beroepen: niveau, loon en kans op stage',
  desc='Alle {n} mbo-opleidingen van KiesMBO op één pagina: wat je doet, niveau, duur, startloon en kans op stage en werk. Met directe link naar stageplaatsen.',
  sum='Typ een beroep of kies een sector en tik erop: duur, loon en baankans, met een knop naar stageplaatsen.',
  q='Zoek een beroep', ph='Bijvoorbeeld: elektricien, kapper', sec='Sector', way='Leerweg', sort='Volgorde', sorts=[('', 'Sector'), ('w', 'Loon'), ('k', 'Stagekans')], more='Bekijk bij KiesMBO', maps='Uitgebreide stappenplannen',
  ex_h='Wat betekenen de cijfers?', ex=['<b>Niveau:</b> van 1 (entree, zonder diploma) tot 4. Met niveau 4 kun je naar het hbo.', '<b>Bol:</b> school met stage. <b>Bbl:</b> meestal 4 dagen werken met contract en loon en 1 dag school.',
   '<b>Startloon:</b> landelijk gemiddeld bruto uurloon na je diploma.', f'<b>Baankans tot 10:</b> 1 is veel meer gediplomeerden dan banen, 10 is veel meer banen dan gediplomeerden ({a(BAAN, "SBB")}).',
   '<b>Kans op stage:</b> het oordeel van SBB voor heel Nederland. In jouw regio kan het anders zijn.', '<b>Diploma uit een ander land?</b> Vraag de school vooraf naar toelating. Meld je voor een voltijdopleiding vóór 1 april aan, dan heb je recht op een plek.'], src=KSRC),
 find=dict(name='Stage vinden', h1='Vind een stage of leerbedrijf bij jou in de buurt', title='Mbo-stage vinden: erkende leerbedrijven in de buurt',
  desc='Kies je beroep en plaats en zie erkende leerbedrijven en ziekenhuizen in de buurt. Met een kant-en-klaar bericht en hulp als je niets vindt.',
  sum='Kies je beroep en plaats. De groene knop opent alle erkende leerbedrijven in de buurt; daaronder staat je bericht klaar.',
  job='Beroep of opleiding', job_ph='Bijvoorbeeld: elektricien', place='Plaats of postcode', place_ph='Rotterdam', km='Afstand', way='Wat zoek je?', res='Jouw resultaat', b_comp='Bekijk erkende leerbedrijven', b_open='Of bekijk plekken die nu open staan',
  msg_h='Je bericht aan het bedrijf', msg_n='Bericht', msg_p='Kopieer de tekst en vul in wat tussen haken [ ] staat.', copy='Kopieer bericht',
  care_h='Ziekenhuizen en praktijken met stageplaatsen', care_n='Zorg', care_p='Elke link opent de afdelingen die SBB heeft erkend. De eerste rij zoekt rond de plaats die je hierboven invult.',
  emp_h='Grote erkende leerbedrijven', emp_n='Grote bedrijven', emp_p='Een erkenning geldt per vestiging voor bepaalde opleidingen. Open het bedrijf en kijk of jouw opleiding erbij staat. Een naam in deze lijst betekent niet dat er nu plek is.',
  stuck_h='Niets gevonden?', stuck=[f'<b>Meld het vandaag bij school.</b> De school is verantwoordelijk voor je hele opleiding, ook voor de stage ({a(MUST, "Rijksoverheid")}). Vraag je stagebegeleider schriftelijk om hulp en vraag of de school aan stagematching doet.',
   'Zoek tot 50 km en probeer een verwante opleiding of een ander niveau.', 'Bel of ga langs, twee dagen na je bericht. Veel erkende bedrijven plaatsen geen vacature.',
   f'<b>Ken je een winkel, garage of restaurant?</b> Het bedrijf kan zelf erkend worden: {a("#new-company", "gebruik het bericht hieronder")}.', f'<b>Afgewezen om je naam, afkomst of hoofddoek?</b> Meld het bij school of discriminatie.nl. {a(DISC, "Alle meldpunten bij SBB")}.',
   f'Je bent niet de enige: in november 2026 zochten 6.252 studenten een plek, vooral in zorg, onderwijs en techniek ({a(BARO, "SBB")}).'],
  new_h='Laat een bedrijf dat je kent leerbedrijf worden', new_p=f'Het bedrijf regelt dit online bij SBB: een quickscan, opleidingen kiezen, aanvragen, en daarna belt een adviseur. Nodig zijn een veilige plek, passend werk en een begeleider ({a(COND, "voorwaarden")}). Stuur dit bericht:', new_msg=NEW_MSG,
  right_h='Je rechten tijdens de stage', right=['Een stage mag je geen geld kosten: reiskosten, VOG en werkkleding betaalt het bedrijf.', 'Er is een praktijkovereenkomst (pok), getekend door jou, het bedrijf en de school.', 'De school heeft minstens 3 keer contact per stage, waarvan 1 keer bij het bedrijf.', 'In de bbl heb je een arbeidscontract en loon. In de bol hangt de vergoeding af van de cao.', f'Bron: {a(STAGE, "Rijksoverheid")}. Een klacht over het bedrijf? {a(COMPL, "SBB")}.'], src=FSRC)),
'en': dict(home='Home', tools='Practical tools', src='Official sources', rev=REV['en'], all='All',
 jobs=dict(name='MBO professions', h1='All Dutch MBO professions: {n} programmes', title='All {n} Dutch MBO professions: level, pay and placements',
  desc='All {n} MBO programmes from KiesMBO in English and Dutch: what you do, level, length, starting pay and your chance of a placement and a job.',
  sum='Type a profession or pick a sector and tap it: length, pay and job chance, with a button to placements.',
  q='Search a profession', ph='For example: electrician, nurse, kapper', sec='Sector', way='Learning route', sort='Order', sorts=[('', 'Sector'), ('w', 'Pay'), ('k', 'Stage')], more='See it on KiesMBO', maps='Detailed roadmaps',
  ex_h='What do the figures mean?', ex=['<b>Level:</b> from 1 (entree, no diploma needed) to 4. Level 4 gives access to hbo.', '<b>BOL:</b> school with a placement. <b>BBL:</b> usually 4 days of work with a contract and pay, and 1 day of school.',
   '<b>Starting pay:</b> national average gross hourly wage after graduating.', f'<b>Job chance out of 10:</b> 1 means far more graduates than jobs, 10 means far more jobs than graduates ({a(BAAN, "SBB")}).',
   '<b>Placement chance:</b> SBB’s view for the whole country. It can differ in your region.', '<b>Diploma from another country?</b> Ask the school about admission first. For a full-time programme, apply before 1 April to have a right to a place.'], src=KSRC),
 find=dict(name='Find a placement', h1='Find an MBO placement or recognised company near you', title='Find an MBO internship (stage) near you in the Netherlands',
  desc='Pick your profession and town and see recognised companies and hospitals near you. With a ready Dutch message and what to do if you find nothing.',
  sum='Pick your profession and town. The green button opens every recognised company nearby; your Dutch message is ready below it.',
  job='Profession', job_ph='For example: electrician', place='Town or postcode', place_ph='Rotterdam', km='Distance', way='What do you need?', res='Your result', b_comp='See recognised companies', b_open='Or see places open right now',
  msg_h='Your message to the company', msg_n='Ready message', msg_p='It says who you are, what you study and why you chose this company. Copy it and fill in the parts in brackets [ ].', copy='Copy message',
  care_h='Hospitals and practices that take trainees', care_n='Health care', care_p='Each link opens the departments recognised by SBB. The first row searches around the town you typed above.',
  emp_h='Large recognised companies', emp_n='Large companies', emp_p='Recognition is per branch and for certain programmes. Open the company and check that yours is listed. A name here does not mean there is a free place now.',
  stuck_h='Found nothing?', stuck=[f'<b>Tell your school today.</b> The school is responsible for your whole programme, including the placement ({a(MUST, "Rijksoverheid")}). Ask your placement supervisor for help in writing, and ask whether the school does “stagematching”, where it finds the place for you.',
   'Search up to 50 km and try a related programme or another level.', 'Call or drop by two days after your message. Many recognised companies never post a vacancy.',
   f'<b>Do you know a shop, garage or restaurant?</b> It can become recognised: {a("#new-company", "use the message below")}.', f'<b>Turned down because of your name, origin or headscarf?</b> Report it to your school or discriminatie.nl. {a(DISC, "All contact points at SBB")}.',
   f'You are not alone: in November 2026, 6,252 students were looking for a place, mostly in care, education and technology ({a(BARO, "SBB")}).'],
  new_h='Help a company you know become recognised', new_p=f'The company applies online at SBB: a quick scan, choosing programmes, the application, and then an adviser gets in touch. It needs a safe workplace, suitable work and someone to supervise you ({a(COND, "conditions")}). Send this message:', new_msg=NEW_MSG,
  right_h='Your rights during a placement', right=['A placement must not cost you money: the company pays travel, the VOG certificate and work clothes.', 'There is a placement agreement (POK) signed by you, the company and the school.', 'The school is in contact at least 3 times per placement, once at the company.', 'In BBL you have an employment contract and pay. In BOL the allowance depends on the collective agreement.', f'Source: {a(STAGE, "Rijksoverheid")}. A complaint about the company? {a(COMPL, "SBB")}.'], src=FSRC)),
}
