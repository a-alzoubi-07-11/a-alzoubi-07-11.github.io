from a_student_finance import T
SLUG='social-assistance-bijstand'
R='https://www.rijksoverheid.nl/'
SRC=[('Rijksoverheid · Wanneer heb ik recht op bijstand?',R+'vraag-en-antwoord/bijstand/wanneer-heb-ik-recht-op-bijstand'),
('Rijksoverheid · Hoe hoog is mijn bijstandsuitkering?',R+'vraag-en-antwoord/bijstand/hoe-hoog-is-mijn-bijstandsuitkering'),
('Rijksoverheid · Bijstand voor jongeren',R+'vraag-en-antwoord/bijstand/welke-regels-gelden-er-voor-de-bijstand-voor-jongeren'),
('Rijksoverheid · Rechten en plichten in de bijstand',R+'vraag-en-antwoord/bijstand/wat-zijn-mijn-rechten-en-plichten-in-de-bijstand'),
('Rijksoverheid · Taaleis in de bijstand',R+'vraag-en-antwoord/bijstand/wat-is-de-taaleis-in-de-bijstand'),
('Rijksoverheid · Nieuwe regels bijstand 2026 en 2027',R+'themas/belastingen-uitkeringen-en-toeslagen/bijstand/nieuwe-regels-bijstand-2026-en-2027'),
('Rijksoverheid · Regels voor bijstand',R+'onderwerpen/bijstand/regels-voor-bijstand'),
('Rijksoverheid · Uitkeringsbedragen per 1 juli 2026',R+'actueel/nieuws/2026/06/11/uitkeringsbedragen-per-1-juli-2026')]

