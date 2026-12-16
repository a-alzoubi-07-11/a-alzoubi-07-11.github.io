from a_student_finance import T
SLUG='mbo-dutch-language-options'
R='https://www.rijksoverheid.nl/'
SRC=[('Rijksoverheid · Uit welke mbo-opleidingen kan ik kiezen?',R+'vraag-en-antwoord/middelbaar-beroepsonderwijs/uit-welke-mbo-opleidingen-kan-ik-kiezen'),
('Rijksoverheid · Taalexamens mbo',R+'onderwerpen/basisvaardigheden/vraag-en-antwoord/taalexamens-mbo'),
('Rijksoverheid · Aanmelden mbo',R+'vraag-en-antwoord/middelbaar-beroepsonderwijs/aanmelden-mbo'),
('Rijksoverheid · Hoogte lesgeld en cursusgeld mbo',R+'vraag-en-antwoord/middelbaar-beroepsonderwijs/hoogte-lesgeld-en-cursusgeld-mbo'),
('Staatsexamens Nt2 · Wat is het staatsexamen Nt2?','https://www.staatsexamensnt2.nl/over-het-staatsexamen-nt2/wat-is-het-staatsexamen-nt2'),
('Rijksoverheid · Nieuwe Wet inburgering (onderwijsroute)','https://www.rijksoverheid.nl/themas/migratie-en-reizen/inburgeren-in-nederland/nieuwe-wet-inburgering')]

