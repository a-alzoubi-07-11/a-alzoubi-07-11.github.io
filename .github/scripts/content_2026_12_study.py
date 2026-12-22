"""Guide: studying in the Netherlands, institutions on the IND study register, fees (AR + NL).
Facts only from the pages in SOURCES (read 2026-12-22). No programme durations or tuition amounts beyond DUO/IND figures."""
SLUG = "study-in-netherlands-universities-costs-international"
CATEGORY = {"ar": ("/categories/education.html", "الدراسة والتعليم"), "nl": ("/nl/categories/education.html", "Studeren en onderwijs")}
VIDEOS = []
VIDEO_DATES = {}
SOURCES = [
    ("ind-study-register", "IND — Public register Study (updated 1 December 2026)", "https://ind.nl/en/public-register-recognised-sponsors/public-register-study"),
    ("ind-students", "IND — International students and the IND", "https://ind.nl/en/about-us/background-articles/international-students-and-the-ind"),
    ("duo-collegegeld", "DUO — Soort collegegeld bepalen (collegegeld 2026-2027)", "https://duo.nl/zakelijk/hoger-onderwijs/studentenadministratie/soort-collegegeld.jsp"),
    ("duo-nationaliteit", "DUO — Inschrijven student: nationaliteitseis", "https://duo.nl/zakelijk/hoger-onderwijs/studentenadministratie/inschrijven-student.jsp"),
    ("rijksoverheid-collegegeld", "Rijksoverheid — Wanneer moet ik collegegeld betalen?", "https://www.rijksoverheid.nl/documenten/vraag-en-antwoord/hoger-onderwijs/wanneer-moet-ik-collegegeld-betalen"),
    ("ind-fees", "IND — Fees: costs of an application", "https://ind.nl/en/fees-costs-of-an-application"),
    ("ind-orientation", "IND — Residence permit for orientation year", "https://ind.nl/en/residence-permits/work/residence-permit-for-orientation-year"),
]

UNI = ["Erasmus Universiteit Rotterdam", "Radboud Universiteit Nijmegen", "Rijksuniversiteit Groningen", "Technische Universiteit Delft", "Technische Universiteit Eindhoven", "Universiteit Leiden", "Universiteit Maastricht", "Universiteit Twente", "Universiteit Utrecht", "Universiteit van Amsterdam", "Universiteit van Tilburg", "Vrije Universiteit Amsterdam (Stichting VU)", "Wageningen University", "Universiteit Nyenrode", "Universiteit voor Humanistiek", "Protestantse Theologische Universiteit", "Theologische Universiteit Apeldoorn", "IHE Delft"]
HBO = ["Avans Hogeschool", "Breda University of Applied Sciences", "Christelijke Hogeschool Ede", "De Haagse Hogeschool", "Fontys Hogescholen", "HAN University of Applied Sciences", "Hanzehogeschool Groningen", "HAS Hogeschool", "Hogeschool Inholland", "Hogeschool van Amsterdam", "Hogeschool Van Hall Larenstein", "Hogeschool Windesheim", "Hogeschool Zuyd", "Hotelschool The Hague", "HZ University of Applied Sciences", "NHL Stenden Hogeschool", "Saxion Hogescholen", "Hogeschool Leiden", "Hogeschool Rotterdam", "Hogeschool Utrecht", "Aeres Groep", "SOMT University of Physiotherapy", "Thim van der Laan (fysiotherapie)"]
ART = ["Amsterdamse Hogeschool voor de Kunsten", "ArtEZ Hogeschool voor de Kunsten", "Codarts", "Design Academy Eindhoven", "Gerrit Rietveld Academie", "Hogeschool der Kunsten Den Haag", "Hogeschool voor de Kunsten Utrecht", "Rijksakademie van Beeldende Kunsten"]


def ul(items):
    return "<ul class=\"cols\">" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


