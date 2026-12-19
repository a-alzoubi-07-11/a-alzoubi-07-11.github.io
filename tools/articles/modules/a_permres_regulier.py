from a_student_finance import T
from infog import FIG
SLUG='permanent-residence-regular-route'
SRC=[('IND · Verblijfsvergunning onbepaalde tijd aanvragen (regulier)','https://ind.nl/nl/vervangen-verlengen-vernieuwen-en-wijzigen/onbepaalde-tijd/verblijfsvergunning-onbepaalde-tijd-aanvragen'),
('IND · Verblijfsvergunning EU-langdurig ingezetene','https://ind.nl/nl/verblijfsvergunningen/langdurig-ingezetene-eu/verblijfsvergunning-eu-langdurig-ingezetene'),
('IND · Tijdelijke en niet-tijdelijke verblijfsdoelen','https://ind.nl/nl/tijdelijke-en-niet-tijdelijke-verblijfsdoelen'),
('IND · Uitzonderingen 5 jaar verblijf bij onbepaalde tijd','https://ind.nl/nl/uitzonderingen-5-jaar-verblijf-bij-onbepaalde-tijd'),
('IND · Inkomenseisen: zelfstandig, duurzaam en voldoende inkomen','https://ind.nl/nl/zelfstandig-duurzaam-en-voldoende-inkomen'),
('IND · Inkomenseisen normbedragen','https://ind.nl/nl/inkomenseisen-normbedragen'),
('IND · Aanvraagformulier 6009 (EU-langdurig of regulier onbepaalde tijd)','https://ind.nl/nl/formulieren/6009.pdf'),
('IND · Inburgering bij sterkere verblijfsvergunning','https://ind.nl/nl/met-een-verblijfsvergunning-wonen-in-nederland/inburgering-bij-sterkere-verblijfsvergunning'),
('IND · Leges: kosten van een aanvraag','https://ind.nl/nl/leges-kosten-van-een-aanvraag')]

