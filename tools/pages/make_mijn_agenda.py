"""Build «مواعيدي / Mijn agenda / My Dutch dates»: official Dutch payment days and deadlines, for your own situation, into the phone calendar.

Run: python3 tools/pages/make_mijn_agenda.py
New year: read the pages in SRC again, change PAY and EVENTS, rerun. Logic: assets/mijn-agenda.js. Test: tests/mijn-agenda.test.js.
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(__file__))
from build_page import SITE, page, tool_head  # noqa: E402

P = 'calculators/mijn-agenda.html'
HEAD = ('<link rel="stylesheet" href="/assets/tools.css?v=1"><link rel="stylesheet" href="/assets/tool-app.css?v=2"><link rel="stylesheet" href="/assets/toeslagen-check.css?v=2">'
        '<link rel="stylesheet" href="/assets/mijn-agenda.css?v=1"><script src="/assets/mijn-agenda.js?v=1" defer></script>')
_B = 'https://www.belastingdienst.nl/wps/wcm/connect/nl/'
SRC = {
    'toe': ('Dienst Toeslagen · Betaaldatums toeslagen', _B + 'toeslagen/content/betaaldatums-toeslagen'),
    'toe2': ('Dienst Toeslagen · Tot wanneer kan ik een toeslag aanvragen?', _B + 'toeslagen/content/tot-wanneer-kan-ik-toeslag-aanvragen'),
    'kid': ('SVB · Kinderbijslag: bedragen en betaaldagen', 'https://www.svb.nl/nl/kinderbijslag/bedragen-betaaldagen/bedragen-kinderbijslag'),
    'duo': ('DUO · Betaaldatums', 'https://duo.nl/particulier/betaaldatums.jsp'),
    'aow': ('SVB · Betaling AOW', 'https://www.svb.nl/nl/aow/betaling-aow'),
    'tax': ('Belastingdienst · Wanneer moet mijn aangifte binnen zijn?', _B + 'belastingaangifte/content/wanneer-moet-ik-aangifte-doen'),
}
# who -> official payment days
PAY = {
    'toe': '2027-01-20 2027-02-22 2027-03-22 2027-04-20 2027-05-20 2027-06-21 2027-07-20 2027-08-20 2027-09-20 2027-10-20 2027-11-22 2027-12-20',
    'kid': '2027-01-04 2027-04-01 2027-07-01 2027-10-04',
    'duo': '2027-01-22 2027-02-24 2027-03-24 2027-04-23 2027-05-24 2027-06-24 2027-07-23 2027-08-24 2027-09-24 2027-10-22 2027-11-24 2027-12-22',
    'aow': '2027-01-21 2027-02-23 2027-03-23 2027-04-22 2027-05-24 2027-06-23 2027-07-22 2027-08-23 2027-09-23 2027-10-21 2027-11-23 2027-12-22',
}
PAY_T = {
    'toe': ('بتنزل المرتجعات الضريبية', 'Toeslagen worden betaald', 'Benefits (toeslagen) are paid', 'calculators/toeslagen-check'),
    'kid': ('بتنزل kinderbijslag', 'Kinderbijslag wordt betaald', 'Child benefit (kinderbijslag) is paid', 'articles/kinderbijslag-guide'),
    'duo': ('بتنزل فلوس DUO', 'Studiefinanciering wordt betaald', 'Student finance (DUO) is paid', 'articles/student-finance'),
    'aow': ('بينزل معاش AOW', 'AOW wordt betaald', 'State pension (AOW) is paid', 'articles/aow-aio-pension'),
}
# (day, who, kind: d = last day / s = starts, ar, nl, en, page). who: all, or a chip key. Every date is explained with its source on the linked page.
EVENTS = [
    ('2026-12-31', 'all', 'd', 'آخر يوم لتلغي تأمينك الصحي وتبدّل', 'Laatste dag om je zorgverzekering op te zeggen', 'Last day to cancel your health insurance', 'calculators/zorgverzekering-2027'),
    ('2026-12-31', 'toe', 'd', 'آخر يوم لتطلب مرتجعات سنة 2025', 'Laatste dag om toeslag over 2025 aan te vragen', 'Last day to apply for benefits for 2025', 'articles/year-end-checklist-2026'),
    ('2027-01-04', 'all', 's', 'بيفتح طلب دعم الطاقة (Noodfonds Energie)', 'Aanvragen Noodfonds Energie gaat open', 'Applications for the energy fund open', 'articles/energy-emergency-fund-2027'),
    ('2027-01-05', 'prg', 'd', 'آخر يوم للتسجيل بتدريب Accenture للاجئين بأمستردام (ممكن يسكّر قبل)', 'Laatste dag aanmelden traineeship Accenture voor vluchtelingen in Amsterdam (kan eerder sluiten)', 'Last day to apply for the Accenture traineeship for refugees in Amsterdam (may close earlier)', 'calculators/programmas-werk'),
    ('2027-01-14', 'prg', 's', 'لقاء تعريفي أونلاين: Make IT Work (إعادة تأهيل لشغل IT)', 'Online informatiebijeenkomst Make IT Work (omscholing naar ICT)', 'Online information session Make IT Work (retraining for IT)', 'calculators/programmas-werk'),
    ('2027-01-28', 'prg', 's', 'سوق الشركات بـ Make IT Work', 'Bedrijvenmarkt Make IT Work', 'Company fair Make IT Work', 'calculators/programmas-werk'),
    ('2027-01-15', 'stu', 'd', 'آخر يوم للتسجيل على دراسة numerus fixus بـ Studielink', 'Laatste dag aanmelden voor een numerus-fixusopleiding', 'Last day to apply for a numerus fixus programme', 'articles/hbo-wo-university-newcomers'),
    ('2027-01-25', 'g8', 's', 'بيبلّش امتحان groep 8 (doorstroomtoets)، لـ 12 فبراير', 'Doorstroomtoets groep 8 begint, tot en met 12 februari', 'Primary school test (doorstroomtoets) starts, until 12 February', 'articles/secondary-school-advice-2027'),
    ('2027-01-31', 'all', 'd', 'آخر يوم لتعمل تأمين صحي جديد إذا لغيت القديم قبل رأس السنة', 'Laatste dag voor een nieuwe zorgverzekering als je vóór 1 januari hebt opgezegd', 'Last day for new health insurance if you cancelled before 1 January', 'calculators/zorgverzekering-2027'),
    ('2027-01-31', 'zzp', 'd', 'آخر يوم لإقرار btw عن آخر 3 أشهر من 2026', 'Laatste dag btw-aangifte 4e kwartaal 2026', 'Last day for the VAT return, 4th quarter 2026', 'articles/kvk-zzp-business-netherlands'),
    ('2027-03-01', 'all', 's', 'بيفتح الإقرار الضريبي عن 2026', 'Belastingaangifte over 2026 gaat open', 'Tax return for 2026 opens', 'articles/annual-tax-return-2026'),
    ('2027-03-17', 'all', 's', 'انتخابات المقاطعة ومجلس المياه', 'Verkiezingen provincie en waterschap', 'Elections: province and water board', 'articles/voting-netherlands-march-2027'),
    ('2027-03-24', 'g8', 'd', 'بتاخد النصيحة النهائية للمدرسة الثانوية', 'Definitief schooladvies is uiterlijk vandaag bekend', 'Final secondary school advice is known by today', 'articles/secondary-school-advice-2027'),
    ('2027-03-31', 'g8', 'd', 'آخر يوم بأسبوع التسجيل للمدرسة الثانوية', 'Laatste dag aanmeldweek middelbare school', 'Last day of secondary school enrolment week', 'articles/secondary-school-advice-2027'),
    ('2027-03-31', 'all', 'd', 'قدّم الإقرار لليوم وبيجيك الجواب عادةً قبل 1 يوليو', 'Aangifte vandaag binnen? Dan hoor je meestal vóór 1 juli iets', 'File by today and you usually hear before 1 July', 'articles/annual-tax-return-2026'),
    ('2027-04-01', 'stu', 'd', 'آخر يوم للتسجيل بـ MBO حتى يكون إلك حق بالقبول', 'Laatste dag aanmelden mbo met recht op toelating', 'Last day to enrol in MBO with a right to admission', 'articles/mbo-conditions'),
    ('2027-04-30', 'all', 'd', 'آخر يوم للإقرار الضريبي (أو التاريخ اللي برسالتك)', 'Laatste dag belastingaangifte (of de datum in je brief)', 'Last day for the tax return (or the date in your letter)', 'articles/annual-tax-return-2026'),
    ('2027-04-30', 'zzp', 'd', 'آخر يوم لإقرار btw عن الربع الأول', 'Laatste dag btw-aangifte 1e kwartaal', 'Last day for the VAT return, 1st quarter', 'articles/kvk-zzp-business-netherlands'),
    ('2027-05-01', 'stu', 'd', 'آخر يوم للتسجيل ببكالوريوس HBO أو WO بـ Studielink', 'Laatste dag aanmelden voor een bachelor hbo of wo', 'Last day to apply for an HBO or university bachelor', 'articles/hbo-wo-university-newcomers'),
    ('2027-05-07', 'all', 'd', 'آخر يوم لطلب دعم الطاقة', 'Laatste dag Noodfonds Energie', 'Last day for the energy fund', 'articles/energy-emergency-fund-2027'),
    ('2027-05-12', 'g8', 'd', 'المدرسة الثانوية بتخبرك إذا انقبل ابنك', 'Middelbare school laat uiterlijk vandaag weten of je kind is toegelaten', 'Secondary school tells you by today if your child is admitted', 'articles/secondary-school-advice-2027'),
    ('2027-06-07', 'all', 's', 'تجربة NL-Alert الساعة 12: صوت عالي بالتليفون، لا تخاف', 'NL-Alert test om 12.00 uur', 'NL-Alert test at 12:00: a loud sound on your phone', 'articles/essential-apps-netherlands'),
    ('2027-06-30', 'work', 'd', 'آخر يوم لتاخد أيام العطلة القانونية من 2026', 'Laatste dag voor je wettelijke vakantiedagen van 2026', 'Last day to use your statutory leave from 2026', 'articles/holiday-days-allowance'),
    ('2027-07-01', 'work', 's', 'بيتغيّر الحد الأدنى للأجور: افحص راتبك', 'Nieuw minimumloon: controleer je loonstrook', 'New minimum wage: check your payslip', 'articles/minimum-wage-netherlands'),
    ('2027-07-01', 'rent', 's', 'اليوم المعتاد لزيادة إيجار السكن الاجتماعي (لحد 3.7%)', 'Gebruikelijke dag voor huurverhoging sociale huur (max. 3,7%)', 'Usual day for social rent increases (max. 3.7%)', 'articles/social-housing-sociale-huurwoning'),
    ('2027-07-31', 'zzp', 'd', 'آخر يوم لإقرار btw عن الربع الثاني', 'Laatste dag btw-aangifte 2e kwartaal', 'Last day for the VAT return, 2nd quarter', 'articles/kvk-zzp-business-netherlands'),
    ('2027-10-31', 'zzp', 'd', 'آخر يوم لإقرار btw عن الربع الثالث', 'Laatste dag btw-aangifte 3e kwartaal', 'Last day for the VAT return, 3rd quarter', 'articles/kvk-zzp-business-netherlands'),
    ('2027-12-31', 'toe', 'd', 'آخر يوم لتطلب مرتجعات سنة 2026', 'Laatste dag om toeslag over 2026 aan te vragen', 'Last day to apply for benefits for 2026', 'calculators/toeslagen-check'),
    ('2027-12-31', 'all', 'd', 'آخر يوم لتلغي تأمينك الصحي وتبدّل', 'Laatste dag om je zorgverzekering op te zeggen', 'Last day to cancel your health insurance', 'articles/health-insurance-newcomers'),
]
CHIPS = [('toe', 'مرتجعات ضريبية', 'Toeslagen', 'Benefits (toeslagen)'), ('kid', 'أولاد', 'Kinderen', 'Children'), ('g8', 'ولد بـ groep 8', 'Kind in groep 8', 'Child in group 8'),
         ('prg', 'عم دوّر شغل', 'Op zoek naar werk', 'Looking for work'), ('work', 'موظف', 'In loondienst', 'Employee'), ('zzp', 'شغل حر', 'Zzp', 'Self-employed'), ('stu', 'بدي أدرس', 'Ik ga studeren', 'Going to study'),
         ('duo', 'فلوس DUO', 'Studiefinanciering', 'Student finance'), ('rent', 'مستأجر', 'Huurwoning', 'Renting'), ('aow', 'تقاعد AOW', 'AOW', 'State pension')]
ON = ['toe', 'kid', 'work', 'rent']
# own date -> reminders: (key, label, [(months, days, ar, nl, en, page)]); the offset counts from the date the visitor fills in
OWN = [
    ('permit', ('إقامتي بتخلص بـ', 'Mijn verblijfsvergunning verloopt op', 'My residence permit expires on'),
     [(-3, 0, 'جهّز تجديد الإقامة: قدّم قبل ما تخلص', 'Regel je verblijfsvergunning: aanvragen vóór hij verloopt', 'Arrange your residence permit: apply before it expires', 'calculators/permanent-residence-check'),
      (0, 0, 'إقامتك بتخلص اليوم', 'Je verblijfsvergunning verloopt vandaag', 'Your residence permit expires today', 'calculators/aanvraag-versturen')]),
    ('pass', ('جوازي أو هويتي بتخلص بـ', 'Mijn paspoort of ID verloopt op', 'My passport or ID expires on'),
     [(-2, 0, 'احجز بالبلدية لجواز أو هوية جديدة', 'Maak een afspraak voor een nieuw paspoort of ID', 'Book an appointment for a new passport or ID', 'articles/passport-id-refugee-travel-document')]),
    ('lic', ('رخصة القيادة بتخلص بـ', 'Mijn rijbewijs verloopt op', 'My driving licence expires on'),
     [(-2, 0, 'جدّد رخصة القيادة', 'Verleng je rijbewijs', 'Renew your driving licence', 'articles/renew-manage-driving-licence')]),
    ('apk', ('فحص السيارة (APK) بيخلص بـ', 'Mijn APK verloopt op', 'My car’s APK expires on'),
     [(-2, 0, 'من اليوم فيك تعمل APK وبيضل نفس التاريخ', 'Vanaf vandaag kun je APK doen met behoud van je datum', 'From today you can do the APK and keep your date', 'calculators/kenteken-check'),
      (0, -14, 'باقي أسبوعين على APK', 'Nog 2 weken voor je APK', '2 weeks left for your APK', 'calculators/kenteken-check')]),
    ('job', ('عقد شغلي بيخلص بـ', 'Mijn arbeidscontract stopt op', 'My work contract ends on'),
     [(-1, 0, 'لليوم لازم يخبرك صاحب العمل كتابةً إذا بيجدد (عقد 6 أشهر أو أكتر)', 'Uiterlijk vandaag laat je werkgever schriftelijk weten of je blijft (contract van 6 maanden of langer)', 'By today your employer must tell you in writing if you can stay (contract of 6 months or more)', 'articles/employment-contracts-labor-law-2026'),
      (0, -6, 'من هالأسبوع فيك تطلب إعانة البطالة WW إذا ما تجدد', 'Vanaf deze week kun je WW aanvragen als je contract stopt', 'From this week you can apply for WW if your contract ends', 'articles/unemployment-benefit-ww')]),
    ('ene', ('عقد الكهربا أو النت بيخلص بـ', 'Mijn energie- of internetcontract stopt op', 'My energy or internet contract ends on'),
     [(-1, 0, 'قارن وبدّل عقد الكهربا أو النت', 'Vergelijk en stap over', 'Compare and switch', 'calculators/energiecontract-vergelijken')]),
    ('b18', ('ابني أو بنتي بيصير عمره 18 بـ', 'Mijn kind wordt 18 op', 'My child turns 18 on'),
     [(-3, 0, 'قدّموا لـ DUO وافتحوا حساب بنك باسمه', 'Vraag DUO aan en open een eigen bankrekening', 'Apply to DUO and open a bank account in their name', 'articles/turning-18-checklist'),
      (0, 0, 'صار 18: تأمين صحي باسمه وzorgtoeslag', '18 jaar: eigen zorgverzekering en zorgtoeslag', 'Turns 18: own health insurance and zorgtoeslag', 'articles/turning-18-checklist')]),
]
I = {'ar': 0, 'nl': 1, 'en': 2}
T = {
    'ar': dict(home='/', home_t='الرئيسية', tools='/tools.html', tools_t='الأدوات', pre='', name='مواعيدي', title='مواعيدي 2027: إيمتى بتنزل المرتجعات وآخر المواعيد',
               h1='مواعيدي بهولندا 2027', desc='إيمتى بتنزل المرتجعات الضريبية وkinderbijslag وDUO وAOW بـ 2027، وآخر يوم للضريبة والتأمين والدراسة. اختار وضعك وضيفها لتقويم تليفونك بضغطة.',
               sum='اختار شو بيخصّك، وبتشوف فوراً <b>أقرب موعد</b> وكل مواعيد السنة: إيمتى بتنزل الفلوس وإيمتى آخر يوم. وبضغطة وحدة بتنضاف لتقويم تليفونك.',
               nav=[('#pay', 'إيمتى بتنزل الفلوس؟'), ('#faq', 'أسئلة'), ('#sources', 'المصادر')], form='شو بيخصّك؟', own='مواعيد إلك إنت (اختياري)', own_s='اكتب التاريخ، ومنذكّرك قبل بوقت كافي.',
               priv='اختياراتك بتنحفظ بتليفونك بس. ما منبعت ولا منخزّن شي.',
               j=dict(next='أقرب موعد', today='اليوم', tomorrow='بكرا', two='بعد يومين', few='بعد # أيام', inn='بعد # يوم', add='ضيفهم لتقويم تليفوني', added='نزل الملف: افتحه وبتنضاف المواعيد ✓', all='كل المواعيد', d='موعد نهائي', s='بيبلّش', p='دفعة', o='موعدك', more='شو أعمل؟', none='اختار شي من فوق.'),
               pay_h='إيمتى بتنزل الفلوس بـ 2027؟', pay_i='هي التواريخ الرسمية. الساعة بتختلف من بنك لبنك. إذا ما نزلت لنهاية اليوم، استنى لبكرا وبعدين اتصل بالجهة.', th=['الشهر', 'المرتجعات الضريبية', 'DUO', 'AOW'], kid='<b>Kinderbijslag</b> بتنزل 4 مرات بالسنة:',
               month='يناير فبراير مارس أبريل مايو يونيو يوليو أغسطس سبتمبر أكتوبر نوفمبر ديسمبر'.split(),
               toe_note='دفعة المرتجعات بتكون عن الشهر اللي بعده: دفعة 20 يناير هي عن فبراير.',
               faq_h='أسئلة شائعة', faq=[
                   ('إيمتى بتنزل zorgtoeslag وhuurtoeslag؟', 'بنفس اليوم، تقريباً يوم 20 من كل شهر وعن الشهر اللي بعده. إذا 20 وقع سبت أو أحد بتنزل يوم الاثنين. التواريخ كلها بالجدول.'),
                   ('كيف بضيف المواعيد لتقويم الآيفون أو الأندرويد؟', 'اضغط الزر الأخضر، افتح الملف اللي نزل، واختار «إضافة الكل». آخر المواعيد بتذكّرك قبل أسبوع وقبل يوم.'),
                   ('غيّرت شي، كيف بحدّث التقويم؟', 'اضغط الزر مرة تانية. الموعد نفسه إله نفس الرقم، وأغلب التقاويم بتحدّثه وما بتكرره.'),
                   ('وصلتني رسالة فيها موعد، وين بحسبه؟', 'بأداة <a href="/calculators/brief-ontvangen.html">وصلتني رسالة</a>: بتعطيك آخر يوم ورد جاهز بالهولندي.')],
               src_h='المصادر الرسمية', src_i='التواريخ مأخوذة من هالصفحات الرسمية، وقُرئت بـ 25 ديسمبر 2026. باقي المواعيد مصدرها مذكور بصفحة كل موعد.',
               rev='مراجعة الناشر أحمد الزعبي، والأرقام مأخوذة من المصادر الرسمية المذكورة في الصفحة.', disc='إذا رسالتك فيها تاريخ تاني، التزم باللي برسالتك.'),
    'nl': dict(home='/nl/', home_t='Home', tools='/nl/tools.html', tools_t='Hulpmiddelen', pre='/nl', name='Mijn agenda', title='Betaaldatums 2027 en deadlines in je agenda',
               h1='Mijn agenda 2027: betaaldagen en deadlines', desc='Wanneer krijg je toeslagen, kinderbijslag, DUO en AOW in 2027? En wanneer is de laatste dag voor je aangifte, zorgverzekering en school? Zet alles in je agenda.',
               sum='Kies wat voor jou geldt. Je ziet meteen de <b>eerstvolgende datum</b> en alle dagen van het jaar: wanneer er geld komt en wat de laatste dag is. Zet ze met één klik in je telefoon.',
               nav=[('#pay', 'Wanneer komt het geld?'), ('#faq', 'Vragen'), ('#sources', 'Bronnen')], form='Wat geldt voor jou?', own='Je eigen data (niet verplicht)', own_s='Vul de datum in. Je krijgt op tijd een herinnering.',
               priv='Je keuzes blijven op je eigen telefoon. We versturen en bewaren niets.',
               j=dict(next='Eerstvolgende datum', today='vandaag', tomorrow='morgen', inn='over # dagen', add='Zet ze in mijn agenda', added='Open het bestand en voeg de data toe ✓', all='Alle data', d='Deadline', s='Begint', p='Betaling', o='Jouw datum', more='Wat moet ik doen?', none='Kies hierboven iets.'),
               pay_h='Wanneer komt het geld in 2027?', pay_i='Dit zijn de officiële datums. Het tijdstip verschilt per bank. Staat het er aan het eind van de dag niet, wacht dan tot morgen en bel daarna de instantie.', th=['Maand', 'Toeslagen', 'DUO', 'AOW'], kid='<b>Kinderbijslag</b> komt 4 keer per jaar:',
               month='januari februari maart april mei juni juli augustus september oktober november december'.split(),
               toe_note='Toeslag is voor de maand erna: de betaling van 20 januari is voor februari.',
               faq_h='Veelgestelde vragen', faq=[
                   ('Wanneer worden zorgtoeslag en huurtoeslag betaald?', 'Op dezelfde dag, rond de 20e van de maand en voor de maand erna. Valt de 20e in het weekend, dan is het maandag. Alle datums staan in de tabel.'),
                   ('Hoe zet ik de data in mijn iPhone of Android?', 'Klik op de groene knop, open het bestand en kies ‘alles toevoegen’. Bij een laatste dag krijg je een week en een dag van tevoren een melding.'),
                   ('Ik heb iets veranderd. Hoe werk ik mijn agenda bij?', 'Klik nog een keer op de knop. Dezelfde datum heeft hetzelfde nummer, dus de meeste agenda’s werken hem bij en maken geen dubbele.'),
                   ('Ik kreeg een brief met een termijn.', 'Gebruik <a href="/nl/calculators/brief-ontvangen.html">Brief ontvangen</a>: je ziet de laatste dag en krijgt een antwoord.')],
               src_h='Bronnen', src_i='De datums komen van deze officiële pagina’s, gelezen op 25 december 2026. Bij de andere data staat de bron op de pagina waar je naartoe klikt.',
               rev='Gecontroleerd door de uitgever Ahmad Alzoubi. De cijfers komen uit de officiële bronnen op deze pagina.', disc='Staat er in je eigen brief een andere datum? Dan geldt die.'),
    'en': dict(home='/en/', home_t='Home', tools='/en/tools.html', tools_t='Tools', pre='/en', name='My Dutch dates', title='Dutch payment dates 2027 and deadlines',
               h1='My Dutch dates 2027: payments and deadlines', desc='When are toeslagen, child benefit, DUO and AOW paid in 2027, and what is the last day for your tax return, health insurance and school? Add them all to your calendar.',
               sum='Choose what applies to you. You see the <b>next date</b> at once, and every day of the year that matters: when money comes in and when a deadline ends. One click puts them in your phone.',
               nav=[('#pay', 'When is money paid?'), ('#faq', 'Questions'), ('#sources', 'Sources')], form='What applies to you?', own='Your own dates (optional)', own_s='Fill in the date and you get a reminder in time.',
               priv='Your choices stay on your own phone. We send and store nothing.',
               j=dict(next='Next date', today='today', tomorrow='tomorrow', inn='in # days', add='Add them to my calendar', added='Open the file to add the dates ✓', all='All dates', d='Deadline', s='Starts', p='Payment', o='Your date', more='What should I do?', none='Choose something above.'),
               pay_h='When is money paid in 2027?', pay_i='These are the official dates. The time of day differs per bank. If nothing has arrived by the end of the day, wait until tomorrow and then call the organisation.', th=['Month', 'Benefits (toeslagen)', 'DUO', 'AOW'], kid='<b>Child benefit (kinderbijslag)</b> comes 4 times a year:',
               month='January February March April May June July August September October November December'.split(),
               toe_note='Toeslagen are for the month after: the payment of 20 January is for February.',
               faq_h='Frequently asked questions', faq=[
                   ('When are zorgtoeslag and huurtoeslag paid?', 'On the same day, around the 20th of the month and for the month after. If the 20th falls at the weekend, it is Monday. All dates are in the table.'),
                   ('How do I add the dates to my iPhone or Android?', 'Click the green button, open the file and choose “add all”. For a last day you get a reminder a week and a day before.'),
                   ('I changed something. How do I update my calendar?', 'Click the button again. The same date keeps the same number, so most calendars update it and do not make a copy.'),
                   ('I got a letter with a deadline.', 'Use <a href="/en/calculators/brief-ontvangen.html">I got a letter</a>: you see the last day and get a ready reply.')],
               src_h='Official sources', src_i='The dates come from these official pages, read on 25 December 2026. For the other dates, the source is on the page you click through to.',
               rev='Reviewed by the publisher Ahmad Alzoubi. The figures come from the official sources on this page.', disc='Does your own letter give another date? Then that one counts.'),
}


def rows(lang):
    """Every event for the script: [day, who, kind, text, page]."""
    i, pre = I[lang], T[lang]['pre']
    out = [[d, w, k, x[i], f'{pre}/{p}.html'] for d, w, k, *x, p in EVENTS]
    out += [[d, w, 'p', PAY_T[w][i], f'{pre}/{PAY_T[w][3]}.html'] for w in PAY for d in PAY[w].split()]
    return sorted(out, key=lambda r: r[0])


def build(lang):
    L, i = T[lang], I[lang]
    path = (L['pre'] + '/' + P).lstrip('/')
    url = f'{SITE}/{path}'
    chips = ''.join(f'<label><input type="checkbox" value="{c[0]}"{" checked" if c[0] in ON else ""}><span>{c[i + 1]}</span></label>' for c in CHIPS)
    own = ''.join(f'<div><label for="ma-{k}">{t[i]}</label><input class="ma-in" id="ma-{k}" data-own="{k}" type="date" min="2026-12-25" max="2040-12-31"></div>' for k, t, _ in OWN)
    data = dict(L['j'], rows=rows(lang), month=L['month'], own={k: [[m, d, x[i], f'{L["pre"]}/{x[3]}.html'] for m, d, *x in r] for k, _, r in OWN}, cal=L['name'])
    day = lambda who, m: next((str(int(d[8:])) for d in PAY[who].split() if d[:7] == f'2027-{m:02d}'), '')
    table = ''.join(f'<tr><th scope="row">{L["month"][m - 1]}</th>' + ''.join(f'<td>{day(w, m)}</td>' for w in ('toe', 'duo', 'aow')) + '</tr>' for m in range(1, 13))
    sep = '، ' if lang == 'ar' else ', '
    kid = sep.join(f'{int(d[8:])} {L["month"][int(d[5:7]) - 1]}' for d in PAY['kid'].split())
    main = (f'<main id="content" class="wrap"><nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="{L["home"]}"><span>{L["home_t"]}</span></a></li><li><a href="{L["tools"]}"><span>{L["tools_t"]}</span></a></li>'
            f'<li aria-current="page"><span>{L["name"]}</span></li></ol></nav><article class="reader">' + tool_head(L['name'], 'gi-calendar', '#0f5c4a', L['h1'], L['sum'], L['nav']) +
            f'<section class="tool-section"><h2 class="tc-sr">{L["form"]}</h2><div id="tc-app" class="ma" hidden><div class="tc-form">'
            f'<fieldset class="tc-q"><legend>{L["form"]}</legend><div class="tc-seg ma-chips">{chips}</div><small>{L["priv"]}</small></fieldset>'
            f'<details class="ma-own"><summary>{L["own"]}</summary><p><small>{L["own_s"]}</small></p><div class="ma-grid">{own}</div></details></div>'
            f'<div class="ma-res"><div class="ma-next" aria-live="polite"></div><button type="button" class="ma-add">{L["j"]["add"]}</button><p class="ma-ok" role="status"></p><h2 class="ma-h">{L["j"]["all"]} <small></small></h2><div class="ma-list"></div></div></div>'
            f'<p class="tc-disc">{L["disc"]}</p></section>'
            f'<section id="pay"><h2>{L["pay_h"]}</h2><p>{L["pay_i"]}</p><div class="table-scroll"><table class="ma-t"><thead><tr>{"".join(f"""<th scope="col">{x}</th>""" for x in L["th"])}</tr></thead><tbody>{table}</tbody></table></div><p>{L["toe_note"]}</p><p>{L["kid"]} {kid}.</p></section>'
            f'<section id="faq"><h2>{L["faq_h"]}</h2>{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in L["faq"])}</section>'
            f'<section id="sources"><h2>{L["src_h"]}</h2><p>{L["src_i"]}</p><ul>{"".join(f"""<li><a href="{u}" rel="noopener" target="_blank" lang="nl"><bdi>{x}</bdi></a></li>""" for x, u in SRC.values())}</ul></section>'
            f'<p class="muted"><span>{L["rev"]}</span></p></article><script type="application/json" id="ma-data">{json.dumps(data, ensure_ascii=False).replace("</", "<" + chr(92) + "/")}</script></main>')
    import re
    plain = lambda x: re.sub(r'<[^>]+>', '', x)
    ld = [{'@context': 'https://schema.org', '@type': 'WebApplication', 'name': L['h1'], 'url': url, 'description': L['desc'], 'inLanguage': lang, 'applicationCategory': 'UtilitiesApplication', 'operatingSystem': 'Any',
           'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'EUR'}},
          {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': plain(a)}} for q, a in L['faq']]},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': n + 1, 'name': a, 'item': b} for n, (a, b) in
           enumerate([(L['home_t'], SITE + L['home']), (L['tools_t'], SITE + L['tools']), (L['name'], url)])]}]
    return page(lang=lang, path=path, twin='nl/' + P if lang == 'ar' else P, title=L['title'], desc=L['desc'], main=main, head_extra=HEAD, jsonld=ld, en='en/' + P)


if __name__ == '__main__':
    for lang in T:
        print(build(lang))
    home = {lang: [[r[0], r[3]] for r in rows(lang) if r[1] in ('all', 'toe', 'kid')] for lang in T}  # next date on the home page
    with open(os.path.join(os.path.dirname(__file__), '../../assets/mijn-agenda.json'), 'w', encoding='utf-8') as f:
        json.dump(home, f, ensure_ascii=False, separators=(',', ':'))
