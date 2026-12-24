from a_student_finance import T
SLUG='asylum-family-reunification'
SRC=[('IND · Gezinshereniging asiel (nareis)','https://ind.nl/nl/verblijfsvergunningen/asiel/gezinshereniging-asiel'),
('IND · Wanneer begint de IND met mijn nareisaanvraag?','https://ind.nl/nl/asiel-en-nareis-het-migratiepact-en-andere-ontwikkelingen/wanneer-begint-de-ind-met-mijn-nareisaanvraag'),
('IND · Nieuwe wetten en regels asiel en nareis','https://ind.nl/nl/asiel-en-nareis-het-migratiepact-en-andere-ontwikkelingen/nieuwe-wetten-en-regels-asiel-en-nareis'),
('Rijksoverheid · Mogen familieleden van asielzoekers naar Nederland komen?','https://www.rijksoverheid.nl/onderwerpen/asielbeleid/vraag-en-antwoord/mogen-familieleden-van-asielzoekers-naar-nederland-komen'),
('Eerste Kamer · Wet invoering tweestatusstelsel (36 703)','https://www.eerstekamer.nl/wetsvoorstel/36703_wet_invoering'),
('Eerste Kamer · Senaat verwerpt strafbaarstelling (21-4-2026)','https://www.eerstekamer.nl/nieuws/20260421/senaat_verwerpt_strafbaarstelling')]

