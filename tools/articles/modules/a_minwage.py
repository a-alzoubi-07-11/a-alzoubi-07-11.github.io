from a_student_finance import T
SLUG='minimum-wage-netherlands'
SRC=[('Rijksoverheid · Bedragen minimumloon 2026','https://www.rijksoverheid.nl/themas/werk/minimumloon/bedragen-minimumloon/bedragen-minimumloon-2026'),
('Government.nl · Minimum wage amounts','https://www.government.nl/themes/work/minimum-wage/minimum-wage-amounts'),
('Rijksoverheid · Bedragen minimumloon bbl-opleiding 2026','https://www.rijksoverheid.nl/themas/werk/minimumloon/bedragen-minimumloon-bbl-opleiding/bedragen-minimumloon-bbl-2026'),
('Rijksoverheid · Hoger minimumjeugdloon vanaf 2027 (17-04-2026)','https://www.rijksoverheid.nl/actueel/nieuws/2026/04/17/hoger-minimumjeugdloon-vanaf-2027')]
YOUTH=[['21+','14.71','14.99'],['20','11.77','11.99'],['19','8.83','8.99'],['18','7.36','7.50'],['17','5.81','5.92'],['16','5.07','5.17'],['15','4.41','4.50']]
BBL=[['21+','14.71','14.99'],['20','9.05','9.22'],['19','7.72','7.87'],['18','6.69','6.82'],['17','5.81','5.92'],['16','5.07','5.17'],['15','4.41','4.50']]
def nl(rows): return [[r[0],r[1].replace('.',','),r[2].replace('.',',')] for r in rows]
AR=dict(title='الحد الأدنى للأجر في هولندا 2026: الأجر الساعي حسب العمر، وكيف تحسب راتبك الشهري',
crumb='الحد الأدنى للأجر',
seo_title='الحد الأدنى للأجر minimumloon 2026',
desc='الحد الأدنى للأجر minimumloon في هولندا من 1 يوليو 2026: 14.99 يورو إجمالي للساعة لمن عمره 21+، مع جدول الأعمار وBBL وتحويله إلى راتب شهري.',
summary='<ol><li>منذ 1 يناير 2024 الحد الأدنى <strong>بالساعة</strong> فقط؛ لم يعد هناك حد أدنى شهري أو أسبوعي أو يومي ثابت.</li><li>من <strong>1 يوليو 2026</strong>: <strong>14.99 يورو إجمالي للساعة</strong> لمن هم 21 سنة فأكثر (14.71 من 1 يناير 2026).</li><li>من هم دون 21 يأخذون نسبة تتوقف على العمر؛ وطلاب <strong>BBL</strong> لهم جدول أدنى خاص حتى نهاية 2026.</li><li>الراتب الشهري = الأجر الساعي × عدد ساعات العمل الرسمية، فقد يختلف من شهر لآخر.</li><li>الأرقام <strong>إجمالية قبل الضريبة</strong>؛ ما يصلك صافياً أقل (<a href="/articles/dutch-payslip-explained.html">شرح قسيمة الراتب</a>).</li></ol>',
body=(
'<h2 id="amounts">الأرقام الحالية</h2><p>الأجر الأدنى القانوني هو المبلغ <strong>الإجمالي قبل الضريبة</strong> الذي يجب أن يُدفع لكل ساعة عمل. يتغير مرتين في السنة (1 يناير و1 يوليو). هذه أرقام الحكومة الهولندية:</p>'
+T(YOUTH,['العمر','من 1 يناير 2026 (يورو/ساعة)','من 1 يوليو 2026 (يورو/ساعة)'])
+'<p>كل من بلغ 15 سنة فأكثر يجب أن يُدفع له على الأقل الحد الأدنى المطبّق على عمره. من يبلغ 21 يستحق الرقم الكامل.</p>'
'<h2 id="monthly">كيف أحوّله إلى راتب أسبوعي أو شهري؟</h2><p>لا يوجد رقم شهري رسمي ثابت. الراتب يتبع <strong>ساعات العمل الرسمية</strong>، وهي تشمل ساعات العمل الفعلية وساعات الإجازة المأخوذة وساعات المرض المدفوعة. لذلك قد تختلف من شهر لآخر لأن بعض الأشهر فيها أيام عمل أكثر. وإن اتفقتَ مع صاحب العمل على عدد ثابت من الساعات أسبوعياً فيمكن الاتفاق على راتب شهري ثابت.</p>'
'<p>تقدير تقريبي لمن عمره 21+ (من 1 يوليو 2026): الأجر الساعي × ساعات الأسبوع × 52 ÷ 12.</p>'
+T([['32 ساعة','14.99 × 32 × 52 ÷ 12','≈ 2,078.6'],['36 ساعة','14.99 × 36 × 52 ÷ 12','≈ 2,338.4'],['38 ساعة','14.99 × 38 × 52 ÷ 12','≈ 2,468.4'],['40 ساعة','14.99 × 40 × 52 ÷ 12','≈ 2,598.3']],['ساعات الأسبوع','الحساب','إجمالي شهري تقريبي (يورو)'])
+'<ul><li>هذه <strong>أدنى حد</strong>؛ كثير من العقود الجماعية (CAO) تدفع أكثر.</li><li>الأرقام تقديرية: تحتسب شهراً متوسطاً، وراتبك الفعلي يتبع احتساب صاحب العمل.</li><li>الحد الأدنى لا يشمل عادة <strong>بدل العطلة</strong> (يُدفع عادة 8% إضافة)، فاقرأ عقدك أو CAO لتتأكد.</li><li>إن كنت تخطط للمّ شمل شريكك فهناك شرط دخل خاص بذلك؛ راجع <a href="/articles/family-reunification-mvv-ind.html">دليل لمّ شمل الشريك</a>.</li></ul>'
'<h2 id="youth">الشباب وطلاب BBL</h2><p>طلاب مسار <strong>BBL</strong> (دراسة مع عمل، انظر <a href="/articles/bol-bbl-comparison.html">BOL أم BBL</a>) يطبّق عليهم جدول أدنى خاص حتى نهاية 2026:</p>'
+T(BBL,['العمر','BBL من 1 يناير 2026','BBL من 1 يوليو 2026'])
+'<p>مثلاً من عمره 20 سنة: الحد العام 11.99 يورو/ساعة، لكن في BBL 9.22 يورو/ساعة. <strong>تنبيه:</strong> إن كنت طالب BBL فتحقق من أن جدولك هو المطبّق على عقدك.</p>'
'<h2 id="2027">ما الذي سيتغير في 2027؟</h2><p>أعلنت الحكومة في 17 أبريل 2026 رفع الحد الأدنى للشباب من 16 إلى 20 سنة <strong>اعتباراً من 1 يناير 2027</strong>. النسب الحالية والجديدة من الأجر الكامل:</p>'
+T([['20','80%','87.5%'],['19','60%','75%'],['18','50%','62.5%'],['17','39.5%','50%'],['16','34.5%','40%'],['15','30%','30% (بلا تغيير)']],['العمر','النسبة الحالية','بعد الرفع'])
+'<p>وأعلنت أيضاً أن الحد الأدنى لطلاب BBL يُساوى بالحد العام للشباب. هذه خطط معلنة؛ راجع صفحة الحكومة عند اقتراب الموعد قبل الاعتماد على أرقام 2027.</p>'
'<h2 id="check">كيف تتحقق من راتبك؟</h2><ol><li>اقرأ قسيمة الراتب: ابحث عن الأجر الساعي والساعات الرسمية.</li><li>اقسم <strong>الأجر الإجمالي</strong> على الساعات الرسمية وقارن بالجدول حسب عمرك وتاريخ الشهر.</li><li>إن كان الرقم أقل، اسأل صاحب العمل <strong>كتابياً</strong> (بريد إلكتروني) واحتفظ بنسخة.</li><li>إن لم يُصحَّح فاستشر نقابة أو جهة استشارة قانونية؛ والجهة المكلفة بالتفتيش على تطبيق الحد الأدنى هي Inspectie SZW.</li></ol>'
'<h2 id="mistakes">أخطاء شائعة</h2><ul><li><strong>مقارنة الصافي بالحد الأدنى.</strong> الأرقام الرسمية إجمالية.</li><li><strong>الحديث عن حد شهري ثابت.</strong> انتهى هذا منذ 2024.</li><li><strong>نسيان تاريخ التغيير.</strong> الأجر يتغير في يناير ويوليو.</li><li><strong>خلط BBL بالدراسة العادية:</strong> الجدول مختلف.</li><li><strong>الظن أن العقود المرنة لا يحميها الحد الأدنى.</strong> ساعاتك تُدفع بالحد الأدنى على الأقل (<a href="/articles/zero-hours-contract.html">عقد الصفر ساعة</a>، <a href="/articles/temporary-agency-work-rights.html">وكالات التوظيف</a>).</li></ul>'
'<p>للمزيد: <a href="/articles/employment-contracts-labor-law-2026.html">عقود العمل وقانون العمل</a>.</p>'),
faq=[('كم الحد الأدنى للأجر في هولندا اليوم؟','من 1 يوليو 2026: 14.99 يورو إجمالي للساعة لمن عمره 21 سنة فأكثر.'),
('هل يوجد حد أدنى شهري؟','لا. منذ 2024 الحد الأدنى بالساعة فقط، والراتب الشهري يتبع الساعات الرسمية.'),
('ما الأجر لمن عمره 18 سنة؟','7.50 يورو في الساعة من 1 يوليو 2026 (وفق الجدول العام).'),
('هل الرقم قبل الضريبة؟','نعم، إجمالي قبل الضريبة والاشتراكات.'),
('هل سيرتفع حد الشباب؟','أعلنت الحكومة رفعاً اعتباراً من 1 يناير 2027 لمن 16–20 سنة، وتحقق قبل الاعتماد على الأرقام.')],
src_note='أرقام الأجر الساعي ونسب 2027 من موقع الحكومة الهولندية (Rijksoverheid وGovernment.nl)، راجعناها في 4 أكتوبر 2026. المبالغ الشهرية في الجدول حسابات تقريبية منا وليست أرقاماً رسمية.')
NL=dict(title='Minimumloon 2026: minimumuurloon per leeftijd en wat het per maand betekent',
crumb='Minimumloon',
seo_title='Minimumloon 2026: uurloon per leeftijd',
desc='Minimumloon vanaf 1 juli 2026: € 14,99 bruto per uur (21+). Tabellen per leeftijd en voor bbl, omrekening naar maandloon en plannen voor 2027.',
summary='<ol><li>Sinds 1 januari 2024 geldt een minimum <strong>per uur</strong>; er is geen vast minimum maand-, week- of dagloon meer.</li><li>Per <strong>1 juli 2026</strong>: <strong>€ 14,99 bruto per uur</strong> voor 21 jaar en ouder (€ 14,71 vanaf 1 januari 2026).</li><li>Onder de 21 geldt een percentage per leeftijd; voor <strong>bbl</strong>-leerlingen is er tot eind 2026 een eigen, lagere tabel.</li><li>Maandloon = uurloon × officiele arbeidsduur; dat kan per maand verschillen.</li><li>Alle bedragen zijn <strong>bruto</strong> (<a href="/nl/articles/dutch-payslip-explained.html">loonstrook uitgelegd</a>).</li></ol>',
body=(
'<h2 id="amounts">De actuele bedragen</h2><p>Het wettelijk minimumloon is het brutobedrag per uur dat een werkgever minimaal moet betalen. Het wordt twee keer per jaar aangepast (1 januari en 1 juli).</p>'
+T(nl(YOUTH),['Leeftijd','Vanaf 1 januari 2026 (€/uur)','Vanaf 1 juli 2026 (€/uur)'])
+'<p>Iedereen vanaf 15 jaar moet minimaal het uurloon voor zijn leeftijd krijgen. Vanaf 21 jaar geldt het volledige bedrag.</p>'
'<h2 id="monthly">Omrekenen naar week of maand</h2><p>Er is geen officieel vast maandbedrag. Het loon volgt de <strong>officiele arbeidsduur</strong>: gewerkte uren, opgenomen verlofuren en uren ziekte met loondoorbetaling. Die kan per maand verschillen. Is een vast aantal uren per week afgesproken, dan mag een vast maandsalaris worden afgesproken.</p><p>Indicatie voor 21+ (vanaf 1 juli 2026): uurloon × uren per week × 52 ÷ 12.</p>'
+T([['32 uur','14,99 × 32 × 52 ÷ 12','≈ 2.078,6'],['36 uur','14,99 × 36 × 52 ÷ 12','≈ 2.338,4'],['38 uur','14,99 × 38 × 52 ÷ 12','≈ 2.468,4'],['40 uur','14,99 × 40 × 52 ÷ 12','≈ 2.598,3']],['Uren per week','Berekening','Bruto per maand, indicatie (€)'])
+'<ul><li>Dit is het <strong>minimum</strong>; veel cao-s betalen meer.</li><li>Het zijn eigen indicatieve berekeningen met een gemiddelde maand, geen officiele bedragen.</li><li>Vakantiegeld zit normaal gesproken niet in het minimumloon (meestal 8% extra); controleer je contract of cao.</li><li>Wil je je partner naar Nederland halen? Daarvoor geldt een eigen inkomenseis; zie <a href="/nl/articles/family-reunification-mvv-ind.html">gezinshereniging met een partner</a>.</li></ul>'
'<h2 id="youth">Jongeren en bbl</h2><p>Voor leerlingen in de <strong>bbl</strong> (werken en leren, zie <a href="/nl/articles/bol-bbl-comparison.html">bol of bbl</a>) geldt tot eind 2026 een eigen tabel:</p>'
+T(nl(BBL),['Leeftijd','Bbl vanaf 1 januari 2026','Bbl vanaf 1 juli 2026'])
+'<p>Voorbeeld: op je 20e is het algemene minimum € 11,99, maar in de bbl € 9,22 per uur. Controleer dus welke tabel voor jouw contract geldt.</p>'
'<h2 id="2027">Wat verandert er in 2027?</h2><p>Het kabinet maakte op 17 april 2026 bekend dat het minimumjeugdloon voor 16 tot en met 20 jaar <strong>per 1 januari 2027</strong> stijgt. Percentages van het volledige minimumloon:</p>'
+T([['20','80%','87,5%'],['19','60%','75%'],['18','50%','62,5%'],['17','39,5%','50%'],['16','34,5%','40%'],['15','30%','30% (ongewijzigd)']],['Leeftijd','Huidig percentage','Na verhoging'])
+'<p>Ook het bbl-minimumjeugdloon wordt gelijkgetrokken met het reguliere jeugdloon. Dit zijn aangekondigde plannen; controleer de officiele pagina voordat je op bedragen voor 2027 rekent.</p>'
'<h2 id="check">Zo controleer je je loon</h2><ol><li>Bekijk je loonstrook: uurloon en officiele uren.</li><li>Deel het <strong>brutoloon</strong> door de officiele uren en vergelijk met de tabel voor jouw leeftijd en maand.</li><li>Is het lager, vraag het je werkgever <strong>schriftelijk</strong> (e-mail) en bewaar een kopie.</li><li>Wordt het niet hersteld, vraag advies bij een vakbond of juridisch loket; de Inspectie SZW houdt toezicht op de naleving van het minimumloon.</li></ol>'
'<h2 id="mistakes">Veelgemaakte fouten</h2><ul><li><strong>Netto vergelijken met het minimumloon.</strong> De bedragen zijn bruto.</li><li><strong>Uitgaan van een vast maandminimum.</strong> Dat is er sinds 2024 niet meer.</li><li><strong>De wijzigingsdatum vergeten.</strong> Januari en juli.</li><li><strong>Bbl en gewone tabel door elkaar halen.</strong></li><li><strong>Denken dat flexcontracten uitgezonderd zijn.</strong> Elk uur is minimaal het minimumloon (<a href="/nl/articles/zero-hours-contract.html">nulurencontract</a>, <a href="/nl/articles/temporary-agency-work-rights.html">uitzendwerk</a>).</li></ul>'
'<p>Meer: <a href="/nl/articles/employment-contracts-labor-law-2026.html">arbeidscontracten en arbeidsrecht</a>.</p>'),
faq=[('Hoeveel is het minimumloon nu?','Vanaf 1 juli 2026: € 14,99 bruto per uur voor 21 jaar en ouder.'),
('Is er een minimum maandloon?','Nee. Sinds 2024 alleen per uur; het maandloon volgt de officiele uren.'),
('Wat is het minimumloon op 18 jaar?','€ 7,50 per uur vanaf 1 juli 2026 (algemene tabel).'),
('Is het bedrag bruto?','Ja, voor loonheffing en premies.'),
('Gaat het jeugdloon omhoog?','Het kabinet kondigde een verhoging aan per 1 januari 2027 voor 16 tot en met 20 jaar; controleer de actuele cijfers.')],
src_note='Uurbedragen en percentages voor 2027 komen van Rijksoverheid en Government.nl, gecontroleerd op 4 oktober 2026. De maandbedragen in de tabel zijn onze eigen indicatieve berekeningen.')

