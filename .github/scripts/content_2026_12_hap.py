"""Guide: Huisartsenpost (HAP) — out-of-hours GP care, when to call, cost, 112 (AR + NL).
Facts come only from the official pages listed in SOURCES (checked 2026-12-21)."""
SLUG = "huisartsenpost-hap-out-of-hours-care"
CATEGORY = {"ar": ("/categories/housing.html", "السكن والحياة اليومية"), "nl": ("/nl/categories/housing.html", "Wonen en dagelijks leven")}
VIDEOS = []
VIDEO_DATES = {}
SOURCES = [
    ("thuisarts", "Thuisarts — Spoed: wie moet je bellen?", "https://www.thuisarts.nl/spoed-wie-bel-je"),
    ("rijks-hap", "Rijksoverheid — Wanneer moet ik naar de huisartsenpost of de spoedeisende hulppost?", "https://www.rijksoverheid.nl/documenten/vraag-en-antwoord/eerstelijnszorg/huisartsenpost-spoedeisende-hulp"),
    ("rijks-112", "Rijksoverheid — Wanneer kan ik alarmnummer 112 bellen?", "https://www.rijksoverheid.nl/documenten/vraag-en-antwoord/alarmnummer-112/wanneer-112-bellen"),
    ("rijks-kosten", "Rijksoverheid — Moet ik de huisartskosten zelf betalen?", "https://www.rijksoverheid.nl/documenten/vraag-en-antwoord/eerstelijnszorg/huisartskosten-op-zorgnota"),
    ("rijks-eigenrisico", "Rijksoverheid — Wanneer betaal ik een eigen risico voor mijn zorg?", "https://www.rijksoverheid.nl/documenten/vraag-en-antwoord/zorgverzekering/eigen-risico-zorgverzekering"),
    ("zin-huisarts", "Zorginstituut Nederland — Huisarts (Zvw)", "https://www.zorginstituutnederland.nl/verzekerde-zorg/h/huisarts-zvw"),
]