AR=dict(title='لم شمل عائلة اللاجئ (Nareis) في هولندا 2026: مهلة 3 أشهر، من يحق له، نظام الحالتين منذ 12 يونيو، والطلبات المجمّدة عند IND',
crumb='لم شمل اللاجئين',
seo_title='لم شمل اللاجئين nareis 2026',
desc='لم شمل اللاجئين عبر nareis في 2026: قدّم خلال 3 أشهر من إقامة اللجوء. من يحق له المجيء، نظام الحالتين منذ 12 يونيو، والطلبات التي جمّدها IND.',
summary='<ol><li><strong>قدّم خلال 3 أشهر</strong> من حصولك على إقامة اللجوء: بعدها تصبح الشروط أصعب (لم شمل عادي بشرط دخل).</li><li><strong>العائلة:</strong> الزوج أو الشريك المسجل، والأطفال تحت 18، ووالدا وإخوة القاصر غير المصحوب. يجب أن تكون العائلة قائمة <strong>قبل وصولك</strong> لهولندا.</li><li><strong>منذ 12 يونيو 2026</strong> يسري نظام الحالتين: حاملو <strong>الحماية الثانوية</strong> ينتظرون سنتين ويحتاجون دخلاً بمستوى الحد الأدنى وسكناً مناسباً؛ <strong>اللاجئون المعترف بهم</strong> لا.</li><li><strong>IND جمّد مؤقتاً</strong> البت في طلبات الحماية الثانوية وبعض طلبات اللاجئين، بانتظار حكم قضائي حول الأثر الرجعي.</li><li><strong>مدة القرار</strong> 9 أشهر قابلة للتمديد.</li></ol>',
body=(
'<h2 id="who">من يحق له المجيء؟</h2>'
+T([['الزوج/الزوجة أو الشريك المسجل','نعم، إن كانت العلاقة قائمة قبل وصولك إلى هولندا'],
    ['الأطفال تحت 18','نعم'],
    ['والدا القاصر غير المصحوب وإخوته القاصرون','نعم، إن كان مقدم الطلب دون 18 عند طلب اللجوء'],
    ['أقارب آخرون (إخوة بالغون، أبناء بالغون…)','ليس عبر nareis عادة؛ فقط في حالات استثنائية (المادة 8 من الاتفاقية الأوروبية)']],
   ['فرد العائلة','nareis'])
+'<h2 id="deadline">مهلة الأشهر الثلاثة</h2><ul><li>قدّم طلب nareis <strong>خلال 3 أشهر</strong> من قرار منحك إقامة اللجوء (حسب Rijksoverheid).</li><li>بعد الأشهر الثلاثة يبقى أمامك طريق «لم الشمل العادي»، وفيه شروط مثل الدخل الكافي.</li><li>إن لم تكن وثائق القرابة متاحة، يمكن أن يعرض IND <strong>فحص DNA</strong> أو <strong>مقابلة تعريفية</strong>.</li></ul>'
'<h2 id="two-status">نظام الحالتين منذ 12 يونيو 2026</h2><p>صادق مجلس الشيوخ في 21 أبريل 2026 (41 مقابل 34) على قانون نظام الحالتين، وبدأ في 12 يونيو 2026. حسب التحليل القانوني المنشور عن القانون:</p>'
+T([['لاجئ معترف به (اتفاقية اللاجئين)','بلا فترة انتظار، وبلا شرط دخل أو سكن إضافي في nareis.'],
    ['حماية ثانوية (subsidiair)','انتظار <strong>سنتين</strong>، و<strong>دخل مستقل بمستوى الحد الأدنى للأجر</strong>، و<strong>سكن مناسب</strong>.'],
    ['من يُشمل','العائلة الأساسية: الزوج والأطفال القاصرون؛ الوالدان والإخوة القاصرون فقط للقاصر غير المصحوب.']],
   ['نوع الحماية','قواعد nareis'])
+'<p>في اليوم نفسه <strong>رفض</strong> مجلس الشيوخ «قانون إجراءات اللجوء الطارئة» (31 مقابل 44) وتجريم الإقامة غير القانونية (37 مقابل 38). لذلك انتبه للأخبار المتداولة: ليس كل ما أُعلن أصبح قانوناً.</p>'
'<h2 id="frozen">الطلبات المجمّدة مؤقتاً عند IND</h2><p>حسب IND، لا يبت حالياً في:</p><ul><li>كل طلبات nareis لحاملي <strong>الحماية الثانوية</strong>؛</li><li>طلبات اللاجئين الذين لا ينطبق على أفراد عائلتهم المعيار الجديد،</li></ul><p>لأن IND ينتظر حكماً قضائياً حول قانونية تطبيق الشروط الجديدة بأثر رجعي، وإن لم يتضح الأمر بنهاية 2026 يحدد IND الخطوة التالية.</p><p><strong>ما يستمر طبيعياً:</strong> لاجئ معترف به مع زوج وأطفال قاصرين بيولوجيين، والقاصر غير المصحوب سابقاً بحماية ثانوية، وحالات المادة 8. وذكر IND أن معالجة بعض الحالات السريعة (طلبات أغسطس–سبتمبر 2025) والمعقدة (يوليو 2024) تبدأ في سبتمبر 2026.</p>'
'<h2 id="process">الإجراءات خطوة بخطوة</h2><ol><li><strong>قدّم الطلب خلال 3 أشهر</strong> من إقامة اللجوء (غالباً بمساعدة VluchtelingenWerk).</li><li>أرفق إثبات القرابة: عقد الزواج، شهادات الميلاد، صور ووثائق تثبت أن العائلة كانت قائمة قبل وصولك.</li><li>عند غياب الوثائق: فحص DNA أو مقابلة.</li><li>قرار IND: خلال <strong>9 أشهر</strong>، قابلة للتمديد.</li><li>عند الموافقة: يحصل أفراد العائلة على تأشيرة MVV من السفارة الهولندية، ثم يسافرون.</li><li>بعد الوصول: التسجيل في البلدية و<a href="/articles/health-insurance-newcomers.html">التأمين الصحي</a> والمرتجعات الضريبية (<a href="/articles/bsn-municipality-registration.html">التسجيل في البلدية</a>).</li></ol>'
'<h2 id="after3">فاتتك الأشهر الثلاثة؟</h2><p>يبقى طريق <strong>لم الشمل العادي</strong> (<a href="/articles/family-reunification-mvv-ind.html">دليل لم الشمل وMVV</a>): فيه شروط مثل دخل كافٍ ومستقر، ورسوم، وامتحان الاندماج في الخارج للزوج في كثير من الحالات. لم نتمكن من تأكيد كل الاستثناءات من صفحة رسمية، فاستشر VluchtelingenWerk.</p>'
'<h2 id="money">التكاليف والمساعدة</h2><ul><li>رسوم طلبات لم الشمل لدى IND بين 85 و254 يورو حسب النوع؛ لم نؤكد ما إذا كان طلب nareis خلال الأشهر الثلاثة معفى، فاسأل عند التقديم.</li><li>تكاليف السفر والتذاكر غالباً على العائلة.</li><li>مساعدة مجانية: VluchtelingenWerk Nederland (منظمة غير حكومية) وJuridisch Loket. وإن احتجت محامياً فراجع <a href="/articles/legal-aid-lawyer-toevoeging.html">دليل المحامي المدعوم (toevoeging)</a>.</li></ul>'
'<h2 id="mistakes">أخطاء شائعة</h2><ol><li>تفويت مهلة الأشهر الثلاثة بانتظار الوثائق: قدّم الطلب ثم أكمل الوثائق.</li><li>تقديم معلومات مختلفة عما قلته في مقابلة اللجوء عن عائلتك.</li><li>الاعتماد على أخبار عن قوانين رُفضت أو لم تُطبق بعد.</li><li>عدم تجديد الإقامة في وقتها أثناء الانتظار (راجع <a href="/articles/eu-permanent-residence-netherlands.html">دليل الإقامة الدائمة</a>).</li></ol>'),
faq=[('كم لدي من الوقت لطلب لم الشمل؟','3 أشهر من منحك إقامة اللجوء. بعدها يصبح لم الشمل عادياً بشروط دخل.'),
('من يمكنه المجيء؟','الزوج أو الشريك المسجل، والأطفال تحت 18، ووالدا وإخوة القاصر غير المصحوب. يجب أن تكون العائلة قائمة قبل وصولك.'),
('ما الفرق بين اللاجئ والحماية الثانوية في لم الشمل؟','منذ 12 يونيو 2026: الحماية الثانوية تنتظر سنتين وتحتاج دخلاً بمستوى الحد الأدنى وسكناً مناسباً؛ اللاجئ المعترف به لا.'),
('لماذا لم يبت IND في طلبي؟','IND جمّد مؤقتاً طلبات الحماية الثانوية وبعض طلبات اللاجئين بانتظار حكم قضائي حول الأثر الرجعي للقواعد الجديدة.'),
('كم يستغرق القرار؟','9 أشهر قابلة للتمديد.'),
('هل أُقر قانون إجراءات اللجوء الطارئة؟','لا، رفضه مجلس الشيوخ في 21 أبريل 2026.')],
src_note='راجعنا IND وRijksoverheid ومجلس الشيوخ في 5 أكتوبر 2026. تفاصيل شروط الحماية الثانوية من تحليل قانوني منشور (NJB) يتوافق مع القانون؛ الوضع يتغير بسرعة، فراجع صفحة IND قبل أي خطوة واستشر VluchtelingenWerk.')

