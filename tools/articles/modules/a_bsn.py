from a_student_finance import T
SLUG='bsn-municipality-registration'
SRC=[('Rijksoverheid · Wanneer moet ik mij inschrijven in de BRP?','https://www.rijksoverheid.nl/vraag-en-antwoord/privacy-en-persoonsgegevens/wanneer-in-brp-inschrijven'),
('Rijksoverheid · Hoe kom ik aan een burgerservicenummer (BSN)?','https://www.rijksoverheid.nl/onderwerpen/privacy-en-persoonsgegevens/vraag-en-antwoord/hoe-kom-ik-aan-een-burgerservicenummer-bsn'),
('RvIG · Als je in Nederland wilt komen wonen','https://www.rvig.nl/als-je-nederland-wilt-komen-wonen'),
('RvIG · Veelgestelde vragen BRP','https://www.rvig.nl/veelgestelde-vragen-brp'),
('Nederland Wereldwijd · Wat is de RNI?','https://www.nederlandwereldwijd.nl/wonen-werken/registratie-niet-ingezetenen/over-de-rni/wat-is-de-rni'),
('Rijksoverheid · Uittreksel bevolkingsregister aanvragen','https://www.rijksoverheid.nl/vraag-en-antwoord/privacy-en-persoonsgegevens/uittreksel-bevolkingsregister-aanvragen'),
('Gemeente Den Haag · Eerste inschrijving vanuit het buitenland (voorbeeld)','https://www.denhaag.nl/nl/verhuizen-en-migratie/verhuizen-vanuit-het-buitenland/inschrijven-vanuit-het-buitenland-u-heeft-nog-geen-bsn/1e-inschrijving-brp-vanuit-het-buitenland-met-verblijfsvergunning-u-heeft-nog-geen-bsn.htm')]