AR = dict(
    seo_title="HAP في هولندا: طبيب الليل والعطلة، متى تتصل وكم تدفع؟",
    title="Huisartsenpost (HAP): كيف تحصل على طبيب ليلاً وفي العطلة في هولندا، ومتى تتصل بـ112",
    desc="مرضت ليلاً أو في العطلة في هولندا؟ اتصل بـ Huisartsenpost قبل المستشفى: متى تتصل، ماذا يحدث، هل تدفع، ومتى تطلب 112، مع جمل هولندية جاهزة.",
    summary="إذا لم يكن الخطر على الحياة وكنت تحتاج طبيباً بسرعة مساءً أو ليلاً أو في عطلة نهاية الأسبوع أو العطلة الرسمية، فاتصل بـ <strong>Huisartsenpost (HAP)</strong> قبل أن تذهب إلى المستشفى. أما إذا كانت الحياة في خطر فاتصل بـ <strong>112</strong> فوراً، ليلاً أو نهاراً. زيارة HAP مغطاة بالكامل ولا تُحسب من الـ eigen risico، بينما قسم الطوارئ في المستشفى (SEH) يدخل ضمن الـ eigen risico.",
    sections=[
        ("answer", "الجواب أولاً: من تتصل به الآن؟", '''<p>اختر وضعك، ثم اقرأ بقية الصفحة عند الحاجة. هذا الترتيب هو ما تقوله <a href="#source-thuisarts">Thuisarts</a> و<a href="#source-rijks-hap">Rijksoverheid</a>:</p>
<ol>
<li><strong>حياتك أو حياة شخص آخر في خطر، أو تظن ذلك؟</strong> اتصل بـ <strong>112</strong> فوراً. الخدمة تعمل ليلاً ونهاراً، والموظف يخبرك ماذا تفعل حتى تصل سيارة الإسعاف.</li>
<li><strong>لا خطر على الحياة، لكنك تحتاج طبيباً بسرعة، ونحن في يوم عمل من الثامنة صباحاً إلى الخامسة مساءً؟</strong> اتصل بعيادة طبيب الأسرة (huisarts) الخاصة بك.</li>
<li><strong>لا خطر على الحياة، ونحن في المساء أو الليل أو عطلة نهاية الأسبوع أو عطلة رسمية؟</strong> اتصل بـ <strong>Huisartsenpost</strong> الخاصة بمنطقتك.</li>
<li><strong>لست متأكداً هل الأمر يستدعي طبيباً سريعاً؟</strong> ابحث عن العَرَض في موقع <a href="https://www.thuisarts.nl/">Thuisarts</a> لتقرأ متى يجب الاتصال بالطبيب.</li>
</ol>
<p><strong>القاعدة الذهبية:</strong> لا تذهب إلى قسم الطوارئ في المستشفى قبل أن تتصل بـ HAP، إلا في حالة تهدد الحياة، فتتصل بـ112 مباشرة. المصدر: <a href="#source-rijks-hap">Rijksoverheid</a>.</p>
<p class="muted">هذه الصفحة معلومات إجرائية عامة وليست نصيحة طبية ولا تشخيصاً. القرار في حالتك يتخذه الموظف المدرَّب على الهاتف والطبيب.</p>'''),
        ("what", "ما هي Huisartsenpost (HAP)؟", '''<p>HAP، أو بالهولندية الكاملة <bdi lang="nl" dir="ltr">huisartsenpost</bdi> وتسمّى أيضاً <bdi lang="nl" dir="ltr">huisartsen-spoedpost</bdi>، هي خدمة طبيب الأسرة للحالات المستعجلة عندما تكون عيادة طبيبك مغلقة. وبحسب <a href="#source-thuisarts">Thuisarts</a> تكون عيادة طبيب الأسرة مفتوحة في أيام العمل من الثامنة صباحاً إلى الخامسة مساءً، وخارج هذه الساعات تأتي HAP.</p>
<p>الفكرة أن HAP <strong>ليست مستشفى ولا بديلاً عن الطوارئ</strong>. هي الحلقة الأولى: تقيّم حالتك، وقد تحلّها بنصيحة أو دواء، وقد تحوّلك إلى المستشفى أو ترسل لك سيارة إسعاف إذا لزم. كما تقول <a href="#source-rijks-hap">Rijksoverheid</a>: HAP تحدد هل تأتي إليها، أم الأفضل أن تحجز موعداً عند طبيبك في ساعات عمله، وقد تحوّلك إلى قسم الطوارئ.</p>
<p>الخلاصة: HAP هي «طبيب الأسرة بعد ساعات الدوام». لذلك من المهم أن تكون مسجّلاً أصلاً عند طبيب أسرة، وإلا فلن تعرف أي HAP تتبع لها. انظر <a href="/articles/huisarts-registration.html">دليل التسجيل عند طبيب الأسرة</a>.</p>'''),
        ("when", "متى تتصل بـ HAP؟", '''<p>تتصل بـ HAP عندما تتوفر ثلاثة شروط معاً:</p>
<ul>
<li><strong>تحتاج طبيباً بسرعة:</strong> الحالة لا تحتمل الانتظار إلى أن تفتح عيادة طبيبك.</li>
<li><strong>لا يوجد خطر على الحياة:</strong> وإلا فالرقم هو 112.</li>
<li><strong>عيادتك مغلقة:</strong> مساءً أو ليلاً أو في عطلة نهاية الأسبوع أو عطلة رسمية.</li>
</ul>
<p>إن كانت الحالة يمكن أن تنتظر إلى الصباح، فقد يطلب منك موظف HAP أن تحجز موعداً عند طبيبك. هذا ليس رفضاً، بل جزء من الفرز. وإن كنت متردداً، فالاتصال أفضل من الانتظار والتخمين: الموظف مدرَّب على تحديد درجة الاستعجال، كما تذكر <a href="#source-thuisarts">Thuisarts</a>.</p>
<p>وللتمييز بين الاستعجال والعادي لا تعتمد على هذه الصفحة. ابحث عن العَرَض في <a href="https://www.thuisarts.nl/">Thuisarts</a>، فهو الموقع الحكومي-الطبي الذي يوضح متى يجب الاتصال بالطبيب.</p>'''),
        ("find", "كيف تجد HAP الخاصة بك؟", '''<p>لكل منطقة HAP خاصة بها، ولا يوجد رقم واحد يصلح للجميع. تقترح <a href="#source-thuisarts">Thuisarts</a> هذه الطرق:</p>
<ol>
<li>افتح موقع <strong>طبيب أسرتك</strong>؛ غالباً مكتوب فيه اسم HAP التابعة لك ورقمها.</li>
<li>اكتب في محرك البحث: <bdi lang="nl" dir="ltr">huisartsen-spoedpost + اسم مدينتك</bdi>.</li>
<li>استمع إلى <strong>التسجيل الصوتي</strong> عندما تتصل برقم طبيبك: غالباً يذكر رقم HAP.</li>
</ol>
<p>وبحسب نفس الصفحة يمكن غالباً التواصل عبر الهاتف، وأحياناً عبر البريد الإلكتروني أو الدردشة، وقد يُطلب منك أولاً ملء استبيان قصير ثم تتكلم مع المساعد إذا لزم.</p>
<p><strong>افعلها الآن وليس وقت الحاجة:</strong> ابحث عن HAP الخاصة بك واحفظ الرقم في هاتفك باسم «HAP». في الليل وأنت قلق لن يكون لديك وقت للبحث. ولم نضع هنا رقماً محدداً لأن الرقم يختلف بحسب المنطقة، ولا نريد أن نعطيك رقماً قد لا يخص منطقتك.</p>'''),
        ("call", "ماذا يحدث عندما تتصل؟", '''<p>تتكلم أولاً مع مساعد متخصص يسمى <bdi lang="nl" dir="ltr">triagist</bdi>، مدرَّب إضافياً على الحالات المستعجلة. يستمع إلى شكواك ويسأل أسئلة، ثم تتفقان على ما يلزم. وفقاً لـ <a href="#source-thuisarts">Thuisarts</a> تكون النتيجة واحدة من هذه:</p>
<ul>
<li>نصيحة تعطيك ما تفعله بنفسك.</li>
<li>أن تأخذ دواء من الصيدلية.</li>
<li>أن يتصل بك طبيب من HAP.</li>
<li>موعد لتأتي إلى HAP.</li>
<li>أن يأتي طبيب إلى بيتك.</li>
<li>أن يطلب المساعد سيارة إسعاف.</li>
<li>أن تأتي إليك الرعاية المنزلية (thuiszorg).</li>
<li>أن تتصل بك خدمة الأزمات النفسية (crisisdienst GGZ) أو تعطيك موعداً أو تأتي إليك.</li>
</ul>
<p>هذه الخطوات تفسّر لماذا لا يجوز أن «تذهب مباشرة»: الفرز هو الذي يوفّر لك المكان المناسب بأسرع وقت، وليس عقبة.</p>
<h3>الأسئلة التي ستسمعها</h3>
<p>تقول Thuisarts إن المساعد يستمع إلى شكواك ويسأل أسئلة. هذه ثلاثة أسئلة نموذجية من صياغتنا، وليست نصاً رسمياً؛ جهّز جوابها مسبقاً:</p>
<ul>
<li><bdi lang="nl" dir="ltr">Wat zijn uw klachten?</bdi> ما الأعراض؟</li>
<li><bdi lang="nl" dir="ltr">Sinds wanneer heeft u deze klachten?</bdi> منذ متى؟</li>
<li><bdi lang="nl" dir="ltr">Hoe ernstig is het?</bdi> ما شدّتها؟</li>
</ul>'''),
        ("phrases", "جمل هولندية جاهزة للمكالمة", '''<p>اللغة هي أكبر عقبة عند القادمين الجدد وقت الأزمة. اقرأ هذه الجمل أو ألصقها في ملاحظات هاتفك. هي ترجمتنا لعبارات بسيطة، وليست نصاً رسمياً.</p>
<table>
<thead><tr><th>بالعربية</th><th>بالهولندية</th></tr></thead>
<tbody>
<tr><td>أريد التكلم مع الطبيب بخصوص حالة مستعجلة</td><td><bdi lang="nl" dir="ltr">Ik bel voor een spoedgeval.</bdi></td></tr>
<tr><td>اسمي … وتاريخ ميلادي …</td><td><bdi lang="nl" dir="ltr">Mijn naam is … en mijn geboortedatum is …</bdi></td></tr>
<tr><td>طبيب أسرتي هو …</td><td><bdi lang="nl" dir="ltr">Mijn huisarts is …</bdi></td></tr>
<tr><td>عندي ألم / حرارة / قيء منذ …</td><td><bdi lang="nl" dir="ltr">Ik heb pijn / koorts / moeten overgeven sinds …</bdi></td></tr>
<tr><td>ابني / ابنتي عمره …</td><td><bdi lang="nl" dir="ltr">Mijn zoon / dochter is … jaar oud.</bdi></td></tr>
<tr><td>هل يمكنك التكلم ببطء من فضلك؟</td><td><bdi lang="nl" dir="ltr">Kunt u langzamer praten, alstublieft?</bdi></td></tr>
<tr><td>هل يمكنك التكرار؟</td><td><bdi lang="nl" dir="ltr">Kunt u dat herhalen?</bdi></td></tr>
<tr><td>لا أتكلم الهولندية جيداً</td><td><bdi lang="nl" dir="ltr">Ik spreek niet goed Nederlands.</bdi></td></tr>
</tbody>
</table>
<p><strong>ماذا تجهّز قبل الاتصال؟</strong> نصيحة عملية من الناشر لا من مصدر رسمي: اكتب الأعراض ووقت بدايتها، والأدوية التي تأخذها، واسم طبيب أسرتك، واجعل هاتفك قريباً. إن كنت لا تتكلم الهولندية فاطلب من قريب أو جار يتكلمها أن يتصل معك. لم نجد في المصادر الرسمية التي راجعناها وعداً بخدمة ترجمة عربية على الهاتف، لذلك لا نعدك بها.</p>'''),
        ("cost", "التكلفة والتأمين: هل تدفع؟", '''<p>الجواب الرسمي مفيد جداً هنا:</p>
<ul>
<li><strong>HAP:</strong> تقول <a href="#source-rijks-kosten">Rijksoverheid</a> إن الرعاية في HAP «تُغطّى بالكامل» ولا تُحسب من الـ <bdi lang="nl" dir="ltr">eigen risico</bdi> الإلزامي. وتؤكد <a href="#source-rijks-eigenrisico">صفحة eigen risico</a> أن رعاية طبيب الأسرة، ومنها HAP، معفاة.</li>
<li><strong>قسم الطوارئ في المستشفى (SEH):</strong> يدخل ضمن الـ eigen risico. وبحسب <a href="#source-rijks-eigenrisico">Rijksoverheid</a> مبلغه لعام 2026 هو 385 يورو، وتدفع جزءاً من الفاتورة إن لم تكن استهلكته. القاصرون دون 18 لا يدفعون eigen risico.</li>
<li><strong>الأدوية والفحوص والتحويل:</strong> تنبّه <a href="#source-zin-huisarts">Zorginstituut Nederland</a> إلى أن الـ eigen risico يسري على الأدوية التي يصفها الطبيب، وعلى الفحوص التي يجريها خارج العيادة مثل تحليل الدم، وعلى الرعاية التي يحوّلك إليها مثل المستشفى.</li>
</ul>
<p>أي أن الاتصال بـ HAP وزيارتها لا يستهلكان eigen risico، لكن الدواء المصروف لك قد يستهلكه. ولمعرفة ما تغطيه وثيقتك بالضبط، اسأل شركة التأمين، فالتغطية تختلف باختلاف الوثيقة. للتفاصيل انظر <a href="/articles/health-insurance-newcomers.html">دليل التأمين الصحي للقادمين الجدد</a>.</p>
<p><strong>تغيير في 1 يناير 2027:</strong> تذكر <a href="#source-rijks-hap">Rijksoverheid</a> أن طريقة ظهور زيارة قسم الطوارئ في فاتورة شركة التأمين ستتغير، فتصير الفاتورة من جزأين: مبلغ الزيارة، ثم تكلفة الرعاية التي تلقيتها. وقد يكون المجموع أعلى أو أقل مما في 2026، لكنك لا تدفع أبداً أكثر من eigen risico المتبقي لك. هذا يخص قسم الطوارئ لا HAP.</p>'''),
        ("er", "متى تتصل بـ112 بدل HAP؟", '''<p>بحسب <a href="#source-rijks-112">Rijksoverheid</a> تتصل بـ112 في الحالات المهددة للحياة، وكذلك للحريق أو الجريمة. وبحسب <a href="#source-thuisarts">Thuisarts</a> اتصل فوراً إذا كان أنت أو شخص آخر في خطر على حياته، <strong>أو إذا ظننت ذلك</strong>. لا تتردد لأن «لعله ليس خطيراً».</p>
<p>عند الاتصال بـ112 قل:</p>
<ul>
<li><strong>ماذا حدث:</strong> <bdi lang="nl" dir="ltr">Ik heb een ambulance nodig.</bdi> أحتاج سيارة إسعاف.</li>
<li><strong>أين:</strong> <bdi lang="nl" dir="ltr">Het adres is …</bdi> العنوان هو …</li>
<li><strong>أي خدمة تحتاج:</strong> إسعاف أو شرطة أو إطفاء، ثم يوصلك الموظف بالجهة المناسبة في منطقتك.</li>
</ul>
<p>وتقول Thuisarts إن الموظف سيخبرك بما تفعله إلى حين وصول الإسعاف. أما الأمور التي لا تهدد الحياة فلا تُحلّ بـ112؛ اتصل بـ HAP أو بطبيبك. وللتفاصيل عن ما يحدث عند الاتصال بـ112 راجع <a href="#source-rijks-112">صفحة Rijksoverheid</a>.</p>'''),
        ("after", "بعد المكالمة: ماذا تفعل؟", '''<ul>
<li><strong>اتبع ما اتفقتم عليه:</strong> إن حدّدوا موعداً فاذهب في الوقت، وإن طلبوا أن ينتظر الطبيب اتصالك فاترك الخط مفتوحاً.</li>
<li><strong>الدواء:</strong> قد تأخذه من الصيدلية، وقد يدخل في الـ eigen risico كما سبق.</li>
<li><strong>إن كان الأمر يحتمل الانتظار:</strong> احجز موعداً مع طبيب أسرتك في ساعات عمله، كما تقترح Rijksoverheid.</li>
<li><strong>إن ساءت حالتك قبل الموعد:</strong> اتصل بـ HAP مرة أخرى، أو بـ112 إن صارت الحياة في خطر.</li>
</ul>'''),
        ("mistakes", "أخطاء شائعة يقع فيها القادمون الجدد", '''<ul>
<li><strong>الذهاب إلى المستشفى مباشرة:</strong> تقول Rijksoverheid أن تتصل أولاً بـ HAP، إلا في الخطر على الحياة. وفي المستشفى قد تدفع من eigen risico.</li>
<li><strong>الاتصال بـ112 لأمر غير مهدد للحياة:</strong> هذا الرقم للحياة المهددة والحوادث والجرائم والحرائق.</li>
<li><strong>عدم التسجيل عند طبيب أسرة:</strong> تقول Thuisarts إن اسم HAP غالباً مكتوب في موقع طبيبك. بلا طبيب أسرة لا تعرف أين تبدأ. سجّل الآن.</li>
<li><strong>عدم معرفة رقم HAP:</strong> احفظه قبل أن تحتاجه.</li>
<li><strong>الانتظار بدافع الحرج من الهولندية:</strong> قل الجمل البسيطة أعلاه، أو اطلب من قريب أن يتصل معك. الأهم أن تتصل.</li>
</ul>'''),
        ("checklist", "قائمة التحضير: 5 خطوات تنجزها هذا الأسبوع", '''<ol>
<li>تأكد أنك <strong>مسجّل عند طبيب أسرة</strong> قريب من سكنك: <a href="/articles/huisarts-registration.html">دليل التسجيل</a>.</li>
<li>تأكد أن <strong>تأمينك الصحي</strong> ساري: <a href="/articles/health-insurance-newcomers.html">التأمين الصحي للقادمين الجدد</a>.</li>
<li>ابحث عن <strong>HAP الخاصة بك</strong> من موقع طبيبك، واحفظ رقمها في هاتفك.</li>
<li>احفظ في هاتفك الجمل الهولندية أعلاه، وعنوانك مكتوباً بالهولندية.</li>
<li>علّم أفراد أسرتك الكبار متى يتصلون بـ HAP ومتى بـ112، ولو بمثال واحد لكل حالة.</li>
</ol>
<p>لفهم مصطلحات الرسائل الرسمية في هذه الحالات راجع <a href="/articles/dutch-government-terms-glossary.html">قاموس المصطلحات الحكومية الهولندية</a>.</p>'''),
    ],
    faq=[
        ("ما هي HAP في هولندا؟", "HAP أو Huisartsenpost هي خدمة طبيب الأسرة للحالات المستعجلة مساءً وليلاً وفي عطلة نهاية الأسبوع والعطل الرسمية، أي عندما تكون عيادة طبيبك مغلقة. تقيّم حالتك هاتفياً أولاً."),
        ("هل أذهب إلى HAP مباشرة أم أتصل أولاً؟", "اتصل أولاً. تقول Rijksoverheid إنه يجب الاتصال بـ HAP قبل الذهاب إلى قسم الطوارئ في المستشفى، إلا في حالة تهدد الحياة فتتصل بـ112."),
        ("هل أدفع مقابل HAP؟", "بحسب Rijksoverheid رعاية HAP مغطاة بالكامل ولا تُحسب من الـ eigen risico الإلزامي. لكن الأدوية والفحوص خارج العيادة والتحويلات قد تدخل في الـ eigen risico، فاسأل شركة التأمين عن وثيقتك."),
        ("هل قسم الطوارئ في المستشفى يدخل في الـ eigen risico؟", "نعم. تقول Rijksoverheid إن الرعاية في قسم الطوارئ (SEH) تخضع للـ eigen risico الإلزامي، ومبلغه 385 يورو لعام 2026. القاصرون دون 18 لا يدفعونه."),
        ("متى أتصل بـ112؟", "عندما تكون حياتك أو حياة شخص آخر في خطر، أو تظن ذلك. الخدمة تعمل ليلاً ونهاراً والموظف يخبرك بما تفعله إلى حين وصول الإسعاف."),
        ("كيف أعرف رقم HAP الخاص بمنطقتي؟", "افتح موقع طبيب أسرتك، أو ابحث عن huisartsen-spoedpost واسم مدينتك، أو استمع إلى التسجيل الصوتي عند الاتصال بعيادة طبيبك. الرقم يختلف بحسب المنطقة."),
        ("ماذا يسألني موظف HAP؟", "تقول Thuisarts إن المساعد يستمع إلى شكواك ويسأل أسئلة. عادةً تدور حول الأعراض وبدايتها وشدتها، فجهّز الإجابة مسبقاً وراجع الجمل الهولندية الجاهزة في هذه الصفحة."),
        ("هل تتوفر ترجمة عربية على الهاتف؟", "لم نجد في المصادر الرسمية التي راجعناها وعداً بذلك، فلا نعدك به. الأفضل أن تجهّز جملاً بسيطة أو تطلب من قريب يتكلم الهولندية أن يتصل معك."),
        ("هل يمكنني الاتصال بـ HAP إن لم أكن مسجلاً عند طبيب أسرة؟", "لم نجد في المصادر الرسمية ما يحسم ذلك، فاسأل HAP أو شركة التأمين. وعلى كل حال سجّل عند طبيب أسرة، لأن موقعه هو ما يخبرك أي HAP تتبع لها."),
    ],
    related=[("/articles/huisarts-registration.html", "التسجيل عند طبيب الأسرة (huisarts)"),
             ("/articles/health-insurance-newcomers.html", "التأمين الصحي للقادمين الجدد"),
             ("/articles/pregnancy-newborn-care.html", "الحمل والولادة ورعاية المولود"),
             ("/articles/dutch-government-terms-glossary.html", "قاموس المصطلحات الحكومية الهولندية")],
)