AR=dict(title='المساعدة الاجتماعية (Bijstand) في هولندا 2026: من يستحقها، المبالغ من 1 يوليو، حد المدخرات، الالتزامات وشرط اللغة، والقواعد الجديدة لعامي 2026 و2027',
seo_title='المساعدة الاجتماعية bijstand 2026',
crumb='المساعدة الاجتماعية',
desc='المساعدة الاجتماعية bijstand 2026: من 1 يوليو 1,419.46 يورو شهرياً للشخص الوحيد و2,027.79 للزوجين، حد المدخرات 8,000 يورو، الالتزامات وشرط اللغة 1F.',
summary='<ol><li><strong>Bijstand</strong> هي شبكة الأمان الأخيرة: دخل حتى «الحد الاجتماعي الأدنى» لمن لا يملك دخلاً أو مالاً كافياً، من سن 18 وبإقامة قانونية.</li><li><strong>المبالغ الشهرية من 1 يوليو 2026</strong> (21 سنة حتى سن التقاعد، شاملة بدل العطلة): شخص وحيد <strong>1,419.46</strong> يورو، متزوجان أو ساكنان معاً <strong>2,027.79</strong> يورو.</li><li><strong>حد المدخرات 2026:</strong> 8,000 يورو للشخص الوحيد، و16,000 للأسرة أو الوالد الوحيد.</li><li><strong>الالتزامات:</strong> البحث عن عمل وقبوله، إبلاغ كل تغيير، و<strong>شرط لغة بمستوى 1F</strong> (بسيط جداً).</li><li><strong>جديد 2026:</strong> الهدايا حتى 1,200 يورو سنوياً لا تُبلَّغ، ورعاية قريب لا تخفض المساعدة. <strong>من 2027:</strong> هامش حتى 1,000 يورو سنوياً للدخل المتقلب.</li></ol>',
body=(
'<h2 id="who">من يستحق المساعدة الاجتماعية؟</h2><ul><li>عمرك 18 سنة فأكثر.</li><li>تسكن في هولندا بجنسية هولندية أو إقامة سارية.</li><li>دخلك ومالك أقل من الحد اللازم للعيش (تحت معيار المساعدة).</li><li>لا يحق لك دخل أو دعم آخر قبلها (مثل WW أو تمويل الدراسة) (<a href="/articles/unemployment-benefit-ww.html">إعانة البطالة WW</a>).</li><li>من بلغ سن التقاعد يطلب عبر SVB (<a href="/articles/aow-aio-pension.html">AOW وAIO</a>).</li></ul>'
'<h2 id="amounts">كم المبلغ؟ (1 يوليو 2026، شاملة بدل العطلة)</h2>'
+T([['شخص وحيد، 21 سنة حتى سن التقاعد','1,401.50','<strong>1,419.46</strong>'],['متزوجان أو ساكنان معاً، 21 حتى سن التقاعد','2,002.13','<strong>2,027.79</strong>'],['شخص وحيد بعد سن التقاعد','—','1,587.34'],['متزوجان بعد سن التقاعد','—','2,176.10']],['الحالة (يورو شهرياً)','1 يناير 2026','1 يوليو 2026'])
+'<ul><li><strong>قاعدة تقاسم التكاليف (kostendelersnorm):</strong> إن سكن معك بالغون عمرهم 27 سنة فأكثر (غير شريكك) ينخفض المبلغ؛ كلما زاد عددهم انخفض أكثر. الأبناء تحت 27 لا يُحسبون.</li><li><strong>18–20 سنة:</strong> معيار أقل للشباب، لأن على الأهل واجب النفقة.</li><li>تُرفع المبالغ مرتين سنوياً مع <a href="/articles/minimum-wage-netherlands.html">الحد الأدنى للأجر</a> (14.99 يورو للساعة من 1 يوليو 2026).</li></ul>'
'<h2 id="assets">حد المدخرات والممتلكات (2026)</h2>'
+T([['شخص وحيد','8,000 يورو'],['زوجان/ساكنان معاً','16,000 يورو'],['والد وحيد','16,000 يورو']],['الحالة','حد المدخرات'])
+'<p>يمكن خصم الديون المثبتة؛ لكن قرض الدراسة والديون للعائلة لا تُخصم. السيارة والبيت يُنظر فيهما حسب القواعد والبلدية.</p>'
'<h2 id="youth">الشباب تحت 27</h2><ul><li>تبحث أولاً <strong>4 أسابيع</strong> عن عمل أو دراسة، ثم تقدّم الطلب النهائي.</li><li>الشباب في وضع هش (بلا مأوى، مشكلة نفسية أو جسدية، مشاكل في البيت) يحصلون على المساعدة فوراً.</li><li>منذ 2026 يحتفظ الشباب (15–27) بـ15% من أجرهم إن عملوا بجانب المساعدة.</li></ul>'
'<h2 id="duties">الالتزامات</h2>'
+T([['العمل','قبول العمل المناسب والحفاظ عليه، والتعاون في برامج العودة للعمل'],['المقابل (tegenprestatie)','أنشطة مفيدة للمجتمع بلا أجر إن طلبتها البلدية'],['واجب الإبلاغ','كل تغيير: دخل، ميراث، انتقال، علاقة، هدايا فوق 1,200 يورو سنوياً'],['الهوية','هوية سارية؛ منذ 2026 تقبل رخصة القيادة السارية'],['الإجازة','حتى 28 يوماً سنوياً، بإذن مسبق'],['اللغة','شرط اللغة 1F (انظر أدناه)']],['الالتزام','التفاصيل'])
+'<p>عدم الالتزام قد يخفض المساعدة، ويجب على البلدية مراعاة ظروفك. عدم الإبلاغ يؤدي إلى استرداد المبلغ وقد تُضاف غرامة. وإن لم توافق على قرار البلدية، راجع <a href="/articles/bezwaar-objection-letter.html">دليل تقديم الاعتراض (bezwaar)</a>.</p>'
'<h2 id="language">شرط اللغة في المساعدة الاجتماعية</h2><ul><li>المستوى المطلوب <strong>1F</strong>: قراءة وكتابة نصوص قصيرة وبسيطة (ليس B1).</li><li>الإثبات: 8 سنوات تعليم بالهولندية، أو امتحان الاندماج، أو ما يعادله؛ وإلا تُجري اختبار لغة.</li><li>إن لم تستوفِ الشرط ولم تبذل جهداً: خصم <strong>20%</strong> في أول 6 أشهر، ثم <strong>40%</strong> في الأشهر الستة التالية، ثم حتى <strong>100%</strong>.</li><li>المشاركة في دروس الاندماج تُعد جهداً (<a href="/articles/inburgering-integration-law-2026.html">الاندماج</a>).</li></ul>'
'<h2 id="new">القواعد الجديدة 2026 و2027</h2>'
+T([['1 يناير 2026','يمكن للبلدية الصرف بأثر رجعي حتى 3 أشهر؛ الهدايا حتى 1,200 يورو سنوياً لا تُبلَّغ؛ إعادة الطلب خلال سنة دون كل الوثائق من جديد؛ رعاية قريب (mantelzorg) لا تخفض المساعدة؛ 15% من أجر الشباب يبقى لهم.'],['1 يناير 2027','هامش حتى <strong>1,000 يورو</strong> سنوياً لمن دخله متقلب (عمل جزئي)؛ اعتراف أوسع بالتطوع والدراسة والرعاية كمشاركة؛ دعم للوالد الوحيد.']],['التاريخ','التغيير'])
+'<h2 id="apply">كيف تطلب؟</h2><ol><li>اطلب عبر <strong>werk.nl</strong> أو مباشرة من البلدية.</li><li>جهّز: الهوية، الإقامة، عقد الإيجار، كشوف البنك لكل الحسابات، إثبات الدخل، والديون.</li><li>تطلب البلدية مقابلة وقد تزورك.</li><li>القرار عادة خلال 8 أسابيع؛ اسأل عن «سلفة» إن كنت بلا مال.</li><li>بعدها اطلب أيضاً: <a href="/articles/zorgtoeslag-guide.html">المرتجعات الضريبية للتأمين الصحي</a>، <a href="/articles/housing-rent-allowance-2026.html">المرتجعات الضريبية للإيجار</a>، و<a href="/articles/municipal-taxes-exemption-kwijtschelding.html">إعفاء ضرائب البلدية</a>.</li></ol>'
'<h2 id="work">العمل بجانب المساعدة</h2><p>العمل الجزئي يُخصم من المساعدة عادة، مع استثناءات (مثل نسبة الشباب 15%، وهامش 2027). أبلغ كل دخل فوراً. الهدف من المساعدة الانتقال للعمل؛ اسأل عن برامج البلدية والتدريب (<a href="/articles/trending-jobs-2026.html">المهن المطلوبة</a>).</p>'
'<h2 id="mistakes">أخطاء تكلّف غالياً</h2><ol><li>عدم إبلاغ ساكن جديد أو علاقة.</li><li>تحويلات مالية من العائلة دون إبلاغ (فوق 1,200 يورو).</li><li>السفر دون إذن أو أكثر من 28 يوماً.</li><li>إخفاء حساب بنكي في الخارج.</li><li>تجاهل رسائل البلدية.</li></ol>'),
faq=[('كم مبلغ المساعدة الاجتماعية في 2026؟','من 1 يوليو 2026: 1,419.46 يورو شهرياً للشخص الوحيد و2,027.79 للزوجين (21 سنة حتى سن التقاعد، شاملة بدل العطلة).'),
('كم يمكن أن أملك من مدخرات؟','8,000 يورو للشخص الوحيد، و16,000 للأسرة أو الوالد الوحيد في 2026.'),
('هل يجب أن أتكلم الهولندية؟','نعم بمستوى 1F البسيط. عدم بذل الجهد قد يخفض المساعدة 20% ثم 40% ثم أكثر.'),
('هل أبلغ عن مال تعطيني إياه عائلتي؟','الهدايا حتى 1,200 يورو سنوياً لا تُبلَّغ منذ 2026؛ ما فوقها يجب إبلاغه.'),
('ابني البالغ يسكن معي، هل تنخفض مساعدتي؟','فقط إن كان عمره 27 سنة فأكثر (قاعدة تقاسم التكاليف).'),
('أين أطلب؟','عبر werk.nl أو البلدية؛ ومن بلغ سن التقاعد عبر SVB.')],
src_note='راجعنا صفحات Rijksoverheid عن المساعدة الاجتماعية في 5 أكتوبر 2026. البلديات تنفذ القانون وتختلف في التفاصيل؛ اعتمد على رسائل بلديتك. لم نتمكن من تأكيد نسب قاعدة تقاسم التكاليف ومعيار 18–20 سنة بالأرقام.')

