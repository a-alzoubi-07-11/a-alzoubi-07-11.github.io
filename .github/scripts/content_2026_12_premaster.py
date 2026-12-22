"""Guide: transition year (schakeljaar / pre-master), master and the ECTS credit system (AR + NL).
Facts only from the pages in SOURCES (read 2026-12-22)."""
SLUG = "pre-master-schakeljaar-ects-credits"
CATEGORY = {"ar": ("/categories/education.html", "الدراسة والتعليم"), "nl": ("/nl/categories/education.html", "Studeren en onderwijs")}
VIDEOS = []
VIDEO_DATES = {}
SOURCES = [
    ("ut", "Universiteit Twente — Pre-master (cost per EC, study load)", "https://www.utwente.nl/en/education/master/pre-master/"),
    ("wur", "Wageningen University & Research — Pre-master's", "https://www.wur.nl/en/education/master/application-admission-masters/pre-masters"),
    ("uva", "Universiteit van Amsterdam — Pre-Master's programmes", "https://www.uva.nl/en/masters/pre-masters-programmes"),
    ("radboud", "Radboud Universiteit — From applied sciences to university", "https://www.ru.nl/en/education/pre-masters-and-minors/from-applied-sciences-to-university"),
    ("um", "Maastricht University — Pre-masters", "https://www.maastrichtuniversity.nl/education/pre-masters"),
    ("duo-master", "DUO — Een master gaan doen (studiefinanciering)", "https://duo.nl/particulier/opleiding-stoppen-of-wijzigen/een-master-gaan-doen.jsp"),
    ("collegegeld", "Rijksoverheid — Wanneer moet ik collegegeld betalen?", "https://www.rijksoverheid.nl/documenten/vraag-en-antwoord/hoger-onderwijs/wanneer-moet-ik-collegegeld-betalen"),
    ("bsa", "Rijksoverheid — Bindend studieadvies", "https://www.rijksoverheid.nl/documenten/vraag-en-antwoord/hoger-onderwijs/wat-is-het-bindend-studieadvies-bsa-in-het-hoger-onderwijs-ho"),
    ("ind-students", "IND — International students and the IND", "https://ind.nl/en/about-us/background-articles/international-students-and-the-ind"),
]

