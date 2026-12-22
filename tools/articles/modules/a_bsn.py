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
'<h2 id="what">ما هو BRP وما هو BSN؟</h2><ul><li><strong>BRP</strong> هو سجل السكان الهولندي لدى البلديات: اسمك وعنوانك وتاريخ ميلادك وحالتك المدنية.</li><li><strong>BSN</strong> رقم شخصي من 9 أرقام، تحصل عليه عند تسجيلك في BRP، ويبقى صالحاً دون حد. تستخدمه في التعامل مع الحكومة والضرائب والتأمين الصحي والطبيب والبنك والعمل.</li><li>بدون BSN لا تستطيع عملياً: العمل رسمياً، فتح حساب بنكي، التأمين الصحي، البدلات، أو DigiD (<a href="/articles/digid-registration-guide.html">دليل DigiD</a>).</li></ul>'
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
'<h2 id="fraud">احذر: احتيال العناوين</h2><p>يحذّر RvIG من <strong>شراء عنوان سكن أو بريد</strong> عبر مواقع أو شركات. هذا احتيال عناوين قد يؤدي إلى مشاكل جدية: إلغاء تسجيلك، استرداد البدلات، وغرامات. إن عرض عليك أحد «عنواناً مقابل مال» فلا تقبل، ويمكنك الإبلاغ لدى مركز بلاغات الاحتيال (CMI).</p>'
'<h2 id="correct">بياناتك خاطئة في BRP؟</h2><ul><li>تواصل مع بلديتك وأحضر الإثبات (مثلاً وثيقة ميلاد صحيحة).</li><li>تقرر البلدية <strong>خلال شهر</strong>.</li><li>الأخطاء الشائعة: الاسم بالحروف اللاتينية، تاريخ الميلاد (01-01)، الحالة المدنية. صححها مبكراً، لأنها تنتقل إلى IND وBelastingdienst وDUO ووثائقك المستقبلية.</li></ul>'
'<h2 id="privacy">حماية بياناتك</h2><ul><li>اطّلع على بياناتك مجاناً في <strong>MijnOverheid</strong> (MijnGegevens) بـDigiD.</li><li>يمكنك طلب <strong>تقييد تزويد البيانات</strong> (verstrekkingsbeperking) من البلدية، حتى لا تُعطى بياناتك لبعض المنظمات غير الحكومية.</li></ul>'
'<h2 id="extract">مستخرج BRP (uittreksel)</h2><p>تطلبه من بلديتك؛ المستخرج العادي فيه الاسم والعنوان وتاريخ الميلاد، وهناك أنواع موسعة. اذكر دائماً لماذا تحتاجه. حسب RvIG: مجاني عند التسجيل الأول أو العودة، والنسخة الورقية مدفوعة غالباً (السعر حسب البلدية).</p>'
'<h2 id="after">بعد الحصول على BSN: الخطوات التالية</h2><ol><li>فعّل <a href="/articles/digid-registration-guide.html">DigiD</a>.</li><li>اشترك في <a href="/articles/health-insurance-newcomers.html">التأمين الصحي</a> (إلزامي).</li><li>سجّل عند <a href="/articles/huisarts-registration.html">طبيب عام</a>.</li><li>افتح حساباً بنكياً (وفعّل تطبيق البنك: <a href="/articles/ing-bank-app-card-guide.html">دليل تطبيق ING</a>) واطلب البدلات المستحقة (<a href="/articles/zorgtoeslag-guide.html">بدل الرعاية</a>).</li><li>عند الانتقال لاحقاً، أبلغ البلدية (<a href="/articles/change-address-netherlands.html">دليل تغيير العنوان</a>).</li><li>إن كانت لديك رخصة قيادة من بلدك فراجع <a href="/articles/foreign-driving-license-exchange.html">دليل تبديل رخصة القيادة الأجنبية</a>.</li></ol>'
'<h2 id="mistakes">أخطاء شائعة</h2><ol><li>تأخير التسجيل أسابيع: يؤخر كل شيء (العمل، التأمين، البدلات).</li><li>السكن عند شخص دون إذن مكتوب منه.</li><li>قبول «عنوان مدفوع».</li><li>ترك أخطاء الاسم أو التاريخ دون تصحيح.</li><li>إعطاء BSN لكل من يطلبه؛ أعطه فقط لجهات رسمية وصاحب العمل والطبيب والبنك.</li></ol>'),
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
#deepen-2026-12-21 (Rijksoverheid-pagina's over BRP-inschrijving, bsn en uittreksel herlezen 21-12-2026; rvig.nl en nederlandwereldwijd.nl niet bereikbaar)
AR['body']+='''<h2 id="examples">أمثلة توضيحية: ماذا أفعل في وضعي؟</h2>
<p><strong>أمثلة توضيحية وليست حالات أشخاص حقيقيين.</strong> هذه حالات افتراضية تشرح القواعد المنشورة في <a href="#sources">Rijksoverheid</a>، ولا تغني عن مراجعة موقع بلديتك.</p>
<ul><li><strong>وصلتُ لأسكن مع عائلتي لمدة طويلة:</strong> ستبقى أكثر من 4 أشهر، فعليك التسجيل كمقيم في BRP <strong>خلال 5 أيام من وصولك</strong>. إن جاء شريكك وأطفالك معك فعليهم الحضور معك إلى مبنى البلدية. التسجيل مجاني، وبعده تحصل على BSN.</li><li><strong>سأبقى 3 أشهر فقط للعمل الموسمي:</strong> أقل من 4 أشهر، فتسجّل كـ«غير مقيم» في BRP بعنوان خارج هولندا، وتحصل أيضاً على BSN.</li><li><strong>أنتظر قرار الإقامة:</strong> إن لم يكن لديك وضع إقامة صالح بعد وكنت تنتظره، فلا يلزمك التسجيل خلال 5 أيام.</li><li><strong>لا أستطيع إثبات هويتي بعد:</strong> قد يلزم تحقيق إضافي. يمكنك انتظار نتيجته، ثم عليك التسجيل بعدها.</li><li><strong>ليس لي عنوان ثابت:</strong> يمكن التسجيل على عنوان بريدي (briefadres) في حالات مثل من يعيش على قارب أو في مؤسسة، وتقرر البلدية إن كان مسموحاً لك.</li></ul>
<h2 id="bsn-facts">معلومات عن BSN يجهلها كثيرون</h2>
<ul><li>BSN هو رقمك الشخصي للتعامل مع الحكومة (الضرائب والرعاية). تحصل عليه حين تُسجَّل في BRP، <strong>ويبقى لك دائماً ولا تنتهي صلاحيته</strong>.</li><li>يتكون من <strong>9 أرقام</strong> وهو مكتوب على جواز السفر ورخصة القيادة وبطاقة الهوية.</li><li>إن كان لديك إثبات هوية وليس عليه BSN، فتطلبه من البلدية.</li><li>المولود الجديد يحصل على BSN تلقائياً عند الإعلان عن ولادته إن كانت الأم تسكن في هولندا.</li><li>يمكن لمن يسكن خارج هولندا أو يبقى أقل من 4 أشهر طلب BSN، مثلاً للـAOW أو البدلات أو الدراسة أو الضرائب.</li></ul>
<h2 id="change">تغيير بياناتك أو تصحيحها</h2>
<ul><li>إن انتقلت إلى بلدية أخرى فأبلغ <strong>البلدية التي تنتقل إليها</strong>.</li><li>الزواج وولادة طفل في هولندا تُسجَّلان في BRP تلقائياً.</li><li>لتصحيح بيان خاطئ، تطلب من <strong>بلدية سكنك</strong> وتُحضر الإثبات (شهادة ميلاد أو عقد زواج مثلاً). وإن لم تتفقا فاتصل بـ<strong>Meldpunt Fouten in Overheidsregistraties (MFO)</strong>.</li><li>غير المقيم يتوجه إلى مكتب RNI لتغيير بياناته.</li></ul>
<h2 id="uittreksel-detail">المستخرج: اذكر السبب دائماً</h2>
<p>المستخرج العادي فيه الاسم والعنوان ومكان السكن وتاريخ الميلاد. تقول Rijksoverheid إن عليك ذكر سبب الطلب (زواج، امتحان، سكن)، لأن هناك مستخرجات فيها بيانات أكثر مثل العناوين السابقة والجنسية. ويمكنك طلب مستخرج لشخص آخر، فاسأل بلديتك عن المستندات المطلوبة. من لا يسكن في هولندا يطلبه عبر RNI.</p>'''
AR['faq']+=[
('أنا قادم مع زوجتي وأطفالي، هل يسجَّلون معي؟','نعم. تقول Rijksoverheid إن على الشريك والأطفال الحضور معك إلى مبنى البلدية خلال 5 أيام من الوصول.'),
('هل أسجّل إن بقيت أقل من 4 أشهر؟','لا يلزمك كمقيم. يمكنك التسجيل كـ«غير مقيم» بعنوان خارج هولندا، وتحصل أيضاً على BSN إن احتجته.'),
('أنتظر قرار الإقامة، هل أسجّل خلال 5 أيام؟','إن لم يكن لديك وضع إقامة صالح وكنت تنتظره فلا يلزمك التسجيل خلال 5 أيام.'),
('لا أملك إثبات هوية الآن، ماذا أفعل؟','قد يلزم تحقيق إضافي. يمكنك انتظار نتيجته، ثم تسجّل بعدها.'),
('أين أجد رقم BSN؟','على جواز السفر ورخصة القيادة وبطاقة الهوية، وهو مكوّن من 9 أرقام. إن لم يكن عليها فاطلبه من البلدية.'),
('هل ينتهي BSN؟','لا. يبقى لك دائماً وصلاحيته غير محدودة.'),
('ماذا عن BSN لمولودي الجديد؟','يحصل عليه تلقائياً عند تسجيل الولادة إن كانت الأم تسكن في هولندا.'),
('انتقلت إلى بلدية أخرى، ماذا أفعل؟','أبلغ بالانتقال البلدية التي ستسكن فيها، لا البلدية القديمة.'),
('هل يمكنني طلب مستخرج BRP لشخص آخر؟','نعم، لكن اسأل بلديتك عن المستندات المطلوبة. واذكر دائماً سبب الطلب.')]
AR['src_note']='راجعنا ثلاث صفحات من Rijksoverheid (التسجيل في BRP، الحصول على BSN، مستخرج BRP) في 21 ديسمبر 2026. لم نستطع إعادة قراءة rvig.nl وnederlandwereldwijd.nl في هذا التاريخ، وبقية الأقسام من مراجعة 5 أكتوبر 2026. الوثائق وطريقة الحجز تختلف بين البلديات؛ راجع موقع بلديتك.'
NL['body']+='''<h2 id="examples">Illustratieve voorbeelden: wat moet ik doen in mijn situatie?</h2>
<p><strong>Illustratief, geen echte personen.</strong> Dit zijn fictieve situaties bij de regels van <a href="#sources">Rijksoverheid</a>; kijk altijd ook op de website van je gemeente.</p>
<ul><li><strong>Ik kom langer in Nederland wonen:</strong> je verblijft langer dan 4 maanden, dus je schrijft je als ingezetene in de BRP in <strong>binnen 5 dagen na aankomst</strong>. Zijn je partner en kinderen meegekomen, dan komen zij mee naar het gemeentehuis. Inschrijven is gratis en daarna krijg je een bsn.</li><li><strong>Ik werk 3 maanden seizoenswerk:</strong> korter dan 4 maanden, dus je laat je inschrijven als niet-ingezetene met een adres buiten Nederland. Ook dan krijg je een bsn.</li><li><strong>Ik wacht op een verblijfsvergunning:</strong> heb je nog geen geldige verblijfsstatus en wacht je erop, dan hoef je je niet binnen 5 dagen in te schrijven.</li><li><strong>Ik kan mijn identiteit nog niet bewijzen:</strong> er kan extra onderzoek nodig zijn. Je mag de uitkomst afwachten en moet je daarna alsnog inschrijven.</li><li><strong>Ik heb geen vast woonadres:</strong> inschrijven kan op een briefadres, bijvoorbeeld bij schippers of in een instelling. De gemeente bepaalt of dat mag.</li></ul>
<h2 id="bsn-facts">Wat je over je bsn moet weten</h2>
<ul><li>Het bsn is je eigen persoonsnummer voor contact met de overheid, zoals zorg en belastingzaken. Je krijgt het zodra je in de BRP staat; het blijft <strong>voor altijd van jou en is onbeperkt geldig</strong>.</li><li>Het bestaat uit <strong>9 cijfers</strong> en staat op je paspoort, rijbewijs en identiteitskaart.</li><li>Staat je bsn niet op je identiteitsbewijs? Vraag het bij de gemeente.</li><li>Een pasgeboren kind krijgt automatisch een bsn bij de geboorteaangifte, als de moeder in Nederland woont.</li><li>Woon je buiten Nederland of kom je korter dan 4 maanden? Dan kun je een bsn aanvragen, bijvoorbeeld voor AOW, toeslagen, studiefinanciering en belastingen.</li></ul>
<h2 id="change">Gegevens wijzigen of corrigeren</h2>
<ul><li>Verhuis je naar een andere gemeente? Geef het door aan de <strong>gemeente waar je naartoe verhuist</strong>.</li><li>Trouwen of een kind krijgen in Nederland wordt automatisch in de BRP ingeschreven.</li><li>Kloppen je gegevens niet? Vraag de <strong>gemeente waar je woont</strong> om een wijziging en neem bewijsstukken mee, zoals een geboorteakte of huwelijksakte. Komen jullie er niet uit, neem dan contact op met het <strong>Meldpunt Fouten in Overheidsregistraties (MFO)</strong>.</li><li>Niet-ingezetenen gaan naar een RNI-loket.</li></ul>
<h2 id="uittreksel-detail">Uittreksel: vermeld altijd waarvoor</h2>
<p>Op het standaarduittreksel staan je naam, adres, woonplaats en geboortedatum. Volgens Rijksoverheid geef je bij je aanvraag altijd aan waarvoor je het nodig hebt (bijvoorbeeld een huwelijk, examen of woning), want er bestaan ook uittreksels met meer gegevens, zoals eerdere adressen of nationaliteit. Je mag een uittreksel voor iemand anders aanvragen; vraag de gemeente welke documenten je meeneemt. Woon je niet in Nederland, dan kan het via de RNI.</p>'''
NL['faq']+=[
('Moeten mijn partner en kinderen meekomen om in te schrijven?','Ja. Volgens Rijksoverheid komen ze mee naar het gemeentehuis, binnen 5 dagen na aankomst.'),
('Moet ik inschrijven als ik korter dan 4 maanden blijf?','Als ingezetene niet. Je kunt je inschrijven als niet-ingezetene met een adres buiten Nederland en krijgt dan ook een bsn.'),
('Ik wacht op mijn verblijfsvergunning. Moet ik binnen 5 dagen inschrijven?','Heb je nog geen geldige verblijfsstatus en wacht je erop, dan hoef je je niet binnen 5 dagen in te schrijven.'),
('Ik kan mijn identiteit niet bewijzen. Wat nu?','Er kan extra onderzoek nodig zijn. Je mag de uitkomst afwachten en daarna schrijf je je alsnog in.'),
('Waar vind ik mijn bsn?','Op je paspoort, rijbewijs en identiteitskaart; het zijn 9 cijfers. Staat het er niet op, vraag het dan bij de gemeente.'),
('Verloopt een bsn?','Nee. Het blijft voor altijd van jou en is onbeperkt geldig.'),
('Hoe krijgt mijn pasgeboren kind een bsn?','Automatisch bij de geboorteaangifte, als de moeder in Nederland woont.'),
('Ik ben verhuisd naar een andere gemeente. Wat moet ik doen?','Geef het door aan de gemeente waar je naartoe verhuist.'),
('Mag ik een uittreksel BRP voor iemand anders aanvragen?','Ja, maar vraag je gemeente welke documenten je meeneemt. Geef altijd aan waarvoor je het uittreksel nodig hebt.')]
NL['src_note']='Drie Rijksoverheid-pagina’s (inschrijven in de BRP, bsn krijgen, uittreksel BRP) geraadpleegd op 21 december 2026. rvig.nl en nederlandwereldwijd.nl konden die dag niet opnieuw worden gelezen; de rest komt uit de controle van 5 oktober 2026. Documenten en afspraken verschillen per gemeente; kijk op de website van je gemeente.'
