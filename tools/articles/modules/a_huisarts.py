from a_student_finance import T
SLUG='huisarts-registration'
SRC=[('Thuisarts.nl (NHG) · Inschrijven bij een huisarts','https://www.thuisarts.nl/inschrijven-bij-huisarts'),
('Rijksoverheid · Ben ik vrij om zelf een huisarts te kiezen?','https://www.rijksoverheid.nl/onderwerpen/eerstelijnszorg/vraag-en-antwoord/ben-ik-vrij-om-zelf-een-huisarts-te-kiezen-en-hoe-verander-ik-van-huisarts'),
('Rijksoverheid · Huisartskosten op de zorgnota','https://www.rijksoverheid.nl/onderwerpen/eerstelijnszorg/vraag-en-antwoord/huisartskosten-op-zorgnota'),
('Rijksoverheid · Huisartsenpost en spoedeisende hulp','https://www.rijksoverheid.nl/onderwerpen/eerstelijnszorg/vraag-en-antwoord/huisartsenpost-spoedeisende-hulp'),
('Rijksoverheid · Gezondheidszorg asielzoekers','https://rijksoverheid.nl/onderwerpen/asielbeleid/vraag-en-antwoord/gezondheidszorg-asielzoekers'),
('Rijksoverheid · Eigen risico zorgverzekering','https://www.rijksoverheid.nl/documenten/vraag-en-antwoord/zorgverzekering/eigen-risico-zorgverzekering')]