NL=dict(title='Bijstand in 2026: wie recht heeft, normen per 1 juli, vermogensgrens, plichten en taaleis, en de nieuwe regels voor 2026 en 2027',
seo_title='Bijstand 2026: bedragen, voorwaarden en plichten',
crumb='Bijstand',
desc='Bijstand 2026: per 1 juli € 1.419,46 per maand alleenstaand en € 2.027,79 gehuwd, vermogensgrens € 8.000, plichten, taaleis 1F en nieuwe regels 2027.',
summary='<ol><li><strong>Bijstand</strong> is het laatste vangnet: inkomen tot het sociaal minimum voor wie niet genoeg inkomen of vermogen heeft (18+, rechtmatig verblijf).</li><li><strong>Normen per 1 juli 2026</strong> (21 tot AOW, incl. vakantiegeld): alleenstaande <strong>€ 1.419,46</strong>, gehuwd/samenwonend <strong>€ 2.027,79</strong>.</li><li><strong>Vermogensgrens 2026:</strong> € 8.000 alleenstaand, € 16.000 gezin of alleenstaande ouder.</li><li><strong>Plichten:</strong> werk zoeken en aanvaarden, wijzigingen doorgeven en een <strong>taaleis op niveau 1F</strong>.</li><li><strong>Nieuw 2026:</strong> giften tot € 1.200 per jaar hoef je niet te melden; mantelzorg verlaagt de uitkering niet. <strong>2027:</strong> buffer tot € 1.000 bij wisselend inkomen.</li></ol>',
body=(
'<h2 id="who">Wie heeft recht?</h2><ul><li>18 jaar of ouder.</li><li>Wonen in Nederland met Nederlandse nationaliteit of geldige vergunning.</li><li>Te weinig inkomen en vermogen.</li><li>Geen recht op een voorliggende voorziening zoals WW of studiefinanciering (<a href="/nl/articles/unemployment-benefit-ww.html">WW</a>).</li><li>Vanaf AOW-leeftijd via de SVB (<a href="/nl/articles/aow-aio-pension.html">AOW en AIO</a>).</li></ul>'
'<h2 id="amounts">Bedragen (incl. vakantiegeld)</h2>'
+T([['Alleenstaande, 21 tot AOW','1.401,50','<strong>1.419,46</strong>'],['Gehuwd/samenwonend, 21 tot AOW','2.002,13','<strong>2.027,79</strong>'],['Alleenstaande vanaf AOW','—','1.587,34'],['Gehuwd vanaf AOW','—','2.176,10']],['Situatie (€ per maand)','1 januari 2026','1 juli 2026'])
+'<ul><li><strong>Kostendelersnorm:</strong> wonen er volwassenen van 27+ bij je (niet je partner), dan daalt je uitkering. Jongeren onder 27 tellen niet mee.</li><li><strong>18–20 jaar:</strong> lagere jongerennorm (onderhoudsplicht ouders).</li><li>Bedragen stijgen twee keer per jaar mee met het <a href="/nl/articles/minimum-wage-netherlands.html">minimumloon</a> (€ 14,99 per uur per 1 juli 2026).</li></ul>'
'<h2 id="assets">Vermogensgrens 2026</h2>'
+T([['Alleenstaande','€ 8.000'],['Gehuwd/samenwonend','€ 16.000'],['Alleenstaande ouder','€ 16.000']],['Situatie','Grens'])
+'<p>Aantoonbare schulden mogen eraf; studieschuld en schulden bij familie niet.</p>'
'<h2 id="youth">Jongeren onder 27</h2><ul><li>Eerst <strong>4 weken</strong> zoeken naar werk of opleiding, dan de definitieve aanvraag.</li><li>Kwetsbare jongeren krijgen direct bijstand.</li><li>Sinds 2026 houden jongeren (15–27) 15% van hun loon.</li></ul>'
'<h2 id="duties">Plichten</h2>'
+T([['Werk','Werk aanvaarden en behouden, meewerken aan re-integratie'],['Tegenprestatie','Onbetaalde nuttige activiteiten als de gemeente dat vraagt'],['Inlichtingenplicht','Inkomen, erfenis, verhuizing, relatie, giften boven € 1.200 per jaar'],['ID','Geldig ID; sinds 2026 ook een geldig rijbewijs'],['Vakantie','Max. 28 dagen per jaar, vooraf toestemming'],['Taal','Taaleis 1F']],['Plicht','Toelichting'])
+'<p>Niet nakomen kan tot verlaging leiden; de gemeente moet rekening houden met je situatie. Niet melden betekent terugvordering en mogelijk een boete. Ben je het niet eens met een besluit van de gemeente? Zie onze <a href="/nl/articles/bezwaar-objection-letter.html">gids over bezwaar maken</a>.</p>'
'<h2 id="language">Taaleis</h2><ul><li>Niveau <strong>1F</strong>: korte, eenvoudige teksten lezen en schrijven (geen B1).</li><li>Bewijs: 8 jaar Nederlandstalig onderwijs, inburgeringsexamen of gelijkwaardig; anders een taaltoets.</li><li>Geen inspanning: <strong>20%</strong> verlaging de eerste 6 maanden, dan <strong>40%</strong>, daarna tot <strong>100%</strong>.</li><li>Deelname aan inburgeringslessen telt als inspanning (<a href="/nl/articles/inburgering-integration-law-2026.html">inburgeren</a>).</li></ul>'
'<h2 id="new">Nieuwe regels 2026 en 2027</h2>'
+T([['1 januari 2026','Tot 3 maanden terugwerkend uitkeren; giften tot € 1.200 per jaar niet melden; binnen een jaar opnieuw aanvragen zonder alle bewijsstukken; mantelzorg verlaagt de uitkering niet; jongeren houden 15% van hun loon.'],['1 januari 2027','Buffer tot <strong>€ 1.000</strong> per jaar bij schommelend inkomen; ruimere erkenning van vrijwilligerswerk, opleiding en mantelzorg; tegemoetkoming alleenstaande ouders.']],['Datum','Wijziging'])
+'<h2 id="apply">Aanvragen</h2><ol><li>Via <strong>werk.nl</strong> of de gemeente.</li><li>Neem mee: ID, verblijfsdocument, huurcontract, bankafschriften van alle rekeningen, inkomen en schulden.</li><li>Gesprek en soms huisbezoek.</li><li>Besluit meestal binnen 8 weken; vraag om een voorschot als je niets hebt.</li><li>Vraag ook <a href="/nl/articles/zorgtoeslag-guide.html">zorgtoeslag</a>, <a href="/nl/articles/housing-rent-allowance-2026.html">huurtoeslag</a> en <a href="/nl/articles/municipal-taxes-exemption-kwijtschelding.html">kwijtschelding</a>.</li></ol>'
'<h2 id="work">Werken naast bijstand</h2><p>Inkomsten worden meestal verrekend, met uitzonderingen (15% voor jongeren, buffer 2027). Geef alles direct door. Vraag naar werkprogramma’s van de gemeente (<a href="/nl/articles/trending-jobs-2026.html">kansrijke beroepen</a>).</p>'
'<h2 id="mistakes">Dure fouten</h2><ol><li>Een nieuwe huisgenoot of relatie niet melden.</li><li>Geld van familie boven € 1.200 niet melden.</li><li>Zonder toestemming of langer dan 28 dagen op reis.</li><li>Een buitenlandse rekening verzwijgen.</li><li>Brieven van de gemeente negeren.</li></ol>'),
faq=[('Hoe hoog is de bijstand in 2026?','Per 1 juli 2026: € 1.419,46 alleenstaand en € 2.027,79 gehuwd (21 tot AOW, incl. vakantiegeld).'),
('Hoeveel vermogen mag ik hebben?','€ 8.000 alleenstaand, € 16.000 gezin of alleenstaande ouder.'),
('Moet ik Nederlands spreken?','Ja, op niveau 1F; zonder inspanning volgt een verlaging van 20%, dan 40% en meer.'),
('Moet ik geld van familie melden?','Giften tot € 1.200 per jaar niet sinds 2026; daarboven wel.'),
('Mijn volwassen zoon woont bij mij. Daalt mijn bijstand?','Alleen als hij 27 of ouder is (kostendelersnorm).'),
('Waar vraag ik aan?','Via werk.nl of de gemeente; vanaf AOW-leeftijd bij de SVB.')],
src_note='Gecontroleerd op Rijksoverheid-pagina’s over bijstand op 5 oktober 2026. Gemeenten voeren uit en verschillen in details; ga uit van je gemeente. Percentages van de kostendelersnorm en de jongerennorm konden we niet officieel bevestigen.')