AR=dict(title='اللغة الهولندية ودراسة MBO للقادمين الجدد 2026: شروط الدخول لكل مستوى، مستوى اللغة 2F و3F، امتحان NT2، مسار التعليم في الاندماج، التسجيل قبل 1 أبريل، والرسوم',
crumb='اللغة وMBO',
seo_title='دراسة MBO واللغة الهولندية للقادمين 2026',
desc='دراسة MBO للقادمين الجدد: المستوى 1 دون شهادة من سن 16، الهولندية 2F أو 3F عند التخرج، دور امتحان NT2 B1، والتسجيل قبل 1 أبريل لضمان القبول.',
summary='<ol><li><strong>المستوى 1 (Entree)</strong>: لا يتطلب شهادة، العمر 16 سنة على الأقل في 1 أغسطس، ومدته سنة.</li><li><strong>المستوى 2</strong>: شهادة vmbo أو ما يعادلها، أو إكمال Entree. <strong>المستويان 3 و4</strong>: vmbo أو المستوى 2 أو ما يعادل havo/vwo.</li><li><strong>عند التخرج</strong> امتحان هولندية: <strong>2F</strong> للمستويات 1–3، و<strong>3F</strong> للمستوى 4.</li><li>كثير من المدارس تطلب من القادمين الجدد مستوى لغة قبل البدء (غالباً قريباً من A2–B1)؛ <strong>امتحان الدولة NT2 B1</strong> مصمم أصلاً لمن يريد دراسة MBO.</li><li><strong>سجّل قبل 1 أبريل</strong> ليكون لك حق القبول. <strong>الرسوم</strong> لمن عمره 18+: BOL 1,511 يورو في 2026/2027.</li></ol>',
body=(
'<h2 id="levels">شروط الدخول لكل مستوى</h2>'
+T([['المستوى 1: Entree','لا شهادة مطلوبة؛ 16 سنة على الأقل في 1 أغسطس؛ سنة واحدة','الباب لمن لا يملك شهادة معترفاً بها'],
    ['المستوى 2: مساعد مهني','شهادة lbo/vbo/vmbo، أو إكمال Entree، أو إثبات 3 سنوات havo/vwo','مثلاً مساعد في الرعاية أو المستودع'],
    ['المستوى 3: مهني مستقل','vmbo (المسار المناسب)، أو المستوى 2، أو إثبات havo/vwo','مثلاً Verzorgende IG'],
    ['المستوى 4: متوسط/متخصص','vmbo (المسار المناسب) أو havo/vwo؛ والتخصص 4 بعد المستوى 3','يفتح الطريق إلى HBO']],
   ['المستوى','شرط الدخول','ملاحظة'])
+'<p>شهادتك الأجنبية قد تعادل vmbo أو havo أو أكثر: اطلب <strong>معادلتها</strong> أولاً (مجانية للاجئين) (<a href="/articles/diploma-evaluation-sbb.html">دليل معادلة الشهادة</a>).</p>'
'<h2 id="language">ما مستوى الهولندية المطلوب؟</h2><ul><li><strong>عند التخرج</strong> تجري امتحاناً مركزياً في الهولندية على الحاسوب: <strong>2F</strong> للمستويات 1 و2 و3 (90 دقيقة)، و<strong>3F</strong> للمستوى 4 (120 دقيقة).</li><li><strong>عند البدء</strong>: لا يوجد مستوى وطني موحد للقادمين الجدد؛ كل مدرسة تحدد شروطها الإضافية وتعلنها <strong>قبل 1 فبراير</strong>، وقد تطلب مقابلة أو اختبار لغة.</li><li><strong>امتحان الدولة NT2 البرنامج I (B1)</strong> مصمم «لمن يريد دراسة MBO» بمهام بمستوى MBO 3–4، ويُقبل كإثبات قوي لدى المدارس (<a href="/articles/nt2-b1-exam-guide.html">دليل NT2</a>).</li></ul>'
'<h2 id="routes">طرق الوصول إلى MBO</h2>'
+T([['مسار التعليم في الاندماج (onderwijsroute)','للشباب غالباً: لغة B1 أو أعلى وتحضير لـMBO أو HBO أو الجامعة، تنظمه البلدية (<a href="/articles/inburgering-integration-law-2026.html">الاندماج</a>).'],
    ['سنة تحضيرية أو برنامج انتقالي في المدرسة','كثير من مدارس MBO تقدم صفوف NT2 أو برامج تحضيرية قبل المساق المهني؛ اسأل المدرسة.'],
    ['Entree (المستوى 1)','ابدأ دون شهادة ثم انتقل للمستوى 2.'],
    ['BBL (عمل ودراسة)','تعمل وتتقاضى أجراً وتدرس يوماً في الأسبوع؛ فرص عمل عالية جداً بعد التخرج (<a href="/articles/bol-bbl-comparison.html">BOL أم BBL</a>).']],
   ['الطريق','التفاصيل'])
+'<h2 id="apply">التسجيل والمواعيد</h2><ol><li><strong>قبل 1 فبراير</strong>: المدارس تعلن الشروط الإضافية للمساقات.</li><li><strong>قبل 1 أبريل</strong>: سجّل ليكون لك <strong>حق القبول</strong> في المساق (إن استوفيت الشروط).</li><li>مقابلة التعارف (intake) قد تكون إلزامية.</li><li>لمن عمره 18+ قد تطلب المدرسة إثبات دفع الرسوم.</li></ol><p>تفاصيل الشروط العامة في <a href="/articles/mbo-conditions.html">دليل شروط MBO</a>.</p>'
'<h2 id="costs">الرسوم والدعم المالي</h2>'
+T([['BOL، 18 سنة فأكثر في 1 أغسطس','1,511 يورو (2026/2027)؛ 1,554 يورو (2027/2028)'],['BBL المستويان 1–2','314 يورو (2026/2027)'],['BBL المستويان 3–4','762 يورو (2026/2027)'],['تحت 18 سنة','لا رسوم دراسية']],['الحالة','الرسوم'])
+'<p>لطلاب BOL من 18 سنة قد يحق لهم <strong>تمويل الدراسة من DUO</strong> (<a href="/articles/student-finance.html">دليل تمويل الدراسة</a>). المدارس الخاصة تحدد رسومها بنفسها.</p>'
'<h2 id="plan">خطة عملية من الصفر</h2><ol><li>عادل شهادتك (IDW).</li><li>حدد المهنة (انظر <a href="/articles/trending-jobs-2026.html">المهن المطلوبة</a>).</li><li>اسأل 2–3 مدارس MBO عن شروط اللغة والبرامج التحضيرية.</li><li>استهدف NT2 B1 أو أجزاءه الأقوى أولاً.</li><li>سجّل قبل 1 أبريل.</li><li>فكّر في BBL إن كنت تحتاج دخلاً.</li></ol>'
'<h2 id="mistakes">أخطاء شائعة</h2><ol><li>انتظار «إتقان» الهولندية قبل السؤال عن البرامج التحضيرية.</li><li>التسجيل بعد 1 أبريل وفقدان حق القبول.</li><li>عدم معادلة الشهادة، فتبدأ بمستوى أدنى من اللازم.</li><li>نسيان امتحان 2F/3F في خطة الدراسة.</li></ol>'),
faq=[('هل أستطيع دراسة MBO دون شهادة؟','نعم، المستوى 1 (Entree) لا يتطلب شهادة، بشرط 16 سنة على الأقل.'),
('ما مستوى الهولندية المطلوب؟','عند التخرج 2F (المستويات 1–3) أو 3F (المستوى 4). عند البدء تحدد كل مدرسة شروطها؛ NT2 B1 مصمم لمن يريد MBO.'),
('متى يجب أن أسجل؟','قبل 1 أبريل لضمان حق القبول.'),
('كم الرسوم؟','لـ18+ في BOL: 1,511 يورو في 2026/2027. BBL: 314 أو 762 يورو حسب المستوى.'),
('ما هو مسار التعليم في الاندماج؟','مسار للشباب غالباً للوصول إلى B1 أو أعلى والتحضير لـMBO أو HBO أو الجامعة.')],
src_note='راجعنا Rijksoverheid وstaatsexamensnt2.nl في 5 أكتوبر 2026. شروط اللغة عند البدء تختلف بين المدارس؛ اسأل المدرسة مباشرة.')