AR=dict(title='الطبيب العام (Huisarts) في هولندا 2026: كيف تسجّل، إن رفضك الطبيب، الطوارئ ومركز الأطباء الليلي، التكاليف، وكيف تستفيد من الموعد',
seo_title='الطبيب العام huisarts: التسجيل والطوارئ',
crumb='الطبيب العام',
desc='الطبيب العام huisarts في هولندا: كيف تسجّل، ماذا تفعل إن كانت العيادة ممتلئة، ومتى تتصل بـ112 أو huisartsenpost. الزيارة لا تُخصم من المخاطرة الذاتية.',
summary='<ol><li><strong>الطبيب العام هو بوابة العلاج</strong> في هولندا: لا تذهب للمختص أو المستشفى عادة دون تحويل منه.</li><li><strong>التسجيل غير إلزامي لكنه ضروري عملياً</strong>؛ سجّل فور حصولك على عنوان وتأمين صحي.</li><li>يحق للطبيب رفضك إن كانت عيادته ممتلئة أو كنت بعيداً. إن لم تجد طبيباً: <strong>شركة تأمينك تساعدك</strong> في البحث.</li><li><strong>زيارة الطبيب العام لا تُخصم من المخاطرة الذاتية</strong>؛ لكن التحاليل والأدوية التي يطلبها قد تُخصم.</li><li><strong>الطوارئ:</strong> خطر على الحياة 112؛ مساءً وفي العطل اتصل بمركز الأطباء (huisartsenpost) قبل الذهاب للمستشفى.</li></ol>',
body=(
'<h2 id="role">لماذا الطبيب العام مهم جداً؟</h2><ul><li>هو أول من تراجعه في كل مشكلة صحية غير طارئة: جسدية أو نفسية.</li><li>يقرر هل تحتاج مختصاً أو علاجاً طبيعياً أو مستشفى، ويكتب <strong>التحويل</strong> (verwijzing). بدونه قد لا يدفع التأمين.</li><li>يحتفظ بملفك الطبي ويعرف تاريخك؛ لذلك من المهم أن يكون لك طبيب ثابت.</li><li>للأطفال تحت 4 سنوات هناك أيضاً مركز رعاية الطفل (consultatiebureau) للتطعيمات والنمو. وللحمل والولادة انظر <a href="/articles/pregnancy-newborn-care.html">دليل الحمل ورعاية المولود</a>.</li></ul>'
'<h2 id="register">كيف تسجّل؟ خطوة بخطوة</h2><ol><li>ابحث عن «huisarts» واسم مدينتك أو حيّك، أو اسأل الجيران.</li><li>اتصل بالعيادة أو املأ نموذج التسجيل على موقعها.</li><li>جهّز: BSN، بطاقة التأمين الصحي، الهوية، وعنوانك.</li><li>كثير من العيادات تطلب «موعد تعارف» قصيراً.</li><li>إن كان لديك طبيب سابق (في مركز اللجوء أو مدينة أخرى)، اطلب <strong>نقل ملفك</strong> إلى الطبيب الجديد.</li></ol><p>تحتاج أولاً <a href="/articles/bsn-municipality-registration.html">التسجيل في البلدية</a> و<a href="/articles/health-insurance-newcomers.html">التأمين الصحي</a>.</p>'
'<h2 id="refusal">إن رفضك الطبيب</h2>'
+T([['العيادة ممتلئة','سبب مقبول للرفض. جرّب عيادات أخرى قريبة، أو ضع اسمك على قائمة الانتظار.'],
    ['تسكن بعيداً','سبب مقبول؛ الطبيب يحتاج أن يصلك بسرعة عند الزيارة المنزلية.'],
    ['أسباب مبدئية','ممكنة في حالات محددة.'],
    ['رفض بلا سبب مقبول','تواصل مع <strong>شركة تأمينك الصحي</strong> أو مركز Zorgbelang الإقليمي.'],
    ['لا تجد أي طبيب','<strong>شركة التأمين تساعدك في البحث والوساطة</strong>؛ اتصل بها.']],
   ['الحالة','ماذا تفعل'])
+'<h2 id="urgent">الطوارئ وخارج الدوام</h2>'
+T([['خطر على الحياة (ألم صدر شديد، فقدان وعي، نزيف قوي)','<strong>112</strong> فوراً'],
    ['مشكلة عاجلة في وقت الدوام','اتصل بطبيبك العام؛ قل إنها عاجلة'],
    ['مساءً، ليلاً، عطلة نهاية الأسبوع','<strong>مركز الأطباء (huisartsenpost)</strong> في منطقتك؛ رقمه على موقع طبيبك'],
    ['الطوارئ بالمستشفى (SEH)','عادة بعد اتصالك بمركز الأطباء أو بتحويل']],
   ['الحالة','لمن تتصل'])
+'<p><strong>التكلفة:</strong> زيارة مركز الأطباء لا تُخصم من المخاطرة الذاتية، أما الطوارئ بالمستشفى فتُخصم. لهذا اتصل بمركز الأطباء أولاً إلا في الخطر على الحياة.</p>'
'<h2 id="costs">كم يكلف؟</h2><ul><li><strong>زيارة الطبيب العام</strong> لا تُخصم من المخاطرة الذاتية (385 يورو في 2026).</li><li>التحاليل (مثل الدم) والأدوية بوصفة والتحويل للمستشفى قد تُخصم (<a href="/articles/health-insurance-2027.html">المخاطرة الذاتية وتغييرات 2027</a>).</li><li>طالبو اللجوء في مراكز COA يحصلون على الرعاية عبر نظام خاص دون مساهمة أو مخاطرة ذاتية، مع خط هاتفي على مدار الساعة؛ هذا ينتهي عادة بعد السكن في البلدية والاشتراك في تأمين هولندي.</li></ul>'
'<p>الطبيب العام لا يعالج الأسنان: تسجّل عند طبيب أسنان (tandarts) منفصل، والتغطية تختلف بين الأطفال والكبار (<a href="/articles/dental-care-children-adults.html">دليل طبيب الأسنان</a>).</p><h2 id="change">تغيير الطبيب</h2><ol><li>سجّل عند الطبيب الجديد واحصل على التأكيد.</li><li>أبلغ الطبيب القديم.</li><li>اطلب نقل ملفك الطبي.</li></ol><p>يحق لك اختيار طبيبك بحرية. وإن انتقلت إلى مدينة أخرى فابحث عن طبيب قريب من عنوانك الجديد (<a href="/articles/change-address-netherlands.html">دليل تغيير العنوان</a>).</p>'
'<h2 id="visit">كيف تستفيد من الموعد؟</h2><ul><li>الموعد العادي قصير (غالباً نحو 10 دقائق): اكتب أعراضك وأسئلتك مسبقاً.</li><li>لموضوعين أو أكثر اطلب موعداً أطول.</li><li>كثير من العيادات تتيح «استشارة إلكترونية» أو تطبيقاً لطلب الوصفات.</li><li><strong>اللغة:</strong> إن لم تتقن الهولندية فاطلب التحدث بالإنجليزية، أو أحضر من يترجم لك. تكلفة المترجم المحترف في الرعاية العامة غير مضمونة التغطية؛ اسأل العيادة أو بلديتك عن الخيارات.</li><li>موقع <strong>Thuisarts.nl</strong> من جمعية الأطباء العامين يشرح الأمراض بلغة بسيطة.</li></ul>'
'<h2 id="mistakes">أخطاء شائعة</h2><ol><li>انتظار المرض للبحث عن طبيب.</li><li>الذهاب للطوارئ مباشرة لمشكلة غير خطيرة، ثم دفع المخاطرة الذاتية.</li><li>عدم نقل الملف من مركز اللجوء.</li><li>الذهاب لمختص دون تحويل.</li></ol>'),
faq=[('هل التسجيل عند طبيب عام إلزامي؟','ليس إلزامياً لكنه ضروري عملياً، لأن الطبيب العام بوابة كل العلاج.'),
('هل يمكن للطبيب رفضي؟','نعم إن كانت العيادة ممتلئة أو كنت بعيداً. إن لم تجد طبيباً فشركة التأمين تساعدك.'),
('كم تكلف زيارة الطبيب العام؟','لا تُخصم من المخاطرة الذاتية؛ التحاليل والأدوية قد تُخصم.'),
('ماذا أفعل ليلاً؟','اتصل بمركز الأطباء (huisartsenpost)؛ في الخطر على الحياة 112.'),
('كيف أغيّر طبيبي؟','سجّل عند الجديد، أبلغ القديم، واطلب نقل الملف.')],
src_note='راجعنا Thuisarts.nl (جمعية الأطباء العامين NHG) وRijksoverheid في 5 أكتوبر 2026. لم نجد مصدراً رسمياً حديثاً حول تمويل المترجمين في الرعاية العامة، لذلك لا نجزم به.')

