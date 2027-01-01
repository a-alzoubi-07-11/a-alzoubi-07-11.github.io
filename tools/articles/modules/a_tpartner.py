from a_student_finance import T
SLUG='toeslagpartner-guide'
B='https://www.belastingdienst.nl/wps/wcm/connect/'
SRC=[('Dienst Toeslagen · Toeslagpartner',B+'nl/toeslagen/content/toeslagpartner'),
('Dienst Toeslagen · Toeslagpartners als partner op ander adres woont',B+'nl/toeslagen/content/toeslagpartners-als-partner-op-ander-adres-woont'),
('Dienst Toeslagen · Wij gaan uit elkaar',B+'nl/toeslagen/content/wij-gaan-uit-elkaar'),
('Dienst Toeslagen · Zorgtoeslag met een andere nationaliteit',B+'nl/zorgtoeslag/content/zorgtoeslag-andere-nationaliteit'),
('Dienst Toeslagen · Huurtoeslag als ik geen Nederlander ben',B+'nl/huurtoeslag/content/kan-ik-huurtoeslag-krijgen-als-ik-geen-nederlander-ben'),
('Dienst Toeslagen · In het buitenland wonen',B+'bldcontentnl/belastingdienst/prive/toeslagen/hoe_werken_toeslagen/in_het_buitenland_wonen_of_werken/ik_woon_in_het_buitenland/'),
('Dienst Toeslagen · Wijzigingen doorgeven',B+'bldcontentnl/belastingdienst/prive/toeslagen/wijzigingen_doorgeven/wijzigingen_doorgeven')]