NL = dict(
    seo_title="Huisartsenpost: dokter 's avonds, 's nachts en in het weekend",
    title="Huisartsenpost (HAP): zo krijgt u 's avonds, 's nachts en in het weekend een huisarts, en wanneer u 112 belt",
    desc="Ziek 's avonds of in het weekend in Nederland? Bel eerst de huisartsenpost, niet direct de spoedeisende hulp. Wanneer bellen, wat gebeurt er, kosten en 112.",
    summary="Is er geen levensgevaar, maar heeft u 's avonds, 's nachts, in het weekend of op een feestdag snel een arts nodig? Bel dan de <strong>huisartsenpost</strong> voordat u naar het ziekenhuis gaat. Is er wel levensgevaar? Bel dan direct <strong>112</strong>, dag en nacht. Zorg op de huisartsenpost wordt volledig vergoed en gaat niet ten koste van uw verplichte eigen risico; de spoedeisende hulp (SEH) valt wel onder het eigen risico.",
    sections=[
        ("answer", "Het antwoord eerst: wie belt u nu?", '''<p>Kies uw situatie. Deze volgorde komt van <a href="#source-thuisarts">Thuisarts</a> en <a href="#source-rijks-hap">Rijksoverheid</a>:</p>
<ol>
<li><strong>Is uw leven of dat van een ander in gevaar, of denkt u dat?</strong> Bel direct <strong>112</strong>. Dat kan dag en nacht en de telefonist vertelt wat u moet doen tot de ambulance er is.</li>
<li><strong>Geen levensgevaar, maar wel snel een arts nodig op een werkdag tussen 8 en 17 uur?</strong> Bel uw eigen huisartsenpraktijk.</li>
<li><strong>Geen levensgevaar, en het is avond, nacht, weekend of feestdag?</strong> Bel de <strong>huisartsenpost</strong> in uw regio.</li>
<li><strong>Twijfelt u of u snel naar een arts moet?</strong> Zoek uw klacht op <a href="https://www.thuisarts.nl/">Thuisarts</a>.</li>
</ol>
<p><strong>De gouden regel:</strong> ga niet naar de spoedeisende hulp voordat u de huisartsenpost heeft gebeld, behalve bij levensgevaar: dan belt u direct 112. Bron: <a href="#source-rijks-hap">Rijksoverheid</a>.</p>
<p class="muted">Deze pagina geeft algemene informatie over de route, geen medisch advies en geen diagnose. Wat in uw situatie nodig is, bepaalt de getrainde assistent en de arts.</p>'''),
        ("what", "Wat is de huisartsenpost (HAP)?", '''<p>De huisartsenpost, ook huisartsen-spoedpost genoemd, is de huisartsenzorg voor spoed als uw eigen praktijk dicht is. Volgens <a href="#source-thuisarts">Thuisarts</a> is uw huisartsenpraktijk op werkdagen open van 8 uur 's ochtends tot 5 uur 's middags; daarbuiten is de huisartsenpost er.</p>
<p>De huisartsenpost is <strong>geen ziekenhuis en geen vervanging van de spoedeisende hulp</strong>. Het is de eerste stap. Zij beoordelen uw klachten en lossen het soms op met advies of medicijnen; soms verwijzen zij u door of sturen zij een ambulance. <a href="#source-rijks-hap">Rijksoverheid</a>: de huisartsenpost geeft aan of u moet langskomen of beter een afspraak kunt maken met uw huisarts binnen werktijden, en kan u doorverwijzen naar de spoedeisende hulppost van een ziekenhuis.</p>
<p>Kortom: de HAP is de huisarts buiten kantooruren. Daarom is het belangrijk dat u bij een huisarts staat ingeschreven. Zie de <a href="/nl/articles/huisarts-registration.html">gids over inschrijven bij een huisarts</a>.</p>'''),
        ("when", "Wanneer belt u de huisartsenpost?", '''<p>U belt de huisartsenpost als aan drie voorwaarden tegelijk is voldaan:</p>
<ul>
<li><strong>U heeft snel een arts nodig:</strong> het kan niet wachten tot uw praktijk opent.</li>
<li><strong>Er is geen levensgevaar:</strong> anders belt u 112.</li>
<li><strong>Uw praktijk is dicht:</strong> 's avonds, 's nachts, in het weekend of op een feestdag.</li>
</ul>
<p>Kan het wachten tot de ochtend, dan kan de assistent adviseren een afspraak bij uw eigen huisarts te maken. Dat is geen weigering maar onderdeel van de triage. Twijfelt u? Bel liever dan dat u wacht en gokt: de assistent is getraind om de urgentie in te schatten, zegt <a href="#source-thuisarts">Thuisarts</a>.</p>
<p>Om te bepalen of iets urgent is, kunt u zich niet op deze pagina baseren. Zoek uw klacht op <a href="https://www.thuisarts.nl/">Thuisarts</a>: daar staat wanneer u de huisarts moet bellen.</p>'''),
        ("find", "Hoe vindt u uw huisartsenpost?", '''<p>Elke regio heeft een eigen huisartsenpost en er is geen nummer dat voor iedereen geldt. <a href="#source-thuisarts">Thuisarts</a> noemt deze manieren:</p>
<ol>
<li>Kijk op de website van <strong>uw eigen huisarts</strong>; daar staat meestal welke huisartsen-spoedpost bij u hoort, met het nummer.</li>
<li>Zoek op internet naar: <bdi>huisartsen-spoedpost + uw woonplaats</bdi>.</li>
<li>Luister naar de <strong>bandje</strong> als u uw huisarts belt: daar staat vaak het nummer van de huisartsenpost.</li>
</ol>
<p>Volgens dezelfde pagina kunt u meestal bellen, en soms ook mailen of chatten. Soms vult u eerst een vragenlijst in en spreekt u daarna een assistent als dat nodig is.</p>
<p><strong>Doe het nu, niet op het moment dat u het nodig heeft:</strong> zoek uw huisartsenpost op en sla het nummer op in uw telefoon als 'HAP'. 's Nachts en ongerust is daar geen tijd voor. Wij noemen bewust geen nummer, omdat het per regio verschilt.</p>'''),
        ("call", "Wat gebeurt er als u belt?", '''<p>U spreekt eerst een speciale assistent, de <bdi>triagist</bdi>, die extra is getraind voor spoedsituaties. De assistent luistert naar uw klachten en stelt vragen, en samen bespreekt u wat nodig is. Volgens <a href="#source-thuisarts">Thuisarts</a> is dat een van deze dingen:</p>
<ul>
<li>U krijgt advies over wat u zelf kunt doen.</li>
<li>U kunt medicijnen ophalen bij de apotheek.</li>
<li>Een huisarts van de huisartsenpost belt u terug.</li>
<li>U krijgt een afspraak om naar de huisartsenpost te komen.</li>
<li>Er komt een huisarts naar u toe.</li>
<li>De assistent belt een ambulance.</li>
<li>Er komt iemand van de thuiszorg.</li>
<li>De crisisdienst van de GGZ neemt contact op, geeft u een afspraak of komt naar u toe.</li>
</ul>
<p>Dit is ook waarom u niet 'direct langs' moet gaan: de triage zorgt dat u zo snel mogelijk op de juiste plek komt.</p>
<h3>De vragen die u hoort</h3>
<p>Thuisarts zegt dat de assistent naar uw klachten luistert en vragen stelt. Dit zijn drie typische vragen in onze eigen woorden, geen officiële tekst. Bereid het antwoord voor:</p>
<ul>
<li><bdi>Wat zijn uw klachten?</bdi></li>
<li><bdi>Sinds wanneer heeft u deze klachten?</bdi></li>
<li><bdi>Hoe ernstig is het?</bdi></li>
</ul>'''),
        ("phrases", "Handige zinnen voor het telefoongesprek", '''<p>Taal is vaak de grootste drempel voor nieuwkomers in een noodsituatie. Zet deze zinnen in uw telefoon. Het zijn simpele zinnen van ons, geen officiële tekst.</p>
<table>
<thead><tr><th>Zin</th><th>Uitleg</th></tr></thead>
<tbody>
<tr><td><bdi>Ik bel voor een spoedgeval.</bdi></td><td>Zo begint u het gesprek.</td></tr>
<tr><td><bdi>Mijn naam is … en mijn geboortedatum is …</bdi></td><td>Naam en geboortedatum.</td></tr>
<tr><td><bdi>Mijn huisarts is …</bdi></td><td>De naam van uw eigen huisarts.</td></tr>
<tr><td><bdi>Ik heb pijn / koorts / moeten overgeven sinds …</bdi></td><td>Klacht en wanneer het begon.</td></tr>
<tr><td><bdi>Mijn zoon / dochter is … jaar oud.</bdi></td><td>Als het om uw kind gaat.</td></tr>
<tr><td><bdi>Kunt u langzamer praten, alstublieft?</bdi></td><td>Als het te snel gaat.</td></tr>
<tr><td><bdi>Kunt u dat herhalen?</bdi></td><td>Als u iets niet verstaat.</td></tr>
<tr><td><bdi>Ik spreek niet goed Nederlands.</bdi></td><td>Laat het de assistent weten.</td></tr>
</tbody>
</table>
<p><strong>Wat bereidt u voor?</strong> Een praktische tip van de uitgever, geen officiële bron: schrijf op wat de klachten zijn en sinds wanneer, welke medicijnen u gebruikt en wie uw huisarts is, en houd uw telefoon bij de hand. Spreekt u weinig Nederlands, vraag dan een familielid of buur om mee te bellen. In de officiële bronnen die wij hebben bekeken staat geen toezegging over een Arabische tolk aan de telefoon, dus die beloven wij niet.</p>'''),
        ("cost", "Kosten en zorgverzekering: wat betaalt u?", '''<p>Het officiële antwoord:</p>
<ul>
<li><strong>Huisartsenpost:</strong> <a href="#source-rijks-kosten">Rijksoverheid</a> zegt dat de zorg op de huisartsenpost volledig wordt vergoed en niet ten koste gaat van uw verplichte <bdi>eigen risico</bdi>. Ook de <a href="#source-rijks-eigenrisico">pagina over eigen risico</a> noemt huisartsenzorg, waaronder de huisartsenpost, als uitzondering.</li>
<li><strong>Spoedeisende hulp (SEH):</strong> valt wel onder het eigen risico. Volgens <a href="#source-rijks-eigenrisico">Rijksoverheid</a> is dat in 2026 € 385, en u betaalt een deel van de rekening als u het nog niet heeft gebruikt. Voor kinderen tot 18 jaar geldt geen eigen risico.</li>
<li><strong>Medicijnen, onderzoek en doorverwijzing:</strong> het <a href="#source-zin-huisarts">Zorginstituut Nederland</a> noemt dat het eigen risico wel geldt voor medicijnen die de huisarts voorschrijft, voor testen buiten de praktijk zoals bloedonderzoek, en voor zorg waarnaar de huisarts verwijst, zoals het ziekenhuis.</li>
</ul>
<p>Het bellen en bezoeken van de huisartsenpost gaat dus niet ten koste van uw eigen risico, maar medicijnen die u meekrijgt wel. Wilt u precies weten wat uw polis vergoedt, vraag dat uw zorgverzekeraar. Zie ook de <a href="/nl/articles/health-insurance-newcomers.html">gids over zorgverzekering voor nieuwkomers</a>.</p>
<p><strong>Verandering per 1 januari 2027:</strong> <a href="#source-rijks-hap">Rijksoverheid</a> meldt dat de rekening voor een bezoek aan de spoedeisende hulp uit twee delen gaat bestaan: het bedrag voor het bezoek en de kosten van de zorg die u kreeg. Het totaal kan hoger of lager uitvallen dan in 2026, maar u betaalt nooit meer dan het eigen risico dat u nog open heeft. Dit gaat over de SEH, niet over de huisartsenpost.</p>'''),
        ("er", "Wanneer belt u 112 in plaats van de huisartsenpost?", '''<p>Volgens <a href="#source-rijks-112">Rijksoverheid</a> belt u 112 bij levensbedreigende situaties, en ook bij brand of een misdrijf. <a href="#source-thuisarts">Thuisarts</a> zegt: bel meteen als u of iemand anders in levensgevaar is, <strong>of als u dat denkt</strong>. Wacht niet omdat het 'misschien niet erg is'.</p>
<p>Bij 112 geeft u door:</p>
<ul>
<li><strong>Wat er aan de hand is:</strong> <bdi>Ik heb een ambulance nodig.</bdi></li>
<li><strong>Waar:</strong> <bdi>Het adres is …</bdi></li>
<li><strong>Welke hulpdienst:</strong> ambulance, politie of brandweer; de centralist verbindt u door met de juiste dienst in uw regio.</li>
</ul>
<p>Thuisarts zegt dat de telefonist vertelt wat u moet doen tot de ambulance er is. Situaties zonder levensgevaar lost u niet op met 112: bel de huisartsenpost of uw huisarts.</p>'''),
        ("after", "Na het gesprek: wat doet u?", '''<ul>
<li><strong>Volg wat u afspreekt:</strong> krijgt u een afspraak, ga dan op tijd. Gaat de arts u terugbellen, houd dan de lijn vrij.</li>
<li><strong>Medicijnen:</strong> u kunt ze soms ophalen bij de apotheek; ze kunnen onder het eigen risico vallen, zoals hierboven.</li>
<li><strong>Kan het wachten?</strong> Maak dan een afspraak met uw eigen huisarts binnen werktijden, zoals Rijksoverheid noemt.</li>
<li><strong>Worden de klachten erger vóór de afspraak?</strong> Bel de huisartsenpost opnieuw, of 112 bij levensgevaar.</li>
</ul>'''),
        ("mistakes", "Veelgemaakte fouten van nieuwkomers", '''<ul>
<li><strong>Direct naar het ziekenhuis gaan:</strong> Rijksoverheid zegt: bel eerst de huisartsenpost, behalve bij levensgevaar. Op de SEH kan het eigen risico gelden.</li>
<li><strong>112 bellen zonder levensgevaar:</strong> dat nummer is voor levensbedreigende situaties, ongelukken, misdrijven en brand.</li>
<li><strong>Niet bij een huisarts ingeschreven zijn:</strong> Thuisarts zegt dat de website van uw huisarts meestal laat zien welke huisartsenpost u heeft. Zonder huisarts weet u niet waar u moet beginnen. Schrijf u nu in.</li>
<li><strong>Het nummer niet kennen:</strong> sla het op voordat u het nodig heeft.</li>
<li><strong>Wachten uit schaamte voor het Nederlands:</strong> gebruik de simpele zinnen hierboven of laat iemand meebellen. Belangrijker is dat u belt.</li>
</ul>'''),
        ("checklist", "Checklist: 5 stappen voor deze week", '''<ol>
<li>Zorg dat u bij een <strong>huisarts</strong> in de buurt staat ingeschreven: <a href="/nl/articles/huisarts-registration.html">inschrijven bij de huisarts</a>.</li>
<li>Zorg dat uw <strong>zorgverzekering</strong> loopt: <a href="/nl/articles/health-insurance-newcomers.html">zorgverzekering voor nieuwkomers</a>.</li>
<li>Zoek <strong>uw huisartsenpost</strong> op de website van uw huisarts en sla het nummer op.</li>
<li>Bewaar de Nederlandse zinnen hierboven, en uw adres in het Nederlands, in uw telefoon.</li>
<li>Leg volwassenen in uw gezin uit wanneer ze de huisartsenpost bellen en wanneer 112, met één voorbeeld per situatie.</li>
</ol>
<p>Voor de woorden in officiële brieven: zie het <a href="/nl/articles/dutch-government-terms-glossary.html">woordenboek met Nederlandse overheidstermen</a>.</p>'''),
    ],
    faq=[
        ("Wat is de huisartsenpost?", "De huisartsenpost (HAP) is de huisartsenzorg voor spoed 's avonds, 's nachts, in het weekend en op feestdagen, als uw eigen praktijk dicht is. U wordt eerst telefonisch beoordeeld."),
        ("Ga ik direct naar de huisartsenpost of bel ik eerst?", "Bel eerst. Rijksoverheid zegt dat u altijd eerst de huisartsenpost belt voordat u naar de spoedeisende hulp gaat, behalve bij levensgevaar: dan belt u 112."),
        ("Betaal ik voor de huisartsenpost?", "Volgens Rijksoverheid wordt de zorg op de huisartsenpost volledig vergoed en gaat niet ten koste van uw verplichte eigen risico. Medicijnen, onderzoek buiten de praktijk en doorverwijzingen kunnen wel onder het eigen risico vallen; vraag het uw zorgverzekeraar."),
        ("Valt de spoedeisende hulp onder het eigen risico?", "Ja. Rijksoverheid zegt dat zorg op de spoedeisende hulp onder het verplichte eigen risico valt, in 2026 € 385. Kinderen tot 18 jaar betalen geen eigen risico."),
        ("Wanneer bel ik 112?", "Als uw leven of dat van een ander in gevaar is, of als u dat denkt. Dit kan dag en nacht; de telefonist zegt wat u moet doen tot de ambulance er is."),
        ("Hoe vind ik de huisartsenpost in mijn regio?", "Kijk op de website van uw huisarts, zoek op huisartsen-spoedpost en uw woonplaats, of luister naar het bandje als u uw huisarts belt. Het nummer verschilt per regio."),
        ("Welke vragen stelt de assistent?", "Thuisarts zegt dat de assistent naar uw klachten luistert en vragen stelt. Meestal gaat het over de klachten, het begin en de ernst. Bereid het antwoord voor en gebruik de zinnen op deze pagina."),
        ("Is er een Arabische tolk aan de telefoon?", "Dat staat niet in de officiële bronnen die wij hebben bekeken, dus wij beloven het niet. Bereid simpele zinnen voor of laat iemand die Nederlands spreekt meebellen."),
        ("Kan ik bellen als ik niet bij een huisarts ben ingeschreven?", "Dat staat niet duidelijk in de officiële bronnen die wij hebben bekeken; vraag het de huisartsenpost of uw zorgverzekeraar. Schrijf u in elk geval in bij een huisarts, want via hun website weet u welke huisartsenpost bij u hoort."),
    ],
    related=[("/nl/articles/huisarts-registration.html", "Inschrijven bij de huisarts"),
             ("/nl/articles/health-insurance-newcomers.html", "Zorgverzekering voor nieuwkomers"),
             ("/nl/articles/pregnancy-newborn-care.html", "Zwangerschap, bevalling en zorg voor de pasgeborene"),
             ("/nl/articles/dutch-government-terms-glossary.html", "Woordenboek met Nederlandse overheidstermen")],
)