AR=dict(title='التسجيل في البلدية والحصول على BSN في هولندا 2026: متى وكيف، الوثائق، تسجيل RNI لأقل من 4 أشهر، تصحيح البيانات، ومستخرج السجل',
seo_title='رقم BSN والتسجيل في البلدية BRP في هولندا',
crumb='BSN والتسجيل في البلدية',
desc='رقم BSN والتسجيل في البلدية (BRP): سجّل خلال 5 أيام إن كنت ستقيم أكثر من 4 أشهر، الوثائق المطلوبة، وتسجيل RNI للإقامات القصيرة.',
summary='<ol><li><strong>إن كنت ستسكن في هولندا أكثر من 4 أشهر</strong> فسجّل في البلدية (BRP) <strong>خلال 5 أيام</strong> من وصولك. التسجيل مجاني.</li><li>تحصل على <strong>رقم BSN</strong> (9 أرقام، صالح مدى الحياة) عند تسجيلك.</li><li>تحتاج: هوية سارية، وإثبات إقامة قانونية، وإثبات سكن، ووثائق الأحوال المدنية الأجنبية إن وُجدت.</li><li><strong>للإقامة أقل من 4 أشهر</strong>: تسجيل RNI في أحد 19 مكتباً، ويمنحك BSN أيضاً.</li><li><strong>لا تشترِ عنوان سكن أو بريد</strong> من مواقع أو شركات: هذا احتيال عناوين.</li></ol>',
body=(
'<h2 id="what">ما هو BRP وما هو BSN؟</h2><ul><li><strong>BRP</strong> هو سجل السكان الهولندي لدى البلديات: اسمك وعنوانك وتاريخ ميلادك وحالتك المدنية.</li><li><strong>BSN</strong> رقم شخصي من 9 أرقام، تحصل عليه عند تسجيلك في BRP، ويبقى صالحاً دون حد. تستخدمه في التعامل مع الحكومة والضرائب والتأمين الصحي والطبيب والبنك والعمل.</li><li>بدون BSN لا تستطيع عملياً: العمل رسمياً، فتح حساب بنكي، التأمين الصحي، المرتجعات الضريبية، أو DigiD (<a href="/articles/digid-registration-guide.html">دليل DigiD</a>).</li></ul>'
'<h2 id="who">من يجب أن يسجّل ومتى؟</h2>'
+T([['ستسكن في هولندا أكثر من 4 أشهر','سجّل في BRP كمقيم، <strong>خلال 5 أيام</strong> من الوصول (RvIG يذكر «5 أيام عمل»). عملياً: سجّل بأسرع وقت.'],
    ['ستبقى أقل من 4 أشهر (عمل موسمي، دراسة قصيرة)','تسجيل «غير مقيم» في <strong>RNI</strong> في أحد 19 بلدية بمكاتب RNI. غير إلزامي، لكنه ضروري إن احتجت BSN.'],
    ['طالب لجوء في مركز الاستقبال','التسجيل والـBSN يتمان عادة عبر إجراءات الاستقبال؛ بعد الحصول على الإقامة والسكن تسجل في بلديتك الجديدة.']],
   ['وضعك','ما تفعله'])
+'<p><strong>شرط الإقامة القانونية:</strong> جنسية هولندية أو أوروبية، أو تصريح إقامة ساري. قد يُؤجل التسجيل إن كان طلب إقامتك قيد المعالجة أو كانت هويتك قيد التحقق.</p>'
'<h2 id="documents">الوثائق المطلوبة</h2>'
+T([['هوية سارية','جواز سفر أو بطاقة هوية (رخصة القيادة لا تكفي في كثير من البلديات)'],
    ['إثبات الإقامة القانونية','بطاقة الإقامة، أو رسالة IND، أو تأشيرة MVV'],
    ['إثبات السكن','عقد إيجار، أو عقد شراء، أو <strong>إذن مكتوب من الساكن الرئيسي</strong> مع نسخة من هويته'],
    ['وثائق مدنية أجنبية','شهادة الميلاد، عقد الزواج أو الطلاق، إن وُجدت؛ قد تطلب البلدية تصديقاً أو ترجمة محلفة حسب البلد']],
   ['الوثيقة','التفاصيل'])
+'<p>مثال من بلدية لاهاي: التسجيل الأول مجاني، ويصلك BSN بالبريد خلال 4 أسابيع. كل بلدية لها طريقة حجز موعد خاصة؛ ابحث في موقع بلديتك عن «eerste inschrijving vanuit het buitenland».</p>'
'<h2 id="fraud">احذر: احتيال العناوين</h2><p>يحذّر RvIG من <strong>شراء عنوان سكن أو بريد</strong> عبر مواقع أو شركات. هذا احتيال عناوين قد يؤدي إلى مشاكل جدية: إلغاء تسجيلك، استرداد المرتجعات الضريبية، وغرامات. إن عرض عليك أحد «عنواناً مقابل مال» فلا تقبل، ويمكنك الإبلاغ لدى مركز بلاغات الاحتيال (CMI).</p>'
'<h2 id="correct">بياناتك خاطئة في BRP؟</h2><ul><li>تواصل مع بلديتك وأحضر الإثبات (مثلاً وثيقة ميلاد صحيحة).</li><li>تقرر البلدية <strong>خلال شهر</strong>.</li><li>الأخطاء الشائعة: الاسم بالحروف اللاتينية، تاريخ الميلاد (01-01)، الحالة المدنية. صححها مبكراً، لأنها تنتقل إلى IND وBelastingdienst وDUO ووثائقك المستقبلية.</li></ul>'
'<h2 id="privacy">حماية بياناتك</h2><ul><li>اطّلع على بياناتك مجاناً في <strong>MijnOverheid</strong> (MijnGegevens) بـDigiD.</li><li>يمكنك طلب <strong>تقييد تزويد البيانات</strong> (verstrekkingsbeperking) من البلدية، حتى لا تُعطى بياناتك لبعض المنظمات غير الحكومية.</li></ul>'
'<h2 id="extract">مستخرج BRP (uittreksel)</h2><p>تطلبه من بلديتك؛ المستخرج العادي فيه الاسم والعنوان وتاريخ الميلاد، وهناك أنواع موسعة. اذكر دائماً لماذا تحتاجه. حسب RvIG: مجاني عند التسجيل الأول أو العودة، والنسخة الورقية مدفوعة غالباً (السعر حسب البلدية).</p>'
'<h2 id="after">بعد الحصول على BSN: الخطوات التالية</h2><ol><li>فعّل <a href="/articles/digid-registration-guide.html">DigiD</a>.</li><li>اشترك في <a href="/articles/health-insurance-newcomers.html">التأمين الصحي</a> (إلزامي).</li><li>سجّل عند <a href="/articles/huisarts-registration.html">طبيب عام</a>.</li><li>افتح حساباً بنكياً (وفعّل تطبيق البنك: <a href="/articles/ing-bank-app-card-guide.html">دليل تطبيق ING</a>) واطلب المرتجعات الضريبية المستحقة (<a href="/articles/zorgtoeslag-guide.html">المرتجعات الضريبية للتأمين الصحي</a>).</li><li>عند الانتقال لاحقاً، أبلغ البلدية (<a href="/articles/change-address-netherlands.html">دليل تغيير العنوان</a>).</li><li>إن كانت لديك رخصة قيادة من بلدك فراجع <a href="/articles/foreign-driving-license-exchange.html">دليل تبديل رخصة القيادة الأجنبية</a>.</li></ol>'
'<h2 id="mistakes">أخطاء شائعة</h2><ol><li>تأخير التسجيل أسابيع: يؤخر كل شيء (العمل، التأمين، المرتجعات الضريبية).</li><li>السكن عند شخص دون إذن مكتوب منه.</li><li>قبول «عنوان مدفوع».</li><li>ترك أخطاء الاسم أو التاريخ دون تصحيح.</li><li>إعطاء BSN لكل من يطلبه؛ أعطه فقط لجهات رسمية وصاحب العمل والطبيب والبنك.</li></ol>'),
faq=[('متى يجب أن أسجل في البلدية؟','خلال 5 أيام من وصولك إن كنت ستسكن في هولندا أكثر من 4 أشهر.'),
('كم يكلف التسجيل؟','التسجيل في BRP مجاني.'),
('كيف أحصل على BSN؟','تلقائياً عند تسجيلك في BRP، أو عبر تسجيل RNI إن كانت إقامتك أقل من 4 أشهر.'),
('أسكن عند صديق، هل يمكنني التسجيل على عنوانه؟','نعم، بإذن مكتوب من الساكن الرئيسي ونسخة من هويته، وحسب قواعد البلدية.'),
('اسمي مكتوب خطأ في BRP، ماذا أفعل؟','تواصل مع البلدية بالإثبات؛ القرار خلال شهر.'),
('هل يمكن شراء عنوان للتسجيل؟','لا. هذا احتيال عناوين يحذر منه RvIG وقد يكلفك غالياً.')],
src_note='راجعنا Rijksoverheid وRvIG وNederland Wereldwijd وبلدية لاهاي (مثالاً) في 5 أكتوبر 2026. الوثائق وطريقة الحجز تختلف قليلاً بين البلديات؛ راجع موقع بلديتك.')