#deepen-2026-12-17 (Rijksoverheid and Government.nl pages re-read 17-12-2026)
SRC+=[('Rijksoverheid · Bedragen minimumloon 2027','https://www.rijksoverheid.nl/themas/werk/minimumloon/bedragen-minimumloon/bedragen-minimumloon-2027'),
('Rijksoverheid · Bedragen minimumloon bbl-opleiding','https://www.rijksoverheid.nl/themas/werk/minimumloon/bedragen-minimumloon-bbl-opleiding')]
Y27=[['21+','14.99','15.29'],['20','11.99','13.38'],['19','8.99','11.47'],['18','7.50','9.56'],['17','5.92','7.65'],['16','5.17','6.12'],['15','4.50','4.59']]
AR['body']+=('<h2 id="official2027">أرقام 1 يناير 2027 أصبحت رسمية</h2><p>نشرت الحكومة الآن المبالغ الرسمية من <strong>1 يناير 2027</strong> (إجمالي بالساعة). يتأكد فيها رفع حد الشباب الذي أُعلن في أبريل 2026:</p>'
+T(Y27,['العمر','من 1 يوليو 2026 (يورو/ساعة)','من 1 يناير 2027 (يورو/ساعة)'])
+'<ul><li><strong>طلاب BBL:</strong> بحسب صفحة الحكومة، من 1 يناير 2027 يحصل كل طلاب BBL الذين يعملون بعقد عمل على الحد الأدنى العادي لعمرهم. أي ينتهي جدول BBL الخاص الأقل.</li><li>تقدير شهري تقريبي لمن عمره 21+ في 2027 (15.29 × الساعات × 52 ÷ 12): 32 ساعة ≈ 2,120.2، و36 ساعة ≈ 2,385.2، و38 ساعة ≈ 2,517.8، و40 ساعة ≈ 2,650.3 يورو إجمالي. هذه حساباتنا التقريبية، وليست أرقاماً رسمية.</li></ul>'
'<h2 id="examples">أمثلة توضيحية</h2><p><strong>أمثلة توضيحية وليست حالات أشخاص حقيقيين.</strong> كل المبالغ إجمالية وتستعمل الحد الأدنى فقط.</p><ul>'
'<li><strong>عامل عمره 19 يعمل 20 ساعة أسبوعياً:</strong> في النصف الثاني من 2026: ‏8.99 × 20 = <strong>179.80 يورو</strong> في الأسبوع. من 1 يناير 2027: ‏11.47 × 20 = <strong>229.40 يورو</strong>، أي 49.60 يورو أكثر في الأسبوع.</li>'
'<li><strong>موظف عمره 22 بدوام 40 ساعة:</strong> تقريباً 2,598.3 يورو شهرياً في النصف الثاني من 2026، ونحو 2,650.3 يورو من يناير 2027 (تقدير بشهر متوسط).</li>'
'<li><strong>قسيمة راتب يناير 2027 لموظف عمره 25:</strong> إجمالي 1,200 يورو عن 80 ساعة رسمية = 15.00 يورو للساعة. هذا كان كافياً في ديسمبر 2026 (14.99)، لكنه أقل من 15.29 في يناير 2027. اطلب من صاحب العمل كتابياً تصحيح الأجر.</li>'
'<li><strong>طالب BBL عمره 18:</strong> حدّه الآن 6.82 يورو للساعة. من 1 يناير 2027 يصبح الحد العادي لعمره: 9.56 يورو.</li>'
'<li><strong>شاب عمره 15 في عمل صغير:</strong> 4.50 يورو للساعة الآن، و4.59 يورو من 1 يناير 2027.</li></ul>')
AR['faq']+=[
('كم الحد الأدنى للأجر في 2027؟','من 1 يناير 2027: ‏15.29 يورو إجمالي للساعة لمن عمره 21 سنة فأكثر، بحسب صفحة الحكومة.'),
('كم الأجر الأدنى لعمر 18 في 2027؟','‏9.56 يورو للساعة من 1 يناير 2027، بدلاً من 7.50 يورو الآن.'),
('هل تأكد رفع حد الشباب في 2027؟','نعم. الحكومة نشرت مبالغ 1 يناير 2027 الرسمية، مثلاً 13.38 يورو لعمر 20، و11.47 لعمر 19، و6.12 لعمر 16.'),
('أنا طالب BBL، هل يتغير أجري في 2027؟','نعم. من 1 يناير 2027 يحصل كل طالب BBL يعمل بعقد عمل على الحد الأدنى العادي لعمره.'),
('ما الساعات التي تُحسب في الراتب؟','على الأقل: الساعات التي عملتها، وساعات الإجازة التي أخذتها، وساعات المرض المدفوعة. لذلك قد يختلف الراتب من شهر لآخر.'),
('هل يجوز الاتفاق على راتب شهري ثابت؟','نعم، إن اتفقت مع صاحب العمل على عدد ثابت من الساعات أسبوعياً.'),
('من أي عمر ينطبق الحد الأدنى؟','من 15 سنة. كل عامل عمره 15 أو أكثر يجب أن يحصل على الأقل على الحد الأدنى لعمره.'),
('صاحب العمل ما زال يدفع أجر 2026 في يناير 2027، ماذا أفعل؟','قارن أجرك الإجمالي للساعة بجدول 2027، واطلب التصحيح كتابياً واحتفظ بنسخة. إن لم يُصحَّح فاستشر نقابة أو جهة استشارة قانونية.'),
('هل الصافي الذي يصلني هو الحد الأدنى؟','لا. الأرقام الرسمية إجمالية قبل ضريبة الأجر والاشتراكات، والصافي يختلف من شخص لآخر.'),
('لماذا راتبي في فبراير أقل من مارس مع أن أجري الساعي نفسه؟','لأن الراتب يتبع عدد الساعات الرسمية، وبعض الأشهر فيها أيام عمل أكثر من غيرها.')]
AR['src_note']='راجعنا صفحات الحكومة الهولندية (Rijksoverheid وGovernment.nl) عن الحد الأدنى للأجر 2026 و2027 وأجر BBL وخبر 17 أبريل 2026 في 17 ديسمبر 2026. المبالغ الشهرية في الجداول حسابات تقريبية منا وليست أرقاماً رسمية.'
NL['body']+=('<h2 id="official2027">Bedragen per 1 januari 2027 zijn nu officieel</h2><p>De overheid heeft de officiële bedragen per <strong>1 januari 2027</strong> gepubliceerd (bruto per uur). De verhoging van het jeugdloon uit april 2026 is daarmee bevestigd:</p>'
+T(nl(Y27),['Leeftijd','Vanaf 1 juli 2026 (€/uur)','Vanaf 1 januari 2027 (€/uur)'])
+'<ul><li><strong>Bbl-studenten:</strong> volgens de overheid krijgen vanaf 1 januari 2027 alle bbl-studenten die met een arbeidsovereenkomst werken het minimumloon voor hun leeftijd. De aparte, lagere bbl-tabel verdwijnt.</li><li>Indicatie per maand voor 21+ in 2027 (15,29 × uren × 52 ÷ 12): 32 uur ≈ 2.120,2, 36 uur ≈ 2.385,2, 38 uur ≈ 2.517,8 en 40 uur ≈ 2.650,3 euro bruto. Dit zijn onze eigen indicaties, geen officiële bedragen.</li></ul>'
'<h2 id="examples">Rekenvoorbeelden</h2><p><strong>Illustratief, geen echte personen.</strong> Bedragen zijn bruto en gaan uit van het minimum.</p><ul>'
'<li><strong>Werknemer van 19, 20 uur per week:</strong> in de tweede helft van 2026: € 8,99 × 20 = <strong>€ 179,80</strong> per week. Vanaf 1 januari 2027: € 11,47 × 20 = <strong>€ 229,40</strong>, dus € 49,60 per week meer.</li>'
'<li><strong>Werknemer van 22, 40 uur per week:</strong> ongeveer € 2.598,3 per maand in de tweede helft van 2026, en ongeveer € 2.650,3 vanaf januari 2027 (indicatie met een gemiddelde maand).</li>'
'<li><strong>Loonstrook januari 2027, werknemer van 25:</strong> € 1.200 bruto voor 80 officiële uren = € 15,00 per uur. In december 2026 was dat genoeg (€ 14,99), maar in januari 2027 is het minder dan € 15,29. Vraag je werkgever schriftelijk om correctie.</li>'
'<li><strong>Bbl-student van 18:</strong> nu minimaal € 6,82 per uur. Vanaf 1 januari 2027 het gewone minimum voor zijn leeftijd: € 9,56.</li>'
'<li><strong>Scholier van 15 met een bijbaan:</strong> nu € 4,50 per uur, vanaf 1 januari 2027 € 4,59.</li></ul>')
NL['faq']+=[
('Hoeveel is het minimumloon in 2027?','Vanaf 1 januari 2027: € 15,29 bruto per uur voor 21 jaar en ouder, volgens de overheid.'),
('Wat is het minimumloon op 18 jaar in 2027?','€ 9,56 per uur vanaf 1 januari 2027, in plaats van € 7,50 nu.'),
('Is de verhoging van het jeugdloon in 2027 zeker?','Ja. De overheid heeft de officiële bedragen per 1 januari 2027 gepubliceerd, bijvoorbeeld € 13,38 op 20, € 11,47 op 19 en € 6,12 op 16 jaar.'),
('Ik ben bbl-student. Verandert mijn loon in 2027?','Ja. Vanaf 1 januari 2027 krijgt elke bbl-student met een arbeidsovereenkomst het gewone minimumloon voor zijn leeftijd.'),
('Welke uren tellen mee voor mijn loon?','In elk geval gewerkte uren, opgenomen verlofuren en uren ziekte met loondoorbetaling. Daarom kan je loon per maand verschillen.'),
('Mag ik een vast maandsalaris afspreken?','Ja, als je met je werkgever een vast aantal uren per week hebt afgesproken.'),
('Vanaf welke leeftijd geldt het minimumloon?','Vanaf 15 jaar. Iedere werknemer vanaf 15 jaar krijgt minimaal het minimumloon voor zijn leeftijd.'),
('Mijn werkgever betaalt in januari 2027 nog het bedrag van 2026. Wat nu?','Vergelijk je bruto uurloon met de tabel voor 2027, vraag schriftelijk om correctie en bewaar een kopie. Wordt het niet hersteld, vraag dan advies bij een vakbond of juridisch loket.'),
('Is het netto bedrag dat ik krijg het minimumloon?','Nee. De officiële bedragen zijn bruto, vóór loonheffing en premies; het nettobedrag verschilt per persoon.'),
('Waarom is mijn loon in februari lager dan in maart bij hetzelfde uurloon?','Omdat je loon het aantal officiële uren volgt, en de ene maand meer werkdagen heeft dan de andere.')]
NL['src_note']='Pagina’s van de Rijksoverheid en Government.nl over het minimumloon 2026 en 2027, het bbl-minimumloon en het nieuwsbericht van 17 april 2026 opnieuw geraadpleegd op 17 december 2026. De maandbedragen in de tabellen zijn onze eigen indicatieve berekeningen.'