AR=dict(title='شريك المرتجعات الضريبية (Toeslagpartner) في هولندا 2026: من هو شريكك، الزوج في الخارج أو بلا إقامة، الانفصال، ولماذا يغيّر مرتجعاتك الضريبية',
seo_title='شريك المرتجعات الضريبية toeslagpartner: من هو شريكك',
crumb='شريك المرتجعات الضريبية',
desc='شريك المرتجعات الضريبية toeslagpartner: الزوج دائماً شريك، ومتى يصبح المساكن شريكاً (6 حالات)، الزوج في الخارج أو بلا إقامة، الانفصال، ومهلة 4 أسابيع للإبلاغ.',
summary='<ol><li><strong>زوجك أو شريكك المسجل هو دائماً شريك المرتجعات الضريبية</strong>، حتى لو كان يسكن على عنوان آخر.</li><li><strong>المساكن غير المتزوج</strong> يصبح شريكاً إن كنتما على العنوان نفسه وتحقق شرط واحد من 6 (منها طفل مشترك، أو عقد مساكنة، أو كنتما شريكين العام الماضي) في 2026؛ ومن 2027 تبقى 4 حالات فقط.</li><li><strong>منذ يناير 2025</strong> ابنك أو والدك لم يعد شريك مرتجعات ضريبية.</li><li><strong>دخل الشريك يُجمع مع دخلك</strong>؛ لذلك تغيّر الشريك يغيّر المرتجعات الضريبية، وقد يسبب استرداداً كبيراً.</li><li><strong>أبلغ عن أي تغيير خلال 4 أسابيع</strong> عبر Mijn toeslagen.</li></ol>',
body=(
'<h2 id="who">من هو شريك المرتجعات الضريبية؟</h2>'
+T([['متزوج أو شراكة مسجلة','<strong>دائماً</strong> شريك مرتجعات ضريبية.'],
    ['تسكنان معاً (نفس العنوان في BRP) ولديكما عقد مساكنة عند كاتب العدل','شريك'],
    ['تسكنان معاً ولديكما طفل مشترك أو اعترف أحدكما بطفل الآخر','شريك'],
    ['تسكنان معاً وأحدكما شريك في نظام تقاعد الآخر','شريك'],
    ['تسكنان معاً وتملكان بيتاً معاً وتعيشان فيه','شريك'],
    ['تسكنان معاً ولأحدكما طفل تحت 18 مسجل على العنوان','شريك'],
    ['كنتما شريكي مرتجعات ضريبية العام الماضي','شريك'],
    ['ابنك أو والدك يسكن معك','<strong>ليس شريكاً منذ يناير 2025</strong> (لكن قد يُحسب دخله كـ«ساكن مشارك» في المرتجعات الضريبية للإيجار)']],
   ['الحالة','شريك مرتجعات ضريبية؟'])
+'<h2 id="why">لماذا يهم؟</h2><ul><li>المرتجعات الضريبية (<a href="/articles/zorgtoeslag-guide.html">المرتجعات الضريبية للتأمين الصحي</a>، الإيجار، الأطفال، الحضانة) تُحسب على <strong>مجموع</strong> دخلكما وأصولكما.</li><li>شريك بدخل جيد قد يقلل المرتجع الضريبي أو يلغيه.</li><li>إن لم تُبلغ عن شريك جديد، قد تُطالَب بإعادة كل المرتجعات الضريبية عن الفترة كلها (<a href="/articles/toeslagen-income-update.html">تحديث الدخل</a>).</li></ul>'
'<h2 id="address">الزوج على عنوان آخر داخل هولندا</h2>'
+T([['متزوج/شراكة مسجلة، عنوانان مختلفان','تبقيان شريكين. الشريك يُحسب في المرتجعات الضريبية للتأمين الصحي والمرتجعات الضريبية للحضانة وميزانية الأطفال، لكن <strong>لا يُحسب في المرتجعات الضريبية للإيجار</strong> لأنه ليس على عنوانك.'],
    ['غير متزوجين وعنوانان مختلفان','لستما شريكين.']],
   ['الحالة','النتيجة'])
+'<h2 id="abroad">الزوج في الخارج أو بلا إقامة</h2><ul><li><strong>المرتجعات الضريبية للإيجار:</strong> الشريك غير المسجل على عنوانك لا يُحسب؛ لا يُحسب دخله وأصوله.</li><li><strong>المرتجعات الضريبية للتأمين الصحي:</strong> إن كان الشريك ينتظر قراراً في طلب إقامة، أو في اعتراض أو استئناف على الرفض، يمكنك الاحتفاظ بالمرتجعات الضريبية للتأمين الصحي. وإن لم يكن لشريكك تأمين صحي هولندي، تحصل على <strong>نصف</strong> المرتجع الضريبي المشترك، ويُحسب دخله.</li><li><strong>غير الأوروبيين</strong> يحتاجون إقامة سارية تعطي حق المرتجعات الضريبية.</li><li><strong>زوج يعيش في سوريا أو بلد آخر:</strong> القواعد التفصيلية لكل بدل (خاصة ميزانية الأطفال) لم نستطع تأكيدها من صفحة رسمية مفتوحة. اتصل بـDienst Toeslagen أو اذهب لنقطة خدمة المرتجعات الضريبية قبل تعبئة الطلب. (<a href="/articles/asylum-family-reunification.html">لم شمل الزوج</a>)</li></ul>'
'<h2 id="housemate">الساكن المشارك (medebewoner)</h2><p>في المرتجعات الضريبية للإيجار، شخص بالغ يسكن معك (مثل ابن بالغ أو صديق) قد يُحسب دخله كـ«ساكن مشارك» حتى لو لم يكن شريك مرتجعات ضريبية. إن كان الساكن المشارك غير أوروبي بلا إقامة سارية، قد يبقى لك حق إن كان ينتظر قراراً أو يحق له انتظار نتيجة الاستئناف في هولندا (<a href="/articles/housing-rent-allowance-2026.html">المرتجعات الضريبية للإيجار</a>).</p>'
'<h2 id="split">الانفصال</h2>'
+T([['متزوجان','لم يعد شريكاً من أول الشهر التالي لتغيير العنوان <strong>و</strong>تقديم طلب الطلاق للمحكمة.'],
    ['مساكنان','لم يعد شريكاً من أول الشهر التالي لعدم تسجيلكما على العنوان نفسه.']],
   ['الحالة','متى ينتهي'])
+'<p>أبلغ بسرعة؛ بعد الانفصال قد يحق لك بدل أعلى بدخلك وحدك. وإن بقي الأطفال معك فراجع <a href="/articles/single-parent-support.html">دليل دعم الوالد الوحيد</a>.</p>'
'<h2 id="report">ماذا تفعل عند أي تغيير؟</h2><ol><li>ادخل Mijn toeslagen أو تطبيق Toeslagen.</li><li>أضف الشريك أو احذفه مع التاريخ الصحيح.</li><li>أدخل تقدير دخله السنوي.</li><li>افعل ذلك <strong>خلال 4 أسابيع</strong> من التغيير.</li><li>احتفظ بالتأكيد.</li></ol>'
'<h2 id="mistakes">أخطاء شائعة</h2><ol><li>تسجيل صديق أو قريب على عنوانك دون فهم أثره على المرتجعات الضريبية للإيجار.</li><li>الظن أن الزوج على عنوان آخر ليس شريكاً.</li><li>تأخير الإبلاغ بعد الزواج أو ولادة طفل مشترك.</li><li>نسيان أن الشريك العام الماضي يبقى شريكاً هذا العام.</li></ol>'),
faq=[('هل زوجي شريك مرتجعات ضريبية حتى لو يسكن في مدينة أخرى؟','نعم، الزوج دائماً شريك؛ لكنه لا يُحسب في المرتجعات الضريبية للإيجار إن لم يكن على عنوانك.'),
('صديقي يسكن معي، هل هو شريك؟','فقط إن تحقق أحد الشروط (عقد مساكنة، طفل مشترك، بيت مشترك…). وقد يُحسب دخله كساكن مشارك في المرتجعات الضريبية للإيجار.'),
('ابني البالغ يسكن معي، هل هو شريك؟','لا، منذ يناير 2025 لم يعد الابن أو الوالد شريك مرتجعات ضريبية.'),
('زوجي بلا تأمين صحي هولندي، ماذا يحدث للمرتجعات الضريبية للتأمين الصحي؟','تحصل على نصف المرتجع الضريبي المشترك، ويُحسب دخله.'),
('متى أبلغ عن التغيير؟','خلال 4 أسابيع عبر Mijn toeslagen.')],
src_note='راجعنا صفحات Dienst Toeslagen في 5 أكتوبر 2026. قواعد الزوج المقيم خارج هولندا معقدة وتختلف بين المرتجعات الضريبية؛ اسأل Dienst Toeslagen لحالتك.')