#deepen-2026-12-28 (Rijksoverheid bijstand pages re-read 28-12-2026: norms and asset limits per 1-1-2027)
AR['body'] += ('<h2 id="amounts-2027">المبالغ وحد الممتلكات من 1 يناير 2027</h2>'
+T([['شخص وحيد، من 21 سنة حتى سن التقاعد AOW','1,419.46 يورو','<strong>1,448.05 يورو</strong>'],
    ['متزوج أو يعيش مع شريك، من 21 حتى AOW','2,027.79 يورو','<strong>2,068.63 يورو</strong>'],
    ['شخص وحيد من سن AOW','1,587.34 يورو','<strong>1,621.78 يورو</strong>'],
    ['متزوج من سن AOW','2,176.10 يورو','<strong>2,223.80 يورو</strong>']],['الحالة (شهرياً مع بدل العطلة)','من 1 يوليو 2026','من 1 يناير 2027'])
+T([['شخص وحيد','8,000 يورو','<strong>8,265 يورو</strong>'],['أسرة مشتركة','16,000 يورو','<strong>16,530 يورو</strong>'],['أب أو أم وحيد','16,000 يورو','<strong>16,530 يورو</strong>']],['حد الممتلكات (vermogen)','2026','2027'])
+'<p>المبلغ للشخص الوحيد هو 70% من مبلغ المتزوجين. وإن كان لك دخل من عمل، تكمّله البلدية حتى هذا المبلغ فقط. ومن 2027 يجوز للبلدية أن تكمّل لمن يعمل بدوام جزئي ودخله متقلب حتى <strong>1,000 يورو</strong> في السنة؛ وهذا المبلغ لا يُحسب دخلاً للضرائب ولا للمرتجعات الضريبية (toeslagen).</p>'
'<h2 id="examples">أمثلة توضيحية</h2><p><strong>أمثلة توضيحية وليست حالات أشخاص حقيقيين.</strong> المبالغ من صفحات Rijksoverheid لعام 2027.</p>'
+T([['شخص وحيد عمره 35، يعمل ويكسب صافياً 600 يورو شهرياً في 2027','تكمّل البلدية حتى 1,448.05 يورو، أي نحو <strong>848 يورو</strong> شهرياً، إن لم يكن من القواعد الأخرى ما يغيّر ذلك.'],
    ['زوجان لديهما مدخرات 17,000 يورو في 2027','فوق الحد 16,530 يورو: لا مساعدة حتى يصرفا الـ470 يورو الزائدة على معيشتهما.'],
    ['شخص وحيد لديه 9,000 يورو ودين مثبت 1,000 يورو لجهة رسمية','الدين يُخصم: يبقى 8,000 يورو، تحت حد 8,265 يورو. أما قرض الدراسة فلا يُخصم.'],
    ['شاب عمره 23 يطلب المساعدة','يبحث أولاً 4 أسابيع عن عمل أو دراسة، إلا إن كان في وضع صعب فيحصل على المساعدة فوراً.'],
    ['تلقيت من العائلة 900 يورو في السنة','تحت 1,200 يورو: لا تحتاج أن تبلغ عنها، لكن احتفظ بحسابها بنفسك.'],
    ['سافرت 30 يوماً في السنة','مع الاحتفاظ بالمساعدة: 28 يوماً كحد أقصى في السنة الميلادية، مع عطل نهاية الأسبوع، وبعد إبلاغ البلدية مسبقاً. اليومان الزائدان ليسا ضمن هذا الحد.']],
   ['الحالة','ماذا يعني ذلك']))