NL=dict(title='Inschrijven bij de gemeente en een BSN krijgen in 2026: wanneer en hoe, documenten, RNI bij korter dan 4 maanden, gegevens corrigeren en een BRP-uittreksel',
seo_title='BSN aanvragen en inschrijven bij de gemeente',
crumb='BSN en inschrijving',
desc='BSN aanvragen en inschrijven bij de gemeente: binnen 5 dagen als je langer dan 4 maanden blijft, welke documenten je nodig hebt en RNI bij kort verblijf.',
summary='<ol><li><strong>Woon je langer dan 4 maanden in Nederland</strong>, schrijf je dan <strong>binnen 5 dagen</strong> na aankomst in bij de gemeente (BRP). Gratis.</li><li>Je krijgt een <strong>BSN</strong> (9 cijfers, onbeperkt geldig).</li><li>Nodig: geldig ID, bewijs van rechtmatig verblijf, bewijs van bewoning en eventueel buitenlandse akten.</li><li><strong>Korter dan 4 maanden</strong>: inschrijving in de RNI bij een van de 19 RNI-loketten, ook met BSN.</li><li><strong>Koop geen woon- of postadres</strong>: dat is adresfraude.</li></ol>',
body=(
'<h2 id="what">Wat zijn de BRP en het BSN?</h2><ul><li><strong>BRP</strong>: de basisregistratie personen bij de gemeente (naam, adres, geboortedatum, burgerlijke staat).</li><li><strong>BSN</strong>: persoonlijk nummer van 9 cijfers, onbeperkt geldig, voor contact met overheid, belastingen, zorg, werk en bank.</li><li>Zonder BSN geen officieel werk, bankrekening, zorgverzekering, toeslagen of <a href="/nl/articles/digid-registration-guide.html">DigiD</a>.</li></ul>'
'<h2 id="who">Wie moet zich inschrijven en wanneer?</h2>'
+T([['Langer dan 4 maanden in Nederland','Inschrijven als ingezetene <strong>binnen 5 dagen</strong> (RvIG: 5 werkdagen). Doe het zo snel mogelijk.'],['Korter dan 4 maanden','Inschrijving als niet-ingezetene in de <strong>RNI</strong> (19 gemeenten met RNI-loket); niet verplicht, wel nodig voor een BSN.'],['Asielzoeker in de opvang','Inschrijving verloopt via de opvang; na vergunning en woning schrijf je je in bij je nieuwe gemeente.']],['Situatie','Actie'])
+'<p><strong>Rechtmatig verblijf:</strong> Nederlandse of EU-nationaliteit of een geldige verblijfsvergunning. Inschrijving kan worden uitgesteld als je aanvraag nog loopt of je identiteit wordt onderzocht.</p>'
'<h2 id="documents">Documenten</h2>'
+T([['Geldig ID','Paspoort of ID-kaart (geen rijbewijs bij veel gemeenten)'],['Rechtmatig verblijf','Verblijfsdocument, IND-brief of mvv'],['Bewijs van bewoning','Huurcontract, koopakte of <strong>toestemming van de hoofdbewoner</strong> met kopie ID'],['Buitenlandse akten','Geboorte-, huwelijks- of scheidingsakte; soms gelegaliseerd of beëdigd vertaald']],['Document','Toelichting'])
+'<p>Voorbeeld Den Haag: eerste inschrijving gratis, BSN binnen 4 weken per post. Zoek op de site van je gemeente naar «eerste inschrijving vanuit het buitenland».</p>'
'<h2 id="fraud">Pas op voor adresfraude</h2><p>De RvIG waarschuwt: <strong>koop geen woon- of postadres</strong> via websites of bedrijven. Dat leidt tot uitschrijving, terugvordering van toeslagen en boetes. Melden kan bij het CMI.</p>'
'<h2 id="correct">Gegevens fout in de BRP?</h2><ul><li>Neem contact op met je gemeente met bewijsstukken.</li><li>De gemeente beslist <strong>binnen een maand</strong>.</li><li>Corrigeer fouten in naam, geboortedatum of burgerlijke staat snel: ze gaan door naar IND, Belastingdienst en DUO.</li></ul>'
'<h2 id="privacy">Je gegevens beschermen</h2><ul><li>Bekijk je gegevens gratis via <strong>MijnOverheid</strong> (MijnGegevens) met DigiD.</li><li>Vraag een <strong>verstrekkingsbeperking</strong> aan bij de gemeente.</li></ul>'
'<h2 id="extract">Uittreksel BRP</h2><p>Aanvragen bij je woongemeente; standaard met naam, adres en geboortedatum, uitgebreid mogelijk. Gratis bij eerste inschrijving of terugkeer; papieren uittreksel meestal betaald (prijs per gemeente).</p>'
'<h2 id="after">Daarna</h2><ol><li><a href="/nl/articles/digid-registration-guide.html">DigiD</a> aanvragen.</li><li><a href="/nl/articles/health-insurance-newcomers.html">Zorgverzekering</a> afsluiten.</li><li>Inschrijven bij een <a href="/nl/articles/huisarts-registration.html">huisarts</a>.</li><li>Bankrekening (en je bankapp: <a href="/nl/articles/ing-bank-app-card-guide.html">ING App-gids</a>) en <a href="/nl/articles/zorgtoeslag-guide.html">zorgtoeslag</a>.</li><li>Verhuizing later doorgeven (<a href="/nl/articles/change-address-netherlands.html">adreswijziging</a>).</li><li>Rijbewijs uit je herkomstland? Zie onze <a href="/nl/articles/foreign-driving-license-exchange.html">gids over een buitenlands rijbewijs omwisselen</a>.</li></ol>'
'<h2 id="mistakes">Veelgemaakte fouten</h2><ol><li>Weken wachten met inschrijven.</li><li>Inwonen zonder schriftelijke toestemming.</li><li>Een «betaald adres» accepteren.</li><li>Fouten in naam of datum laten staan.</li><li>Je BSN aan iedereen geven.</li></ol>'),
faq=[('Wanneer moet ik me inschrijven?','Binnen 5 dagen na aankomst als je langer dan 4 maanden blijft.'),
('Wat kost inschrijven?','Inschrijving in de BRP is gratis.'),
('Hoe krijg ik een BSN?','Automatisch bij inschrijving in de BRP, of via de RNI bij verblijf korter dan 4 maanden.'),
('Ik woon bij een vriend. Kan ik me daar inschrijven?','Ja, met schriftelijke toestemming van de hoofdbewoner en kopie van zijn ID.'),
('Mijn naam staat fout in de BRP.','Neem contact op met de gemeente met bewijs; besluit binnen een maand.'),
('Mag ik een adres kopen om me in te schrijven?','Nee, dat is adresfraude.')],
src_note='Gecontroleerd bij Rijksoverheid, RvIG, Nederland Wereldwijd en (als voorbeeld) gemeente Den Haag op 5 oktober 2026. Documenten en afspraakroute verschillen per gemeente.')
#xlink
AR['body']+='<p><strong>مصطلح غير مفهوم في رسالتك؟</strong> ابحث عنه في <a href="/articles/dutch-government-terms-glossary.html">قاموس المصطلحات الحكومية الهولندية</a> (141 مصطلحاً مع النطق والمعنى).</p>'
NL['body']+='<p><strong>Een woord in uw brief niet begrepen?</strong> Zoek het op in <a href="/nl/articles/dutch-government-terms-glossary.html">Overheidstaal uitgelegd</a> (141 begrippen met het Arabische woord).</p>'