NL=dict(title='Toeslagpartner in 2026: wie je partner is, partner op ander adres, in het buitenland of zonder verblijfsvergunning, uit elkaar gaan en de gevolgen voor je toeslagen',
seo_title='Toeslagpartner: wie telt mee voor je toeslagen',
crumb='Toeslagpartner',
desc='Toeslagpartner: je echtgenoot altijd; samenwoners in 6 situaties, partner in het buitenland of zonder vergunning, en 4 weken om wijzigingen te melden.',
summary='<ol><li><strong>Echtgenoot of geregistreerd partner is altijd toeslagpartner</strong>, ook op een ander adres.</li><li><strong>Samenwoners</strong> op hetzelfde adres zijn toeslagpartner bij één van 6 situaties (o.a. samen een kind, samenlevingscontract, vorig jaar al toeslagpartners) in 2026; vanaf 2027 nog maar 4 situaties.</li><li><strong>Sinds januari 2025</strong> zijn je kind of ouder geen toeslagpartner meer.</li><li><strong>Het inkomen van je partner telt mee</strong>; een nieuwe partner kan je toeslagen sterk veranderen.</li><li><strong>Wijzigingen binnen 4 weken</strong> doorgeven.</li></ol>',
body=(
'<h2 id="who">Wie is je toeslagpartner?</h2>'
+T([['Gehuwd of geregistreerd partner','<strong>Altijd</strong>'],['Samenwonend + notarieel samenlevingscontract','Ja'],['Samenwonend + samen een kind of erkend kind van de ander','Ja'],['Samenwonend + partner in elkaars pensioenregeling','Ja'],['Samenwonend + samen een koopwoning waar jullie wonen','Ja'],['Samenwonend + kind jonger dan 18 van een van beiden ingeschreven op het adres','Ja'],['Vorig jaar al toeslagpartners','Ja'],['Je kind of ouder woont bij je','<strong>Nee, sinds januari 2025</strong> (wel mogelijk medebewoner voor huurtoeslag)']],['Situatie','Toeslagpartner?'])
+'<h2 id="why">Waarom dit telt</h2><ul><li>Toeslagen worden berekend met <strong>jullie samen</strong> inkomen en vermogen.</li><li>Een partner met inkomen kan je toeslag verlagen of laten vervallen.</li><li>Niet doorgeven kan leiden tot terugbetalen over de hele periode (<a href="/nl/articles/toeslagen-income-update.html">inkomen doorgeven</a>).</li></ul>'
'<h2 id="address">Partner op ander adres in Nederland</h2>'
+T([['Gehuwd/geregistreerd, verschillende adressen','Blijven toeslagpartners. Telt mee voor <a href="/nl/articles/zorgtoeslag-guide.html">zorgtoeslag</a>, kinderopvangtoeslag en kindgebonden budget, <strong>niet voor huurtoeslag</strong>.'],['Niet gehuwd, verschillende adressen','Geen toeslagpartners.']],['Situatie','Gevolg'])
+'<h2 id="abroad">Partner in het buitenland of zonder vergunning</h2><ul><li><strong>Huurtoeslag:</strong> een partner die niet op je adres staat, telt niet mee.</li><li><strong>Zorgtoeslag:</strong> wacht je partner op een besluit over een verblijfsvergunning of loopt bezwaar/beroep, dan kun je zorgtoeslag houden. Heeft je partner geen Nederlandse zorgverzekering, dan krijg je de <strong>helft</strong> van de gezamenlijke toeslag; het partnerinkomen telt mee.</li><li><strong>Niet-EU</strong>: een geldige verblijfsvergunning die recht geeft op toeslagen is nodig.</li><li><strong>Partner in Syrië of elders:</strong> de details per toeslag (vooral kindgebonden budget) konden we niet officieel bevestigen; vraag Dienst Toeslagen of een toeslagenservicepunt (<a href="/nl/articles/asylum-family-reunification.html">nareis</a>).</li></ul>'
'<h2 id="housemate">Medebewoner</h2><p>Voor huurtoeslag kan het inkomen van een volwassen medebewoner meetellen, ook als die geen toeslagpartner is. Voor een niet-EU-medebewoner zonder vergunning kun je toch recht hebben als die op een besluit wacht of de uitspraak in Nederland mag afwachten (<a href="/nl/articles/housing-rent-allowance-2026.html">huurtoeslag</a>).</p>'
'<h2 id="split">Uit elkaar</h2>'
+T([['Gehuwd','Geen partner meer vanaf de 1e van de maand na de adreswijziging <strong>én</strong> het indienen van de scheiding bij de rechtbank.'],['Samenwonend','Vanaf de 1e van de maand nadat jullie niet meer op hetzelfde adres staan.']],['Situatie','Einde partnerschap'])
+'<p>Na de scheiding alleen met de kinderen? Zie onze <a href="/nl/articles/single-parent-support.html">gids over steun voor alleenstaande ouders</a>.</p>'
'<h2 id="report">Wijziging doorgeven</h2><ol><li>Mijn toeslagen of app Toeslagen.</li><li>Partner toevoegen of verwijderen met juiste datum.</li><li>Jaarinkomen van de partner invullen.</li><li><strong>Binnen 4 weken</strong>.</li><li>Bevestiging bewaren.</li></ol>'
'<h2 id="mistakes">Veelgemaakte fouten</h2><ol><li>Iemand op je adres inschrijven zonder het effect op huurtoeslag te kennen.</li><li>Denken dat een echtgenoot op een ander adres geen partner is.</li><li>Huwelijk of geboorte van een gezamenlijk kind te laat doorgeven.</li><li>Vergeten dat je vorig-jaar-partner dit jaar partner blijft.</li></ol>'),
faq=[('Is mijn echtgenoot toeslagpartner als hij elders woont?','Ja, maar hij telt niet mee voor huurtoeslag als hij niet op jouw adres staat.'),
('Mijn vriend woont bij mij. Is hij toeslagpartner?','Alleen bij een van de situaties (samenlevingscontract, kind, koopwoning…); mogelijk wel medebewoner voor huurtoeslag.'),
('Is mijn volwassen kind toeslagpartner?','Nee, sinds januari 2025 niet meer.'),
('Mijn partner heeft geen Nederlandse zorgverzekering.','Je krijgt de helft van de gezamenlijke zorgtoeslag; het inkomen van je partner telt mee.'),
('Wanneer geef ik het door?','Binnen 4 weken via Mijn toeslagen.')],
src_note='Gecontroleerd op pagina’s van Dienst Toeslagen op 5 oktober 2026. Regels voor een partner in het buitenland verschillen per toeslag; vraag Dienst Toeslagen naar jouw situatie.')
#xlink
AR['body']+='<p><strong>جرّب الحاسبة:</strong> <a href="/calculators/zorgtoeslag.html">حاسبة zorgtoeslag 2026</a> تقدّر مرتجعك الضريبي من دخلك وأصولك.</p>'
NL['body']+='<p><strong>Probeer de rekenhulp:</strong> <a href="/nl/calculators/zorgtoeslag.html">Zorgtoeslag berekenen 2026</a> geeft een schatting op basis van inkomen en vermogen.</p>'