NL['body'] += ('<h2 id="amounts-2027">Bedragen en vermogensgrens per 1 januari 2027</h2>'
+T([['Alleenstaande, 21 tot AOW','€ 1.419,46','<strong>€ 1.448,05</strong>'],
    ['Gehuwd of samenwonend, 21 tot AOW','€ 2.027,79','<strong>€ 2.068,63</strong>'],
    ['Alleenstaande vanaf AOW','€ 1.587,34','<strong>€ 1.621,78</strong>'],
    ['Gehuwd vanaf AOW','€ 2.176,10','<strong>€ 2.223,80</strong>']],['Situatie (per maand, incl. vakantiegeld)','1 juli 2026','1 januari 2027'])
+T([['Alleenstaande','€ 8.000','<strong>€ 8.265</strong>'],['Gezamenlijke huishouding','€ 16.000','<strong>€ 16.530</strong>'],['Alleenstaande ouder','€ 16.000','<strong>€ 16.530</strong>']],['Vermogensgrens','2026','2027'])
+'<p>Alleenstaanden krijgen 70% van het bedrag voor gehuwden. Heb je inkomen uit werk, dan vult de gemeente aan tot de norm. Vanaf 2027 mag de gemeente deeltijdwerkers met een schommelend inkomen aanvullen met maximaal <strong>€ 1.000</strong> per jaar; dat telt niet mee als inkomen voor belastingen en toeslagen.</p>'
'<h2 id="examples">Voorbeelden</h2><p><strong>Illustratief, geen echte personen.</strong> Bedragen van de Rijksoverheid voor 2027.</p>'
+T([['Alleenstaande van 35 die in 2027 netto € 600 per maand verdient','De gemeente vult aan tot € 1.448,05, dus circa <strong>€ 848</strong> per maand, als andere regels niets veranderen.'],
    ['Echtpaar met € 17.000 spaargeld in 2027','Boven de grens van € 16.530: geen bijstand tot ze de € 470 erboven aan levensonderhoud hebben besteed.'],
    ['Alleenstaande met € 9.000 en een aantoonbare schuld van € 1.000','De schuld gaat eraf: € 8.000, onder de grens van € 8.265. Een studieschuld gaat er niet af.'],
    ['Jongere van 23 vraagt bijstand aan','Eerst 4 weken zoeken naar werk of opleiding, behalve als de jongere kwetsbaar is; dan direct bijstand.'],
    ['€ 900 per jaar van familie gekregen','Onder € 1.200: niet melden, maar zelf bijhouden.'],
    ['30 dagen op vakantie in een jaar','Met behoud van bijstand maximaal 28 dagen per kalenderjaar, inclusief weekenden, na overleg met de gemeente. De 2 extra dagen vallen daarbuiten.']],
   ['Situatie','Wat betekent het']))