AR = dict(
    seo_title="السنة الانتقالية (pre-master) والماجستير ونظام النقاط ECTS في هولندا",
    title="السنة الانتقالية (schakeljaar / pre-master) والماجستير ونظام النقاط في الجامعات الهولندية",
    desc="متى تحتاج سنة انتقالية قبل الماجستير، كم تكلف (44,90 € لكل نقطة في 2026-2027)، ما هي النقطة ECTS (28 ساعة)، النصيحة الملزمة BSA، والتمويل من DUO.",
    summary="لديك بكالوريوس hbo أو من تخصص آخر وتريد ماجستير جامعياً؟ غالباً تحتاج <strong>pre-master (سنة انتقالية)</strong>: من 15 إلى 60 نقطة، وبسعر <strong>44,90 € للنقطة</strong> في 2026-2027، أي 1.347 € لنصف سنة و2.694 € لسنة كاملة. النقطة الواحدة تساوي <strong>28 ساعة دراسة</strong>.",
    sections=[
        ("answer", "الجواب أولاً: كم أدفع للسنة الانتقالية؟", '''<div class="table-scroll"><table><thead><tr><th>حجم البرنامج</th><th>ساعات الدراسة</th><th>2026-2027 (44,90 €)</th><th>2027-2028 (46,18 €)</th></tr></thead><tbody>
<tr><td>15 نقطة</td><td>420</td><td>673,50 €</td><td>692,70 €</td></tr>
<tr><td>30 نقطة (نصف سنة)</td><td>840</td><td><strong>1.347 €</strong></td><td>1.385,40 €</td></tr>
<tr><td>45 نقطة</td><td>1.260</td><td>2.020,50 €</td><td>2.078,10 €</td></tr>
<tr><td>60 نقطة (سنة)</td><td>1.680</td><td><strong>2.694 €</strong></td><td>2.770,80 €</td></tr></tbody></table></div>
<p>السعر للنقطة من <a href="#source-ut">جامعة Twente</a>، والمجاميع حساب مباشر. في Twente السعر نفسه <strong>لكل الجنسيات</strong>. ليست كل الجامعات كذلك: <a href="#source-wur">Wageningen</a> تطلب <strong>365 € للنقطة</strong> من غير المواطنين الهولنديين والأوروبيين والسويسريين والسوريناميين، أي 10.950 € لـ 30 نقطة. اسأل قبل التسجيل.</p>'''),
        ("path", "أي طريق يناسبك؟", '''<div class="table-scroll"><table><thead><tr><th>ما لديك</th><th>طريقك إلى الماجستير</th></tr></thead><tbody>
<tr><td>بكالوريوس wo في التخصص نفسه</td><td>غالباً قبول مباشر في الماجستير</td></tr>
<tr><td>بكالوريوس hbo</td><td>pre-master في أغلب الحالات، عادةً من 6 أشهر إلى سنة</td></tr>
<tr><td>بكالوريوس wo من تخصص مختلف</td><td>pre-master حسب المواد الناقصة</td></tr>
<tr><td>النقص أكثر من 60 نقطة</td><td>بكالوريوس ثانٍ، مع إعفاءات محتملة (<a href="#source-uva">UvA</a>)</td></tr>
<tr><td>شهادة من خارج هولندا</td><td>لجنة القبول تقارن شهادتك وتقرر: مباشر أو pre-master</td></tr></tbody></table></div>
<p><strong>schakeljaar</strong> و<strong>schakelprogramma</strong> و<strong>pre-master</strong> أسماء للشيء نفسه تقريباً: مواد تسد الفجوة قبل الماجستير. لا تحصل بعدها على شهادة بكالوريوس، بل على حق الدخول إلى ماجستير محدد.</p>'''),
        ("steps", "الخطوات بالترتيب", '''<ol><li><strong>اختر الماجستير أولاً</strong>، لا البري ماستر. كل ماجستير له برنامجه وشروطه.</li><li><strong>قدّم للماجستير نفسه.</strong> في <a href="#source-wur">Wageningen</a> مثلاً لا يوجد طلب منفصل: إن لم تُقبل مباشرة تعرض عليك اللجنة برنامجاً تمهيدياً.</li><li><strong>اسأل عن السعر لجنسيتك</strong> وعن الإقامة وعن قاعدة استرداد المبلغ.</li><li><strong>ادفع قبل البدء</strong>، فالدفع مقدّم.</li><li><strong>أنهِ البرنامج في سنته.</strong> في Wageningen لا يمكن إعادة التسجيل فيه في السنة التالية.</li><li><strong>انتقل إلى الماجستير.</strong> النجاح يعطيك قبولاً مباشراً في الماجستير المرتبط.</li></ol>
<p><strong>توفير:</strong> إن كنت ما زلت في hbo، اسأل عن <em>doorstroomminor</em> (minor انتقالي): جامعتا <a href="#source-ut">Twente</a> و<a href="#source-radboud">Radboud</a> تذكران أنه قد يختصر جزءاً من البري ماستر.</p>'''),
        ("ects", "نظام النقاط ECTS ببساطة", '''<ul><li><strong>1 نقطة (EC أو ECTS أو studiepunt) = 28 ساعة</strong> من المحاضرات والقراءة والمشاريع والامتحانات (<a href="#source-ut">Twente</a>).</li><li><strong>سنة كاملة = 60 نقطة</strong>، أي 1.680 ساعة. مادة من 5 نقاط تعني 140 ساعة.</li><li>النظام مستخدم في الاتحاد الأوروبي كله، فيسهل مقارنة المواد ونقلها، لكن الإعفاء يقرره مجلس الامتحانات في مؤسستك.</li><li>النقاط تُمنح كاملة عند النجاح بالمادة.</li></ul>
<h3>لماذا تهمك النقاط؟</h3>
<ul><li><strong>الاستمرار في الدراسة:</strong> نهاية السنة الأولى تصدر نصيحة الدراسة (<em>BSA</em>). المؤسسة تقرر إن كانت ملزمة وكم نقطة تطلب، ومكتوب ذلك في نظام الدراسة والامتحانات (<em>OER</em>).</li><li><strong>الإقامة:</strong> من لديه إقامة دراسة يحتاج عادةً <strong>50% من النقاط كل سنة</strong> (<a href="#source-ind-students">IND</a>).</li><li><strong>التكلفة:</strong> البري ماستر يُحسب بالنقطة.</li></ul>'''),
        ("bsa", "النصيحة الملزمة BSA: حقوقك", '''<p>قبل أن توقفك المؤسسة عليها، بحسب <a href="#source-bsa">Rijksoverheid</a>:</p>
<ol><li>أن ترشدك وتساعدك خلال السنة.</li><li>أن تنذرك في الوقت المناسب وتعطيك فرصة لتحسين نتائجك.</li><li>أن تراعي ظروفك الشخصية، مثل الإعاقة أو ظروف عائلية خاصة.</li><li>أن تسمع رأيك قبل القرار.</li></ol>
<p>بلّغ مستشار الدراسة (<em>studieadviseur</em>) عن أي ظرف <strong>فور حدوثه</strong> وكتابةً. وإن صدر القرار فمن حقك الاعتراض، والطريقة مكتوبة في <em>studentenstatuut</em>.</p>'''),
        ("finance", "التمويل من DUO", '''<ul><li>لدراسة hbo أو الجامعة تحصل على التمويل <strong>7 سنوات</strong> في المجموع، وقد يُمدد للماجستير حسب مدته (<a href="#source-duo-master">DUO</a>).</li><li><strong>البري ماستر:</strong> ليس دائماً. تحصل على التمويل فقط إذا سجلتك الجامعة <strong>كطالب بكالوريوس</strong> (voltijd أو duaal). اسألها كيف ستسجلك.</li><li>مثال: hbo-bachelor ثم wo-master لسنة واحدة: منحة أساسية وإضافية 4 سنوات، ومواصلات 5 سنوات، وقرض 7 سنوات.</li><li>لا تمديد لماجستير ما بعد الأساسي (<em>postinitiële master</em>).</li></ul>
<p>الشروط والمبالغ في <a href="/articles/student-finance.html">دليل التمويل الدراسي</a>، واللاجئون يستطيعون سؤال <a href="/articles/uaf-study-work-programmes-refugees.html">UAF</a>.</p>'''),
        ("where", "أين توجد برامج pre-master؟", '''<ul><li><a href="#source-radboud">Radboud (Nijmegen)</a>: أكثر من 60 برنامجاً في كل الكليات، وأغلبها سنة.</li><li><a href="#source-um">Maastricht</a>: قائمة حسب الكلية، منها الاقتصاد والأعمال الدولية وعلم النفس والقانون والذكاء الاصطناعي وعلوم البيانات. رسم معالجة 100 € لمن شهادته من خارج الاتحاد الأوروبي.</li><li><a href="#source-uva">Amsterdam (UvA)</a>: قائمة على الصفحة، وبحد أقصى 60 نقطة.</li><li><a href="#source-ut">Twente</a>: من 15 إلى 60 نقطة.</li><li><a href="#source-wur">Wageningen</a>: بحد أقصى 30 نقطة، ويبدأ في 1 سبتمبر أو 1 فبراير.</li></ul>
<p>أسماء كل الجامعات والمعاهد المسجلة في <a href="/articles/study-in-netherlands-universities-costs-international.html#register">دليل الدراسة في هولندا</a>.</p>'''),
        ("mistakes", "أخطاء مكلفة", '''<ol><li><strong>التوقف في منتصف الطريق:</strong> UvA وWageningen لا تعيدان الرسوم. Twente تعيد جزءاً فقط إن انسحبت خلال أول 3 أشهر.</li><li><strong>افتراض أن الإقامة مضمونة:</strong> UvA تقدّم على الإقامة فقط إن كان البري ماستر يفتح الماجستير مباشرة وتبدأ به فوراً بعده.</li><li><strong>أخذ بري ماستر من جامعة والماجستير في أخرى</strong> دون سؤال: القبول مرتبط ببرنامج محدد.</li><li><strong>حساب التكلفة بلا معيشة:</strong> قد لا تحصل على تمويل خلال هذه السنة.</li></ol>'''),
    ],
    faq=[
        ("ما هو pre-master؟", "برنامج من 15 إلى 60 نقطة يسد الفجوة بين بكالوريوسك والماجستير الجامعي. يسمى أيضاً schakeljaar أو schakelprogramma."),
        ("كم يكلف pre-master في 2026-2027؟", "44,90 يورو للنقطة، أي 1.347 يورو لـ 30 نقطة و2.694 يورو لـ 60 نقطة. بعض الجامعات تطلب أكثر بكثير من غير الأوروبيين."),
        ("كم ساعة تساوي نقطة ECTS؟", "28 ساعة دراسة في هولندا."),
        ("كم نقطة في السنة؟", "60 نقطة، أي 1.680 ساعة."),
        ("هل أحصل على شهادة بعد pre-master؟", "لا تحصل على شهادة بكالوريوس، بل على قبول في الماجستير المرتبط."),
        ("هل يموّل DUO السنة الانتقالية؟", "فقط إذا كنت مسجلاً كطالب بكالوريوس بدوام كامل أو duaal."),
        ("هل أحتاج pre-master بعد hbo؟", "في أغلب الحالات نعم للماجستير الجامعي، ويختلف حسب البرنامج."),
        ("ما هو BSA؟", "نصيحة الدراسة في نهاية السنة الأولى. إن كانت ملزمة وسلبية تتوقف عن هذا البرنامج."),
        ("شهادتي من خارج هولندا، هل أدفع الرسم القانوني للماجستير؟", "إن كنت تستوفي شرط الجنسية أو الإقامة، فالشهادة الأجنبية السابقة لا تمنع الرسم القانوني في مؤسسة ممولة، بحسب Rijksoverheid."),
        ("هل تكفي إقامة الدراسة للبري ماستر؟", "ليس دائماً. اسأل الجامعة إن كانت تقدّم طلب الإقامة لهذا البرنامج."),
    ],
    related=[("/articles/study-in-netherlands-universities-costs-international.html", "الجامعات والمعاهد والتكاليف"), ("/careers.html", "خرائط طريق المهن"), ("/exam-samples.html", "نماذج امتحانات رسمية"), ("/articles/student-finance.html", "التمويل الدراسي"), ("/articles/diploma-recognition-by-education-level.html", "الاعتراف بالشهادات")],
)