AR = dict(
    seo_title="الدراسة في هولندا للطلاب الدوليين: الجامعات والمعاهد والتكاليف والإقامة",
    title="الدراسة في هولندا للطلاب الدوليين والمحليين: الجامعات والمعاهد المعتمدة، التكاليف، وإقامة الدراسة",
    desc="قائمة الجامعات والمعاهد (hogescholen) المسجلة لدى IND لاستقدام الطلاب، رسوم الدراسة القانونية 2026-2027 (2.694 يورو) ومتى تدفع رسماً أعلى، رسوم إقامة الدراسة 254 يورو، العمل أثناء الدراسة وسنة البحث عن عمل.",
    summary="الجامعة التي تقبلك هي التي <strong>تقدّم طلب إقامة الدراسة</strong> إلى IND، ولا يحق لها ذلك إلا إن كانت <strong>كفيلاً معتمداً</strong>. رسم الدراسة القانوني للسنة 2026-2027 هو <strong>2.694 يورو</strong>، لكنه يخص من يستوفي شروطاً (منها الجنسية)، ومن لا يستوفيها يدفع «رسم المؤسسة» الذي تحدده كل جامعة وهو غالباً أعلى.",
    sections=[
        ("answer", "الجواب أولاً: ماذا أفعل وكم أدفع؟", '''<div class="table-scroll"><table><thead><tr><th>الوضع</th><th>الرسم</th><th>المصدر</th></tr></thead><tbody>
<tr><td>مستوفٍ لشروط الرسم القانوني (بكالوريوس أو ماجستير أول في مؤسسة ممولة)</td><td><strong>2.694 €</strong> للسنة الدراسية 2026-2027</td><td><a href="#source-duo-collegegeld">DUO</a></td></tr>
<tr><td>غير مستوفٍ (مثلاً دراسة ثانية بنفس المستوى)</td><td>«رسم المؤسسة»: تحدده الجامعة وغالباً أعلى من القانوني</td><td><a href="#source-duo-collegegeld">DUO</a></td></tr>
<tr><td>إقامة الدراسة لمن يحتاج تصريح إقامة</td><td><strong>254 €</strong> للطلب الأول وللتمديد</td><td><a href="#source-ind-fees">IND</a></td></tr>
<tr><td>سنة البحث عن عمل بعد التخرج</td><td><strong>254 €</strong></td><td><a href="#source-ind-fees">IND</a></td></tr></tbody></table></div>
<ol><li>اختر الجامعة أو المعهد من القائمة أدناه وسجّل لديه.</li><li>الجامعة تتحقق من شروطك (مثل قدرتك المالية) ثم تقدّم الطلب إلى IND، والقرار عادةً خلال <strong>أسبوعين</strong>.</li><li>لا تحتاج وسيطاً: اسأل مكتب القبول في الجامعة نفسها.</li></ol>'''),
        ("register", "الجامعات والمعاهد المسجلة لدى IND لاستقدام الطلاب", f'''<p>هذه أسماء مؤسسات التعليم العالي الواردة في <a href="#source-ind-study-register">السجل العام «Study» عند IND</a> (آخر تحديث للسجل 1 ديسمبر 2026). المؤسسة المسجلة تستطيع تقديم طلب إقامة الدراسة نيابة عنك. السجل نفسه أطول: فيه أيضاً مدارس ومؤسسات صغيرة، ويتحدث شهرياً.</p>
<h3>الجامعات البحثية</h3>{ul(UNI)}
<h3>معاهد التعليم التطبيقي (Hogescholen)</h3>{ul(HBO)}
<h3>الفنون</h3>{ul(ART)}
<p>الورود في السجل يعني أنها تستطيع كفالة الدراسة، وليس أنها تقدّم البرنامج الذي تريده. للتخصصات (طب، هندسة، تمريض) افتح موقع المؤسسة نفسها. الطب والتمريض والهندسة تتوزع بين الجامعات والمعاهد التطبيقية.</p>'''),
        ("fees", "الرسوم: القانوني مقابل رسم المؤسسة", '''<p>بحسب <a href="#source-duo-collegegeld">DUO</a> تدفع الرسم القانوني (2.694 € للعام 2026-2027) إذا استوفيت كل الشروط التالية:</p>
<ol><li>مسجّل في برنامج ممول في التعليم العالي.</li><li>لم تحصل بعد على بكالوريوس من مؤسسة ممولة إن سجلت في بكالوريوس آخر، ولم تحصل على ماجستير من مؤسسة ممولة إن سجلت في ماجستير آخر.</li><li>تستوفي شرط الجنسية أو الإقامة (التفصيل تحت).</li></ol>
<h3>من يستوفي شرط الجنسية؟</h3>
<p>بحسب <a href="#source-duo-nationaliteit">DUO</a>: من يحمل الجنسية الهولندية أو جنسية من الاتحاد الأوروبي/المنطقة الاقتصادية أو سويسرا أو سورينام. وأيضاً من لديه إقامة من النوع <strong>II أو III أو IV أو V</strong>، أو إقامة كفرد من عائلة مواطن أوروبي، أو النوع I بالشرط المناسب. إقامة اللجوء المؤقتة هي النوع III والدائمة هي النوع IV، والرقم مكتوب على بطاقتك.</p>
<h3>شهادة سابقة؟ ثلاث حالات تبقى فيها على الرسم القانوني</h3>
<ul><li><strong>شهادتك الأولى من خارج هولندا</strong> أو من مؤسسة خاصة، ودراستك الثانية في مؤسسة ممولة (<a href="#source-rijksoverheid-collegegeld">Rijksoverheid</a>). هذا مهم لمن درس في بلده.</li><li>إن كان لديك شهادة من مؤسسة ممولة في هولندا وتدرس لأول مرة تخصص <strong>تعليم أو رعاية صحية</strong>، فلا تزال تدفع الرسم القانوني.</li><li>إن بدأت دراسة ثانية أثناء الأولى وتابعتها دون انقطاع.</li></ul>
<p>من لا يستوفي الشروط يدفع <strong>رسم المؤسسة</strong>: تحدده كل مؤسسة، وغالباً أعلى. بعض البرامج «الصغيرة والمكثفة» قد تطلب رسماً أعلى حتى <strong>5 أضعاف</strong> الرسم القانوني. وتستطيع الاقتراض من DUO لدفع الرسم (collegegeldkrediet). أرقام رسوم كل برنامج غير معروضة هنا: اطلبها من الجامعة.</p>'''),
        ("permit", "إقامة الدراسة والعمل أثناء الدراسة", '''<ul><li>الإقامة صالحة لمدة الدراسة <strong>+ 3 أشهر</strong> وبحد أقصى <strong>5 سنوات</strong>، بشرط أن تحصل على <strong>50% من النقاط (credits) على الأقل كل سنة</strong> (<a href="#source-ind-students">IND</a>).</li><li>التسجيل في البلدية والتأمين الصحي وفتح حساب بنكي يحتاج وثيقة الإقامة، ولهذا تنظم IND أياماً مركزية لتسليمها قبل بدء السنة.</li><li>العمل: بحد أقصى <strong>16 ساعة أسبوعياً</strong> أو في أشهر الصيف فقط، وبتصريح عمل من UWV.</li><li><strong>بعد التخرج:</strong> سنة البحث عن عمل (orientation year) بإقامة رسمها 254 € (<a href="#source-ind-orientation">IND</a>). بعدها تنتقل لإقامة عمل عبر <a href="/articles/ind-recognised-sponsor-work-permit-route.html">شركة كفيلة</a>.</li></ul>'''),
        ("local", "للطالب المقيم أو اللاجئ", '''<p>إن كنت لاجئاً أو مقيماً فالخيارات مختلفة: تمويل الدراسة والتحضير ومسارات الأطباء والمهندسين في <a href="/articles/uaf-study-work-programmes-refugees.html">دليل UAF</a>، وتمويل المعيشة في <a href="/articles/student-finance.html">دليل التمويل الدراسي</a>.</p>'''),
        ("mistakes", "أخطاء شائعة", '''<ol><li>التسجيل في مؤسسة ليست في سجل IND ثم اكتشاف أنها لا تستطيع كفالة الإقامة.</li><li>الاعتقاد أن الرسم القانوني ينطبق على الجميع: الجنسية والشهادة السابقة تغيّران الرسم.</li><li>الدفع لوسيط قبول: القبول والكفالة من الجامعة نفسها.</li><li>العمل أكثر من 16 ساعة بدون تصريح UWV.</li><li>الدراسة بلا نقاط كافية: تقل فرصة تمديد الإقامة عن 50% من النقاط سنوياً.</li></ol>
<p><strong>لم نتحقق منه بعد:</strong> أسماء البرامج ومدتها ورسوم كل برنامج. تُضاف حين تُقرأ من صفحات الجامعات نفسها.</p>'''),
    ],
    faq=[
        ("كم رسم الدراسة القانوني 2026-2027؟", "2.694 يورو، بحسب DUO، لمن يستوفي الشروط."),
        ("ما هو رسم المؤسسة؟", "رسم تحدده الجامعة لمن لا يستوفي شروط الرسم القانوني، وغالباً أعلى منه."),
        ("هل الدراسة الثانية في الرعاية الصحية أرخص؟", "من لديه شهادة سابقة من مؤسسة ممولة ويدرس لأول مرة تعليماً أو رعاية صحية يدفع الرسم القانوني، بحسب DUO."),
        ("كم رسوم إقامة الدراسة؟", "254 يورو للطلب الأول وللتمديد، بحسب IND."),
        ("من يقدّم طلب الإقامة؟", "الجامعة المعتمدة كفيلاً، وليس الطالب."),
        ("كم مدة الإقامة؟", "مدة الدراسة زائد 3 أشهر وبحد أقصى 5 سنوات."),
        ("ما شرط التمديد؟", "الحصول على 50% من النقاط على الأقل كل سنة."),
        ("كم ساعة أعمل؟", "16 ساعة أسبوعياً كحد أقصى أو في أشهر الصيف، بتصريح من UWV."),
        ("ماذا أفعل بعد التخرج؟", "تطلب إقامة سنة البحث عن عمل (254 يورو)."),
        ("هل أستطيع الاقتراض لدفع الرسم؟", "نعم، collegegeldkrediet من DUO."),
        ("أين أجد قائمة المؤسسات؟", "في السجل العام Study على موقع IND، ويتحدث شهرياً."),
    ],
    related=[("/articles/pre-master-schakeljaar-ects-credits.html", "السنة الانتقالية والماجستير ونظام النقاط"), ("/careers.html", "خرائط طريق المهن"), ("/articles/ind-recognised-sponsor-work-permit-route.html", "الشركات الكفيلة وإقامة العمل"), ("/articles/uaf-study-work-programmes-refugees.html", "برامج UAF للاجئين"), ("/articles/student-finance.html", "التمويل الدراسي"), ("/articles/health-insurance-newcomers.html", "التأمين الصحي"), ("/organisations.html", "دليل المنظمات")],
)