AR['faq'] += [('كم المساعدة الاجتماعية (bijstand) من 1 يناير 2027؟','للشخص الوحيد من 21 حتى AOW: 1,448.05 يورو شهرياً، وللمتزوجين: 2,068.63 يورو، مع بدل العطلة.'),
('كم حد الممتلكات في 2027؟','8,265 يورو للشخص الوحيد، و16,530 يورو للأسرة المشتركة وللأب أو الأم الوحيد.'),
('ما هو «الحاجز» (buffer) 1,000 يورو في 2027؟','إن كنت تعمل بدوام جزئي ودخلك ينزل في بعض الأشهر تحت الحد الأدنى، يجوز للبلدية أن تكمّل حتى 1,000 يورو في السنة. لا يُحسب دخلاً للضرائب ولا للمرتجعات الضريبية.'),
('هل يحسب دخل شريكي؟','نعم. إن كنت متزوجاً أو تعيش مع شريك في أسرة مشتركة، يُحسب دخل وممتلكات الاثنين معاً.'),
('هل تُخصم ديوني من الممتلكات؟','نعم إن أثبتّ أنك يجب أن تسددها. لا يُخصم قرض الدراسة ولا الديون التي يجوز سدادها لاحقاً.'),
('أنا أب أو أم وحيد ولا أحصل على ALO-kop بسبب شريك ضريبي، ماذا أفعل؟','حسب Rijksoverheid يمكن أن تحصل على مساعدة أعلى منذ 2026 إن بقي لك أقل من الحد الأدنى. اسأل بلديتك.'),
('هل يمكنني الحصول على المساعدة بأثر رجعي؟','منذ 2026 يجوز للبلدية أن تعطي المساعدة عن 3 أشهر سابقة، مثلاً إن تأخرت في الطلب لأنك كنت تبحث عن عمل.'),
('هل تُخفَّض مساعدتي إن انتقلت للعيش عند من أعتني به؟','لا. منذ 2026 لا يُخفَّض مقدّم الرعاية (mantelzorger) لأنه سكن مؤقتاً عند الشخص الذي يرعاه.')]
NL['faq'] += [('Hoe hoog is de bijstand per 1 januari 2027?','Alleenstaande van 21 tot AOW: € 1.448,05 per maand; gehuwd of samenwonend: € 2.068,63, inclusief vakantiegeld.'),
('Wat is de vermogensgrens in 2027?','€ 8.265 voor alleenstaanden en € 16.530 voor een gezamenlijke huishouding en alleenstaande ouders.'),
('Wat is de buffer van € 1.000 in 2027?','Werk je in deeltijd en kom je in een maand onder het sociaal minimum, dan mag de gemeente aanvullen tot maximaal € 1.000 per jaar. Dat telt niet mee als inkomen voor belastingen en toeslagen.'),
('Telt het inkomen van mijn partner mee?','Ja. Ben je getrouwd, woon je samen of heb je een gezamenlijke huishouding, dan tellen inkomen en vermogen van jullie samen.'),
('Mogen mijn schulden van mijn vermogen af?','Ja, als je kunt bewijzen dat je ze moet terugbetalen. Studieschulden en schulden die je later mag terugbetalen gaan er niet af.'),
('Ik ben alleenstaande ouder en mis de ALO-kop door een toeslagpartner. Wat nu?','Volgens de Rijksoverheid kun je sinds 2026 een hogere bijstand krijgen als je te weinig overhoudt om van te leven. Vraag het je gemeente.'),
('Kan ik bijstand met terugwerkende kracht krijgen?','Sinds 2026 mag de gemeente tot 3 maanden terug uitkeren, bijvoorbeeld als je later aanvroeg omdat je eerst zelf werk zocht.'),
('Word ik gekort als ik bij degene ga wonen voor wie ik zorg?','Nee. Sinds 2026 wordt een mantelzorger die tijdelijk gaat inwonen niet meer gekort omdat hij of zij gaat samenwonen.')]
AR['src_note'] = 'راجعنا صفحات Rijksoverheid عن المساعدة الاجتماعية في 28 ديسمبر 2026، ومنها المبالغ وحد الممتلكات من 1 يناير 2027. البلديات تطبق القواعد وتختلف في التفاصيل؛ اعتمد على بلديتك. نسب kostendelersnorm ومعيار الشباب لم نؤكدها من مصدر رسمي.'
NL['src_note'] = 'Rijksoverheid-pagina’s over bijstand opnieuw gecontroleerd op 28 december 2026, waaronder normen en vermogensgrens per 1 januari 2027. Gemeenten voeren uit en verschillen in details; ga uit van je gemeente. Percentages van de kostendelersnorm en de jongerennorm konden we niet officieel bevestigen.'