AR=dict(title='الإقامة الدائمة لأصحاب الإقامة العادية (regulier) 2026: الأوروبية أم regulier onbepaalde tijd؟',
seo_title='الإقامة الدائمة لأصحاب إقامة regulier 2026',
crumb='الإقامة الدائمة: regulier',
desc='لأصحاب إقامة الشريك أو العمل أو kennismigrant: الفرق بين EU-langdurig ingezetene وregulier onbepaalde tijd، الإعفاءات من شرط الدخل، الاستمارة 6009 وملاحقها.',
summary='<ol><li>إن كان غرض إقامتك <strong>غير مؤقت</strong> (شريك، عائلة، عمل، kennismigrant، عمل حر، Chavez…) فلك مساران بعد <strong>5 سنوات</strong>: <strong>EU-langdurig ingezetene</strong> (النوع V) أو <strong>regulier onbepaalde tijd</strong> (النوع II).</li><li>لا تختار بنفسك: بالاستمارة <strong>6009</strong> يفحص IND الإقامة الأوروبية <strong>أولاً</strong>، ثم العادية الدائمة، ثم تمديد إقامتك الحالية.</li><li>الفرق الأهم: سنوات <strong>الدراسة</strong> تُحسب بالنصف للأوروبية وكاملة للعادية، و<strong>إعفاءات شرط الدخل</strong> (10 سنوات إقامة، الولادة في هولندا…) للعادية فقط.</li><li>الاندماج: مستوى <strong>A2</strong> على الأقل أو إعفاء. الدخل: <strong>1.635,90 يورو</strong> sv-loon شهرياً (أو 2.337 يورو مع الشريك).</li><li>الأغراض المؤقتة (دراسة، zoekjaar، au pair، عمل موسمي…) <strong>لا تؤهل</strong> للتقديم.</li></ol>',
body=(
'<h2 id="check">افحص وضعك في دقيقتين</h2><p>جرّب <a href="/calculators/permanent-residence-check.html">فاحص الإقامة الدائمة</a>: يحدد نوع إقامتك، ويقيّم عقد عملك من 5، ويعطيك مؤشر جاهزية لكل مسار والاستمارة الصحيحة.</p>'
'<h2 id="purpose">هل غرض إقامتك مؤقت أم غير مؤقت؟</h2><p>هذا أول ما يحدد إن كان يمكنك التقديم. انظر خانة الملاحظات على بطاقة إقامتك (إن كانت إقامتك لجوءاً فراجع <a href="/articles/permanent-residence-asylum-route.html">مسار الإقامة الدائمة للاجئين</a>):</p>'
+T([['<span lang="nl" dir="ltr">verblijf bij partner of gezinslid</span> (غالباً)، <span lang="nl" dir="ltr">arbeid in loondienst</span>، <span lang="nl" dir="ltr">kennismigrant</span>، <span lang="nl" dir="ltr">arbeid als zelfstandige</span>، <span lang="nl" dir="ltr">Europese blauwe kaart</span>، <span lang="nl" dir="ltr">onderzoek</span>، <span lang="nl" dir="ltr">humanitair niet-tijdelijk</span>، <span lang="nl" dir="ltr">Chavez</span>','غير مؤقت: <strong>يمكنك التقديم</strong> على المسارين.'],
    ['<span lang="nl" dir="ltr">studie</span>، <span lang="nl" dir="ltr">zoekjaar hoogopgeleiden</span>، <span lang="nl" dir="ltr">au pair</span>، <span lang="nl" dir="ltr">seizoenarbeid</span>، <span lang="nl" dir="ltr">stage/praktikant</span>، <span lang="nl" dir="ltr">overplaatsing binnen een onderneming</span>، <span lang="nl" dir="ltr">uitwisseling</span>، <span lang="nl" dir="ltr">medische behandeling</span>، <span lang="nl" dir="ltr">tijdelijke humanitaire gronden</span>','مؤقت: <strong>لا يمكنك التقديم</strong> بهذا الغرض. غيّر الغرض أولاً (مثلاً من zoekjaar إلى kennismigrant).']],
   ['الغرض على بطاقتك','النتيجة'])
+'<p>الإقامة مع الشريك أو العائلة قد تكون مؤقتة أو غير مؤقتة حسب وضع الشريك المقيم (مثلاً إن كان الشريك طالباً فإقامتك مؤقتة). القرار المكتوب على بطاقتك هو المرجع.</p>'
'<h2 id="compare">المساران جنباً إلى جنب</h2>'
+FIG('permres-regular-route','ar','إنفوغرافيك: شجرة قرار لأصحاب الإقامة العادية بين EU-langdurig ingezetene وregulier onbepaalde tijd','إنفوغرافيك: أي إقامة دائمة تناسبك؟')
+T([['المدة','5 سنوات متواصلة','5 سنوات متواصلة'],
    ['سنوات الدراسة','تُحسب بالنصف','تُحسب كاملة (حسب استمارة 6009)'],
    ['سنوات الطفولة','—','لا تُحسب السنوات قبل سن 8؛ الطفل يقدّم من سن 13'],
    ['الغياب','حتى 6 أشهر متتالية و10 أشهر إجمالاً','مركز الحياة (<span lang="nl" dir="ltr">hoofdverblijf</span>) في هولندا طوال المدة'],
    ['التجديد في الوقت','لا فجوة في الإقامة','يجب أنك جدّدت دائماً في الوقت'],
    ['الدخل','دائماً مطلوب، بلا إعفاء','مطلوب، مع إعفاءات (انظر أدناه)'],
    ['الاندماج','شهادة أو إعفاء','<strong>A2</strong> على الأقل أو إعفاء'],
    ['الحقوق','إقامة دائمة + تسهيلات للإقامة في دولة أوروبية أخرى','إقامة دائمة في هولندا'],
    ['الرسوم 2026','254 يورو','254 يورو']],
   ['البند','EU-langdurig ingezetene (V)','regulier onbepaalde tijd (II)'])
+'<h2 id="exempt">من يُعفى من شرط الدخل في الإقامة العادية؟</h2><p>تنطبق هذه الإعفاءات على <span lang="nl" dir="ltr">regulier onbepaalde tijd</span> فقط، ولمن عمره 18 سنة أو أكثر:</p><ul><li>لديك إقامة متواصلة منذ <strong>10 سنوات أو أكثر</strong> (وسنوات الجنسية الهولندية السابقة تُحسب).</li><li>حصلت كقاصر على إقامة للعيش مع والديك، وبقيت في هولندا، ولم تستقل أو تتزوج خلال سنة من حصولك عليها.</li><li><strong>وُلدت في هولندا</strong> وعشت فيها دائماً.</li><li>وصلت إلى هولندا <strong>قبل سن 3</strong> وعشت فيها دائماً.</li></ul><p>ومن وُلد في هولندا أو وصلها قبل سن 3 لا يُرفض طلبه إلا لأسباب النظام العام أو الأمن الوطني.</p>'
'<h2 id="five">استثناءات من شرط الخمس سنوات</h2><ul><li>الجنسية <strong>البلجيكية أو اللوكسمبورغية</strong>.</li><li>المتمتعون بامتيازات دبلوماسية سابقاً وأفراد عائلاتهم.</li><li>حاملو الجنسية الهولندية سابقاً، ومن عاش في هولندا كطفل بشروط محددة (<span lang="nl" dir="ltr">remigratie</span>).</li></ul><p>حامل البطاقة الزرقاء له قواعد أخف للإقامة الأوروبية: سنتان في هولندا بعد 12 شهراً ببطاقة زرقاء في دولة أوروبية أخرى.</p>'
'<h2 id="income">الدخل وعقد العمل</h2>'
+T([['تثبت الدخل بنفسك','1.635,90 يورو','1.766,77 يورو'],['مع الشريك (متزوجان أو شراكة مسجلة، تسكنان معاً)','2.337,00 يورو','2.523,96 يورو']],['الحالة (1 يوليو – 31 ديسمبر 2026)','بدون vakantiegeld','مع vakantiegeld'])
+'<p>العقد الدائم أو المؤقت المتبقي منه 12 شهراً كافٍ. العقد الأقصر أو المرن (مثل <a href="/articles/zero-hours-contract.html">عقد الساعات الصفرية</a>) يحتاج سجل دخل كافٍ لآخر 12 شهراً أو 3 سنوات. كل الحالات والأوراق في <a href="/articles/eu-permanent-residence-netherlands.html">دليل الإقامة الأوروبية الدائمة</a>.</p>'
'<h2 id="form">الاستمارة 6009 وملاحقها</h2>'
+T([['6009','الطلب نفسه، عبر الإنترنت بـ <span lang="nl" dir="ltr">DigiD</span> (بعد 5 سنوات إقامة) أو ورقياً إلى <span lang="nl" dir="ltr">IND, Postbus 9, 9560 AA Ter Apel</span>.'],
    ['7101 Antecedentenverklaring','إلزامي لكل من عمره 12 سنة أو أكثر.'],
    ['7110 Werkgeversverklaring','واحدة لكل صاحب عمل (ولصاحب عمل الشريك)، لا يزيد عمرها عن 3 أشهر.'],
    ['7112 Verklaring inkomen zelfstandig ondernemer','للعمل الحر فقط، بتوقيع محاسب أو إداري برقم <span lang="nl" dir="ltr">BECON</span>.'],
    ['7116 Bijlage inburgeringsvereiste','لإثبات الاندماج أو الإعفاء، بنسخ مصدّقة (إلا نسخة شهادة الاندماج).'],
    ['7111 Bewijsmiddelen inkomen','قائمة إرشادية بأوراق الدخل حسب حالتك. <strong>لا ترسلها</strong>.']],
   ['الوثيقة','متى ولماذا'])
+'<ul><li><strong>ترتيب الفحص:</strong> IND يفحص الأوروبية أولاً، ثم العادية الدائمة، ثم تمديد إقامتك الحالية. لا تحتاج طلبين.</li><li>إن كانت لديك <span lang="nl" dir="ltr">regulier onbepaalde tijd</span> وتريد الأوروبية، اختر المسار 503 في القسم 2؛ وإن لم تستوفِ الشروط يُرفض الطلب دون فحص آخر.</li><li>تأكد أن IND يستلم طلبك <strong>قبل انتهاء إقامتك الحالية</strong>، وإلا تنشأ فجوة (<span lang="nl" dir="ltr">verblijfsgat</span>) تضر بالإقامة الدائمة والتجنّس لاحقاً.</li><li>القرار يستغرق عادة حتى 6 أشهر. الرسوم لا تُعاد عند الرفض.</li></ul>'
'<h2 id="examples">أمثلة</h2><p><em>أمثلة توضيحية وليست حالات أشخاص حقيقيين.</em></p>'
+T([['ليلى: إقامة شريك منذ 6 سنوات، شهادة اندماج، عقد مؤقت متبقٍّ منه 14 شهراً براتب 2.000 يورو','تستوفي الأوروبية. IND يمنحها EU-langdurig.'],
    ['عمر: kennismigrant منذ 5 سنوات بعد 4 سنوات دراسة، شهادة اندماج','9 سنوات متواصلة: تُحسب منها 7 للأوروبية (الدراسة بالنصف) و9 للعادية. يستوفي المسارين.'],
    ['سارة: إقامة منذ 11 سنة، دخلها من bijstand، شهادة اندماج','الأوروبية: لا (الدخل). العادية: نعم، لأنها معفاة من شرط الدخل بعد 10 سنوات.'],
    ['أحمد: zoekjaar منذ سنة بعد 4 سنوات دراسة','غرضه مؤقت، لا يمكنه التقديم. يحتاج أولاً إقامة kennismigrant أو عمل.']],
   ['الحالة','النتيجة'])
+'<h2 id="mistakes">أخطاء شائعة</h2><ol><li>التقديم بغرض مؤقت (دراسة أو zoekjaar).</li><li>التجديد المتأخر وترك فجوة في الإقامة.</li><li>الاعتقاد بأن إعفاء الـ 10 سنوات ينطبق على الأوروبية.</li><li><span lang="nl" dir="ltr">Werkgeversverklaring</span> أقدم من 3 أشهر.</li><li>نسيان ملحق 7101 لأفراد العائلة من عمر 12 فأكثر.</li></ol><p>وبعدها قد تكون الخطوة التالية <a href="/articles/dutch-naturalisation-guide.html">التجنّس</a>.</p>'),
faq=[('هل أختار بين الأوروبية والعادية؟','لا. بالاستمارة 6009 يفحص IND الأوروبية أولاً ثم العادية الدائمة.'),
('هل تُحسب سنوات الدراسة؟','للأوروبية بالنصف، وللعادية الدائمة كاملة، بشرط أن تكون إقامتك الحالية غير مؤقتة.'),
('أقيم منذ 10 سنوات ودخلي ضعيف، هل لي فرصة؟','نعم للإقامة العادية الدائمة، لأنك معفى من شرط الدخل. ليس للأوروبية.'),
('ما مستوى الاندماج المطلوب؟','A2 على الأقل للإقامة العادية الدائمة، أو إعفاء موثّق بالملحق 7116.'),
('كم الرسوم؟','254 يورو للبالغ و85 يورو دون 18 في 2026.')],
src_note='راجعنا صفحات IND والاستمارة 6009 في 19 أكتوبر 2026. المبالغ سارية حتى 31 ديسمبر 2026. تحقق من صفحة IND لحالتك قبل التقديم.')