NL=dict(title='Nareis (gezinshereniging asiel) in 2026: termijn van 3 maanden, wie mag komen, het tweestatusstelsel sinds 12 juni en aangehouden aanvragen bij de IND',
crumb='Nareis',
seo_title='Nareis 2026: gezinshereniging asiel',
desc='Nareis in 2026: vraag binnen 3 maanden na je asielvergunning aan. Wie mag komen, het tweestatusstelsel sinds 12 juni en welke aanvragen de IND aanhoudt.',
summary='<ol><li><strong>Vraag binnen 3 maanden</strong> na je asielvergunning aan; daarna geldt reguliere gezinshereniging met inkomenseis.</li><li><strong>Gezin:</strong> echtgenoot of geregistreerd partner, kinderen onder 18, ouders en minderjarige broers/zussen van een alleenstaande minderjarige; het gezin moet al vóór aankomst bestaan.</li><li><strong>Sinds 12 juni 2026</strong> geldt het tweestatusstelsel: <strong>subsidiair beschermden</strong> wachten 2 jaar en hebben inkomen op minimumloonniveau en passende huisvesting nodig; <strong>vluchtelingen</strong> niet.</li><li><strong>De IND houdt aanvragen</strong> van subsidiair beschermden en sommige vluchtelingen tijdelijk aan.</li><li><strong>Beslistermijn</strong> 9 maanden, verlengbaar.</li></ol>',
body=(
'<h2 id="who">Wie mag komen?</h2>'
+T([['Echtgenoot of geregistreerd partner','Ja, als de relatie al bestond vóór je aankomst'],['Kinderen onder 18','Ja'],['Ouders en minderjarige broers/zussen van een alleenstaande minderjarige','Ja, als de referent bij de asielaanvraag jonger dan 18 was'],['Andere familieleden','Meestal niet via nareis; alleen uitzonderlijk (artikel 8 EVRM)']],['Gezinslid','Nareis'])
+'<h2 id="deadline">Termijn van 3 maanden</h2><ul><li>Aanvragen <strong>binnen 3 maanden</strong> na verlening van de asielvergunning.</li><li>Daarna blijft reguliere gezinshereniging over, met onder meer een inkomenseis.</li><li>Ontbreken documenten, dan kan de IND <strong>DNA-onderzoek</strong> of een <strong>identificerend gehoor</strong> aanbieden.</li></ul>'
'<h2 id="two-status">Tweestatusstelsel sinds 12 juni 2026</h2><p>De Eerste Kamer stemde op 21 april 2026 in (41–34); in werking per 12 juni 2026. Volgens de juridische analyse van de wet:</p>'
+T([['Vluchteling (Vluchtelingenverdrag)','Geen wachttijd, geen extra inkomens- of huisvestingseis voor nareis.'],['Subsidiair beschermde','<strong>2 jaar</strong> wachttijd, <strong>zelfstandig inkomen op minimumloonniveau</strong> en <strong>passende huisvesting</strong>.'],['Wie','Kerngezin; ouders en minderjarige broers/zussen alleen bij een alleenstaande minderjarige.']],['Status','Nareisregels'])
+'<p>Dezelfde dag <strong>verwierp</strong> de Eerste Kamer de Asielnoodmaatregelenwet (31–44) en de strafbaarstelling van illegaliteit (37–38).</p>'
'<h2 id="frozen">Aangehouden aanvragen</h2><p>Volgens de IND wordt tijdelijk niet beslist over:</p><ul><li>alle nareisaanvragen van <strong>subsidiair beschermden</strong>;</li><li>aanvragen van vluchtelingen van wie de gezinsleden niet onder de nieuwe criteria vallen,</li></ul><p>omdat wordt getoetst of de nieuwe voorwaarden met terugwerkende kracht rechtmatig zijn; is er eind 2026 geen duidelijkheid, dan bepaalt de IND het vervolg. <strong>Wel in behandeling:</strong> vluchteling met echtgenoot en minderjarige biologische kinderen, voormalig amv met subsidiaire bescherming en artikel-8-zaken. Snelle zaken (aanvragen aug–sep 2025) en complexe zaken (juli 2024) zouden in september 2026 starten.</p>'
'<h2 id="process">Procedure</h2><ol><li>Aanvraag <strong>binnen 3 maanden</strong> (vaak met hulp van VluchtelingenWerk).</li><li>Bewijs van gezinsband: huwelijksakte, geboorteakten, foto’s en documenten van vóór je aankomst.</li><li>Zonder documenten: DNA-onderzoek of gehoor.</li><li>Besluit binnen <strong>9 maanden</strong>, verlengbaar.</li><li>Na inwilliging: mvv bij de Nederlandse ambassade, daarna reizen.</li><li>Na aankomst: inschrijven bij de gemeente, <a href="/nl/articles/health-insurance-newcomers.html">zorgverzekering</a> en toeslagen (<a href="/nl/articles/bsn-municipality-registration.html">inschrijven</a>).</li></ol>'
'<h2 id="after3">Termijn gemist?</h2><p>Dan reguliere gezinshereniging (<a href="/nl/articles/family-reunification-mvv-ind.html">gezinshereniging en mvv</a>) met onder meer een inkomenseis, leges en vaak het basisexamen inburgering buitenland. Vraag VluchtelingenWerk om advies.</p>'
'<h2 id="money">Kosten en hulp</h2><ul><li>IND-leges voor gezinshereniging € 85–€ 254; of nareis binnen 3 maanden is vrijgesteld konden we niet bevestigen.</li><li>Reiskosten meestal voor het gezin.</li><li>Gratis hulp: VluchtelingenWerk Nederland (ngo) en Juridisch Loket. Heb je een advocaat nodig, zie dan onze <a href="/nl/articles/legal-aid-lawyer-toevoeging.html">gids over een advocaat met toevoeging</a>.</li></ul>'
'<h2 id="mistakes">Veelgemaakte fouten</h2><ol><li>De 3 maanden laten verlopen in afwachting van documenten.</li><li>Andere gezinsinformatie geven dan in je asielgehoor.</li><li>Vertrouwen op berichten over wetten die zijn verworpen.</li><li>Je vergunning niet op tijd verlengen tijdens het wachten (zie <a href="/nl/articles/eu-permanent-residence-netherlands.html">permanent verblijf</a>).</li></ol>'),
faq=[('Hoeveel tijd heb ik voor nareis?','3 maanden na verlening van je asielvergunning.'),
('Wie mag komen?','Echtgenoot/partner, kinderen onder 18, en ouders en minderjarige broers/zussen van een alleenstaande minderjarige; het gezin moet al vóór aankomst bestaan.'),
('Wat is het verschil tussen vluchteling en subsidiair beschermde?','Sinds 12 juni 2026: subsidiair beschermden wachten 2 jaar en hebben inkomen en huisvesting nodig; vluchtelingen niet.'),
('Waarom beslist de IND niet?','De IND houdt aanvragen van subsidiair beschermden en sommige vluchtelingen aan tot de rechter oordeelt over de terugwerkende kracht.'),
('Hoe lang duurt het?','9 maanden, verlengbaar.'),
('Is de Asielnoodmaatregelenwet aangenomen?','Nee, de Eerste Kamer verwierp die op 21 april 2026.')],
src_note='Gecontroleerd bij IND, Rijksoverheid en Eerste Kamer op 5 oktober 2026. Details over subsidiaire bescherming uit de gepubliceerde juridische analyse (NJB). De situatie verandert snel; check de IND-pagina en vraag VluchtelingenWerk om advies.')
#deepen-2026-12-21 (IND nareis pages re-read 21-12-2026: gezinshereniging-asiel updated 3-12-2026, wachttijden 15-12-2026, nieuwe regels 19-11-2026)
def _rep(d,pairs):
    for a,b in pairs:
        assert d['body'].count(a)==1, a[:60]
        d['body']=d['body'].replace(a,b)