NL=dict(title='Huisarts in Nederland 2026: inschrijven, wat als de praktijk vol is, huisartsenpost en spoed, kosten, en meer uit je afspraak halen',
seo_title='Huisarts inschrijven, huisartsenpost en kosten',
crumb='Huisarts',
desc='Huisarts inschrijven: wat als de praktijk vol is, wanneer bel je 112 of de huisartsenpost, en waarom een huisartsbezoek niet van je eigen risico afgaat.',
summary='<ol><li><strong>De huisarts is de poortwachter</strong>: zonder verwijzing meestal geen specialist of ziekenhuis.</li><li><strong>Inschrijven is niet verplicht maar wel nodig</strong>; doe het zodra je een adres en zorgverzekering hebt.</li><li>Een huisarts mag weigeren bij een volle praktijk of te grote afstand. Lukt het niet: <strong>je zorgverzekeraar helpt</strong>.</li><li><strong>Huisartsbezoek valt niet onder het eigen risico</strong>; onderzoeken en medicijnen soms wel.</li><li><strong>Spoed:</strong> levensgevaar 112; ’s avonds en in het weekend eerst de huisartsenpost bellen.</li></ol>',
body=(
'<h2 id="role">Waarom de huisarts zo belangrijk is</h2><ul><li>Eerste aanspreekpunt bij niet-spoedeisende klachten, lichamelijk of psychisch.</li><li>Bepaalt of je een specialist nodig hebt en schrijft de <strong>verwijzing</strong>.</li><li>Beheert je dossier.</li><li>Voor kinderen onder 4 is er ook het consultatiebureau. Zwanger? Zie onze <a href="/nl/articles/pregnancy-newborn-care.html">gids over zwangerschap en bevallen</a>.</li></ul>'
'<h2 id="register">Inschrijven in stappen</h2><ol><li>Zoek op «huisarts» en je woonplaats of wijk.</li><li>Bel of vul het inschrijfformulier in.</li><li>Houd BSN, zorgpas, ID en adres bij de hand.</li><li>Soms volgt een kennismakingsgesprek.</li><li>Vraag je vorige huisarts (ook in de opvang) je <strong>dossier over te dragen</strong>.</li></ol><p>Eerst nodig: <a href="/nl/articles/bsn-municipality-registration.html">inschrijving bij de gemeente</a> en <a href="/nl/articles/health-insurance-newcomers.html">zorgverzekering</a>.</p>'
'<h2 id="refusal">Geweigerd?</h2>'
+T([['Praktijk vol','Geldige reden; probeer andere praktijken of een wachtlijst.'],['Te ver weg','Geldige reden.'],['Principiële redenen','Mogelijk in bepaalde gevallen.'],['Zonder geldige reden','Neem contact op met je <strong>zorgverzekeraar</strong> of het regionale Adviespunt Zorgbelang.'],['Geen huisarts te vinden','De <strong>zorgverzekeraar helpt zoeken en bemiddelt</strong>.']],['Situatie','Actie'])
+'<h2 id="urgent">Spoed en buiten kantoortijd</h2>'
+T([['Levensgevaar','<strong>112</strong>'],['Spoed overdag','Je eigen huisarts, zeg dat het spoed is'],['Avond, nacht, weekend','<strong>Huisartsenpost</strong> in je regio (nummer op de site van je huisarts)'],['Spoedeisende hulp (SEH)','Meestal na contact met de huisartsenpost of op verwijzing']],['Situatie','Bel'])
+'<p>De huisartsenpost valt niet onder het eigen risico, de SEH wel. Bel dus eerst de huisartsenpost, behalve bij levensgevaar.</p>'
'<h2 id="costs">Kosten</h2><ul><li><strong>Huisartsbezoek</strong> gaat niet van je eigen risico af (€ 385 in 2026).</li><li>Bloedonderzoek, medicijnen en ziekenhuiszorg op verwijzing soms wel (<a href="/nl/articles/health-insurance-2027.html">eigen risico en 2027</a>).</li><li>Asielzoekers in de COA-opvang krijgen zorg via een aparte regeling zonder eigen bijdrage, met een 24/7 hulplijn.</li></ul>'
'<p>Voor je gebit ga je niet naar de huisarts maar schrijf je je apart in bij een tandarts; de vergoeding verschilt voor kinderen en volwassenen (<a href="/nl/articles/dental-care-children-adults.html">gids tandartsvergoeding</a>).</p><h2 id="change">Wisselen</h2><ol><li>Inschrijven bij de nieuwe praktijk.</li><li>Oude huisarts informeren.</li><li>Dossier laten overdragen.</li></ol><p>Je bent vrij in je keuze. Verhuis je naar een andere plaats, zoek dan een huisarts dicht bij je nieuwe adres (<a href="/nl/articles/change-address-netherlands.html">verhuizen en adres wijzigen</a>).</p>'
'<h2 id="visit">Haal meer uit je consult</h2><ul><li>Een consult duurt vaak kort (ongeveer 10 minuten): schrijf klachten en vragen op.</li><li>Meerdere onderwerpen? Vraag een dubbel consult.</li><li>Veel praktijken bieden e-consult en een app voor herhaalrecepten.</li><li>Taal: vraag om Engels of neem iemand mee; vergoeding van een professionele tolk in de huisartsenzorg is niet gegarandeerd, vraag de praktijk of gemeente.</li><li><strong>Thuisarts.nl</strong> (NHG) legt klachten eenvoudig uit.</li></ul>'
'<h2 id="mistakes">Veelgemaakte fouten</h2><ol><li>Pas een huisarts zoeken als je ziek bent.</li><li>Direct naar de SEH bij niet-ernstige klachten.</li><li>Dossier uit de opvang niet laten overdragen.</li><li>Zonder verwijzing naar een specialist.</li></ol>'),
faq=[('Is inschrijven bij een huisarts verplicht?','Niet verplicht, maar wel nodig: de huisarts is de poortwachter.'),
('Mag een huisarts mij weigeren?','Ja, bij een volle praktijk of te grote afstand. De zorgverzekeraar helpt je zoeken.'),
('Wat kost de huisarts?','Het bezoek valt niet onder het eigen risico; onderzoeken en medicijnen soms wel.'),
('Wat doe ik ’s nachts?','Bel de huisartsenpost; bij levensgevaar 112.'),
('Hoe wissel ik van huisarts?','Inschrijven bij de nieuwe, oude informeren, dossier laten overdragen.')],
src_note='Gecontroleerd bij Thuisarts.nl (NHG) en Rijksoverheid op 5 oktober 2026. Over vergoeding van tolken in de huisartsenzorg vonden we geen actuele officiële bron.')