NL = dict(
    seo_title="Studeren in Nederland voor internationale studenten: instellingen, kosten en verblijf",
    title="Studeren in Nederland: erkende instellingen, collegegeld en verblijfsvergunning voor studie",
    desc="Overzicht van universiteiten en hogescholen in het IND-register voor studie, wettelijk collegegeld 2026-2027 (€ 2.694) en instellingscollegegeld, leges € 254, werken naast je studie en het zoekjaar.",
    summary="De instelling die je toelaat dient de <strong>verblijfsvergunning voor studie</strong> in bij de IND en mag dat alleen als <strong>erkend referent</strong>. Het wettelijk collegegeld voor 2026-2027 is <strong>€ 2.694</strong>, maar alleen als je aan voorwaarden voldoet (onder meer nationaliteit); anders betaal je instellingscollegegeld, dat de instelling zelf bepaalt en meestal hoger is.",
    sections=[
        ("answer", "Eerst het antwoord: wat doe ik en wat betaal ik?", '''<div class="table-scroll"><table><thead><tr><th>Situatie</th><th>Bedrag</th><th>Bron</th></tr></thead><tbody>
<tr><td>Je voldoet aan de voorwaarden (eerste bachelor of master aan een bekostigde opleiding)</td><td><strong>€ 2.694</strong> in studiejaar 2026-2027</td><td><a href="#source-duo-collegegeld">DUO</a></td></tr>
<tr><td>Je voldoet niet (bijvoorbeeld tweede studie op hetzelfde niveau)</td><td>Instellingscollegegeld: door de instelling bepaald, meestal hoger</td><td><a href="#source-duo-collegegeld">DUO</a></td></tr>
<tr><td>Verblijfsvergunning studie, indien nodig</td><td><strong>€ 254</strong> eerste aanvraag en verlenging</td><td><a href="#source-ind-fees">IND</a></td></tr>
<tr><td>Zoekjaar na afstuderen</td><td><strong>€ 254</strong></td><td><a href="#source-ind-fees">IND</a></td></tr></tbody></table></div>
<ol><li>Kies een instelling uit de lijst hieronder en schrijf je in.</li><li>De instelling controleert je voorwaarden (zoals financiële middelen) en dient de aanvraag in; de IND beslist doorgaans binnen <strong>2 weken</strong>.</li><li>Je hebt geen tussenpersoon nodig: vraag het aan de afdeling toelating van de instelling zelf.</li></ol>'''),
        ("register", "Instellingen in het IND-register voor studie", f'''<p>Dit zijn de instellingen voor hoger onderwijs uit het <a href="#source-ind-study-register">openbare register Study van de IND</a> (stand 1 december 2026). Een instelling in het register mag namens jou de verblijfsvergunning voor studie aanvragen. Het register zelf is langer (ook scholen en kleine organisaties) en wordt maandelijks bijgewerkt.</p>
<h3>Universiteiten</h3>{ul(UNI)}
<h3>Hogescholen</h3>{ul(HBO)}
<h3>Kunstonderwijs</h3>{ul(ART)}
<p>Een vermelding betekent dat de instelling kan sponsoren, niet dat zij jouw opleiding aanbiedt. Kijk voor geneeskunde, techniek of verpleegkunde op de site van de instelling zelf.</p>'''),
        ("fees", "Collegegeld: wettelijk of instelling", '''<p>Volgens <a href="#source-duo-collegegeld">DUO</a> betaal je het wettelijk collegegeld (€ 2.694 in 2026-2027) als je aan alle voorwaarden voldoet:</p>
<ol><li>Je bent ingeschreven voor een bekostigde opleiding in het hoger onderwijs.</li><li>Je hebt nog geen bachelordiploma aan een bekostigde opleiding als je voor een andere bachelor inschrijft, en nog geen masterdiploma als je voor een andere master inschrijft.</li><li>Je voldoet aan de nationaliteitseis of hebt een passende verblijfsvergunning (zie hieronder).</li></ol>
<h3>Wie voldoet aan de nationaliteitseis?</h3>
<p>Volgens <a href="#source-duo-nationaliteit">DUO</a>: wie de Nederlandse nationaliteit heeft, of die van een EU/EER-land, Zwitserland of Suriname. Ook met een verblijfsvergunning type <strong>II, III, IV of V</strong>, als familielid van een EU/EER-burger, of met type I onder de juiste beperking voldoe je. Een tijdelijke asielvergunning is type III, een permanente type IV; het nummer staat op je pas.</p>
<h3>Al een diploma? In drie gevallen betaal je toch het wettelijke tarief</h3>
<ul><li><strong>Je eerste diploma komt uit het buitenland</strong> of van een particuliere instelling en je tweede studie is bekostigd (<a href="#source-rijksoverheid-collegegeld">Rijksoverheid</a>).</li><li>Heb je al een diploma van een bekostigde instelling in Nederland maar volg je voor het eerst een opleiding op het gebied van <strong>onderwijs of gezondheidszorg</strong>? Dan betaal je ook wettelijk collegegeld.</li><li>Je begon een tweede opleiding tijdens je eerste en volgde die zonder onderbreking.</li></ul>
<p>Anders betaal je <strong>instellingscollegegeld</strong>: de instelling bepaalt het en het is meestal hoger. Kleinschalige en intensieve opleidingen mogen maximaal <strong>5 keer</strong> het wettelijk collegegeld vragen. Je kunt bij DUO extra lenen voor collegegeld (collegegeldkrediet). Bedragen per opleiding noemen we hier niet: vraag ze bij de instelling.</p>'''),
        ("permit", "Verblijf en werken naast je studie", '''<ul><li>De vergunning geldt voor de duur van de studie <strong>plus 3 maanden</strong>, maximaal <strong>5 jaar</strong>, zolang je aan de voorwaarden voldoet, zoals elk jaar minimaal <strong>50% van de studiepunten</strong> (<a href="#source-ind-students">IND</a>).</li><li>Zonder verblijfsdocument kun je geen zorgverzekering krijgen of bankrekening openen; daarom organiseert de IND centrale uitreikdagen vóór het studiejaar.</li><li>Werken mag maximaal <strong>16 uur per week</strong> of alleen in de zomermaanden, met een tewerkstellingsvergunning van UWV.</li><li><strong>Na je studie:</strong> zoekjaar (orientation year), leges € 254 (<a href="#source-ind-orientation">IND</a>). Daarna werk via een <a href="/nl/articles/ind-recognised-sponsor-work-permit-route.html">erkend referent</a>.</li></ul>'''),
        ("local", "Voor vluchtelingen en inwoners", '''<p>Ben je vluchteling of woon je al in Nederland? Dan gelden andere routes: studiefinanciering, voorbereiding en de routes voor artsen en ingenieurs staan in de <a href="/nl/articles/uaf-study-work-programmes-refugees.html">UAF-gids</a> en financiering in de <a href="/nl/articles/student-finance.html">gids studiefinanciering</a>.</p>'''),
        ("mistakes", "Veelgemaakte fouten", '''<ol><li>Je inschrijven bij een instelling die niet in het IND-register staat en niet kan sponsoren.</li><li>Denken dat het wettelijk collegegeld voor iedereen geldt: nationaliteit en eerder diploma bepalen het tarief.</li><li>Een tussenpersoon betalen voor toelating: toelating en sponsoring lopen via de instelling.</li><li>Meer dan 16 uur werken zonder UWV-vergunning.</li><li>Te weinig studiepunten halen: onder 50% per jaar komt je verblijf in gevaar.</li></ol>
<p><strong>Nog niet gecontroleerd:</strong> opleidingsnamen, duur en collegegeld per opleiding. Die voegen we toe zodra we ze op de sites van de instellingen hebben gelezen.</p>'''),
    ],
    faq=[
        ("Wat is het wettelijk collegegeld 2026-2027?", "€ 2.694, volgens DUO, als je aan de voorwaarden voldoet."),
        ("Wat is instellingscollegegeld?", "Het tarief dat de instelling bepaalt als je niet aan de voorwaarden voor het wettelijk collegegeld voldoet; meestal hoger."),
        ("Is een tweede studie in de zorg goedkoper?", "Wie al een diploma van een bekostigde instelling heeft en voor het eerst onderwijs of gezondheidszorg studeert, betaalt volgens DUO wettelijk collegegeld."),
        ("Wat kost de verblijfsvergunning voor studie?", "€ 254 voor de eerste aanvraag en voor verlenging, volgens de IND."),
        ("Wie dient de aanvraag in?", "De instelling als erkend referent, niet de student."),
        ("Hoe lang geldt de vergunning?", "De duur van de studie plus 3 maanden, maximaal 5 jaar."),
        ("Wat is de voorwaarde voor verlenging?", "Minimaal 50% van de studiepunten per jaar."),
        ("Hoeveel mag ik werken?", "Maximaal 16 uur per week of alleen in de zomermaanden, met een UWV-vergunning."),
        ("Wat na mijn afstuderen?", "Je kunt een zoekjaar aanvragen (€ 254)."),
        ("Kan ik collegegeld lenen?", "Ja, via het collegegeldkrediet van DUO."),
        ("Waar vind ik de lijst van instellingen?", "In het openbare register Study op de site van de IND; het wordt maandelijks bijgewerkt."),
    ],
    related=[("/nl/articles/pre-master-schakeljaar-ects-credits.html", "Pre-master, master en studiepunten"), ("/nl/careers.html", "Stappenplan per beroep"), ("/nl/articles/ind-recognised-sponsor-work-permit-route.html", "Erkend referent en werkvergunning"), ("/nl/articles/uaf-study-work-programmes-refugees.html", "UAF-programma’s voor vluchtelingen"), ("/nl/articles/student-finance.html", "Studiefinanciering"), ("/nl/articles/health-insurance-newcomers.html", "Zorgverzekering"), ("/nl/organisations.html", "Organisaties die helpen")],
)