NL=dict(title='Nederlands en mbo voor nieuwkomers in 2026: toelating per niveau, taalniveau 2F en 3F, staatsexamen Nt2, onderwijsroute, aanmelden vóór 1 april en lesgeld',
crumb='Taal en mbo',
seo_title='Mbo en Nederlands voor nieuwkomers 2026',
desc='Mbo voor nieuwkomers: entree zonder diploma vanaf 16, taalniveau 2F of 3F, staatsexamen Nt2 B1, aanmelden vóór 1 april en lesgeld € 1.511 (bol 2026/2027).',
summary='<ol><li><strong>Niveau 1 (entree)</strong>: geen diploma nodig, minimaal 16 op 1 augustus, 1 jaar.</li><li><strong>Niveau 2</strong>: vmbo of gelijkwaardig, of entree. <strong>Niveau 3 en 4</strong>: vmbo, niveau 2 of havo/vwo-bewijs.</li><li><strong>Bij diplomering</strong> een taalexamen: <strong>2F</strong> (niveau 1–3), <strong>3F</strong> (niveau 4).</li><li>Scholen bepalen zelf extra taaleisen bij de start; <strong>staatsexamen Nt2 programma I (B1)</strong> is gemaakt voor wie mbo wil doen.</li><li><strong>Aanmelden vóór 1 april</strong> voor recht op toelating. <strong>Lesgeld</strong> 18+: bol € 1.511 in 2026/2027.</li></ol>',
body=(
'<h2 id="levels">Toelating per niveau</h2>'
+T([['Niveau 1: entree','Geen diploma; minimaal 16 op 1 augustus; 1 jaar','Instap zonder erkend diploma'],['Niveau 2','Diploma lbo/vbo/vmbo, entree afgerond, of bewijs eerste 3 jaar havo/vwo','Bijv. helpende of magazijn'],['Niveau 3','Vmbo (passende leerweg), niveau 2 of havo/vwo-bewijs','Bijv. verzorgende IG'],['Niveau 4','Vmbo (passende leerweg) of havo/vwo; specialist na niveau 3','Doorstroom naar hbo']],['Niveau','Toelating','Opmerking'])
+'<p>Laat je buitenlandse diploma eerst <strong>waarderen</strong> (gratis voor vluchtelingen) (<a href="/nl/articles/diploma-evaluation-sbb.html">diplomawaardering</a>).</p>'
'<h2 id="language">Welk taalniveau?</h2><ul><li><strong>Bij diplomering</strong>: centraal digitaal examen Nederlands: <strong>2F</strong> voor niveau 1, 2 en 3 (90 min), <strong>3F</strong> voor niveau 4 (120 min).</li><li><strong>Bij de start</strong>: geen landelijke eis voor nieuwkomers; scholen maken extra toelatingscriteria uiterlijk <strong>1 februari</strong> bekend en kunnen een intake of taaltoets vragen.</li><li><strong>Staatsexamen Nt2 programma I (B1)</strong> is bedoeld «als u een mbo-opleiding wilt doen» (<a href="/nl/articles/nt2-b1-exam-guide.html">Nt2</a>).</li></ul>'
'<h2 id="routes">Routes naar het mbo</h2>'
+T([['Onderwijsroute (inburgering)','Vooral jongeren: B1 of hoger en voorbereiding op mbo/hbo/wo, via de gemeente (<a href="/nl/articles/inburgering-integration-law-2026.html">inburgeren</a>).'],['Voorbereidend jaar of schakeltraject','Veel mbo-scholen bieden NT2-klassen of voorbereidende programma’s; vraag de school.'],['Entree','Start zonder diploma en stroom door naar niveau 2.'],['Bbl','Werken, loon en één dag school; zeer goede baankansen (<a href="/nl/articles/bol-bbl-comparison.html">bol of bbl</a>).']],['Route','Toelichting'])
+'<h2 id="apply">Aanmelden en data</h2><ol><li>Uiterlijk <strong>1 februari</strong>: scholen maken extra toelatingseisen bekend.</li><li>Vóór <strong>1 april</strong> aanmelden voor <strong>recht op toelating</strong>.</li><li>Intake kan verplicht zijn.</li><li>18+: bewijs van betaling lesgeld kan worden gevraagd.</li></ol><p>Zie ook <a href="/nl/articles/mbo-conditions.html">toelating mbo</a>.</p>'
'<h2 id="costs">Lesgeld en financiering</h2>'
+T([['Bol, 18+ op 1 augustus','€ 1.511 (2026/2027); € 1.554 (2027/2028)'],['Bbl niveau 1–2','€ 314 (2026/2027)'],['Bbl niveau 3–4','€ 762 (2026/2027)'],['Onder 18','Geen lesgeld']],['Situatie','Bedrag'])
+'<p>Bol-studenten vanaf 18 kunnen recht hebben op <strong>studiefinanciering</strong> (<a href="/nl/articles/student-finance.html">studiefinanciering</a>). Particuliere instellingen bepalen eigen tarieven.</p>'
'<h2 id="plan">Plan vanaf nul</h2><ol><li>Diploma laten waarderen (IDW).</li><li>Beroep kiezen (<a href="/nl/articles/trending-jobs-2026.html">kansrijke beroepen</a>).</li><li>2–3 mbo-scholen vragen naar taaleisen en voorbereidende programma’s.</li><li>Werk naar Nt2 B1 (sterkste onderdelen eerst).</li><li>Aanmelden vóór 1 april.</li><li>Overweeg bbl als je inkomen nodig hebt.</li></ol>'
'<h2 id="mistakes">Veelgemaakte fouten</h2><ol><li>Wachten tot je «perfect» Nederlands spreekt.</li><li>Na 1 april aanmelden.</li><li>Geen diplomawaardering, waardoor je te laag instapt.</li><li>Het 2F/3F-examen vergeten.</li></ol>'),
faq=[('Kan ik zonder diploma naar het mbo?','Ja, entree (niveau 1) vraagt geen diploma; minimaal 16 jaar.'),
('Welk taalniveau heb ik nodig?','Bij diplomering 2F (niveau 1–3) of 3F (niveau 4). Bij de start bepaalt de school; Nt2 B1 is bedoeld voor mbo.'),
('Wanneer moet ik me aanmelden?','Vóór 1 april voor recht op toelating.'),
('Hoe hoog is het lesgeld?','Bol 18+: € 1.511 in 2026/2027; bbl € 314 of € 762.'),
('Wat is de onderwijsroute?','Een inburgeringsroute, vooral voor jongeren, naar B1 of hoger en vervolgonderwijs.')],
src_note='Gecontroleerd bij Rijksoverheid en staatsexamensnt2.nl op 5 oktober 2026. Taaleisen bij de start verschillen per school.')