SRC.append(('IND · Leges: kosten van een aanvraag','https://ind.nl/nl/leges-kosten-van-een-aanvraag'))
AR['summary']=('<ol><li><strong>اللاجئ المعترف به (vluchteling):</strong> قدّم خلال <strong>3 أشهر</strong> من قرار منحك إقامة اللجوء.</li>'
'<li><strong>الحماية الثانوية (subsidiair):</strong> منذ 12 يونيو 2026 <strong>انتظار سنتين</strong> من قرار الإقامة حتى قرار IND، و<strong>دخل مستقل ودائم وكافٍ</strong>، و<strong>سكن خاص</strong> بعقد سارٍ 6 أشهر على الأقل. للقاصر غير المصحوب: شرط الانتظار فقط.</li>'
'<li><strong>العائلة:</strong> الزوج بعقد زواج قانوني، والأطفال البيولوجيون أو المتبنَّون تحت 18، ولقاصر غير مصحوب: والداه، وإخوته تحت 18 مع الوالدين فقط. العائلة يجب أن تكون قائمة قبل دخولك هولندا.</li>'
'<li><strong>الطلب مجاني</strong> للزوج والأطفال (أو للوالدين والإخوة إن كنت قاصراً)، و254 يورو لغيرهم.</li>'
'<li><strong>IND لا يبت مؤقتاً</strong> في طلبات قُدمت قبل 12 يونيو 2026 وتؤثر فيها القواعد الجديدة، بانتظار أحكام قضائية. القرار القانوني خلال 9 أشهر قابلة للتمديد.</li></ol>')
NL['summary']=('<ol><li><strong>Vluchteling:</strong> vraag aan binnen <strong>3 maanden</strong> na het besluit over je asielvergunning.</li>'
'<li><strong>Subsidiair beschermde:</strong> sinds 12 juni 2026 <strong>2 jaar wachttijd</strong> (van het asielbesluit tot het nareisbesluit), <strong>zelfstandig, duurzaam en voldoende inkomen</strong> en een <strong>eigen woning</strong> met een contract dat nog minstens 6 maanden geldt. Alleenstaande minderjarige: alleen de wachttijd.</li>'
'<li><strong>Gezin:</strong> wettelijk getrouwde partner, biologische of geadopteerde kinderen onder 18; voor een alleenstaande minderjarige: ouders, en broers/zussen onder 18 alleen samen met de ouder(s). Het gezin bestond al vóór je in Nederland kwam.</li>'
'<li><strong>Gratis</strong> voor partner en kinderen (of ouders en broers/zussen als je minderjarig was); andere gezinsleden € 254.</li>'
'<li><strong>De IND beslist tijdelijk niet</strong> op aanvragen van vóór 12 juni 2026 waarop de nieuwe regels invloed hebben, in afwachting van de rechter. Beslistermijn 9 maanden, verlengbaar.</li></ol>')
_rep(AR,[
('الزوج/الزوجة أو الشريك المسجل','الزوج/الزوجة بعقد زواج قانوني'),('نعم، إن كانت العلاقة قائمة قبل وصولك إلى هولندا','نعم، إن كان الزواج قائماً قبل دخولك هولندا (الشريك غير المتزوج: عبر المادة 8)'),
('والدا القاصر غير المصحوب وإخوته القاصرون','والدا القاصر غير المصحوب، وإخوته تحت 18 مع الوالدين فقط'),('نعم، إن كان مقدم الطلب دون 18 عند طلب اللجوء','نعم، إن كان مقدم الطلب دون 18 وبلا والدين عند طلب اللجوء'),
('و<strong>دخل مستقل بمستوى الحد الأدنى للأجر</strong>، و<strong>سكن مناسب</strong>.','و<strong>دخل مستقل ودائم وكافٍ</strong>، و<strong>سكن خاص</strong> بعقد سارٍ 6 أشهر على الأقل (حسب IND).'),
("<p>لأن IND ينتظر حكماً قضائياً حول قانونية تطبيق الشروط الجديدة بأثر رجعي، وإن لم يتضح الأمر بنهاية 2026 يحدد IND الخطوة التالية.</p><p><strong>ما يستمر طبيعياً:</strong> لاجئ معترف به مع زوج وأطفال قاصرين بيولوجيين، والقاصر غير المصحوب سابقاً بحماية ثانوية، وحالات المادة 8. وذكر IND أن معالجة بعض الحالات السريعة (طلبات أغسطس–سبتمبر 2025) والمعقدة (يوليو 2024) تبدأ في سبتمبر 2026.</p>",
 "<p><strong>تحديث 15 ديسمبر 2026 (IND):</strong> لا يبت IND مؤقتاً في الطلب إذا قُدّم <strong>قبل 12 يونيو 2026</strong> وكانت <strong>القواعد الجديدة تؤثر</strong> في القرار، لأن المحاكم ستحكم إن كانت الشروط الجديدة تنطبق على هذه الطلبات. جدول أوقات الانتظار الحالي في <a href=\"#waiting\">القسم أدناه</a>.</p>"),
("<li>رسوم طلبات لم الشمل لدى IND بين 85 و254 يورو حسب النوع؛ لم نؤكد ما إذا كان طلب nareis خلال الأشهر الثلاثة معفى، فاسأل عند التقديم.</li>","<li>حسب IND: الطلب <strong>مجاني</strong> للزوج والأطفال البيولوجيين أو المتبنَّين (وللوالدين والإخوة إن كنت قاصراً بلا والدين عند طلب اللجوء)، و<strong>254 يورو</strong> لغيرهم من أفراد العائلة.</li>"),
])
_rep(NL,[
('Echtgenoot of geregistreerd partner</td>','Wettelijk getrouwde partner</td>'),('Ja, als de relatie al bestond vóór je aankomst','Ja, als het huwelijk al bestond vóór je in Nederland kwam (ongetrouwde partner: via artikel 8)'),
('Ouders en minderjarige broers/zussen van een alleenstaande minderjarige</td>','Ouders van een alleenstaande minderjarige; broers/zussen onder 18 alleen samen met de ouder(s)</td>'),('Ja, als de referent bij de asielaanvraag jonger dan 18 was','Ja, als de referent bij de asielaanvraag jonger dan 18 en zonder ouders was'),
('<strong>zelfstandig inkomen op minimumloonniveau</strong> en <strong>passende huisvesting</strong>.','<strong>zelfstandig, duurzaam en voldoende inkomen</strong> en een <strong>eigen woning</strong> met een contract dat nog minstens 6 maanden geldt (volgens de IND).'),
("<p>omdat wordt getoetst of de nieuwe voorwaarden met terugwerkende kracht rechtmatig zijn; is er eind 2026 geen duidelijkheid, dan bepaalt de IND het vervolg. <strong>Wel in behandeling:</strong> vluchteling met echtgenoot en minderjarige biologische kinderen, voormalig amv met subsidiaire bescherming en artikel-8-zaken. Snelle zaken (aanvragen aug–sep 2025) en complexe zaken (juli 2024) zouden in september 2026 starten.</p>",
 "<p><strong>Update 15 december 2026 (IND):</strong> de IND beslist tijdelijk niet als je <strong>vóór 12 juni 2026</strong> aanvroeg en de <strong>nieuwe voorwaarden gevolgen</strong> hebben voor de beslissing, omdat de rechter uitspraak doet of de nieuwe voorwaarden ook dan gelden. De actuele wachttijden staan <a href=\"#waiting\">hieronder</a>.</p>"),
("<li>IND-leges voor gezinshereniging € 85–€ 254; of nareis binnen 3 maanden is vrijgesteld konden we niet bevestigen.</li>","<li>Volgens de IND is de aanvraag <strong>gratis</strong> voor je getrouwde partner en biologische of geadopteerde kinderen (en voor ouders en broers/zussen als je als alleenstaande minderjarige asiel aanvroeg); voor andere gezinsleden <strong>€ 254</strong>.</li>"),
])
AR['body']+=('<h2 id="waiting">متى يبدأ IND بطلبك؟ (جدول IND، تحديث 15 ديسمبر 2026)</h2>'
'<p><strong>المجموعة الأسرع:</strong> لاجئ معترف به طلب لزوجته/زوجها بعقد قانوني مع أطفاله البيولوجيين تحت 18 فقط، أو قاصر غير مصحوب طلب لوالديه معاً (مع إخوته تحت 18 أو بدونهم).</p>'
+T([['يوليو – سبتمبر 2026','ديسمبر 2026'],['أكتوبر – نوفمبر 2026','يناير 2027']],['شهر تقديم الطلب','الشهر المتوقع لبدء IND'])
+'<p><strong>باقي الطلبات</strong> (مثلاً: ولد فوق 18، طفل بالتبني أو مكفول، زوج بلا أطفال، شريك غير متزوج مع أطفال، طفل وحده دون الوالد الآخر، أخ أو أخت دون الوالدين، والد واحد فقط):</p>'
+T([['ديسمبر 2024','ديسمبر 2026'],['يناير – فبراير 2025','يناير 2027'],['مارس – مايو 2025','فبراير 2027'],['يونيو – سبتمبر 2025','مارس 2027'],['أكتوبر – ديسمبر 2025','أبريل 2027'],['يناير – مارس 2026','مايو 2027'],['أبريل – يوليو 2026','يونيو 2027'],['أغسطس – سبتمبر 2026','يوليو 2027'],['أكتوبر – نوفمبر 2026','أغسطس 2027']],['شهر تقديم الطلب','الشهر المتوقع لبدء IND'])
+'<p>إن كان شهر طلبك أقدم من الجدول ولم تصلك رسالة، فطلبك على الأرجح من الطلبات التي لا يبت فيها IND مؤقتاً. الطلب الكامل بالوثائق أسرع، والحالات الطبية الخطيرة قد تُعالج استثنائياً بشكل أسرع.</p>'
'<h2 id="documents">الوثائق: ما يطلبه IND</h2><ul>'
'<li>أرسل <strong>نسخاً</strong> مع الطلب. الأصول (عقد الزواج، شهادة الميلاد) ترسلها لاحقاً بالنموذج المرفق مع رسالة تأكيد الاستلام. <strong>لا ترسل</strong> جواز السفر أو الهوية الأصلية.</li>'
'<li>الوثائق الأجنبية تُترجم إلى الهولندية أو الإنجليزية أو الفرنسية أو الألمانية لدى مترجم محلّف أمام محكمة هولندية.</li>'
'<li>نموذج السوابق <strong>7101</strong> لكل فرد من سن 12 فأكثر. للأطفال فوق 15: استبيان رابطة الطفل <strong>7147</strong> وبيان الحالة المدنية <strong>7109</strong>.</li>'
'<li>إن لم يسافر أحد الوالدين مع الطفل: موافقته بالنموذج <strong>7148</strong>، أو النموذج <strong>7149</strong> إن تعذّرت الموافقة.</li>'
'<li>لحامل الحماية الثانوية: وثائق الدخل ووثائق السكن.</li>'
'<li>إن لم تعد لديك وثائق فاشرح السبب في رسالة منفصلة. قد يجري IND فحص DNA أو مقابلة. وبلا سبب وجيه قد يرفض دون فحص إضافي.</li>'
'<li>لدى IND قائمة وثائق لكل بلد من البلدان الستة الأكثر طلباً: سوريا وإريتريا والصومال واليمن وأفغانستان وتركيا.</li></ul>'
'<h2 id="after-yes">بعد الموافقة: من السفارة حتى التسجيل</h2><ol>'
'<li>يستلم فرد العائلة ملصق MVV من السفارة <strong>خلال 3 أشهر</strong> من القرار (يمكن تمديدها إلى 6)، مع البصمات وصورة جديدة. الجواز يجب أن يكون سارياً <strong>6 أشهر</strong> على الأقل؛ وبلا جواز قد تُعطى وثيقة سفر مؤقتة (laissez passer).</li>'
'<li>السفر إلى هولندا <strong>خلال 90 يوماً</strong>.</li>'
'<li>التسجيل لدى IND <strong>خلال 3 أيام</strong> من الوصول، بموعد فقط، وكل أفراد العائلة معاً.</li>'
'<li>إن لم يكن لديك سكن مناسب، راسل COA بالبريد الإلكتروني <strong>بعد حجز التذاكر وقبل السفر بأكثر من أسبوعين</strong>؛ الاستقبال مجاني وCOA يحجز موعد IND.</li>'
'<li>قد يحتاج فرد العائلة فحص سل (tbc) حسب جنسيته.</li>'
'<li>يحصل على إقامة لجوء <strong>تابعة</strong> لإقامتك، ويمكنه العمل دون تصريح عمل (TWV)، ويمكنه أيضاً طلب لجوء مستقل.</li></ol>'
'<h2 id="examples">أمثلة توضيحية</h2><p><strong>أمثلة توضيحية وليست حالات أشخاص حقيقيين.</strong></p>'
+T([['لاجئ معترف به حصل على الإقامة في 1 سبتمبر 2026، متزوج وله طفلان 5 و9 سنوات في الخارج','يقدّم قبل 1 ديسمبر 2026 (3 أشهر). الطلب مجاني. من المجموعة الأسرع.'],
['حامل حماية ثانوية حصل على الإقامة في يوليو 2026، يعمل ويسكن في غرفة مشتركة','يجب أن يمر عامان من قرار الإقامة حتى قرار IND، ودخل مستقل ودائم وكافٍ، وسكن خاص بعقد سارٍ 6 أشهر على الأقل. التقديم الآن قد ينتهي بالرفض لأن السنتين لم تمرّا.'],
['قاصر غير مصحوب بحماية ثانوية يريد والديه وأخته (12 سنة)','لا شرط دخل أو سكن، يبقى شرط انتظار السنتين فقط. الأخت تأتي مع الوالدين فقط.'],
['لاجئ يريد زوجته غير المتزوج بها قانونياً','ليست ضمن nareis؛ الطلب عبر المادة 8 EVRM بنموذج آخر، وبرسوم 254 يورو.'],
['لاجئ قدّم في مايو 2026 لابنه البالغ 20 سنة','من «باقي الطلبات». وإن أثرت فيه القواعد الجديدة فقد يكون من الطلبات المجمّدة مؤقتاً.'],
['الموافقة صدرت في 10 يناير 2027','استلام MVV من السفارة حتى نحو 10 أبريل 2027 (قابل للتمديد إلى 6 أشهر)، ثم السفر خلال 90 يوماً، والتسجيل لدى IND خلال 3 أيام من الوصول.']],['الحالة','ماذا يعني ذلك'])
+'<h2 id="asylum-permit">تغييرات في إقامة اللجوء نفسها منذ 12 يونيو 2026</h2><ul><li>لا يمكن طلب إقامة لجوء دائمة بعد الآن؛ من كانت لديه في 12 يونيو يحتفظ بها.</li><li>بطاقة الإقامة الجديدة صالحة 3 سنوات، ويُكتب عليها تاريخ 12 يونيو 2026 عند التجديد، بنفس الحقوق.</li><li>بعد 5 سنوات بإقامة لجوء قد تستحق الإقامة الأوروبية (EU-langdurig ingezetene).</li><li>بعد 12 يونيو يُكتب نوع الحماية على ظهر البطاقة: «vluchteling» أو «subsidiair beschermde».</li></ul>')
AR['faq']+=[('هل مهلة الأشهر الثلاثة تنطبق على الحماية الثانوية؟','IND يذكر مهلة 3 أشهر لمن لديه صفة اللاجئ. لحامل الحماية الثانوية تنطبق شروط أخرى: انتظار سنتين ودخل وسكن خاص.'),
('كيف أعرف إن كنت لاجئاً أو بحماية ثانوية؟','إن صدر القرار قبل 12 يونيو 2026: المادة 29 الفقرة 1 بند a تعني لاجئ، وبند b تعني حماية ثانوية. بعد 12 يونيو يُكتب ذلك على ظهر البطاقة.'),
('هل يمكن جلب شريكتي غير المتزوج بها قانونياً؟','ليس عبر nareis، لأنه للزوج بعقد قانوني. يمكن التقديم عبر المادة 8 EVRM بنموذج آخر وبرسوم 254 يورو.'),
('كم يكلف الطلب؟','مجاني للزوج والأطفال البيولوجيين أو المتبنَّين تحت 18، وللوالدين والإخوة إن كنت قاصراً غير مصحوب. 254 يورو لغيرهم.'),
('هل يمكن جلب أخي القاصر دون والديّ؟','حسب IND: الإخوة تحت 18 يُطلبون مع الوالدين فقط. وطلب الإخوة دون الوالدين يقع في «باقي الطلبات».'),
('متى يبدأ IND بطلبي؟','حسب جدول IND لشهر ديسمبر 2026: للمجموعة الأسرع، طلبات يوليو–سبتمبر 2026 تبدأ في ديسمبر 2026؛ ولباقي الطلبات حسب الجدول في الصفحة.'),
('ماذا أرسل إن ضاعت الوثائق؟','أرسل كل ما لديك من وثائق، واشرح في رسالة منفصلة لماذا لا توجد وثائق. قد يجري IND فحص DNA أو مقابلة.'),
('كم من الوقت لاستلام MVV والسفر؟','الاستلام خلال 3 أشهر من القرار (قابلة للتمديد إلى 6)، ثم السفر خلال 90 يوماً، والتسجيل لدى IND خلال 3 أيام من الوصول.'),
('هل يستطيع فرد العائلة العمل؟','نعم، بالإقامة التابعة يعمل دون تصريح عمل (TWV).'),
('رُفض الطلب، ماذا أفعل؟','يمكنك تقديم اعتراض (bezwaar). استشر VluchtelingenWerk أو محامياً بدعم قانوني.')]
AR['src_note']='راجعنا صفحات IND عن لم شمل اللاجئين (تحديث 3 ديسمبر 2026)، وأوقات الانتظار (15 ديسمبر 2026)، والقواعد الجديدة (19 نوفمبر 2026)، وصفحة Rijksoverheid، في 21 ديسمبر 2026. الوضع يتغير بسرعة؛ راجع صفحة IND قبل أي خطوة واستشر VluchtelingenWerk.'
NL['body']+=('<h2 id="waiting">Wanneer begint de IND? (IND-tabel, update 15 december 2026)</h2>'
'<p><strong>Snellere groep:</strong> vluchteling die alleen aanvroeg voor de getrouwde partner samen met biologische kinderen onder 18, of alleenstaande minderjarige die aanvroeg voor beide ouders (met of zonder broers/zussen onder 18).</p>'
+T([['Juli – september 2026','December 2026'],['Oktober – november 2026','Januari 2027']],['Maand van aanvraag','Verwachte start IND'])
+'<p><strong>Andere aanvragen</strong> (bijvoorbeeld: kind ouder dan 18, pleeg- of adoptiekind, partner zonder kinderen, ongetrouwde partner met kinderen, kind zonder de andere ouder, broer/zus zonder ouders, één ouder alleen):</p>'
+T([['December 2024','December 2026'],['Januari – februari 2025','Januari 2027'],['Maart – mei 2025','Februari 2027'],['Juni – september 2025','Maart 2027'],['Oktober – december 2025','April 2027'],['Januari – maart 2026','Mei 2027'],['April – juli 2026','Juni 2027'],['Augustus – september 2026','Juli 2027'],['Oktober – november 2026','Augustus 2027']],['Maand van aanvraag','Verwachte start IND'])
+'<p>Staat je maand niet meer in de tabel en kreeg je nog geen brief, dan valt je aanvraag waarschijnlijk onder de groep waarop de IND tijdelijk niet beslist. Complete aanvragen gaan sneller; bij ernstige medische problemen kan de IND bij hoge uitzondering eerder beslissen.</p>'
'<h2 id="documents">Documenten: wat de IND vraagt</h2><ul>'
'<li>Stuur <strong>kopieën</strong> mee. Originelen (huwelijksakte, geboorteakte) stuur je later met het formulier bij de ontvangstbevestiging. Stuur <strong>geen</strong> origineel paspoort of identiteitskaart.</li>'
'<li>Buitenlandse documenten laten vertalen naar Nederlands, Engels, Frans of Duits door een bij een Nederlandse rechtbank beëdigde vertaler.</li>'
'<li>Antecedentenverklaring <strong>7101</strong> voor iedereen vanaf 12 jaar. Kinderen ouder dan 15: vragenlijst gezinsband kind <strong>7147</strong> en verklaring burgerlijke staat <strong>7109</strong>.</li>'
'<li>Reist een ouder niet mee met het kind: toestemming met <strong>7148</strong>, of <strong>7149</strong> als toestemming niet kan.</li>'
'<li>Subsidiair beschermde: bewijs van inkomen en van een eigen woning.</li>'
'<li>Geen documenten meer? Leg in een aparte brief uit waarom. De IND kan DNA-onderzoek of een interview doen; zonder goede reden kan de IND afwijzen zonder extra onderzoek.</li>'
'<li>De IND heeft per land een documentenlijst voor de 6 meest voorkomende landen: Syrië, Eritrea, Somalië, Jemen, Afghanistan en Turkije.</li></ul>'
'<h2 id="after-yes">Na inwilliging: van ambassade tot inschrijving</h2><ol>'
'<li>Je gezinslid haalt de mvv op bij de ambassade <strong>binnen 3 maanden</strong> na het besluit (verlengbaar tot 6), met biometrie en een nieuwe pasfoto. Het paspoort moet nog <strong>6 maanden</strong> geldig zijn; zonder paspoort soms een laissez passer.</li>'
'<li>Reizen naar Nederland <strong>binnen 90 dagen</strong>.</li>'
'<li>Melden bij de IND <strong>binnen 3 dagen</strong> na aankomst, alleen op afspraak en met alle gezinsleden samen.</li>'
'<li>Geen geschikte woning? Mail het COA <strong>na het boeken van de reis en meer dan 2 weken vóór vertrek</strong>; de opvang is gratis en het COA maakt de IND-afspraak.</li>'
'<li>Afhankelijk van de nationaliteit volgt een tbc-onderzoek.</li>'
'<li>Je gezinslid krijgt een <strong>afgeleide</strong> asielvergunning, mag werken zonder TWV en kan ook zelf asiel aanvragen.</li></ol>'
'<h2 id="examples">Voorbeelden</h2><p><strong>Illustratief, geen echte personen.</strong></p>'
+T([['Vluchteling, vergunning op 1 september 2026, getrouwd, kinderen van 5 en 9 in het buitenland','Aanvragen vóór 1 december 2026 (3 maanden). Gratis. Snellere groep.'],
['Subsidiair beschermde, vergunning in juli 2026, werkt en woont in een gedeelde kamer','2 jaar moet verstreken zijn tussen het asielbesluit en het nareisbesluit, plus zelfstandig, duurzaam en voldoende inkomen en een eigen woning met een contract van nog minstens 6 maanden. Nu aanvragen kan tot afwijzing leiden omdat de 2 jaar niet voorbij zijn.'],
['Alleenstaande minderjarige met subsidiaire bescherming wil ouders en zus (12)','Geen inkomens- of woningeis, alleen de 2 jaar wachttijd. De zus komt alleen samen met de ouders.'],
['Vluchteling wil ongetrouwde partner laten komen','Niet via nareis; aanvraag via artikel 8 EVRM met een ander formulier, leges € 254.'],
['Vluchteling vroeg in mei 2026 aan voor zoon van 20','Valt onder “andere aanvragen”. Hebben de nieuwe regels invloed, dan kan de aanvraag onder de tijdelijk aangehouden groep vallen.'],
['Besluit op 10 januari 2027','Mvv ophalen tot ongeveer 10 april 2027 (verlengbaar tot 6 maanden), daarna binnen 90 dagen reizen en binnen 3 dagen na aankomst melden bij de IND.']],['Situatie','Wat betekent dat'])
+'<h2 id="asylum-permit">Veranderingen in de asielvergunning sinds 12 juni 2026</h2><ul><li>Asiel voor onbepaalde tijd aanvragen kan niet meer; wie die op 12 juni al had, houdt hem.</li><li>Een nieuw verblijfsdocument asiel is 3 jaar geldig; bij vernieuwing staat 12 juni 2026 als ingangsdatum, met dezelfde rechten.</li><li>Na 5 jaar met een asielvergunning kun je mogelijk EU-langdurig ingezetene aanvragen.</li><li>Na 12 juni staat de status op de achterkant van je pas: ‘vluchteling’ of ‘subsidiair beschermde’.</li></ul>')
NL['faq']+=[('Geldt de termijn van 3 maanden ook voor subsidiair beschermden?','De IND noemt de nareistermijn van 3 maanden voor wie de status vluchteling heeft. Voor subsidiair beschermden gelden andere voorwaarden: 2 jaar wachttijd, inkomen en een eigen woning.'),
('Hoe weet ik of ik vluchteling of subsidiair beschermde ben?','Besluit vóór 12 juni 2026: artikel 29, eerste lid, onder a Vw betekent vluchteling, onder b subsidiaire bescherming. Na 12 juni staat het op de achterkant van je pas.'),
('Kan mijn ongetrouwde partner komen?','Niet via nareis, dat is voor de wettelijk getrouwde partner. Wel een aanvraag via artikel 8 EVRM met een ander formulier en € 254 leges.'),
('Wat kost de aanvraag?','Gratis voor je getrouwde partner en biologische of geadopteerde kinderen onder 18, en voor ouders en broers/zussen als je als alleenstaande minderjarige asiel aanvroeg. € 254 voor andere gezinsleden.'),
('Kan mijn minderjarige broer komen zonder mijn ouders?','Volgens de IND vraag je broers/zussen onder 18 alleen samen met je ouder(s) aan. Broer/zus zonder ouders valt onder “andere aanvragen”.'),
('Wanneer begint de IND met mijn aanvraag?','Volgens de IND-tabel van december 2026: snellere groep, aanvragen juli–september 2026 starten in december 2026; andere aanvragen volgens de tabel op deze pagina.'),
('Wat als ik geen documenten meer heb?','Stuur alles wat je hebt en leg in een aparte brief uit waarom documenten ontbreken. De IND kan DNA-onderzoek of een interview doen.'),
('Hoeveel tijd voor de mvv en de reis?','Mvv ophalen binnen 3 maanden na het besluit (verlengbaar tot 6), binnen 90 dagen reizen en binnen 3 dagen na aankomst melden bij de IND.'),
('Mag mijn gezinslid werken?','Ja, met de afgeleide asielvergunning zonder tewerkstellingsvergunning (TWV).'),
('Aanvraag afgewezen. Wat nu?','Je kunt bezwaar maken. Vraag VluchtelingenWerk of een advocaat met toevoeging om hulp.')]
NL['src_note']='IND-pagina’s over gezinshereniging asiel (update 3 december 2026), wachttijden (15 december 2026) en nieuwe regels (19 november 2026) en de Rijksoverheid-pagina opnieuw gecontroleerd op 21 december 2026. De situatie verandert snel; check de IND-pagina en vraag VluchtelingenWerk om advies.'
_fq={'من يمكنه المجيء؟':'الزوج بعقد زواج قانوني، والأطفال البيولوجيون أو المتبنَّون تحت 18. وللقاصر غير المصحوب: والداه، وإخوته تحت 18 مع الوالدين فقط. يجب أن تكون العائلة قائمة قبل دخولك هولندا.',
'ما الفرق بين اللاجئ والحماية الثانوية في لم الشمل؟':'منذ 12 يونيو 2026: الحماية الثانوية تنتظر سنتين وتحتاج دخلاً مستقلاً ودائماً وكافياً وسكناً خاصاً؛ اللاجئ المعترف به يقدّم خلال 3 أشهر بلا هذه الشروط.',
'لماذا لم يبت IND في طلبي؟':'إن قدّمت قبل 12 يونيو 2026 وكانت القواعد الجديدة تؤثر في قرارك، فإن IND ينتظر أحكام المحاكم ولا يبت مؤقتاً.',
'Wie mag komen?':'Wettelijk getrouwde partner en biologische of geadopteerde kinderen onder 18; voor een alleenstaande minderjarige: ouders, en broers/zussen onder 18 alleen samen met de ouders. Het gezin bestond al vóór je in Nederland kwam.',
'Wat is het verschil tussen vluchteling en subsidiair beschermde?':'Sinds 12 juni 2026: subsidiair beschermden wachten 2 jaar en hebben zelfstandig, duurzaam en voldoende inkomen en een eigen woning nodig; vluchtelingen vragen binnen 3 maanden aan zonder die eisen.',
'Waarom beslist de IND niet?':'Vroeg je vóór 12 juni 2026 aan en hebben de nieuwe regels invloed op je beslissing, dan wacht de IND op uitspraken van de rechter.'}
for _d in (AR,NL):
    _d['faq']=[(q,_fq.get(q,a)) for q,a in _d['faq']]