#deepen-2026-12-18 (Dienst Toeslagen pages re-read 18-12-2026)
AR['body']+=('<h2 id="change2027">تغيير مهم: من 2027 تبقى 4 حالات فقط للمساكنين</h2>'
'<p>صفحة Dienst Toeslagen الحالية تذكر أن غير المتزوجين المسجلين على العنوان نفسه يكونان شريكي مرتجعات ضريبية إن كان عمر كل منهما <strong>18 سنة أو أكثر</strong> وتحققت حالة واحدة من هذه الأربع:</p><ol><li>عقد مساكنة عند كاتب العدل.</li><li>طفل مشترك، أو اعترف أحدكما بطفل الآخر.</li><li>أحدكما شريك في نظام تقاعد الآخر، أو سُجّلتما كشريكين فيه.</li><li>بيت ملك مشترك تسكنان فيه كلاكما.</li></ol>'
'<p>وتقول الصفحة إن حالتين كانتا تنطبقان <strong>حتى 2026 ضمناً</strong>:</p><ul><li>أن يكون لأحدكما طفل قاصر مسجل على العنوان نفسه.</li><li>أن تكونا شريكي مرتجعات ضريبية في السنة السابقة.</li></ul>'
'<p>أي أن هاتين الحالتين لا تجعلانكما شريكين بعد 2026. إن كنت في إحداهما فقط، راجع وضعك في Mijn toeslagen أو بأداة «Wie is mijn toeslagpartner?». وقد يبقى الشخص «ساكناً مشاركاً» في المرتجعات الضريبية للإيجار.</p>'
'<h2 id="rules-more">قواعد أخرى تحتاج معرفتها</h2><ul>'
'<li><strong>شريك واحد فقط:</strong> إن انطبقت حالة على شخصين يسكنان معك، يُؤخذ أول شخص بحسب ترتيب الحالات. مثلاً من لك معه طفل (الحالة 2) يتقدّم على من تملك معه بيتاً (الحالة 4).</li>'
'<li><strong>عنوان البريد فقط:</strong> من يستعمل عنوانك للبريد ولا يسكن معك ليس شريك مرتجعات ضريبية.</li>'
'<li><strong>الأخ أو الأخت أو الجد أو الحفيد:</strong> يصبح شريكاً إن انطبقت عليه إحدى الحالات.</li>'
'<li><strong>متى يبدأ؟</strong> من أول الشهر التالي لتغيّر وضعكما. وإن تغيّر في أول يوم من الشهر فمن ذلك اليوم.</li>'
'<li><strong>المال (vermogen):</strong> إن أصبحتما شريكين بعد 1 يناير، لا يُحسب مال الشريك هذه السنة، بل من 1 يناير السنة التالية. أما الدخل فيُحسب من بداية الشراكة.</li>'
'<li><strong>الزوج على عنوان آخر وطلب المرتجعات الضريبية للإيجار:</strong> لا يُحسب الزوج في المرتجعات الضريبية للإيجار، لكن <strong>يجب أن يوقّع</strong> طلبك.</li>'
'<li><strong>الشريك في السجن أو مركز الاحتجاز أو عيادة tbs أكثر من 3 أشهر:</strong> يمكنك أن تطلب عدم حسابه مؤقتاً.</li>'
'<li><strong>إن كنت تعيش في الخارج:</strong> لا يمكن الحصول على المرتجعات الضريبية للإيجار. وللمرتجعات الضريبية الأخرى تحتاجان كلاكما رقم BSN.</li>'
'<li><strong>ما تبلّغ به البلدية</strong> (مثل الانتقال إلى عنوان آخر) لا تحتاج أن تبلّغ به Dienst Toeslagen مرة أخرى.</li></ul>'
'<h2 id="divorce-steps">الطلاق خطوة بخطوة (للمتزوجين)</h2><ol><li>بلّغ البلدية بتغيير العنوان (أو يبلّغ الطرف الذي ينتقل).</li><li>اطلب الطلاق أو الانفصال الجسدي من المحكمة عبر محاميك.</li><li>اتصل بـBelastingTelefoon وأبلغ عن الطلاق، ومعك تاريخ طلبك للمحكمة.</li><li>الطلاق يصبح نهائياً فقط عندما تبلّغ البلدية به أنت أو محاميك؛ إن لم يحدث ذلك فقد يؤثر على مرتجعاتك الضريبية.</li></ol>'
'<h2 id="examples">أمثلة توضيحية</h2><p><strong>أمثلة توضيحية وليست حالات أشخاص حقيقيين.</strong></p><ul>'
'<li><strong>شخصان غير متزوجين، ولأحدهما طفل عمره 8 مسجل على العنوان، ولا شيء آخر بينهما:</strong> في 2026 هما شريكا مرتجعات ضريبية. بحسب صفحة Dienst Toeslagen لا تنطبق هذه الحالة بعد 2026، فراجعا وضعكما لعام 2027. في المرتجعات الضريبية للإيجار قد يُحسب الآخر ساكناً مشاركاً.</li>'
'<li><strong>متزوجان، والزوج يسكن في مدينة أخرى للعمل:</strong> يبقى شريكاً في المرتجعات الضريبية للتأمين الصحي والمرتجعات الضريبية للحضانة وميزانية الأطفال. لا يُحسب في المرتجعات الضريبية للإيجار، لكن عليه أن يوقّع طلب المرتجعات الضريبية للإيجار.</li>'
'<li><strong>طلب الطلاق قُدّم وتغيّر العنوان في 15 مارس:</strong> من 1 أبريل لا يُحسب الطرف الآخر، ويمكنك أن تحصل على بدل لنفسك.</li>'
'<li><strong>بدأت الشراكة في 1 يونيو 2026:</strong> يُحسب دخل الشريك من 1 يونيو، أما ماله فيُحسب من 1 يناير 2027.</li>'
'<li><strong>أخوك البالغ يسكن معك ولا يوجد بينكما أي من الحالات الأربع:</strong> ليس شريك مرتجعات ضريبية، لكن قد يُحسب دخله كساكن مشارك في المرتجعات الضريبية للإيجار.</li>'
'<li><strong>شريكك محتجز لأكثر من 3 أشهر:</strong> يمكنك أن تطلب من Dienst Toeslagen عدم حسابه مؤقتاً.</li></ul>')
AR['faq']+=[
('ما الذي يتغير في شراكة المرتجعات الضريبية في 2027؟','بحسب Dienst Toeslagen، حالتان كانتا تنطبقان حتى 2026 ضمناً: طفل قاصر لأحدكما مسجل على العنوان، والشراكة في السنة السابقة. تبقى 4 حالات: عقد مساكنة، طفل مشترك، شراكة في نظام التقاعد، بيت ملك مشترك.'),
('هل يمكن أن يكون لي شريكا مرتجعات ضريبية؟','لا، شريك واحد فقط. إن انطبقت حالات على شخصين، يُؤخذ الأول بحسب ترتيب الحالات.'),
('صديق يستعمل عنواني للبريد فقط، هل هو شريكي؟','لا. من يستعمل عنوانك للبريد ولا يسكن معك ليس شريك مرتجعات ضريبية.'),
('من متى يُحسب الشريك الجديد؟','من أول الشهر التالي للتغيير، أو من يوم التغيير إن كان أول الشهر. ومال الشريك الجديد بعد 1 يناير يُحسب من 1 يناير التالي.'),
('زوجي على عنوان آخر، هل يوقّع طلب المرتجعات الضريبية للإيجار؟','نعم. لا يُحسب في المرتجعات الضريبية للإيجار، لكن عليه أن يوقّع الطلب.'),
('طلبت الطلاق، ماذا أفعل للمرتجعات الضريبية؟','بلّغ البلدية بتغيير العنوان، واطلب الطلاق من المحكمة، واتصل بـBelastingTelefoon ومعك تاريخ الطلب. يتوقف حساب الطرف الآخر من أول الشهر التالي.'),
('هل الأخ أو الجد يمكن أن يكون شريك مرتجعات ضريبية؟','نعم، إن انطبقت عليه إحدى الحالات، مثل بيت ملك مشترك.'),
('شريكي في السجن لعدة أشهر، هل يُحسب دخله؟','إن طال الاحتجاز أكثر من 3 أشهر، يمكنك أن تطلب عدم حسابه مؤقتاً.'),
('أسكن في الخارج، هل أحصل على المرتجعات الضريبية للإيجار؟','لا، المرتجعات الضريبية للإيجار غير ممكنة لمن يعيش في الخارج. بعض المرتجعات الضريبية الأخرى ممكنة بشروط، وتحتاجان كلاكما رقم BSN.'),
('انتقلت وبلّغت البلدية، هل أبلّغ Dienst Toeslagen أيضاً؟','لا. ما تبلّغ به البلدية لا تحتاج أن تبلّغ به مرة أخرى. لكن تغيّر الدخل والإيجار وغيرهما تبلّغ به خلال 4 أسابيع في Mijn toeslagen.')]
AR['src_note']='راجعنا صفحات Dienst Toeslagen عن شريك المرتجعات الضريبية، والشريك على عنوان آخر، والانفصال، والمرتجعات الضريبية للتأمين الصحي والإيجار لغير الهولنديين، والعيش في الخارج، والإبلاغ عن التغييرات في 18 ديسمبر 2026. الجدول الأول يصف حالات 2026؛ انظر قسم تغيير 2027. قواعد الزوج المقيم خارج هولندا تختلف بين المرتجعات الضريبية؛ اسأل Dienst Toeslagen لحالتك.'
NL['body']+=('<h2 id="change2027">Belangrijke wijziging: vanaf 2027 nog 4 situaties voor samenwoners</h2>'
'<p>De huidige pagina van Dienst Toeslagen zegt: bent u niet getrouwd, dan is iemand op uw adres uw toeslagpartner als u allebei <strong>18 jaar of ouder</strong> bent en 1 van deze 4 situaties geldt:</p><ol><li>Een samenlevingscontract bij de notaris.</li><li>Samen een kind, of een kind van de ander erkend.</li><li>Partner in elkaars pensioenregeling, of daarvoor aangemeld.</li><li>Samen een koopwoning waar u allebei woont.</li></ol>'
'<p>Volgens dezelfde pagina golden 2 situaties <strong>tot en met 2026</strong>:</p><ul><li>Eén van u had een minderjarig kind dat op hetzelfde adres stond ingeschreven.</li><li>U was het jaar ervoor al toeslagpartners.</li></ul>'
'<p>Na 2026 maken die situaties u dus geen toeslagpartners meer. Geldt alleen zo’n situatie voor u? Controleer uw situatie in Mijn toeslagen of met het hulpmiddel «Wie is mijn toeslagpartner?». Voor de huurtoeslag kan iemand wel medebewoner blijven.</p>'
'<h2 id="rules-more">Andere regels die u moet kennen</h2><ul>'
'<li><strong>Maar 1 toeslagpartner:</strong> geldt een situatie voor 2 huisgenoten, dan telt de eerst mogelijke situatie uit het overzicht. Met wie u een kind hebt (situatie 2) gaat bijvoorbeeld vóór wie samen met u een koopwoning heeft (situatie 4).</li>'
'<li><strong>Alleen postadres:</strong> wie uw adres als postadres gebruikt en niet bij u woont, is geen toeslagpartner.</li>'
'<li><strong>Broer, zus, grootouder of kleinkind:</strong> toeslagpartner als 1 van de situaties geldt.</li>'
'<li><strong>Vanaf wanneer?</strong> Vanaf de 1e van de maand nadat uw situatie is veranderd; verandert die op de 1e, dan vanaf die dag.</li>'
'<li><strong>Vermogen:</strong> wordt u na 1 januari toeslagpartners, dan telt het vermogen van uw partner dit jaar nog niet mee, pas vanaf 1 januari volgend jaar. Het inkomen telt wel vanaf het begin.</li>'
'<li><strong>Echtgenoot op ander adres en huurtoeslag:</strong> telt niet mee voor de huurtoeslag, maar <strong>moet uw aanvraag wel ondertekenen</strong>.</li>'
'<li><strong>Partner langer dan 3 maanden in gevangenis, huis van bewaring of tbs-kliniek:</strong> u kunt vragen hem tijdelijk niet mee te tellen.</li>'
'<li><strong>Woont u in het buitenland:</strong> dan kunt u geen huurtoeslag krijgen. Voor andere toeslagen hebt u allebei een burgerservicenummer nodig.</li>'
'<li><strong>Wat u aan de gemeente doorgeeft</strong> (zoals een verhuizing), hoeft u niet ook aan Dienst Toeslagen door te geven.</li></ul>'
'<h2 id="divorce-steps">Scheiden in stappen (gehuwd)</h2><ol><li>Geef de adreswijziging door aan de gemeente (of uw ex doet dat bij verhuizing).</li><li>Vraag via uw advocaat echtscheiding of scheiding van tafel en bed aan bij de rechtbank.</li><li>Bel de BelastingTelefoon en geef de scheiding alvast door, met de datum van uw verzoek aan de rechtbank.</li><li>De scheiding is pas definitief als u of uw advocaat die aan de gemeente doorgeeft; gebeurt dat niet, dan kan dat gevolgen hebben voor uw toeslag.</li></ol>'
'<h2 id="examples">Voorbeelden</h2><p><strong>Illustratief, geen echte personen.</strong></p><ul>'
'<li><strong>Twee niet-getrouwde volwassenen, één heeft een kind van 8 op het adres, verder niets samen:</strong> in 2026 toeslagpartners. Volgens Dienst Toeslagen geldt deze situatie niet meer na 2026, dus controleer uw situatie voor 2027. Voor de huurtoeslag kan de ander medebewoner zijn.</li>'
'<li><strong>Getrouwd, echtgenoot woont voor zijn werk in een andere stad:</strong> blijft toeslagpartner voor zorgtoeslag, kinderopvangtoeslag en kindgebonden budget. Telt niet mee voor huurtoeslag, maar moet de aanvraag wel ondertekenen.</li>'
'<li><strong>Scheiding aangevraagd en adres gewijzigd op 15 maart:</strong> vanaf 1 april telt uw ex niet meer mee en kunt u toeslag voor uzelf krijgen.</li>'
'<li><strong>Toeslagpartners geworden op 1 juni 2026:</strong> het inkomen van de partner telt vanaf 1 juni, het vermogen pas vanaf 1 januari 2027.</li>'
'<li><strong>Volwassen broer woont bij u, geen van de 4 situaties:</strong> geen toeslagpartner, maar zijn inkomen kan als medebewoner meetellen voor de huurtoeslag.</li>'
'<li><strong>Partner langer dan 3 maanden gedetineerd:</strong> u kunt Dienst Toeslagen vragen hem tijdelijk niet mee te tellen.</li></ul>')
NL['faq']+=[
('Wat verandert er in 2027 aan het toeslagpartnerschap?','Volgens Dienst Toeslagen golden 2 situaties tot en met 2026: een minderjarig kind van één van u op het adres, en vorig jaar al toeslagpartners. Er blijven 4 situaties: samenlevingscontract, samen een kind, pensioenpartner, samen een koopwoning.'),
('Kan ik 2 toeslagpartners hebben?','Nee, maar 1. Gelden situaties voor 2 personen, dan telt de eerst mogelijke situatie uit het overzicht.'),
('Een vriend gebruikt mijn adres alleen als postadres. Is hij mijn toeslagpartner?','Nee. Wie uw adres als postadres gebruikt en niet bij u woont, is geen toeslagpartner.'),
('Vanaf wanneer telt een nieuwe partner mee?','Vanaf de 1e van de maand na de verandering, of vanaf die dag als het de 1e is. Het vermogen van een partner die na 1 januari partner werd, telt pas vanaf 1 januari volgend jaar.'),
('Mijn echtgenoot woont op een ander adres. Moet hij de huurtoeslagaanvraag tekenen?','Ja. Hij telt niet mee voor de huurtoeslag, maar moet de aanvraag wel ondertekenen.'),
('Ik heb een scheiding aangevraagd. Wat doe ik voor mijn toeslag?','Adreswijziging bij de gemeente, scheiding aanvragen bij de rechtbank en de BelastingTelefoon bellen met de datum van uw verzoek. Uw ex telt niet meer mee vanaf de 1e van de maand daarna.'),
('Kan mijn broer of grootouder toeslagpartner zijn?','Ja, als 1 van de situaties geldt, bijvoorbeeld samen een koopwoning.'),
('Mijn partner zit een paar maanden vast. Telt zijn inkomen mee?','Duurt de detentie langer dan 3 maanden, dan kunt u vragen hem tijdelijk niet mee te tellen.'),
('Ik woon in het buitenland. Krijg ik huurtoeslag?','Nee, huurtoeslag kan niet als u in het buitenland woont. Andere toeslagen soms wel, onder voorwaarden; u hebt allebei een burgerservicenummer nodig.'),
('Ik ben verhuisd en heb het aan de gemeente doorgegeven. Moet ik het ook aan Toeslagen doorgeven?','Nee, wat u aan de gemeente doorgeeft hoeft niet nog een keer. Wijzigingen in inkomen, huur en dergelijke geeft u binnen 4 weken door in Mijn toeslagen.')]
NL['src_note']='Pagina’s van Dienst Toeslagen over de toeslagpartner, partner op een ander adres, uit elkaar gaan, zorgtoeslag en huurtoeslag zonder Nederlandse nationaliteit, wonen in het buitenland en wijzigingen doorgeven opnieuw geraadpleegd op 18 december 2026. De eerste tabel beschrijft de situaties van 2026; zie de wijziging voor 2027. Regels voor een partner in het buitenland verschillen per toeslag; vraag Dienst Toeslagen naar uw situatie.'