#deepen-2026-12-16 (Rijksoverheid and Staatsexamens Nt2 pages re-read 16-12-2026)
AR['body']+=('<h2 id="exam-details">امتحان الهولندية في MBO: ماذا يشمل؟</h2><ul>'
'<li>هناك نوعان من امتحانات الهولندية أثناء الدراسة: <strong>الامتحان المركزي</strong> على الحاسوب، ويشمل <strong>الاستماع وقراءة النصوص العملية</strong>، و<strong>امتحان المعهد</strong> الذي يضعه المعهد للباقي (الكتابة والمحادثة).</li>'
'<li>مدة الامتحان المركزي: <strong>90 دقيقة</strong> لمستوى 2F (و2A)، و<strong>120 دقيقة</strong> لمستوى 3F.</li>'
'<li>يُسمح بـ<strong>قاموس هولندي ورقي</strong> وورق مسودة، ولا يُسمح بقاموس الحاسوب ولا بالتدقيق الإملائي.</li>'
'<li>عند <strong>عسر القراءة (dyslexie)</strong> مثلاً قد يُسمح بنصف ساعة إضافية أو بامتحان معدّل. المعهد يقرر، وتحتاج إفادة من طبيب أو مختص.</li>'
'<li>للتدريب: امتحانات نموذجية من College voor Toetsen en Examens في بيئة <strong>Facet</strong> الإلكترونية.</li></ul>'
'<h2 id="nt2-levels">NT2 البرنامج I أم II؟</h2>'
+T([['البرنامج I (B1)','لمن يريد العمل أو الدراسة بمستوى MBO 3 أو MBO 4'],['البرنامج II (B2)','لمن يريد الدراسة أو العمل بمستوى HBO أو الجامعة']],['البرنامج','لمن؟'])
+'<ul><li>لا يلزمك أن تجتاز البرنامج I قبل II؛ اختر المستوى الذي يناسبك.</li><li>الامتحان 4 أجزاء على الحاسوب: الكتابة والمحادثة والقراءة والاستماع. <strong>تحصل على الدبلوم فقط عندما تنجح في الأجزاء الأربعة.</strong></li><li>في القراءة والكتابة يُسمح فقط بقاموس <em>Van Dale Pocketwoordenboek Nederlands als tweede taal</em>.</li><li>الدبلوم يظهر في «Mijn diploma\'s» لدى DUO، ويمكنك تنزيل مستخرج رقمي مجاناً له نفس قيمة الدبلوم.</li></ul>'
'<h2 id="apply-more">التسجيل عملياً</h2><ul><li>تسجّل عبر <strong>موقع معهد MBO</strong> نفسه، وتحتاج <strong>DigiD</strong>. اطلبه مبكراً، فقد يستغرق تفعيله حتى 5 أيام عمل.</li><li>يمكنك التسجيل في <strong>أكثر من دراسة</strong> في الوقت نفسه.</li><li>بعض الدراسات لها عدد مقاعد محدد (numerus fixus): توزَّع الأماكن حسب ترتيب التسجيل أو بالقرعة.</li><li>إن سجّلت في الوقت المحدد وأردت التحويل إلى دراسة أخرى، يمكنك التسجيل فيها حتى بعد 1 أبريل، وقد تطلب منك نصيحة اختيار الدراسة.</li><li>إن لم تُقبل، فالمعهد يساعدك غالباً في إيجاد دراسة أخرى؛ اسأل الشخص المسؤول عنك في المعهد.</li></ul>'
'<h2 id="routes-more">مسارات الاندماج الثلاثة باختصار</h2><ul><li><strong>مسار B1:</strong> لغة بمستوى B1 خلال 3 سنوات كحد أقصى، مع عمل أو تطوع.</li><li><strong>مسار التعليم (onderwijsroute):</strong> للشباب غالباً، B1 أو أعلى، وتحضير لـMBO أو HBO أو الجامعة.</li><li><strong>مسار الاعتماد على النفس (Z-route):</strong> لغة بمستوى A1 لمن يصعب عليه المساران الآخران.</li><li>للحاصلين على إقامة لجوء تدفع الدولة تكاليف الاندماج. أما المهاجرون لأجل العائلة وغيرهم فيدفعون بأنفسهم، والبلدية تحدد المسار وقد تنصح بمعهد مناسب.</li></ul>'
'<h2 id="examples">أمثلة توضيحية</h2><p><strong>أمثلة توضيحية وليست حالات أشخاص حقيقيين.</strong></p><ul>'
'<li><strong>شاب عمره 19 حاصل على إقامة لجوء، في مسار التعليم:</strong> يتعلم الهولندية حتى B1 أو أعلى ويتحضر لـMBO، والدولة تدفع الاندماج. يسجّل في دراسة MBO قبل 1 أبريل، ويسأل المعهد عن شرط اللغة الذي يعلنه قبل 1 فبراير.</li>'
'<li><strong>تريد دراسة التمريض في MBO المستوى 4:</strong> عند التخرج امتحان مركزي بمستوى 3F مدته 120 دقيقة. وNT2 البرنامج I (B1) مصمم لمستوى MBO 3 و4، فهو هدف مناسب قبل البدء إن طلبه المعهد.</li>'
'<li><strong>نجحت في 3 أجزاء من NT2 ورسبت في الكتابة:</strong> لا تحصل على الدبلوم بعد؛ الدبلوم يأتي فقط بعد النجاح في الأجزاء الأربعة.</li>'
'<li><strong>عندك عسر قراءة:</strong> اطلب من المعهد نصف ساعة إضافية أو امتحاناً معدّلاً للامتحان المركزي، وأحضر إفادة الطبيب. القرار للمعهد.</li>'
'<li><strong>في منتصف مارس وليس عندك DigiD:</strong> اطلبه فوراً، فقد يأخذ حتى 5 أيام عمل، وأنت تحتاجه للتسجيل قبل 1 أبريل.</li>'
'<li><strong>دراسة مقاعدها محدودة وتوزَّع بالقرعة:</strong> التسجيل قبل 1 أبريل لا يضمن مكاناً. سجّل في دراسة ثانية احتياطاً، فهذا مسموح.</li></ul>')
AR['faq']+=[
('ماذا يشمل امتحان الهولندية المركزي في MBO؟','الاستماع وقراءة النصوص العملية على الحاسوب. أما الكتابة والمحادثة فيختبرها المعهد في امتحانه الخاص.'),
('هل أستطيع استعمال قاموس في امتحان الهولندية؟','نعم، قاموس هولندي ورقي، لكن لا قاموس الحاسوب ولا التدقيق الإملائي.'),
('عندي عسر قراءة، هل أحصل على وقت إضافي؟','قد تحصل على نصف ساعة إضافية أو امتحان معدّل. المعهد يقرر، وتحتاج إفادة من طبيب أو مختص.'),
('NT2 البرنامج I أم II، أيهما لي؟','البرنامج I (B1) لمن يريد MBO 3 أو 4، والبرنامج II (B2) لمن يريد HBO أو الجامعة. لا يلزم البدء بالبرنامج I.'),
('نجحت في بعض أجزاء NT2 فقط، هل لي دبلوم؟','لا. الدبلوم يأتي عند النجاح في الأجزاء الأربعة: الكتابة والمحادثة والقراءة والاستماع.'),
('هل أحتاج DigiD للتسجيل في MBO؟','نعم. اطلبه مبكراً لأن تفعيله قد يأخذ حتى 5 أيام عمل.'),
('هل أستطيع التسجيل في أكثر من دراسة؟','نعم، هذا مسموح، ومفيد خصوصاً في الدراسات ذات المقاعد المحدودة.'),
('نصيحة اختيار الدراسة كانت سلبية، هل أُمنع من الدراسة؟','لا. النصيحة غير ملزمة، ويمكنك أن تدرس حتى لو كانت النصيحة سلبية.'),
('من يدفع تكاليف الاندماج؟','للحاصلين على إقامة لجوء تدفع الدولة. المهاجرون لأجل العائلة وغيرهم يدفعون بأنفسهم، والبلدية تحدد المسار.'),
('أين أتدرب على الامتحان المركزي؟','في امتحانات نموذجية من College voor Toetsen en Examens في بيئة Facet الإلكترونية، ومع مدرّسك في المعهد.')]
AR['src_note']='راجعنا صفحات Rijksoverheid عن مستويات MBO وامتحانات اللغة والتسجيل والرسوم وقانون الاندماج، وصفحة Staatsexamens Nt2 في 16 ديسمبر 2026. شروط اللغة عند البدء تختلف بين المعاهد؛ اسأل المعهد مباشرة.'
NL['body']+=('<h2 id="exam-details">Het taalexamen Nederlands in het mbo</h2><ul>'
'<li>Je maakt 2 soorten examens Nederlands: het <strong>centraal examen</strong> op de computer, met <strong>luisteren en het lezen van zakelijke teksten</strong>, en het <strong>instellingsexamen</strong> van je school voor de rest (schrijven en spreken).</li>'
'<li>Duur centraal examen: <strong>90 minuten</strong> voor 2F (en 2A), <strong>120 minuten</strong> voor 3F.</li>'
'<li>Een <strong>papieren woordenboek Nederlands</strong> en kladpapier mogen; het woordenboek op de computer en de spellingscontrole niet.</li>'
'<li>Bij bijvoorbeeld <strong>dyslexie</strong> kun je soms een half uur extra of een aangepast examen krijgen. De school beslist; je hebt een verklaring van een arts of deskundige nodig.</li>'
'<li>Oefenen kan met voorbeeldexamens van het College voor Toetsen en Examens in de online omgeving <strong>Facet</strong>.</li></ul>'
'<h2 id="nt2-levels">Nt2 programma I of II?</h2>'
+T([['Programma I (B1)','Voor wie wil werken of studeren op mbo 3- of mbo 4-niveau'],['Programma II (B2)','Voor wie wil studeren of werken op hbo- of universitair niveau']],['Programma','Voor wie?'])
+'<ul><li>Je hoeft niet eerst programma I te doen; kies het niveau dat bij je past.</li><li>Het examen heeft 4 onderdelen op de computer: schrijven, spreken, lezen en luisteren. <strong>Je krijgt het diploma pas als je alle 4 haalt.</strong></li><li>Bij lezen en schrijven mag je alleen het <em>Van Dale Pocketwoordenboek Nederlands als tweede taal</em> gebruiken.</li><li>Je diploma staat in Mijn diploma\'s bij DUO; een digitaal uittreksel download je gratis en heeft dezelfde waarde.</li></ul>'
'<h2 id="apply-more">Aanmelden in de praktijk</h2><ul><li>Je meldt je aan via de <strong>website van de mbo-school</strong> en hebt <strong>DigiD</strong> nodig. Vraag het op tijd aan: het kan 5 werkdagen duren voordat je het kunt gebruiken.</li><li>Je mag je voor <strong>meerdere opleidingen</strong> aanmelden.</li><li>Sommige opleidingen hebben een vast aantal plekken (numerus fixus): plekken op volgorde van aanmelding of door loting.</li><li>Op tijd aangemeld maar wil je wisselen? Dan mag je je ook na 1 april voor een andere opleiding aanmelden; die mag wel een studiekeuzeadvies verplichten.</li><li>Niet toegelaten? Vaak helpt de school je een andere opleiding te vinden; vraag je contactpersoon.</li></ul>'
'<h2 id="routes-more">De 3 leerroutes van de inburgering</h2><ul><li><strong>B1-route:</strong> binnen maximaal 3 jaar Nederlands op B1, met (vrijwilligers)werk.</li><li><strong>Onderwijsroute:</strong> vooral voor jongeren, B1 of hoger, met voorbereiding op mbo, hbo of universiteit.</li><li><strong>Zelfredzaamheidsroute (Z-route):</strong> taal op A1-niveau voor wie route 1 en 2 te moeilijk is.</li><li>Voor statushouders betaalt de overheid de inburgering. Gezinsmigranten en overige migranten betalen zelf; de gemeente stelt de leerroute vast en kan adviseren over een passende onderwijsinstelling.</li></ul>'
'<h2 id="examples">Voorbeelden</h2><p><strong>Illustratief, geen echte personen.</strong></p><ul>'
'<li><strong>Statushouder van 19 in de onderwijsroute:</strong> leert Nederlands tot B1 of hoger en wordt voorbereid op het mbo; de overheid betaalt de inburgering. Hij meldt zich vóór 1 april aan en vraagt naar de taaleis die de school uiterlijk 1 februari bekendmaakt.</li>'
'<li><strong>Je wilt verpleegkunde op mbo-niveau 4:</strong> bij diplomering een centraal examen 3F van 120 minuten. Nt2 programma I (B1) is gemaakt voor mbo 3- en 4-niveau en is een goed doel vóór de start als de school dat vraagt.</li>'
'<li><strong>3 onderdelen van Nt2 gehaald, schrijven niet:</strong> nog geen diploma; dat krijg je pas als alle 4 onderdelen zijn gehaald.</li>'
'<li><strong>Je hebt dyslexie:</strong> vraag de school om een half uur extra of een aangepast centraal examen en neem een verklaring mee. De school beslist.</li>'
'<li><strong>Half maart en nog geen DigiD:</strong> vraag het meteen aan, want het kan 5 werkdagen duren en je hebt het nodig om je vóór 1 april aan te melden.</li>'
'<li><strong>Opleiding met een beperkt aantal plekken en loting:</strong> aanmelden vóór 1 april garandeert geen plek. Meld je ook voor een tweede opleiding aan; dat mag.</li></ul>')
NL['faq']+=[
('Wat zit er in het centraal taalexamen mbo?','Luisteren en het lezen van zakelijke teksten, op de computer. Schrijven en spreken toetst de school in het instellingsexamen.'),
('Mag ik een woordenboek gebruiken bij het taalexamen?','Ja, een papieren woordenboek Nederlands, maar niet het woordenboek op de computer of de spellingscontrole.'),
('Ik heb dyslexie. Krijg ik extra tijd?','Soms een half uur extra of een aangepast examen. De school beslist en je hebt een verklaring van een arts of deskundige nodig.'),
('Nt2 programma I of II: welke past bij mij?','Programma I (B1) voor mbo 3 of 4, programma II (B2) voor hbo of universiteit. Je hoeft niet met programma I te beginnen.'),
('Ik heb maar een paar Nt2-onderdelen gehaald. Krijg ik een diploma?','Nee. Je krijgt het diploma als je alle 4 onderdelen haalt: schrijven, spreken, lezen en luisteren.'),
('Heb ik DigiD nodig om me aan te melden?','Ja. Vraag het op tijd aan, want het kan 5 werkdagen duren voordat je het kunt gebruiken.'),
('Mag ik me voor meer opleidingen aanmelden?','Ja, dat mag, en dat is handig bij opleidingen met een beperkt aantal plekken.'),
('Mijn studiekeuzeadvies is negatief. Mag ik de opleiding dan niet doen?','Je mag de opleiding wel doen: het advies is niet bindend, ook als het negatief is.'),
('Wie betaalt de inburgering?','Voor statushouders betaalt de overheid. Gezinsmigranten en overige migranten betalen zelf; de gemeente stelt de leerroute vast.'),
('Waar kan ik het centraal examen oefenen?','Met voorbeeldexamens van het College voor Toetsen en Examens in de online omgeving Facet, en met je docent.')]
NL['src_note']='Rijksoverheid-pagina’s over mbo-niveaus, taalexamens, aanmelden, lesgeld en de Wet inburgering, en de pagina van Staatsexamens Nt2 opnieuw geraadpleegd op 16 december 2026. Taaleisen bij de start verschillen per school.'