#deepen-2026-12-14 (Thuisarts and Rijksoverheid pages re-read 14-12-2026)
AR['body']+=('<h2 id="costs2027">التكاليف بالأرقام، وما يتغير في 2027</h2>'
+T([['زيارة الطبيب العام','لا مخاطرة ذاتية؛ شركة التأمين تدفع الفاتورة للطبيب مباشرة'],['مركز الأطباء (huisartsenpost)','مغطى بالكامل، ولا يُخصم من المخاطرة الذاتية'],['تحليل الدم أو أدوية يصفها الطبيب','تُخصم من المخاطرة الذاتية'],['الطوارئ بالمستشفى (SEH)','تُخصم من المخاطرة الذاتية'],['المخاطرة الذاتية الإلزامية','<strong>385 يورو في 2026</strong>، و<strong>400 يورو من 2027</strong>'],['الأطفال تحت 18 سنة','لا مخاطرة ذاتية لكل رعاية الحزمة الأساسية']],['الرعاية','ماذا تدفع'])
+'<ul><li><strong>فاتورة الطوارئ في 2027:</strong> من 1 يناير 2027 تأتي فاتورة SEH على جزأين: مبلغ للزيارة نفسها، ومبلغ للعلاج الذي حصلت عليه. قد يكون المجموع أعلى أو أقل من 2026، لكنك <strong>لا تدفع أبداً أكثر من المخاطرة الذاتية المتبقية</strong> عليك.</li>'
'<li><strong>«رسوم التسجيل» على فاتورتك:</strong> قد ترى مبلغاً للطبيب العام على كشف التأمين (inschrijftarief). هذا تدفعه شركة التأمين للطبيب، وليس عليك.</li>'
'<li><strong>أمراض مزمنة:</strong> لبعض الأمراض (السكري النوع 2، COPD، وأمراض القلب والأوعية CVR) توجد رعاية منسّقة (ketenzorg) لا تُخصم من المخاطرة الذاتية.</li>'
'<li>يمكنك دفع المخاطرة الذاتية <strong>بالتقسيط</strong>؛ اسأل شركة تأمينك. وإن كان دخلك منخفضاً ففي <a href="/articles/zorgtoeslag-guide.html">المرتجعات الضريبية للتأمين الصحي zorgtoeslag</a> جزء للمخاطرة الذاتية.</li></ul>'
'<h2 id="examples">أمثلة توضيحية</h2><p><strong>أمثلة توضيحية وليست حالات أشخاص حقيقيين.</strong></p><ul>'
'<li><strong>زيارة الطبيب العام ثم تحليل دم في 2026:</strong> الزيارة لا تكلفك شيئاً. تحليل الدم والدواء الذي يصفه يُخصمان من المخاطرة الذاتية (385 يورو في 2026) إن لم تكن استعملتها كلها بعد.</li>'
'<li><strong>طفل عمره 6 بحرارة مساء السبت:</strong> اتصل بمركز الأطباء. الرعاية هناك مجانية، وللأطفال تحت 18 لا مخاطرة ذاتية أصلاً.</li>'
'<li><strong>سقطت عن الدراجة في 2027 ولا تحرّك معصمك:</strong> اتصل بمركز الأطباء أولاً (إلا إن كان الخطر على الحياة: 112). إن أرسلك إلى SEH وصُوّر معصمك ووُضع الجبس، تصلك فاتورة بجزأين: الزيارة والعلاج. لن تدفع أكثر من المتبقي من مخاطرتك الذاتية (400 يورو في 2027).</li>'
'<li><strong>اخترت مخاطرة ذاتية طوعية 500 يورو في 2026:</strong> بحسب الحكومة قد تدفع حتى 885 يورو (500 + 385) مثلاً لعلاج في المستشفى. زيارات الطبيب العام تبقى مجانية.</li>'
'<li><strong>انتقلت من مركز لجوء (azc) إلى بيت في البلدية:</strong> في المركز كانت الرعاية عبر COA دون مساهمة أو مخاطرة ذاتية. بعد الانتقال اشترك في تأمين صحي هولندي، وسجّل عند طبيب قريب، واطلب نقل ملفك الطبي من طبيب المركز.</li></ul>')
AR['faq']+=[
('ما المخاطرة الذاتية في 2027؟','400 يورو، بدلاً من 385 يورو في 2026. وزيارة الطبيب العام ومركز الأطباء لا تُخصم منها.'),
('هل مركز الأطباء الليلي (huisartsenpost) مجاني؟','نعم. الرعاية فيه مغطاة بالكامل ولا تُخصم من المخاطرة الذاتية. أما الطوارئ بالمستشفى (SEH) فتُخصم منها.'),
('ما الذي يتغير في فاتورة الطوارئ (SEH) في 2027؟','تأتي الفاتورة على جزأين: الزيارة والعلاج. قد يختلف المجموع عن 2026، لكنك لا تدفع أكثر من المخاطرة الذاتية المتبقية عليك.'),
('هل يدفع أطفالي مخاطرة ذاتية؟','لا. تحت 18 سنة لا توجد مخاطرة ذاتية لكل رعاية الحزمة الأساسية. عند بلوغ 18 يحتاج الابن تأميناً باسمه، وتبدأ المخاطرة الذاتية.'),
('رأيت مبلغاً للطبيب العام على كشف التأمين، هل أدفعه؟','لا. هذا مبلغ التسجيل (inschrijftarief) الذي تدفعه شركة التأمين للطبيب مباشرة.'),
('رفضني الطبيب بلا سبب مقبول، لمن أشتكي؟','تواصل مع شركة تأمينك أو مع Adviespunt Zorgbelang في منطقتك. الأسباب المقبولة للرفض: العيادة ممتلئة، أو تسكن بعيداً، أو اختلاف في رغبات العلاج مثل طلب القتل الرحيم.'),
('كيف أخبر طبيبي القديم أنني تركته؟','شفهياً أو بالهاتف أو كتابياً، واطلب منه إرسال ملفك إلى الطبيب الجديد. يمكنك أيضاً طلب لقاء مع الطبيب الجديد قبل أن تقرر.'),
('لا أستطيع دفع المخاطرة الذاتية دفعة واحدة، ماذا أفعل؟','اتفق مع شركة تأمينك على دفعها بالتقسيط. وإن كان دخلك منخفضاً فاطلب zorgtoeslag، ففيه جزء للمخاطرة الذاتية.'),
('عندي سكري من النوع 2، هل يُخصم علاجي من المخاطرة الذاتية؟','الرعاية المنسّقة (ketenzorg) للسكري النوع 2 وCOPD وأمراض القلب والأوعية لا تُخصم منها. اسأل شركة تأمينك عن الأدوية والفحوص الأخرى.'),
('أنا طالب لجوء في مركز COA، لمن أتصل ليلاً؟','بخط Praktijklijn التابع لـGZA، وهو متاح 24 ساعة يومياً. ولا تدفع مساهمة ولا مخاطرة ذاتية.')]
AR['src_note']='راجعنا Thuisarts.nl (جمعية الأطباء العامين NHG) وصفحات Rijksoverheid عن اختيار الطبيب وتكاليفه ومركز الأطباء والطوارئ والمخاطرة الذاتية (385 يورو في 2026 و400 يورو من 2027) ورعاية طالبي اللجوء في 14 ديسمبر 2026. لم نجد مصدراً رسمياً حديثاً عن تمويل المترجمين في الرعاية العامة، لذلك لا نجزم به.'
NL['body']+=('<h2 id="costs2027">Kosten op een rij, en wat verandert in 2027</h2>'
+T([['Huisartsbezoek','Geen eigen risico; de verzekeraar betaalt de huisarts rechtstreeks'],['Huisartsenpost','Volledig vergoed, geen eigen risico'],['Bloedonderzoek of medicijnen van de huisarts','Vallen onder het eigen risico'],['Spoedeisende hulp (SEH)','Valt onder het eigen risico'],['Verplicht eigen risico','<strong>€ 385 in 2026</strong>, <strong>€ 400 vanaf 2027</strong>'],['Kinderen tot 18 jaar','Geen eigen risico voor alle zorg uit het basispakket']],['Zorg','Wat betaal je'])
+'<ul><li><strong>SEH-rekening in 2027:</strong> vanaf 1 januari 2027 bestaat de rekening uit 2 delen: een bedrag voor het bezoek aan de SEH en een bedrag voor de zorg die je kreeg. Het totaal kan hoger of lager zijn dan in 2026, maar je betaalt <strong>nooit meer dan je nog openstaande eigen risico</strong>.</li>'
'<li><strong>Inschrijftarief op je zorgnota:</strong> dat bedrag betaalt je verzekeraar aan de huisarts, niet jij.</li>'
'<li><strong>Chronische ziekten:</strong> voor ketenzorg bij diabetes type 2, COPD en CVR geldt geen eigen risico.</li>'
'<li>Je kunt het eigen risico <strong>in termijnen</strong> betalen; vraag het je verzekeraar. Laag inkomen? In de <a href="/nl/articles/zorgtoeslag-guide.html">zorgtoeslag</a> zit een tegemoetkoming voor het eigen risico.</li></ul>'
'<h2 id="examples">Voorbeelden</h2><p><strong>Illustratief, geen echte personen.</strong></p><ul>'
'<li><strong>Huisartsbezoek en daarna bloedprikken in 2026:</strong> het bezoek kost je niets. Bloedonderzoek en de voorgeschreven medicijnen gaan van je eigen risico af (€ 385 in 2026), als dat nog niet op is.</li>'
'<li><strong>Kind van 6 met koorts op zaterdagavond:</strong> bel de huisartsenpost. Die zorg is gratis, en voor kinderen tot 18 geldt sowieso geen eigen risico.</li>'
'<li><strong>Gevallen met de fiets in 2027, pols beweegt niet goed:</strong> bel eerst de huisartsenpost (bij levensgevaar 112). Stuurt die je naar de SEH voor een röntgenfoto en gips, dan krijg je een rekening in 2 delen: bezoek en behandeling. Je betaalt nooit meer dan je openstaande eigen risico (€ 400 in 2027).</li>'
'<li><strong>Vrijwillig eigen risico van € 500 gekozen in 2026:</strong> volgens de overheid betaal je dan mogelijk tot € 885 (€ 500 + € 385), bijvoorbeeld voor een ziekenhuisbehandeling. De huisarts blijft gratis.</li>'
'<li><strong>Verhuisd van een azc naar een woning in de gemeente:</strong> in het azc liep de zorg via het COA, zonder eigen bijdrage of eigen risico. Sluit na de verhuizing een Nederlandse zorgverzekering af, schrijf je in bij een huisarts in de buurt en laat je dossier overdragen.</li></ul>')
NL['faq']+=[
('Hoe hoog is het eigen risico in 2027?','€ 400, in plaats van € 385 in 2026. Huisarts en huisartsenpost gaan er niet van af.'),
('Is de huisartsenpost gratis?','Ja. Die zorg wordt volledig vergoed en valt niet onder het eigen risico. De SEH in het ziekenhuis wel.'),
('Wat verandert er aan de SEH-rekening in 2027?','De rekening komt in 2 delen: het bezoek en de behandeling. Het totaal kan anders zijn dan in 2026, maar je betaalt nooit meer dan je openstaande eigen risico.'),
('Betalen mijn kinderen eigen risico?','Nee. Tot 18 jaar geldt geen eigen risico voor zorg uit het basispakket. Wordt je kind 18, dan sluit het een eigen zorgverzekering af en geldt het eigen risico.'),
('Ik zie een bedrag van de huisarts op mijn zorgnota. Moet ik dat betalen?','Nee. Dat is het inschrijftarief, dat je verzekeraar rechtstreeks aan de huisarts betaalt.'),
('Een huisarts weigert mij zonder goede reden. Waar kan ik terecht?','Bij je zorgverzekeraar of het Adviespunt Zorgbelang in je regio. Geldige redenen zijn: praktijk vol, te ver weg wonen, of verschillende opvattingen over zorg zoals euthanasie.'),
('Hoe meld ik bij mijn oude huisarts dat ik wissel?','Mondeling, telefonisch of schriftelijk, en vraag je dossier naar de nieuwe huisarts te sturen. Je kunt eerst een kennismakingsgesprek met de nieuwe huisarts vragen.'),
('Ik kan het eigen risico niet in één keer betalen. Wat nu?','Spreek met je verzekeraar een betalingsregeling in termijnen af. Bij een laag inkomen kun je zorgtoeslag aanvragen; daarin zit een tegemoetkoming voor het eigen risico.'),
('Ik heb diabetes type 2. Gaat mijn zorg van het eigen risico af?','Voor ketenzorg bij diabetes type 2, COPD en CVR geldt geen eigen risico. Vraag je verzekeraar naar andere medicijnen en onderzoeken.'),
('Ik ben asielzoeker in een COA-opvang. Wie bel ik ’s nachts?','De Praktijklijn van Gezondheidszorg Asielzoekers (GZA), 24/7 bereikbaar. Je betaalt geen eigen bijdrage of eigen risico.')]
NL['src_note']='Gecontroleerd bij Thuisarts.nl (NHG) en Rijksoverheid-pagina’s over huisartskeuze, huisartskosten, huisartsenpost en SEH, eigen risico (€ 385 in 2026, € 400 vanaf 2027) en zorg voor asielzoekers op 14 december 2026. Over vergoeding van tolken in de huisartsenzorg vonden we geen actuele officiële bron.'