NL=dict(title='Permanent verblijf met een reguliere vergunning 2026: EU-langdurig of regulier onbepaalde tijd?',
seo_title='Permanent verblijf met een reguliere vergunning 2026',
crumb='Permanent verblijf: regulier',
desc='Permanent verblijf via partner, gezin of werk: EU-langdurig ingezetene of regulier onbepaalde tijd, vrijstellingen van de inkomenseis en formulier 6009.',
summary='<ol><li>Met een <strong>niet-tijdelijk</strong> verblijfsdoel (partner, gezin, werk, kennismigrant, zelfstandige, Chavez…) heb je na <strong>5 jaar</strong> twee routes: <strong>EU-langdurig ingezetene</strong> (type V) of <strong>regulier onbepaalde tijd</strong> (type II).</li><li>Je kiest niet zelf: met formulier <strong>6009</strong> toetst de IND <strong>eerst</strong> EU-langdurig, dan regulier onbepaalde tijd, dan verlenging.</li><li>Belangrijkste verschil: <strong>studiejaren</strong> tellen half voor EU-langdurig en volledig voor regulier; <strong>vrijstellingen van de inkomenseis</strong> (10 jaar verblijf, geboren in NL…) gelden alleen voor regulier.</li><li>Inburgering minimaal <strong>A2</strong> of vrijstelling. Inkomen: <strong>€ 1.635,90</strong> sv-loon per maand (of € 2.337 met partner).</li><li>Tijdelijke doelen (studie, zoekjaar, au pair, seizoenarbeid…) geven <strong>geen recht</strong>.</li></ol>',
body=(
'<h2 id="check">Check je situatie in twee minuten</h2><p>Probeer de <a href="/nl/calculators/permanent-residence-check.html">check permanent verblijf</a>: die bepaalt je vergunning, geeft je contract een score van 5 en toont per route je gereedheid en het juiste formulier.</p>'
'<h2 id="purpose">Tijdelijk of niet-tijdelijk verblijfsdoel?</h2>'
+T([['Verblijf bij partner of gezinslid (meestal), arbeid in loondienst, kennismigrant, arbeid als zelfstandige, Europese blauwe kaart, onderzoek, humanitair niet-tijdelijk, Chavez','Niet-tijdelijk: <strong>je kunt aanvragen</strong>.'],
    ['Studie, zoekjaar hoogopgeleiden, au pair, seizoenarbeid, stagiair/praktikant, overplaatsing binnen een onderneming, uitwisseling, medische behandeling, tijdelijke humanitaire gronden','Tijdelijk: <strong>geen aanvraag mogelijk</strong>. Wijzig eerst je doel (bijv. zoekjaar → kennismigrant).']],
   ['Doel op je pas','Gevolg'])
+'<p>Verblijf bij een gezinslid kan tijdelijk of niet-tijdelijk zijn, afhankelijk van de vergunning van je referent (studeert je partner, dan is jouw verblijf tijdelijk). Wat op je pas staat, is leidend. Heb je een asielvergunning, zie dan <a href="/nl/articles/permanent-residence-asylum-route.html">permanent verblijf via de asielroute</a>.</p>'
'<h2 id="compare">De twee routes naast elkaar</h2>'
+FIG('permres-regular-route','nl','Infographic: beslisboom voor reguliere vergunninghouders tussen EU-langdurig ingezetene en regulier onbepaalde tijd','Infographic: welk permanent verblijf past bij jou?')
+T([['Duur','5 jaar onafgebroken','5 jaar onafgebroken'],['Studiejaren','Tellen voor de helft','Tellen volledig (volgens formulier 6009)'],['Kinderjaren','—','Jaren vóór je 8e tellen niet; kinderen vanaf 13 jaar'],['Afwezigheid','Max. 6 maanden achter elkaar, 10 maanden totaal','Hoofdverblijf de hele periode in Nederland'],['Op tijd verlengen','Geen verblijfsgat','Altijd op tijd verlengd'],['Inkomen','Altijd, geen vrijstelling','Ja, met vrijstellingen'],['Inburgering','Diploma of vrijstelling','Minimaal <strong>A2</strong> of vrijstelling'],['Rechten','Permanent + makkelijker naar ander EU-land','Permanent in Nederland'],['Leges 2026','€ 254','€ 254']],['Onderdeel','EU-langdurig ingezetene (V)','Regulier onbepaalde tijd (II)'])
+'<h2 id="exempt">Vrijstelling van de inkomenseis (alleen regulier)</h2><p>Voor regulier onbepaalde tijd, als je 18 jaar of ouder bent en:</p><ul><li>je <strong>10 jaar of langer</strong> achter elkaar een vergunning hebt (jaren als Nederlander tellen mee);</li><li>je als minderjarige een vergunning bij je ouders kreeg, hier bleef en niet binnen een jaar zelfstandig ging wonen of trouwde;</li><li>je <strong>in Nederland geboren</strong> bent en hier altijd woonde;</li><li>je <strong>vóór je 3e</strong> naar Nederland kwam en hier altijd woonde.</li></ul><p>Ben je hier geboren of vóór je 3e gekomen, dan kan de IND alleen weigeren om redenen van openbare orde of nationale veiligheid.</p>'
'<h2 id="five">Uitzonderingen op de 5 jaar</h2><ul><li>Belgische of Luxemburgse nationaliteit.</li><li>(Oud-)geprivilegieerden en hun gezinsleden.</li><li>Oud-Nederlanders en wie als kind hier woonde, onder voorwaarden (remigratie).</li></ul><p>Voor houders van een Europese blauwe kaart gelden ruimere regels voor EU-langdurig: 2 jaar in Nederland na 12 maanden blauwe kaart in een ander EU-land.</p>'
'<h2 id="income">Inkomen en contract</h2>'
+T([['Eigen inkomen','€ 1.635,90','€ 1.766,77'],['Met partner (getrouwd of geregistreerd, samenwonend)','€ 2.337,00','€ 2.523,96']],['Situatie (1 juli – 31 december 2026)','Zonder vakantiegeld','Met vakantiegeld'])
+'<p>Een vast contract of tijdelijk contract met nog 12 maanden is genoeg. Korter of flexibel (zoals een <a href="/nl/articles/zero-hours-contract.html">nulurencontract</a>): voldoende inkomen in de laatste 12 maanden of 3 jaar. Alle situaties en documenten in de <a href="/nl/articles/eu-permanent-residence-netherlands.html">gids EU-langdurig ingezetene</a>.</p>'
'<h2 id="form">Formulier 6009 en bijlagen</h2>'
+T([['6009','De aanvraag zelf: online met DigiD (na 5 jaar verblijf) of schriftelijk naar IND, Postbus 9, 9560 AA Ter Apel.'],['7101 Antecedentenverklaring','Verplicht vanaf 12 jaar.'],['7110 Werkgeversverklaring','Eén per werkgever (ook van je partner), niet ouder dan 3 maanden.'],['7112 Verklaring inkomen zelfstandig ondernemer','Alleen voor zelfstandigen, ondertekend door accountant of administrateur met BECON-nummer.'],['7116 Bijlage inburgeringsvereiste','Bewijs van inburgering of vrijstelling, met gewaarmerkte kopieën (behalve het inburgeringsdiploma).'],['7111 Bewijsmiddelen inkomen','Lijst met inkomensbewijzen per situatie. <strong>Niet meesturen</strong>.']],['Document','Wanneer en waarom'])
+'<ul><li><strong>Volgorde van toetsing:</strong> eerst EU-langdurig, dan regulier onbepaalde tijd, dan verlenging. Eén aanvraag is genoeg.</li><li>Heb je al regulier onbepaalde tijd en wil je EU-langdurig? Kies route 503 in deel 2; voldoe je niet, dan volgt afwijzing zonder verdere toets.</li><li>Zorg dat de IND je aanvraag heeft <strong>vóór je vergunning verloopt</strong>; een verblijfsgat schaadt later permanent verblijf en naturalisatie.</li><li>De beslistermijn is meestal tot 6 maanden. Leges krijg je bij afwijzing niet terug.</li></ul>'
'<h2 id="examples">Voorbeelden</h2><p><em>Illustratief, geen echte personen.</em></p>'
+T([['Laila: 6 jaar verblijf bij partner, inburgeringsdiploma, tijdelijk contract nog 14 maanden, € 2.000','Voldoet aan EU-langdurig; de IND verleent EU-langdurig ingezetene.'],['Omar: 5 jaar kennismigrant na 4 jaar studie, inburgeringsdiploma','9 jaar onafgebroken: telt als 7 voor EU-langdurig en 9 voor regulier. Voldoet aan beide.'],['Sara: 11 jaar verblijf, inkomen uit bijstand, inburgeringsdiploma','EU-langdurig: nee (inkomen). Regulier onbepaalde tijd: ja, vrijgesteld van de inkomenseis na 10 jaar.'],['Ahmed: 1 jaar zoekjaar na 4 jaar studie','Tijdelijk doel, geen aanvraag mogelijk. Eerst kennismigrant of arbeid.']],['Situatie','Uitkomst'])
+'<h2 id="mistakes">Veelgemaakte fouten</h2><ol><li>Aanvragen met een tijdelijk doel (studie, zoekjaar).</li><li>Te laat verlengen en een verblijfsgat laten ontstaan.</li><li>Denken dat de 10-jaarsvrijstelling ook voor EU-langdurig geldt.</li><li>Een Werkgeversverklaring ouder dan 3 maanden.</li><li>Bijlage 7101 vergeten voor gezinsleden vanaf 12 jaar.</li></ol><p>Daarna is <a href="/nl/articles/dutch-naturalisation-guide.html">naturalisatie</a> misschien de volgende stap.</p>'),
faq=[('Moet ik kiezen tussen EU-langdurig en regulier?','Nee. Met formulier 6009 toetst de IND eerst EU-langdurig en dan regulier onbepaalde tijd.'),
('Tellen studiejaren mee?','Voor de helft bij EU-langdurig en volledig bij regulier onbepaalde tijd, als je huidige vergunning een niet-tijdelijk doel heeft.'),
('Ik woon hier 10 jaar met een laag inkomen. Kan dat?','Ja voor regulier onbepaalde tijd, want dan geldt vrijstelling van de inkomenseis. Niet voor EU-langdurig.'),
('Welk inburgeringsniveau is nodig?','Minimaal A2 voor regulier onbepaalde tijd, of een onderbouwde vrijstelling met bijlage 7116.'),
('Wat kost het?','€ 254 voor volwassenen en € 85 onder 18 in 2026.')],
src_note='Gecontroleerd op IND-pagina’s en formulier 6009 op 19 oktober 2026. Bedragen gelden tot en met 31 december 2026. Controleer de IND-pagina voor jouw situatie.')
AR['body']+='<p class="gn-related-tools"><strong>شرط الدخل:</strong> <a href="/articles/ind-income-requirement-bruto-netto.html">هل IND تحسب الراتب bruto أو netto؟</a> الجواب: bruto sv-loon، مع الجداول.</p>'
NL['body']+='<p class="gn-related-tools"><strong>Inkomenseis:</strong> <a href="/nl/articles/ind-income-requirement-bruto-netto.html">Kijkt de IND naar bruto of netto?</a> Antwoord: bruto sv-loon, met de tabellen.</p>'
#deepen-2026-12-19 (IND pages re-read 19-12-2026)
AR['body']+=('<h2 id="timing">متى تقدّم، وماذا يحدث أثناء الانتظار؟</h2><ul>'
'<li>يمكنك التقديم من <strong>3 أشهر قبل</strong> انتهاء إقامتك، ويجب أن تكون إقامتك <strong>ما زالت سارية</strong> يوم التقديم. من أقام أكثر من 5 سنوات يختار الموعد بنفسه ولا ينتظر قرب الانتهاء.</li>'
'<li>يجب أن تكون مسجلاً في سجل البلدية (<span lang="nl" dir="ltr">BRP</span>)، وألا تكون قد أعطيت معلومات خاطئة أو أخفيت معلومات في طلب إقامتك الحالية.</li>'
'<li>مدة القرار القانونية <strong>6 أشهر</strong>، ويمكن لـ IND تمديدها (مثلاً إن كان الطلب ناقصاً) وتبلغك بذلك. تتابع الطلب في <span lang="nl" dir="ltr">Mijn IND</span>.</li>'
'<li><strong>العمل أثناء الانتظار:</strong> إن قدّمت قبل انتهاء إقامتك تحتفظ بإذن العمل المكتوب على بطاقتك الحالية. إن انتهت البطاقة ولم يصدر القرار، احجز موعداً لملصق <span lang="nl" dir="ltr">sticker verblijfsaantekening</span>؛ وعندها تحتاج غالباً تصريح عمل (<span lang="nl" dir="ltr">TWV</span>).</li>'
'<li>إن رُفض الطلب يمكنك تقديم اعتراض (<a href="/articles/bezwaar-objection-letter.html">bezwaar</a>). وإن لم تستوفِ شروط المسارين يفحص IND تمديد إقامتك الحالية.</li></ul>'
'<h2 id="durable">متى يُعدّ دخلك «دائماً» (duurzaam)؟</h2><p>للإقامة الدائمة والأوروبية تقبل IND واحدة من هذه الحالات للعمل بأجر:</p>'
+T([['العقد سارٍ <strong>12 شهراً أو أكثر</strong> (فترة التجربة تُحسب)','كافٍ.'],
['العقد سارٍ من <strong>6 إلى أقل من 12 شهراً</strong>','كافٍ إن كان معدل دخلك الشهري كافياً في آخر 12 شهراً أو آخر 3 سنوات (من عمل أو من WW أو ZW).'],
['العقد أقل من 6 أشهر أو عقد مرن','يجب أن يكون معدل دخلك الشهري كافياً في آخر <strong>3 سنوات</strong>.'],
['عقد وكالة توظيف مرحلة A (<span lang="nl" dir="ltr">fase A</span>)','كافٍ إن بقي منه 12 شهراً على الأقل واستُبعد فيه <span lang="nl" dir="ltr">uitzendbeding</span>.']],['وضعك','النتيجة'])
+'<ul><li>عند فحص سنوات سابقة تقارن IND دخلك بالمبلغ المعياري <strong>لتلك السنوات</strong>.</li><li>يمكن جمع أكثر من دخل إذا استوفى كل دخل القواعد.</li><li><span lang="nl" dir="ltr">bijstand</span> وWajong ليست دخلاً مستقلاً. أما AOW والتقاعد وWW وZW وتعويض العجز فتُعدّ دخلاً مستقلاً.</li><li>إن كنت تتلقى بدل العطلة مرة في السنة فقارن بالمبلغ «بدون vakantiegeld»، وإن كنت تتلقاه شهرياً فبالمبلغ «مع vakantiegeld». إن كان دخلك بدونه منخفضاً تنظر IND إلى الدخل معه.</li><li>المبالغ المعيارية على صفحة IND سارية حتى <strong>31 ديسمبر 2026</strong>؛ مبالغ 2027 لم تُنشر بعد على الصفحة عند مراجعتنا (19 ديسمبر 2026).</li></ul>'
'<h2 id="inburgering-exempt">من يُعفى من شرط الاندماج؟</h2><p>حسب IND قد تحصل على إعفاء إن انطبق عليك أحد هذه البنود (وتثبته بالملحق 7116 ونسخ مصدّقة، ولا ترسل الأصل أبداً):</p><ul>'
'<li>عمرك دون 18 أو بلغت سن التقاعد <span lang="nl" dir="ltr">AOW</span>.</li>'
'<li>عشت في هولندا <strong>8 سنوات أو أكثر</strong> خلال سن التعليم الإلزامي.</li>'
'<li>لديك شهادة الاندماج، أو شهادة الاندماج حسب قانون <span lang="nl" dir="ltr">Wi 2021</span>، أو شهادة مسار <span lang="nl" dir="ltr">Z-route</span>.</li>'
'<li>الجنسية البلجيكية أو اللوكسمبورغية.</li>'
'<li>سبب طبي دائم، أو ظروف فردية خاصة، أو أنك «مندمج بما يكفي» بشكل يمكن إثباته بوثيقة.</li>'
'<li>لم تنجح رغم جهودك، بنصيحة من DUO (فقط لمن يخضع لقانون <span lang="nl" dir="ltr">Wi 2013</span>).</li></ul>'
'<h2 id="remigration">من عاش في هولندا صغيراً أو كان هولندياً سابقاً</h2><p>لا تحتاج 5 سنوات متواصلة الآن إن كنت بالغاً و:</p><ul><li>عشت في هولندا <strong>10 سنوات أو أكثر</strong> قبل سن 18 بإقامة سارية، وقدّمت طلب إقامة للعودة قبل بلوغ <strong>28</strong>؛ أو</li><li>عشت فيها <strong>5 سنوات أو أكثر</strong> قبل سن 18 بإقامة سارية، وهولندا هي البلد الأنسب لك للعيش؛ أو</li><li>كنت هولندياً وفقدت الجنسية أو سُحبت، وكنت قد عشت 5 سنوات أو أكثر بإقامة سارية قبل حصولك عليها.</li></ul><p>ومن لديه إقامة دائمة عادية يستطيع طلب الأوروبية فوراً. ولحامل البطاقة الزرقاء الذي عاش 5 سنوات في هولندا قاعدة غياب أوسع للأوروبية: حتى 12 شهراً متتالية و18 شهراً إجمالاً.</p>'
'<h2 id="examples-2">أمثلة إضافية</h2><p><strong>أمثلة توضيحية وليست حالات أشخاص حقيقيين.</strong></p>'
+T([['شخص بإقامة عمل منذ 6 سنوات، بقي من عقده 8 أشهر، ومعدل دخله في آخر 12 شهراً فوق المبلغ المعياري لكل فترة','دخله «دائم» حسب قاعدة 6 إلى 12 شهراً. يمكنه التقديم إن استوفى بقية الشروط.'],
['شريكان متزوجان، كل منهما بعقد دائم: 1.400 و1.000 يورو sv-loon شهرياً بدون vakantiegeld','المجموع 2.400 يورو، فوق 2.337 يورو (حتى 31 ديسمبر 2026). يمكن جمع الدخلين لأن كلاً منهما يستوفي القواعد.'],
['شخص بإقامة شريك منذ 6 سنوات، دخله من bijstand فقط، وله شهادة اندماج','bijstand ليست دخلاً مستقلاً، ولم يبلغ 10 سنوات إقامة. لا يحصل على المسارين الآن؛ تفحص IND تمديد إقامته.'],
['طفلة عمرها 12 سنة، لها إقامة منذ سن 5','لا تستطيع التقديم بعد: الأطفال يقدمون من سن 13، وتُحسب السنوات من سن 8 فقط.'],
['شخص بلغ سن AOW، بإقامة غير مؤقتة منذ 7 سنوات، دخله من AOW وتقاعد','معفى من شرط الاندماج بسبب السن. يبقى شرط الدخل؛ AOW والتقاعد دخل مستقل.'],
['شاب عمره 20، وصل هولندا بعمر 6 وعاش فيها منذ ذلك','عاش 8 سنوات أو أكثر خلال سن التعليم الإلزامي، فيمكنه طلب الإعفاء من شرط الاندماج.']],['الحالة','النتيجة'])
)
AR['faq']+=[('متى أستطيع تقديم الطلب؟','من 3 أشهر قبل انتهاء إقامتك، وإقامتك يجب أن تكون سارية. إن أقمت أكثر من 5 سنوات تختار الموعد بنفسك.'),
('كم ينتظر القرار؟','المدة القانونية 6 أشهر، ويمكن لـ IND تمديدها إن احتاجت وقتاً أطول، مثلاً لأن الطلب ناقص.'),
('هل أستطيع العمل أثناء الانتظار؟','نعم إن قدّمت قبل انتهاء إقامتك: تحتفظ بإذن العمل على بطاقتك. إن انتهت البطاقة تحتاج ملصق verblijfsaantekening، وغالباً تصريح عمل TWV.'),
('عقدي ينتهي بعد 8 أشهر، هل يكفي؟','قد يكفي: العقد من 6 إلى أقل من 12 شهراً مقبول إن كان معدل دخلك كافياً في آخر 12 شهراً أو آخر 3 سنوات.'),
('هل bijstand تكفي كدخل؟','لا. bijstand وWajong ليست دخلاً مستقلاً. إلا إن كنت معفى من شرط الدخل، مثلاً بعد 10 سنوات إقامة، وذلك للإقامة العادية الدائمة فقط.'),
('هل يمكن جمع دخلي ودخل شريكي؟','نعم إن كان كل دخل يستوفي القواعد. ومع الشريك يكون المبلغ المعياري 2.337 يورو بدون vakantiegeld حتى 31 ديسمبر 2026.'),
('أنا في سن AOW، هل أحتاج امتحان الاندماج؟','لا. من بلغ سن AOW يمكنه الحصول على إعفاء من شرط الاندماج.'),
('عشت في هولندا منذ الطفولة، هل أحتاج الاندماج؟','إن عشت 8 سنوات أو أكثر خلال سن التعليم الإلزامي يمكنك طلب الإعفاء بالملحق 7116.'),
('لدي إقامة دائمة عادية، هل أستطيع طلب الأوروبية؟','نعم، فوراً، دون انتظار 5 سنوات جديدة، بشرط استيفاء شروطها الأخرى (مثل الدخل والاندماج).'),
('ماذا أفعل إن رُفض طلبي؟','قدّم اعتراضاً (bezwaar) في المدة المذكورة في القرار. الرسوم لا تُعاد.')]
AR['src_note']='راجعنا صفحات IND عن الإقامة الدائمة والأوروبية وشروط الدخل والاندماج والاستثناءات في 19 ديسمبر 2026. المبالغ المعيارية سارية حتى 31 ديسمبر 2026. تحقق من صفحة IND لحالتك قبل التقديم.'
NL['body']+=('<h2 id="timing">Wanneer aanvragen en wat gebeurt er tijdens het wachten?</h2><ul>'
'<li>Je kunt aanvragen vanaf <strong>3 maanden vóór</strong> je vergunning verloopt, en je vergunning moet bij de aanvraag <strong>nog geldig</strong> zijn. Woon je hier al langer dan 5 jaar met een vergunning, dan kies je zelf het moment.</li>'
'<li>Je staat ingeschreven in de BRP en je hebt bij je huidige aanvraag geen valse informatie gegeven of informatie achtergehouden.</li>'
'<li>De beslistermijn is <strong>6 maanden</strong>; de IND kan die verlengen (bijvoorbeeld als de aanvraag niet compleet is) en laat dat weten. Volg je aanvraag in Mijn IND.</li>'
'<li><strong>Werken tijdens de aanvraag:</strong> vroeg je aan vóór de einddatum, dan houd je de arbeidsmarktaantekening van je huidige pas. Is je pas verlopen zonder beslissing, maak dan een afspraak voor een sticker verblijfsaantekening; meestal heb je dan wel een TWV nodig.</li>'
'<li>Bij afwijzing kun je <a href="/nl/articles/bezwaar-objection-letter.html">bezwaar maken</a>. Voldoe je aan geen van beide routes, dan kijkt de IND of je huidige vergunning verlengd kan worden.</li></ul>'
'<h2 id="durable">Wanneer is je inkomen duurzaam?</h2><p>Voor onbepaalde tijd en EU-langdurig geldt bij werk in loondienst een van deze situaties:</p>'
+T([['Contract nog <strong>12 maanden of langer</strong> geldig (proeftijd telt mee)','Voldoende.'],
['Contract nog <strong>6 tot 12 maanden</strong> geldig','Voldoende als je de laatste 12 maanden of de laatste 3 jaar gemiddeld per maand genoeg inkomen had (uit werk of WW/ZW).'],
['Contract korter dan 6 maanden of flexibel','Je moet de laatste <strong>3 jaar</strong> gemiddeld per maand genoeg inkomen hebben gehad.'],
['Fase A-uitzendcontract','Voldoende als het nog minimaal 12 maanden geldt en het uitzendbeding is uitgesloten.']],['Situatie','Gevolg'])
+'<ul><li>Voor eerdere jaren vergelijkt de IND je inkomen met het normbedrag <strong>van die jaren</strong>.</li><li>Meerdere inkomens mag je optellen als elk inkomen aan de regels voldoet.</li><li>Bijstand en Wajong zijn geen zelfstandig inkomen. AOW, pensioen, WW, ZW en arbeidsongeschiktheidsuitkering wel.</li><li>Krijg je 1 keer per jaar vakantiegeld, kijk dan naar het bedrag zonder vakantiegeld; krijg je het elke maand, naar het bedrag met vakantiegeld. Is je inkomen zonder vakantiegeld te laag, dan kijkt de IND naar je inkomen met vakantiegeld.</li><li>De normbedragen op de IND-pagina gelden tot en met <strong>31 december 2026</strong>; bedragen voor 2027 stonden bij onze controle (19 december 2026) nog niet op de pagina.</li></ul>'
'<h2 id="inburgering-exempt">Vrijstelling van het inburgeringsvereiste</h2><p>Volgens de IND kun je vrijstelling of ontheffing krijgen als een van deze punten geldt (met bijlage 7116 en gewaarmerkte kopieën; stuur nooit het origineel):</p><ul>'
'<li>Je bent jonger dan 18 of hebt de AOW-leeftijd bereikt.</li>'
'<li>Je hebt <strong>8 jaar of langer</strong> in Nederland gewoond tijdens de leerplichtige leeftijd.</li>'
'<li>Je hebt het inburgeringsdiploma, het certificaat inburgering Wi 2021 of een certificaat Z-route.</li>'
'<li>Je hebt de Belgische of Luxemburgse nationaliteit.</li>'
'<li>Blijvende medische redenen, bijzondere individuele omstandigheden, of je bent aantoonbaar voldoende ingeburgerd.</li>'
'<li>Je haalt het examen ondanks inspanningen niet, met advies van DUO (alleen onder de Wi 2013).</li></ul>'
'<h2 id="remigration">Als kind hier gewoond of oud-Nederlander</h2><p>Je hebt geen 5 jaar onafgebroken nodig als je meerderjarig bent en:</p><ul><li>je vóór je 18e <strong>10 jaar of langer</strong> met een geldige vergunning hier woonde en vóór je <strong>28e</strong> een vergunning voor remigratie aanvroeg; of</li><li>je vóór je 18e <strong>5 jaar of langer</strong> met een geldige vergunning hier woonde en Nederland voor jou het meest aangewezen land is; of</li><li>je oud-Nederlander bent en vóór je naturalisatie 5 jaar of langer met een geldige vergunning hier woonde.</li></ul><p>Met regulier onbepaalde tijd kun je EU-langdurig meteen aanvragen. Heb je een Europese blauwe kaart en woon je 5 jaar in Nederland, dan mag je voor EU-langdurig tot 12 maanden achter elkaar en 18 maanden in totaal weg zijn geweest.</p>'
'<h2 id="examples-2">Meer voorbeelden</h2><p><strong>Illustratief, geen echte personen.</strong></p>'
+T([['6 jaar verblijf voor werk, contract nog 8 maanden, gemiddeld inkomen in de laatste 12 maanden boven het normbedrag van elke periode','Duurzaam volgens de regel 6–12 maanden. Aanvragen kan als de overige voorwaarden kloppen.'],
['Gehuwde partners, beiden vast contract: € 1.400 en € 1.000 sv-loon per maand zonder vakantiegeld','Samen € 2.400, boven € 2.337 (tot en met 31 december 2026). Optellen mag omdat elk inkomen aan de regels voldoet.'],
['6 jaar verblijf bij partner, alleen inkomen uit bijstand, inburgeringsdiploma','Bijstand is geen zelfstandig inkomen en er is nog geen 10 jaar verblijf. Geen van beide routes nu; de IND kijkt naar verlenging.'],
['Meisje van 12, vergunning sinds haar 5e','Nog niet: kinderen vragen aan vanaf 13 en alleen jaren vanaf 8 jaar tellen.'],
['AOW-gerechtigde, 7 jaar niet-tijdelijk verblijf, inkomen uit AOW en pensioen','Vrijstelling inburgering wegens leeftijd. De inkomenseis blijft; AOW en pensioen zijn zelfstandig inkomen.'],
['Jongere van 20, kwam op zijn 6e naar Nederland en woont hier sindsdien','8 jaar of langer tijdens de leerplichtige leeftijd: vrijstelling van het inburgeringsvereiste aanvragen.']],['Situatie','Uitkomst'])
)
NL['faq']+=[('Wanneer kan ik aanvragen?','Vanaf 3 maanden vóór je vergunning verloopt; je vergunning moet dan nog geldig zijn. Woon je hier langer dan 5 jaar, dan kies je zelf het moment.'),
('Hoe lang duurt de beslissing?','De beslistermijn is 6 maanden; de IND kan die verlengen, bijvoorbeeld als de aanvraag niet compleet is.'),
('Mag ik werken tijdens de aanvraag?','Ja, als je aanvroeg vóór de einddatum: je houdt de arbeidsmarktaantekening van je pas. Is je pas verlopen, dan heb je een sticker verblijfsaantekening nodig en meestal een TWV.'),
('Mijn contract loopt nog 8 maanden. Is dat genoeg?','Mogelijk: een contract van 6 tot 12 maanden telt als je de laatste 12 maanden of 3 jaar gemiddeld genoeg inkomen had.'),
('Telt een bijstandsuitkering als inkomen?','Nee. Bijstand en Wajong zijn geen zelfstandig inkomen, tenzij je vrijgesteld bent van de inkomenseis, bijvoorbeeld na 10 jaar verblijf, en alleen voor regulier onbepaalde tijd.'),
('Mogen we het inkomen van mij en mijn partner optellen?','Ja, als elk inkomen aan de regels voldoet. Met partner is het normbedrag € 2.337 zonder vakantiegeld tot en met 31 december 2026.'),
('Ik heb de AOW-leeftijd. Moet ik inburgeren?','Nee. Wie de AOW-leeftijd heeft bereikt, kan vrijstelling van het inburgeringsvereiste krijgen.'),
('Ik woon hier sinds mijn jeugd. Moet ik inburgeren?','Heb je 8 jaar of langer hier gewoond tijdens de leerplichtige leeftijd, vraag dan vrijstelling aan met bijlage 7116.'),
('Ik heb regulier onbepaalde tijd. Kan ik EU-langdurig aanvragen?','Ja, meteen, zonder opnieuw 5 jaar te wachten, als je aan de andere voorwaarden (zoals inkomen en inburgering) voldoet.'),
('Wat als mijn aanvraag wordt afgewezen?','Maak bezwaar binnen de termijn in het besluit. De leges krijg je niet terug.')]
NL['src_note']='IND-pagina’s over onbepaalde tijd, EU-langdurig, inkomenseisen, inburgering en uitzonderingen opnieuw gecontroleerd op 19 december 2026. Normbedragen gelden tot en met 31 december 2026. Controleer de IND-pagina voor jouw situatie.'