NL = dict(
    seo_title="Pre-master en schakeljaar: kosten per EC, master en studiepunten (ECTS)",
    title="Pre-master (schakeljaar), master en studiepunten: zo werkt het in Nederland",
    desc="Wanneer heb je een pre-master nodig, wat kost die (€ 44,90 per EC in 2026-2027), wat is een studiepunt (28 uur), hoe werkt het BSA en wanneer krijg je studiefinanciering?",
    summary="Heb je een hbo-bachelor of een bachelor in een ander vak en wil je een universitaire master? Dan volg je meestal een <strong>pre-master (schakeljaar)</strong> van 15 tot 60 EC. Die kost in 2026-2027 <strong>€ 44,90 per EC</strong>: € 1.347 voor een half jaar, € 2.694 voor een heel jaar. Eén studiepunt staat voor <strong>28 uur studie</strong>.",
    sections=[
        ("answer", "Eerst het antwoord: wat kost een pre-master?", '''<div class="table-scroll"><table><thead><tr><th>Omvang</th><th>Studie-uren</th><th>2026-2027 (€ 44,90)</th><th>2027-2028 (€ 46,18)</th></tr></thead><tbody>
<tr><td>15 EC</td><td>420</td><td>€ 673,50</td><td>€ 692,70</td></tr>
<tr><td>30 EC (half jaar)</td><td>840</td><td><strong>€ 1.347</strong></td><td>€ 1.385,40</td></tr>
<tr><td>45 EC</td><td>1.260</td><td>€ 2.020,50</td><td>€ 2.078,10</td></tr>
<tr><td>60 EC (jaar)</td><td>1.680</td><td><strong>€ 2.694</strong></td><td>€ 2.770,80</td></tr></tbody></table></div>
<p>Het bedrag per EC komt van de <a href="#source-ut">Universiteit Twente</a>; de totalen zijn uitgerekend. In Twente geldt dit tarief <strong>voor elke nationaliteit</strong>. Dat is niet overal zo: <a href="#source-wur">Wageningen</a> vraagt studenten van buiten Nederland, de EER, Zwitserland en Suriname <strong>€ 365 per EC</strong>, dus € 10.950 voor 30 EC. Vraag het na voordat je je inschrijft.</p>'''),
        ("path", "Welke route past bij jou?", '''<div class="table-scroll"><table><thead><tr><th>Je hebt</th><th>Route naar de master</th></tr></thead><tbody>
<tr><td>Wo-bachelor in hetzelfde vak</td><td>Meestal direct toelaatbaar</td></tr>
<tr><td>Hbo-bachelor</td><td>Meestal een pre-master, vaak een half tot heel jaar</td></tr>
<tr><td>Wo-bachelor in een ander vak</td><td>Pre-master, afhankelijk van wat je mist</td></tr>
<tr><td>Meer dan 60 EC tekort</td><td>Tweede bachelor, soms met vrijstellingen (<a href="#source-uva">UvA</a>)</td></tr>
<tr><td>Buitenlands diploma</td><td>De toelatingscommissie beslist: direct of via een pre-master</td></tr></tbody></table></div>
<p><strong>Schakeljaar</strong>, <strong>schakelprogramma</strong> en <strong>pre-master</strong> betekenen vrijwel hetzelfde: vakken die het gat naar de master dichten. Je krijgt er geen bachelordiploma voor, wel toegang tot een bepaalde master.</p>'''),
        ("steps", "De stappen op volgorde", '''<ol><li><strong>Kies eerst je master</strong>, niet je pre-master. Elke master heeft een eigen programma en eigen eisen.</li><li><strong>Meld je aan voor die master.</strong> In <a href="#source-wur">Wageningen</a> kun je je bijvoorbeeld niet los voor een pre-master aanmelden: de commissie biedt die aan als je niet direct toelaatbaar bent.</li><li><strong>Vraag naar het tarief voor jouw nationaliteit</strong>, je verblijfsvergunning en de regels voor terugbetaling.</li><li><strong>Betaal vooraf.</strong></li><li><strong>Rond het programma binnen het jaar af.</strong> In Wageningen kun je je het jaar erna niet opnieuw inschrijven.</li><li><strong>Stroom door.</strong> Heb je de pre-master gehaald, dan word je direct toegelaten tot de bijbehorende master.</li></ol>
<p><strong>Besparen:</strong> zit je nog op het hbo? Vraag naar een doorstroomminor. <a href="#source-ut">Twente</a> en <a href="#source-radboud">Radboud</a> noemen die als manier om de pre-master korter te maken.</p>'''),
        ("ects", "Studiepunten (EC of ECTS) in het kort", '''<ul><li><strong>1 EC = 28 uur</strong> colleges, lezen, opdrachten en tentamens samen (<a href="#source-ut">Twente</a>).</li><li><strong>Een studiejaar = 60 EC</strong>, dus 1.680 uur. Een vak van 5 EC is 140 uur werk.</li><li>Het systeem geldt in de hele EU, zodat je vakken kunt vergelijken. Over vrijstellingen beslist de examencommissie van je instelling.</li><li>Je krijgt de punten van een vak in één keer, als je het haalt.</li></ul>
<h3>Waarom tellen ze?</h3>
<ul><li><strong>Doorstuderen:</strong> aan het eind van jaar 1 krijg je een studieadvies. De instelling bepaalt of het bindend is en hoeveel EC je nodig hebt; dat staat in de onderwijs- en examenregeling (OER).</li><li><strong>Verblijf:</strong> met een studievergunning heb je normaal <strong>50% van de punten per jaar</strong> nodig (<a href="#source-ind-students">IND</a>).</li><li><strong>Kosten:</strong> een pre-master betaal je per EC.</li></ul>'''),
        ("bsa", "Bindend studieadvies: je rechten", '''<p>Voordat je instelling je mag laten stoppen, moet zij volgens de <a href="#source-bsa">Rijksoverheid</a>:</p>
<ol><li>je tijdens het jaar begeleiden;</li><li>je op tijd waarschuwen en de kans geven je resultaten te verbeteren;</li><li>rekening houden met persoonlijke omstandigheden, zoals een beperking of bijzondere familieomstandigheden;</li><li>je horen voordat zij beslist.</li></ol>
<p>Meld omstandigheden <strong>meteen</strong> en schriftelijk bij je studieadviseur. Tegen een bindend studieadvies kun je bezwaar maken; hoe dat moet staat in het studentenstatuut.</p>'''),
        ("finance", "Studiefinanciering", '''<ul><li>Voor hbo of universiteit krijg je standaard <strong>7 jaar</strong> studiefinanciering. Voor een master wordt dat soms verlengd (<a href="#source-duo-master">DUO</a>).</li><li><strong>Pre-master:</strong> niet altijd. Alleen als je staat ingeschreven als <strong>bachelorstudent</strong> (voltijd of duaal). Vraag je universiteit hoe zij je inschrijft.</li><li>Voorbeeld: hbo-bachelor plus eenjarige wo-master geeft 4 jaar basis- en aanvullende beurs, 5 jaar reisproduct en 7 jaar lening.</li><li>Voor een postinitiële master krijg je geen extra jaren.</li></ul>
<p>Voorwaarden en bedragen staan in de <a href="/nl/articles/student-finance.html">gids studiefinanciering</a>. Vluchtelingen kunnen terecht bij het <a href="/nl/articles/uaf-study-work-programmes-refugees.html">UAF</a>.</p>'''),
        ("where", "Waar vind je pre-masters?", '''<ul><li><a href="#source-radboud">Radboud (Nijmegen)</a>: ruim 60 pre-masters aan alle faculteiten, meestal een jaar.</li><li><a href="#source-um">Maastricht</a>: lijst per faculteit, met onder meer economie, international business, psychologie, rechten, AI en data science. Met een vooropleiding van buiten de EU/EER betaal je € 100 behandelkosten.</li><li><a href="#source-uva">Amsterdam (UvA)</a>: lijst op de pagina, maximaal 60 EC.</li><li><a href="#source-ut">Twente</a>: 15 tot 60 EC.</li><li><a href="#source-wur">Wageningen</a>: maximaal 30 EC, start op 1 september of 1 februari.</li></ul>
<p>Alle erkende instellingen vind je in de gids <a href="/nl/articles/study-in-netherlands-universities-costs-international.html#register">Studeren in Nederland</a>.</p>'''),
        ("mistakes", "Dure fouten", '''<ol><li><strong>Halverwege stoppen:</strong> UvA en Wageningen betalen niets terug. Twente alleen een deel als je je binnen 3 maanden uitschrijft.</li><li><strong>Denken dat je verblijf geregeld is:</strong> de UvA kan alleen een vergunning aanvragen als de pre-master direct toegang geeft tot de master en je daar meteen aan begint.</li><li><strong>Een pre-master volgen voor een master elders</strong> zonder navraag: de toelating geldt voor een bepaald programma.</li><li><strong>Levensonderhoud vergeten:</strong> mogelijk heb je dit jaar geen studiefinanciering.</li></ol>'''),
    ],
    faq=[
        ("Wat is een pre-master?", "Een programma van 15 tot 60 EC dat het gat dicht tussen je bachelor en een universitaire master. Ook schakeljaar of schakelprogramma genoemd."),
        ("Wat kost een pre-master in 2026-2027?", "€ 44,90 per EC: € 1.347 voor 30 EC en € 2.694 voor 60 EC. Sommige universiteiten vragen veel meer aan studenten van buiten de EER."),
        ("Hoeveel uur is 1 EC?", "In Nederland 28 uur studie."),
        ("Hoeveel EC is een studiejaar?", "60 EC, dus 1.680 uur."),
        ("Krijg ik een diploma na de pre-master?", "Geen bachelordiploma, wel toelating tot de bijbehorende master."),
        ("Krijg ik studiefinanciering voor een schakeljaar?", "Alleen als je bent ingeschreven als bachelorstudent, voltijd of duaal."),
        ("Moet ik na het hbo altijd een pre-master doen?", "Voor een universitaire master meestal wel; het hangt af van de opleiding."),
        ("Wat is het BSA?", "Het studieadvies aan het eind van het eerste jaar. Is het bindend en negatief, dan stop je met die opleiding."),
        ("Betaal ik met een buitenlands diploma wettelijk collegegeld voor de master?", "Voldoe je aan de nationaliteits- of verblijfseis, dan staat een eerder buitenlands diploma het wettelijk collegegeld bij een bekostigde instelling niet in de weg."),
        ("Kan ik een verblijfsvergunning krijgen voor alleen een pre-master?", "Niet altijd. Vraag je universiteit of zij die voor dit programma aanvraagt."),
    ],
    related=[("/nl/articles/study-in-netherlands-universities-costs-international.html", "Studeren in Nederland: instellingen en kosten"), ("/nl/careers.html", "Stappenplan per beroep"), ("/nl/exam-samples.html", "Officiële oefenexamens"), ("/nl/articles/student-finance.html", "Studiefinanciering"), ("/nl/articles/diploma-recognition-by-education-level.html", "Diploma-erkenning")],
)