AR['body']+='<p class="gn-related-tools"><strong>روابط مفيدة:</strong> <a href="/calculators/mijn-gemeente.html">بلديتي</a>: اكتب رمزك البريدي وشوف بلديتك وروابط التسجيل فيها.</p>'
NL['body']+='<p class="gn-related-tools"><strong>Handig:</strong> <a href="/nl/calculators/mijn-gemeente.html">Mijn gemeente</a>: vul je postcode in en zie je gemeente en de inschrijflinks.</p>'
#deepen-2026-12-21 (Rijksoverheid, RvIG and Nederland Wereldwijd pages re-read 21-12-2026)
AR['body']+=('<h2 id="appointment">ماذا تحضر معك إلى موعد التسجيل الأول؟</h2><ul>'
'<li><strong>الأصول</strong> لا النسخ: جواز السفر، وإثبات أنك تستطيع السكن في هولندا (إقامة أو رسالة IND) إن لزم.</li>'
'<li>شهادات الميلاد (لك ولأطفالك)، وعقود الزواج، <strong>ومنها عقود الزيجات السابقة</strong>.</li>'
'<li><strong>زوجك وأطفالك</strong> الذين جاؤوا معك يجب أن يحضروا معك إلى البلدية.</li>'
'<li>بلا عنوان ثابت (مثلاً لأنك في مؤسسة أو تعمل على سفينة) يمكن التسجيل على <strong>عنوان بريدي</strong> (briefadres)، والبلدية تقرر إن كان مسموحاً.</li></ul>'
'<h2 id="exceptions">متى لا يلزمك التسجيل خلال 5 أيام؟</h2>'
+T([['تنتظر قرار إقامة (لا إقامة سارية بعد)','لا يلزمك التسجيل خلال 5 أيام. تسجّل بعد الحصول على الإقامة.'],
['هويتك قيد التحقق','يمكنك انتظار نتيجة التحقق، ثم التسجيل.'],
['طالب لجوء يسكن في مركز COA','يسجّل COA إقامتك في الأشهر الستة الأولى. بعدها، أو إن سكنت خارج المركز قبل ذلك، تسجّل في «BRP-straat»؛ البلدية تشرح لك.'],
['تقيم أقل من 4 أشهر','تسجيل «غير مقيم» (RNI) بعنوان خارج هولندا، وتحصل أيضاً على BSN. يكفي جواز أو هوية سارية.']],['وضعك','ما تفعله'])
+'<h2 id="duties">واجباتك بعد التسجيل</h2>'
+T([['الانتقال داخل هولندا','أبلغ البلدية الجديدة بين <strong>4 أسابيع قبل</strong> الانتقال و<strong>5 أيام بعده</strong>.'],
['السفر أكثر من 8 أشهر خلال سنة','أبلغ بلديتك <strong>خلال 5 أيام قبل</strong> السفر، ويجب إلغاء تسجيلك حتى لو احتفظت ببيتك.'],
['تغيّرت بياناتك في الخارج (زواج، ولادة)','عند عودتك أحضر الوثائق الأصلية.'],
['التعامل مع الحكومة','يجب أن تثبت هويتك بوثيقة سارية، وأن تعطي البلدية معلومات إضافية إن طلبتها.']],['الحالة','الواجب'])
+'<p>حسب RvIG يمكن للبلدية فرض <strong>غرامة إدارية حتى 325 يورو</strong> إن خالفت قانون BRP، مثلاً إن تأخرت في الإبلاغ عن الانتقال. كل بلدية تقرر إن كانت تفرضها، ويمكنك الاعتراض على قرار الغرامة.</p>'
'<h2 id="data-rights">حقوقك في بياناتك</h2><ul>'
'<li>عند التسجيل الأول (أو العودة للسكن في هولندا) تحصل على <strong>نظرة عامة مجانية</strong> على بياناتك. الاطلاع لدى البلدية مجاني، والنسخة الورقية مدفوعة غالباً.</li>'
'<li>رقم BSN مكتوب على جواز السفر ورخصة القيادة وبطاقة الهوية الهولندية. إن لم يكن موجوداً تطلبه من البلدية.</li>'
'<li>منذ 6 يناير 2014 لا يسجل BRP الجنسيات المتعددة؛ يسجل فقط إن كانت لديك جنسية هولندية أو أجنبية.</li>'
'<li>يمكنك أن تسأل بلديتك مجاناً: أي جهات تلقت بياناتك؟ الرد خلال شهر. أو انظر في MijnOverheid تحت «Gedeelde persoonsgegevens».</li>'
'<li>الجهات الحكومية (مثل Belastingdienst) تتلقى بياناتك دائماً. حالياً الجهة الوحيدة التي يمكنك إيقاف تزويدها بالبيانات بطلب «verstrekkingsbeperking» هي SILA (إدارة عضوية الكنائس).</li>'
'<li>إن لم تُحل مشكلة بيانات خاطئة مع البلدية فتواصل مع <strong>Meldpunt Fouten in Overheidsregistraties (MFO)</strong>.</li>'
'<li>المولود الجديد يحصل على BSN تلقائياً عند تسجيل الولادة إن كانت الأم تسكن في هولندا.</li></ul>'
'<h2 id="examples">أمثلة توضيحية</h2><p><strong>أمثلة توضيحية وليست حالات أشخاص حقيقيين.</strong></p>'
+T([['وصلت يوم الاثنين بإقامة سارية لسنتين، مع زوجتك وطفلين','سجّلوا خلال 5 أيام عمل، أي حتى الاثنين التالي. يحضر الجميع، ومعكم الجوازات وشهادات الميلاد وعقد الزواج الأصلية.'],
['عامل موسمي لـ 3 أشهر','لا تسجيل كمقيم. تسجيل في RNI في أحد مكاتب البلديات الـ 19 بجواز سارٍ، فتحصل على BSN.'],
['تنتظر قرار IND على طلب إقامتك','لا يلزمك التسجيل خلال 5 أيام الآن. سجّل بعد الحصول على الإقامة.'],
['تنتقل إلى بيت جديد في 1 مارس 2027','أبلغ البلدية الجديدة بين 1 فبراير و6 مارس 2027. التأخير قد يكلفك غرامة حتى 325 يورو.'],
['ستعمل 9 أشهر في الخارج وتحتفظ بشقتك','يجب إلغاء تسجيلك والإبلاغ خلال 5 أيام قبل السفر، رغم الاحتفاظ بالشقة. رقم BSN يبقى صالحاً.'],
['اسمك مكتوب بحرف خطأ','اطلب التصحيح من البلدية مع الإثبات (مثل شهادة الميلاد). القرار خلال شهر. وإن لم تُحل المشكلة فتواصل مع MFO.']],['الحالة','ما تفعله'])
)
AR['faq']+=[('هل يجب أن تأتي عائلتي معي إلى البلدية؟','نعم، الزوج والأطفال الذين جاؤوا معك يجب أن يحضروا التسجيل معك.'),
('ما الوثائق الأصلية التي أحضرها؟','جواز السفر، وإثبات الإقامة إن لزم، وشهادات الميلاد لك ولأطفالك، وعقود الزواج ومنها السابقة.'),
('أنتظر قرار الإقامة، هل يجب التسجيل خلال 5 أيام؟','لا. حسب Rijksoverheid لا يلزمك التسجيل خلال 5 أيام وأنت تنتظر الإقامة. تسجّل بعدها.'),
('أسكن في مركز COA، هل أسجل في البلدية؟','يسجّل COA إقامتك في الأشهر الستة الأولى. بعدها، أو إن سكنت خارج المركز، تسجّل في BRP-straat.'),
('متى أبلغ عن الانتقال داخل هولندا؟','بين 4 أسابيع قبل الانتقال و5 أيام بعده، للبلدية التي تنتقل إليها.'),
('ما الغرامة إن تأخرت؟','حسب RvIG يمكن للبلدية فرض غرامة إدارية حتى 325 يورو، وكل بلدية تقرر إن كانت تفرضها. يمكنك الاعتراض.'),
('سأسافر سنة للعمل في الخارج، ماذا أفعل؟','إن بقيت أكثر من 8 أشهر خلال سنة في الخارج فألغِ تسجيلك، وأبلغ خلال 5 أيام قبل السفر، حتى لو احتفظت ببيتك.'),
('أين أجد رقم BSN؟','على جواز السفر أو رخصة القيادة أو بطاقة الهوية الهولندية. وإن لم يكن مكتوباً فاسأل البلدية.'),
('لدي جنسيتان، هل تُسجّلان كلتاهما؟','لا. منذ 6 يناير 2014 يسجل BRP فقط إن كانت لديك جنسية هولندية أو أجنبية.'),
('كيف أعرف من حصل على بياناتي؟','اسأل بلديتك مجاناً (الرد خلال شهر)، أو انظر في MijnOverheid تحت «Gedeelde persoonsgegevens».')]
AR['src_note']='راجعنا صفحات Rijksoverheid وRvIG وNederland Wereldwijd في 21 ديسمبر 2026. الوثائق وطريقة الحجز تختلف قليلاً بين البلديات؛ راجع موقع بلديتك.'
NL['body']+=('<h2 id="appointment">Wat neem je mee naar de eerste inschrijving?</h2><ul>'
'<li><strong>Originelen</strong>, geen kopieën: je paspoort en zo nodig bewijs dat je in Nederland mag wonen (verblijfsdocument of IND-brief).</li>'
'<li>Geboorteakten (van jezelf en je kinderen) en huwelijksakten, <strong>ook van eerdere huwelijken</strong>.</li>'
'<li><strong>Partner en kinderen</strong> die meekwamen, moeten mee naar het gemeentehuis.</li>'
'<li>Geen vast woonadres (bijvoorbeeld in een instelling of als schipper)? Dan een <strong>briefadres</strong>; de gemeente bepaalt of dat mag.</li></ul>'
'<h2 id="exceptions">Wanneer hoef je je niet binnen 5 dagen in te schrijven?</h2>'
+T([['Je wacht nog op een verblijfsvergunning','Je hoeft je niet binnen 5 dagen in te schrijven. Daarna wel.'],
['Je identiteit wordt onderzocht','Je mag de uitkomst afwachten en schrijft je daarna in.'],
['Asielzoeker in een COA-azc','Het COA registreert je verblijf de eerste zes maanden. Daarna, of als je eerder buiten het azc woont, schrijf je je in bij een BRP-straat.'],
['Korter dan 4 maanden in Nederland','Inschrijving als niet-ingezetene (RNI) met een adres buiten Nederland, ook met een BSN. Een geldig identiteitsdocument is genoeg.']],['Situatie','Wat je doet'])
+'<h2 id="duties">Je plichten na inschrijving</h2>'
+T([['Verhuizen binnen Nederland','Geef het door aan je nieuwe gemeente tussen <strong>4 weken vóór</strong> en <strong>5 dagen na</strong> de verhuizing.'],
['Meer dan 8 maanden per jaar in het buitenland','Geef het <strong>binnen 5 dagen vóór vertrek</strong> door; uitschrijven moet, ook als je je huis aanhoudt.'],
['Gegevens veranderd in het buitenland (huwelijk, kind)','Laat bij terugkeer de originele documenten zien.'],
['Contact met de overheid','Je moet je kunnen identificeren met een geldig document en de gemeente nadere inlichtingen geven als zij dat vraagt.']],['Situatie','Plicht'])
+'<p>Volgens de RvIG kan de gemeente een <strong>bestuurlijke boete tot € 325</strong> opleggen bij een overtreding van de Wet BRP, bijvoorbeeld als je je verhuizing niet op tijd doorgeeft. Elke gemeente kiest zelf of ze een boete oplegt; je kunt bezwaar maken.</p>'
'<h2 id="data-rights">Je rechten over je gegevens</h2><ul>'
'<li>Bij eerste inschrijving (of terugkeer naar Nederland) krijg je een <strong>gratis overzicht</strong> van je gegevens. Inzien bij de gemeente is gratis; een papieren afschrift meestal niet.</li>'
'<li>Je BSN staat op je paspoort, rijbewijs en identiteitskaart. Staat het er niet op, vraag het dan op bij de gemeente.</li>'
'<li>Sinds 6 januari 2014 registreert de BRP geen meerdere nationaliteiten meer; alleen of je een Nederlandse of buitenlandse nationaliteit hebt.</li>'
'<li>Je kunt je gemeente gratis vragen aan welke instanties je gegevens zijn verstrekt (antwoord binnen een maand), of kijken in MijnOverheid onder ‘Gedeelde persoonsgegevens’.</li>'
'<li>Overheidsinstanties (zoals de Belastingdienst) krijgen je gegevens altijd. Op dit moment kun je met een verstrekkingsbeperking alleen de verstrekking aan de SILA (kerkelijke ledenadministratie) stopzetten.</li>'
'<li>Kom je er met de gemeente niet uit over foute gegevens, neem dan contact op met het <strong>Meldpunt Fouten in Overheidsregistraties (MFO)</strong>.</li>'
'<li>Een pasgeboren kind krijgt automatisch een BSN bij de geboorteaangifte als de moeder in Nederland woont.</li></ul>'
'<h2 id="examples">Voorbeelden</h2><p><strong>Illustratief, geen echte personen.</strong></p>'
+T([['Maandag aangekomen met een verblijfsvergunning voor 2 jaar, met partner en 2 kinderen','Inschrijven binnen 5 werkdagen, dus uiterlijk de maandag erna. Iedereen gaat mee, met originele paspoorten, geboorteakten en huwelijksakte.'],
['Seizoenwerker voor 3 maanden','Geen inschrijving als ingezetene. Inschrijving in de RNI bij een van de 19 RNI-gemeenten met een geldig paspoort; je krijgt een BSN.'],
['Je wacht op een IND-besluit over je verblijf','Je hoeft je nu niet binnen 5 dagen in te schrijven. Schrijf je in na het krijgen van de vergunning.'],
['Verhuizing naar een nieuwe woning op 1 maart 2027','Doorgeven aan de nieuwe gemeente tussen 1 februari en 6 maart 2027. Te laat kan een boete tot € 325 opleveren.'],
['9 maanden werken in het buitenland, woning aanhouden','Uitschrijven en binnen 5 dagen vóór vertrek doorgeven, ook al houd je je woning aan. Je BSN blijft geldig.'],
['Je naam staat met een verkeerde letter in de BRP','Vraag correctie aan bij de gemeente met bewijs (bijvoorbeeld je geboorteakte). Besluit binnen een maand; lukt het niet, neem contact op met het MFO.']],['Situatie','Wat je doet'])
)
NL['faq']+=[('Moet mijn gezin mee naar de gemeente?','Ja, partner en kinderen die met je meekwamen, moeten mee naar het gemeentehuis.'),
('Welke originele documenten neem ik mee?','Je paspoort, zo nodig bewijs van verblijfsrecht, geboorteakten van jezelf en je kinderen en huwelijksakten, ook van eerdere huwelijken.'),
('Ik wacht op mijn verblijfsvergunning. Moet ik me binnen 5 dagen inschrijven?','Nee. Volgens de Rijksoverheid hoeft dat niet zolang je op je vergunning wacht. Daarna wel.'),
('Ik woon in een azc. Moet ik me inschrijven?','Het COA registreert je verblijf de eerste zes maanden. Daarna, of als je eerder buiten het azc woont, schrijf je je in bij een BRP-straat.'),
('Wanneer geef ik een verhuizing binnen Nederland door?','Tussen 4 weken vóór en 5 dagen na de verhuizing, bij je nieuwe gemeente.'),
('Wat is de boete als ik te laat ben?','Volgens de RvIG kan de gemeente een bestuurlijke boete tot € 325 opleggen; elke gemeente kiest zelf. Je kunt bezwaar maken.'),
('Ik ga een jaar in het buitenland werken. Wat moet ik doen?','Ben je meer dan 8 maanden per jaar weg, schrijf je dan uit en geef het binnen 5 dagen vóór vertrek door, ook als je je huis aanhoudt.'),
('Waar vind ik mijn BSN?','Op je paspoort, rijbewijs of identiteitskaart. Staat het er niet op, vraag het dan op bij de gemeente.'),
('Ik heb twee nationaliteiten. Staan die allebei in de BRP?','Nee. Sinds 6 januari 2014 staat in de BRP alleen of je de Nederlandse of een buitenlandse nationaliteit hebt.'),
('Hoe zie ik wie mijn gegevens heeft gekregen?','Vraag het gratis aan je gemeente (antwoord binnen een maand) of kijk in MijnOverheid onder ‘Gedeelde persoonsgegevens’.')]
NL['src_note']='Gecontroleerd bij Rijksoverheid, RvIG en Nederland Wereldwijd op 21 december 2026. Documenten en afspraakroute verschillen per gemeente; check de site van je gemeente.'
