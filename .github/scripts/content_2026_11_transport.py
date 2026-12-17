"""Guide: trains and public transport — NS tickets, OV-chipkaart, OVpay, bikes (AR + NL)."""
SLUG = "ns-train-ov-chipkaart-ovpay"
CATEGORY = {"ar": ("/categories/housing.html", "السكن والحياة اليومية"), "nl": ("/nl/categories/housing.html", "Wonen en dagelijks leven")}
VIDEOS = [("UeVX0GZfXWU", "شراء تذكرة قطار بين مدينتين في هولندا | Treinkaartje kopen"),
          ("-957CtFtHak", "تذكرة الدراجة في قطارات NS: ما الشروط؟ | Fietskaart Dal")]
VIDEO_DATES = {"UeVX0GZfXWU": "2024-06-21", "-957CtFtHak": "2024-09-12"}
SOURCES = [
    ("ovchip", "OV-chipkaart.nl — Reizen met de OV-chipkaart en de overstap naar OVpay", "https://www.ov-chipkaart.nl/reizen-met-de-ov-chipkaart"),
    ("ovchip-ovpay", "OV-chipkaart.nl — OVpay: het nieuwe in- en uitchecken", "https://www.ov-chipkaart.nl/ovpay"),
    ("ovpay", "OVpay — Home", "https://www.ovpay.nl/"),
    ("ovpay-card", "OVpay — Betaalpas", "https://www.ovpay.nl/betaalpas"),
    ("ovpay-switch", "OVpay — Overstaphulp", "https://www.ovpay.nl/overstaphulp"),
    ("bike", "NS — Fiets mee in de trein", "https://www.ns.nl/en/travel/on-the-train/bikes-on-the-train"),
    ("prices", "NS — Prijzen", "https://www.ns.nl/en/service-and-contact/payment/consumer-rates"),
]

AR = dict(
    seo_title="المواصلات في هولندا: تذاكر NS وOV-chipkaart وOVpay والدراجة",
    title="القطار والمواصلات في هولندا: تذاكر NS وOV-chipkaart وOVpay والدراجة في القطار",
    desc="دليل المواصلات في هولندا: الدفع بالبطاقة البنكية عبر OVpay، الفرق بين OV-chipkaart المجهولة والشخصية، تذكرة NS، والدراجة في القطار.",
    summary="تنتقل هولندا تدريجياً من OV-chipkaart إلى OVpay: يمكنك الآن تسجيل الدخول والخروج ببطاقتك البنكية أو هاتفك مباشرة. منذ 1 يوليو 2026 لم تعد تُباع OV-chipkaart المجهولة، لكن البطاقة الموجودة تعمل حالياً. إذا كان لديك اشتراك NS أو منتج سفر الطلاب فما زلت تحتاج OV-chipkaart حالياً. والدراجة العادية تحتاج Fietskaart Dal وتُمنع في ساعات الذروة أيام العمل.",
    sections=[
        ("ways", "طرق الدفع في المواصلات اليوم", "<p>تشرح صفحة <a href=\"#source-ovchip\">OV-chipkaart.nl</a> أن تقنية OV-chipkaart قديمة، وأن هولندا تنتقل تدريجياً إلى <strong>OVpay</strong>. يمكنك السفر اليوم بإحدى هذه الطرق:</p>\n<ul><li><strong>بطاقتك البنكية أو هاتفك أو ساعتك</strong> بالدفع اللاتلامسي عبر OVpay، دون شحن رصيد.</li><li><strong>OV-pas الجديدة</strong> من OVpay، وتشحنها من حساب OVpay لا من الآلة.</li><li><strong>OV-chipkaart الشخصية</strong>، ولا تزال مطلوبة حالياً لاشتراكات NS ومنتج سفر الطلاب.</li><li><strong>OV-chipkaart المجهولة</strong> إن كانت معك: لم تعد تُباع منذ 1 يوليو 2026، لكن يمكنك استخدامها حالياً.</li><li><strong>تذكرة إلكترونية</strong> من تطبيق NS لرحلة محددة.</li></ul>"),
        ("ovpay", "OVpay: الدخول والخروج ببطاقتك البنكية", "<p>بحسب <a href=\"#source-ovpay-card\">صفحة OVpay عن البطاقة البنكية</a> تسجّل الدخول والخروج بالبطاقة البنكية كما اعتدت: تقرّب البطاقة من القارئ وانتهى. يمكنك الاختيار بين البطاقة البنكية أو بطاقة الائتمان أو الهاتف أو الساعة الذكية، ولا تحتاج شحن رصيد.</p>\n<ul><li>استخدم <strong>نفس البطاقة أو نفس الجهاز</strong> للدخول والخروج. إذا دخلت بالهاتف وخرجت بالبطاقة البلاستيكية، يرى النظام وسيلتين مختلفتين.</li><li>لكل مسافر وسيلة دفع خاصة به؛ لا تسجّل دخول شخصين بنفس البطاقة.</li><li>أنشئ حساباً في OVpay (التطبيق أو الموقع) لترى رحلاتك وما دفعته. تساعدك <a href=\"#source-ovpay-switch\">أداة الانتقال</a> في معرفة إن كان وضعك يسمح بالانتقال الآن.</li><li>لإدارة بطاقتك البنكية أو حظرها عند الفقدان انظر <a href=\"/articles/ing-bank-app-card-guide.html\">دليل تطبيق ING</a>.</li></ul>"),
        ("chipcard", "OV-chipkaart: المجهولة والشخصية", "<p>البطاقة <strong>المجهولة</strong> للسفر من حين لآخر ولا تحتاج بيانات شخصية، ولا يمكن إضافة اشتراك عليها. البطاقة <strong>الشخصية</strong> للسفر المنتظم، وعليها تُحمَّل الاشتراكات ومنتجات السفر، ولها حساب تتابع منه رحلاتك، ويمكن شحنها يدوياً أو تلقائياً، كما تذكر <a href=\"#source-ovchip\">صفحة OV-chipkaart.nl</a>.</p>\n<p>إذا ضاعت البطاقة المجهولة أو انتهت صلاحيتها، تنتقل إلى OVpay بدلاً من شراء بطاقة جديدة.</p>"),
        ("ticket", "شراء تذكرة قطار من تطبيق NS", "<ol><li>نزّل تطبيق NS الرسمي، واختر محطة الانطلاق والوصول والوقت.</li><li>اختر الرحلة ثم التذكرة المناسبة (ذهاب فقط أو ذهاب وعودة، والدرجة).</li><li>ادفع داخل التطبيق، وستظهر التذكرة في قسم التذاكر مع رمز يُمسح عند البوابة.</li><li>تأكد أن الهاتف مشحون، فالتذكرة على الشاشة هي إثبات سفرك.</li></ol>\n<p>عرضنا شراء تذكرة بين مدينتين خطوة بخطوة في فيديو القناة. الأسعار الحالية تجدها في <a href=\"#source-prices\">قائمة أسعار NS</a>.</p>"),
        ("bike", "الدراجة في القطار", "<p>بحسب <a href=\"#source-bike\">صفحة NS عن الدراجة في القطار</a>:</p>\n<ul><li><strong>أيام العمل:</strong> مسموح فقط خارج الذروة، من 9:00 إلى 16:00، ومن 18:30 إلى 6:30.</li><li><strong>طوال اليوم:</strong> في عطلة نهاية الأسبوع، والعطل الرسمية (عدا يوم الملك)، وفي شهري يوليو وأغسطس.</li><li>تحتاج <strong>Fietskaart Dal</strong> بسعر <strong>8.50 يورو</strong> إضافة إلى تذكرتك، حتى في عطلة نهاية الأسبوع والصيف. إن أخذتها على OV-chipkaart للاستخدام الواحد من المحطة، تُضاف 1.60 يورو.</li><li>الدراجة القابلة للطي الصغيرة (مطوية بالكامل أقل من 45 × 86 × 80 سم) مجانية طوال اليوم.</li><li>دراجات الشحن والمقطورات ممنوعة.</li></ul>\n<p>اصعد من الأبواب التي عليها رمز الدراجة. إذا امتلأت أماكن الدراجات فانتظر القطار التالي.</p>"),
        ("tips", "نصائح لتجنب الغرامة والمصاريف الزائدة", "<ul><li>سجّل الدخول قبل الصعود والخروج بعد النزول، دائماً بنفس الوسيلة.</li><li>إذا نسيت الخروج، راجع حساب OVpay أو حساب OV-chipkaart الشخصية لترى الرحلة وما خُصم، واتبع تعليمات الجهة التي سافرت معها.</li><li>قبل رحلة طويلة أو دولية اشترِ تذكرتك مسبقاً.</li><li>للتنقل اليومي إلى العمل أو الدراسة قارن الاشتراكات في <a href=\"#source-prices\">صفحة الأسعار</a> قبل الاعتماد على الدفع الفردي.</li><li>للطلاب: منتج السفر الطلابي (studentenreisproduct) جزء من التمويل الدراسي، انظر <a href=\"/articles/student-finance.html\">دليل التمويل الدراسي</a>.</li><li>رسالة تطلب دفع غرامة أو تعدك باسترداد مال عبر رابط؟ تحقق بنفسك في التطبيق الرسمي، وراجع <a href=\"/articles/scams-phishing-netherlands.html\">دليل الاحتيال والتصيّد</a>.</li></ul>"),
        ("checklist", "قائمة سريعة", "<ul><li>وسيلة دفع لاتلامسية جاهزة (بطاقة بنكية أو هاتف) أو بطاقة شخصية فيها رصيد.</li><li>نفس الوسيلة للدخول والخروج.</li><li>حساب OVpay أو OV-chipkaart لمتابعة الرحلات.</li><li>Fietskaart Dal للدراجة، وخارج ساعات الذروة.</li></ul>"),
    ],
    faq=[
        ("هل يمكنني ركوب القطار ببطاقتي البنكية؟", "نعم عبر OVpay: تسجّل الدخول والخروج ببطاقتك البنكية أو هاتفك أو ساعتك دون شحن رصيد."),
        ("هل ما زالت OV-chipkaart المجهولة تعمل؟", "لم تعد تُباع منذ 1 يوليو 2026، لكن يمكنك استخدام البطاقة الموجودة معك حالياً. إذا ضاعت أو انتهت صلاحيتها تنتقل إلى OVpay."),
        ("لدي اشتراك NS، هل أنتقل إلى OVpay؟", "حالياً لا: من لديه اشتراك NS أو منتج سفر الطلاب ما زال يحتاج OV-chipkaart، بحسب OV-chipkaart.nl."),
        ("كم سعر تذكرة الدراجة؟", "Fietskaart Dal بسعر 8.50 يورو بحسب صفحة NS، إضافة إلى تذكرتك العادية."),
        ("هل أستطيع أخذ الدراجة في الصباح الباكر؟", "في أيام العمل لا بين 6:30 و9:00 ولا بين 16:00 و18:30. في عطلة نهاية الأسبوع ويوليو وأغسطس مسموح طوال اليوم."),
    ],
    related=[("/articles/bsn-municipality-registration.html", "التسجيل في البلدية والحصول على BSN"), ("/articles/ing-bank-app-card-guide.html", "تطبيق ING وبطاقة البنك"), ("/articles/student-finance.html", "تمويل الدراسة DUO"), ("/articles/trending-jobs-2026.html", "أكثر المهن المطلوبة في هولندا")],
)

NL = dict(
    seo_title="Trein en ov: NS-kaartje, OV-chipkaart, OVpay en fiets mee",
    title="Trein en ov in Nederland: NS-kaartjes, OV-chipkaart, OVpay en de fiets in de trein",
    desc="Ov-gids: inchecken met je betaalpas via OVpay, anonieme of persoonlijke OV-chipkaart, een NS-kaartje kopen en de regels voor de Fietskaart Dal.",
    summary="Nederland stapt geleidelijk over van de OV-chipkaart naar OVpay: je checkt nu al in en uit met je betaalpas of telefoon. Sinds 1 juli 2026 is de anonieme OV-chipkaart niet meer te koop; een bestaande kaart werkt voorlopig nog. Heb je een NS-abonnement of studentenreisproduct, dan heb je voorlopig nog je OV-chipkaart nodig. Een gewone fiets vraagt een Fietskaart Dal en mag op werkdagen niet mee in de spits.",
    sections=[
        ("ways", "Zo betaal je vandaag in het ov", "<p>Volgens <a href=\"#source-ovchip\">OV-chipkaart.nl</a> is de techniek van de OV-chipkaart verouderd en stapt Nederland geleidelijk over op <strong>OVpay</strong>. Je kunt nu reizen met:</p>\n<ul><li><strong>je betaalpas, telefoon of smartwatch</strong>, contactloos via OVpay, zonder saldo te laden;</li><li><strong>de nieuwe OV-pas</strong> van OVpay, die je via je OVpay-account oplaadt;</li><li><strong>een persoonlijke OV-chipkaart</strong>, voorlopig nog nodig voor NS-abonnementen en het studentenreisproduct;</li><li><strong>een anonieme OV-chipkaart</strong> als je die al hebt: sinds 1 juli 2026 niet meer te koop, maar voorlopig nog te gebruiken;</li><li><strong>een e-ticket</strong> in de NS-app voor een bepaalde reis.</li></ul>"),
        ("ovpay", "OVpay: in- en uitchecken met je betaalpas", "<p>Volgens <a href=\"#source-ovpay-card\">OVpay — Betaalpas</a> check je met je betaalpas in en uit zoals je gewend bent: pas tegen de kaartlezer en klaar. Je kiest zelf: betaalpas, creditcard, telefoon of smartwatch. Opladen is niet nodig.</p>\n<ul><li>Gebruik <strong>dezelfde pas of hetzelfde apparaat</strong> om in en uit te checken. Inchecken met je telefoon en uitchecken met de fysieke pas zijn voor het systeem twee verschillende betaalmiddelen.</li><li>Iedere reiziger checkt in met een eigen betaalmiddel.</li><li>Maak een OVpay-account (app of website) om je reizen en betalingen te zien. De <a href=\"#source-ovpay-switch\">overstaphulp</a> laat zien of jij nu al kunt overstappen.</li><li>Je betaalpas beheren of blokkeren bij verlies: zie de <a href=\"/nl/articles/ing-bank-app-card-guide.html\">ING App-gids</a>.</li></ul>"),
        ("chipcard", "OV-chipkaart: anoniem of persoonlijk", "<p>De <strong>anonieme</strong> kaart is voor af en toe reizen, zonder persoonsgegevens en zonder abonnementen. De <strong>persoonlijke</strong> kaart is voor regelmatig reizen, met abonnementen en reisproducten, een account met inzicht in je reizen en handmatig of automatisch opladen, aldus <a href=\"#source-ovchip\">OV-chipkaart.nl</a>.</p>\n<p>Is je anonieme kaart kwijt of verlopen, dan stap je over op OVpay in plaats van een nieuwe kaart te kopen.</p>"),
        ("ticket", "Een treinkaartje kopen in de NS-app", "<ol><li>Installeer de officiële NS-app en kies vertrek, bestemming en tijd.</li><li>Kies de reis en het juiste kaartje (enkele reis of retour, klasse).</li><li>Betaal in de app; het kaartje verschijnt bij je tickets met een code voor de poort.</li><li>Zorg dat je telefoon is opgeladen: het kaartje op je scherm is je vervoerbewijs.</li></ol>\n<p>In de video op ons kanaal laten we stap voor stap zien hoe je een kaartje tussen twee steden koopt. Actuele prijzen staan in de <a href=\"#source-prices\">NS-prijzen</a>.</p>"),
        ("bike", "De fiets in de trein", "<p>Volgens <a href=\"#source-bike\">NS — Fiets mee in de trein</a>:</p>\n<ul><li><strong>Werkdagen:</strong> alleen buiten de spits, van 9.00 tot 16.00 uur en van 18.30 tot 6.30 uur.</li><li><strong>De hele dag:</strong> in het weekend, op feestdagen (behalve Koningsdag) en in juli en augustus.</li><li>Je hebt een <strong>Fietskaart Dal</strong> van <strong>€ 8,50</strong> nodig naast je eigen kaartje, ook in het weekend en in de zomer. Haal je hem op het station op een OV-chipkaart voor eenmalig gebruik, dan komt er € 1,60 bij.</li><li>Een kleine vouwfiets (helemaal ingeklapt kleiner dan 45 × 86 × 80 cm) mag de hele dag gratis mee.</li><li>Bakfietsen en fietskarren mogen niet mee.</li></ul>\n<p>Stap in bij de deuren met het fietssymbool. Zijn de fietsplekken vol, wacht dan op de volgende trein.</p>"),
        ("tips", "Tips om boetes en extra kosten te voorkomen", "<ul><li>Check in vóór het instappen en uit na het uitstappen, altijd met hetzelfde betaalmiddel.</li><li>Vergeten uit te checken? Bekijk je reis in je OVpay- of OV-chipkaartaccount en volg de instructies van de vervoerder.</li><li>Koop voor een lange of internationale reis je kaartje vooraf.</li><li>Reis je dagelijks naar werk of studie, vergelijk dan de abonnementen in de <a href=\"#source-prices\">prijzenlijst</a>.</li><li>Student? Het studentenreisproduct hoort bij je studiefinanciering: zie <a href=\"/nl/articles/student-finance.html\">Studiefinanciering</a>.</li><li>Een bericht met een link om een boete te betalen of geld terug te krijgen? Controleer het zelf in de officiële app en lees <a href=\"/nl/articles/scams-phishing-netherlands.html\">Oplichting en phishing herkennen</a>.</li></ul>"),
        ("checklist", "Korte checklist", "<ul><li>Contactloos betaalmiddel klaar (betaalpas of telefoon) of een persoonlijke kaart met saldo.</li><li>Hetzelfde betaalmiddel voor in- en uitchecken.</li><li>Een OVpay- of OV-chipkaartaccount om je reizen te zien.</li><li>Fietskaart Dal voor de fiets, buiten de spits.</li></ul>"),
    ],
    faq=[
        ("Kan ik met mijn betaalpas met de trein?", "Ja, via OVpay check je in en uit met je betaalpas, telefoon of smartwatch, zonder saldo te laden."),
        ("Werkt de anonieme OV-chipkaart nog?", "Hij is sinds 1 juli 2026 niet meer te koop, maar een bestaande kaart kun je voorlopig gebruiken. Is hij kwijt of verlopen, dan stap je over op OVpay."),
        ("Ik heb een NS-abonnement. Moet ik overstappen op OVpay?", "Voorlopig niet: met een NS-abonnement of studentenreisproduct heb je nog je OV-chipkaart nodig, volgens OV-chipkaart.nl."),
        ("Wat kost een fietskaartje?", "De Fietskaart Dal kost € 8,50 volgens NS, naast je gewone kaartje."),
        ("Mag mijn fiets 's ochtends vroeg mee?", "Op werkdagen niet tussen 6.30 en 9.00 uur en niet tussen 16.00 en 18.30 uur. In het weekend en in juli en augustus de hele dag wel."),
    ],
    related=[("/nl/articles/bsn-municipality-registration.html", "Inschrijven bij de gemeente en BSN"), ("/nl/articles/ing-bank-app-card-guide.html", "ING App en betaalpas"), ("/nl/articles/student-finance.html", "Studiefinanciering DUO"), ("/nl/articles/trending-jobs-2026.html", "Gevraagde beroepen in Nederland")],
)

#deepen-2026-12-17 (NS, OV-chipkaart.nl and OVpay pages re-read 17-12-2026)
_i = [x[0] for x in AR["sections"]].index("checklist")
AR["sections"][_i:_i] = [
 ("nsprices", "أسعار NS سارية حتى 1 يونيو 2027", "<p>هذه أسعار من <a href=\"#source-prices\">قائمة أسعار NS</a>، وتقول NS إنها سارية <strong>حتى 1 يونيو 2027</strong>، وتنطبق على OV-chipkaart وعلى OV-pas:</p><div class=\"table-scroll\"><table><thead><tr><th>المنتج</th><th>السعر</th></tr></thead><tbody>"
  "<tr><td>تذكرة جماعية (Group ticket)</td><td>38.50 يورو للمجموعة من شخصين أو 3، ثم 4.50 يورو لكل شخص من الرابع حتى السابع</td></tr>"
  "<tr><td>Fietskaart Dal (الدراجة خارج الذروة)</td><td>8.50 يورو*</td></tr>"
  "<tr><td>تذكرة كلب ليوم واحد</td><td>3.70 يورو*</td></tr>"
  "<tr><td>Railrunner</td><td>2.50 يورو*</td></tr>"
  "<tr><td>NS Flex Basis</td><td>0 يورو شهرياً، و10 يورو مرة واحدة</td></tr>"
  "<tr><td>NS Flex Dal Voordeel</td><td>6.35 يورو شهرياً (مجاني لعمر 12 إلى 17)</td></tr>"
  "<tr><td>NS Flex Weekend Vrij (الدرجة الثانية)</td><td>39.50 يورو شهرياً دون خصم خارج الذروة، أو 43.50 معه</td></tr>"
  "<tr><td>NS Flex Dal Vrij (الدرجة الثانية)</td><td>127.95 يورو شهرياً</td></tr>"
  "<tr><td>NS Flex Altijd Vrij (الدرجة الثانية)</td><td>399.95 يورو شهرياً</td></tr>"
  "<tr><td>Kids Vrij</td><td>0 يورو شهرياً، ويحتاج OV-chipkaart شخصية</td></tr></tbody></table></div>"
  "<p>* إن اشتريتها تذكرةً ورقية من آلة NS أو من مكتب التذاكر تُضاف 1.60 يورو. سعر الرحلة العادية يختلف حسب المسار؛ تراه في مخطط الرحلات أو تطبيق NS.</p>"),
 ("bike2", "الدراجة: تفاصيل إضافية", "<ul><li>كل مسافر يأخذ <strong>دراجة واحدة</strong>.</li><li>الدراجة الترادفية وثلاثية العجلات والدراجة المستلقية لذوي الحركة المحدودة مجانية طوال اليوم، إن استوفت شروط وسائل المساعدة على الحركة.</li><li>السكوتر الكهربائي يُعامل كحقيبة يد، ضمن شروط NS العامة للمسافرين (AVR-NS).</li><li><strong>لا دراجات في حافلة NS.</strong></li><li>بديل: <strong>OV-fiets</strong> في أكثر من 300 موقع؛ باشتراك مجاني واحد تستأجر حتى دراجتين معاً. وفي كثير من المحطات الكبيرة تركن دراجتك <strong>مجاناً أول 24 ساعة</strong> في موقف مراقَب.</li></ul>"),
 ("ovpay2", "OVpay: أخطاء تكلّفك مالاً", "<ul><li><strong>لا تقرّب المحفظة كلها من القارئ</strong> إن كان فيها OV-chipkaart وبطاقة بنكية معاً، فقد تسجّل الدخول مرتين. إن حدث ذلك صحّحه بنفسك على zelfregelen.ovpay.nl.</li><li>تأكد أن في حسابك البنكي <strong>مالاً كافياً</strong>.</li><li>للدخول والخروج بالهاتف دون فتح قفله، فعّل إعداد <strong>Express</strong> في المحفظة (Wallet).</li><li>يمكن الآن إضافة <strong>خصم العمر (leeftijdskorting)</strong> في تطبيق OVpay.</li><li>تعمل OVpay مع كل البنوك الهولندية الكبيرة، ولا تحتاج تسجيلاً مسبقاً.</li><li>رصيد <strong>OV-pas</strong> الجديدة تشحنه من حسابك في OVpay، لا من الآلة. حالياً لا يمكن شراء OV-pas بباركود أو شحنها في محلات Primera، لكن يمكن شحنها عبر ovpay.nl.</li><li>قبل الانتقال من OV-chipkaart جهّز رقم البطاقة وتاريخ انتهائها لأداة الانتقال. <strong>الاشتراكات ومنتجات السفر لا تُنقل أو تُوقف تلقائياً دائماً</strong>؛ أحياناً عليك أن تفعل ذلك بنفسك.</li></ul>"),
 ("examples", "أمثلة توضيحية", "<p><strong>أمثلة توضيحية وليست حالات أشخاص حقيقيين.</strong> الأسعار من قائمة NS السارية حتى 1 يونيو 2027.</p><ul>"
  "<li><strong>رحلة عائلية بالقطار لـ5 أشخاص:</strong> تذكرة جماعية: 38.50 يورو لأول 3 أشخاص + 4.50 × 2 = <strong>47.50 يورو</strong> للمجموعة كلها.</li>"
  "<li><strong>أخذ الدراجة يوم السبت:</strong> تحتاج Fietskaart Dal حتى في عطلة نهاية الأسبوع: 8.50 يورو في التطبيق، أو 10.10 يورو إن اشتريتها ورقية من الآلة (8.50 + 1.60).</li>"
  "<li><strong>ابنك عمره 15 ويسافر خارج الذروة:</strong> اشتراك NS Flex Dal Voordeel مجاني له (لعمر 12 إلى 17)، بدل 6.35 يورو شهرياً.</li>"
  "<li><strong>في محفظتك OV-chipkaart وبطاقة بنكية:</strong> قرّبت المحفظة من القارئ فسُجّل دخولان. صحّح الرحلة على zelfregelen.ovpay.nl، وفي المرة القادمة أخرج البطاقة التي تريدها فقط.</li>"
  "<li><strong>طالب معه منتج السفر الطلابي:</strong> يبقى على OV-chipkaart الآن، كما تقول OV-chipkaart.nl وأداة الانتقال، حتى يصبح الانتقال ممكناً لوضعه.</li>"
  "<li><strong>دراجة قابلة للطي صغيرة:</strong> إن كانت مطوية بالكامل أصغر من 45 × 86 × 80 سم فهي مجانية طوال اليوم، ويُفضَّل وضعها في مكان الحقائب.</li></ul>"),
]
AR["faq"] += [
 ("حتى متى أسعار NS الحالية سارية؟", "تقول NS إن قائمة الأسعار الحالية سارية حتى 1 يونيو 2027."),
 ("كم تكلف التذكرة الجماعية؟", "38.50 يورو لشخصين أو 3 معاً، ثم 4.50 يورو لكل شخص إضافي من الرابع حتى السابع."),
 ("لماذا دفعت 1.60 يورو إضافية؟", "لأنك اشتريت المنتج (مثل Fietskaart Dal) تذكرةً ورقية من الآلة أو المكتب. في التطبيق أو أونلاين لا تُضاف هذه الرسوم."),
 ("هل يسافر أولادي المراهقون أرخص؟", "اشتراك NS Flex Dal Voordeel مجاني لعمر 12 إلى 17. وKids Vrij بـ0 يورو شهرياً، لكنه يحتاج OV-chipkaart شخصية."),
 ("سُجّل علي دخولان، ماذا أفعل؟", "غالباً لأن OV-chipkaart والبطاقة البنكية كانتا معاً في المحفظة. صحّح الرحلة بنفسك على zelfregelen.ovpay.nl."),
 ("هل أحتاج التسجيل في OVpay قبل السفر بالبطاقة البنكية؟", "لا. بحسب OVpay لا تحتاج تسجيلاً ولا تفعيلاً مسبقاً، وتعمل مع كل البنوك الهولندية الكبيرة. الحساب مفيد لرؤية الرحلات والتصحيح."),
 ("هل يمكن الدخول بالهاتف دون فتح قفله؟", "نعم، إن فعّلت إعداد Express في المحفظة (Wallet) على هاتفك."),
 ("هل يمكن أخذ الدراجة في حافلة NS؟", "لا. بحسب NS لا يوجد مكان للدراجات في حافلة NS."),
 ("هل يمكنني ركن دراجتي في المحطة؟", "في كثير من المحطات الكبيرة، الركن في الموقف المراقَب مجاني أول 24 ساعة. أو استأجر OV-fiets من أكثر من 300 موقع."),
 ("انتقلت إلى OVpay، هل نُقل اشتراكي تلقائياً؟", "ليس دائماً. بحسب OVpay لا تُنقل الاشتراكات ومنتجات السفر أو تُوقف تلقائياً دائماً، فاتبع الخطة الشخصية من أداة الانتقال."),
]
_i = [x[0] for x in NL["sections"]].index("checklist")
NL["sections"][_i:_i] = [
 ("nsprices", "NS-prijzen geldig tot 1 juni 2027", "<p>Deze prijzen komen uit de <a href=\"#source-prices\">NS-prijslijst</a>. Volgens NS gelden ze <strong>tot 1 juni 2027</strong>, voor de OV-chipkaart en de OV-pas:</p><div class=\"table-scroll\"><table><thead><tr><th>Product</th><th>Prijs</th></tr></thead><tbody>"
  "<tr><td>Groepsticket (Group ticket)</td><td>€ 38,50 voor 2 of 3 personen samen, daarna € 4,50 per persoon voor persoon 4 tot en met 7</td></tr>"
  "<tr><td>Fietskaart Dal</td><td>€ 8,50*</td></tr>"
  "<tr><td>Dagkaart hond</td><td>€ 3,70*</td></tr>"
  "<tr><td>Railrunner</td><td>€ 2,50*</td></tr>"
  "<tr><td>NS Flex Basis</td><td>€ 0 per maand + eenmalig € 10</td></tr>"
  "<tr><td>NS Flex Dal Voordeel</td><td>€ 6,35 per maand (jongeren van 12 tot 17 betalen niets)</td></tr>"
  "<tr><td>NS Flex Weekend Vrij (2e klas)</td><td>€ 39,50 per maand zonder daluurkorting, € 43,50 met</td></tr>"
  "<tr><td>NS Flex Dal Vrij (2e klas)</td><td>€ 127,95 per maand</td></tr>"
  "<tr><td>NS Flex Altijd Vrij (2e klas)</td><td>€ 399,95 per maand</td></tr>"
  "<tr><td>Kids Vrij</td><td>€ 0 per maand; persoonlijke OV-chipkaart nodig</td></tr></tbody></table></div>"
  "<p>* Koop je het als papieren kaartje bij een NS-automaat of servicebalie, dan betaal je € 1,60 extra. De prijs van een gewone reis hangt af van je route; die zie je in de reisplanner of de NS-app.</p>"),
 ("bike2", "Fiets: nog meer regels", "<ul><li>Elke reiziger mag <strong>één fiets</strong> meenemen.</li><li>Tandems, driewielers en ligfietsen voor reizigers met een beperking mogen de hele dag gratis mee, als ze aan de voorwaarden voor mobiliteitshulpmiddelen voldoen.</li><li>Een e-step geldt als handbagage, binnen de AVR-NS.</li><li><strong>In de NS-bus mogen geen fietsen mee.</strong></li><li>Alternatief: de <strong>OV-fiets</strong> op meer dan 300 locaties; met één gratis abonnement huur je tot 2 fietsen tegelijk. Bij veel grote stations stal je je eigen fiets de <strong>eerste 24 uur gratis</strong> in een bewaakte stalling.</li></ul>"),
 ("ovpay2", "OVpay: fouten die geld kosten", "<ul><li><strong>Houd niet je hele portemonnee tegen de kaartlezer</strong> als daar een OV-chipkaart én een betaalpas in zitten: dan check je misschien 2 keer in. Per ongeluk gebeurd? Pas het zelf aan op zelfregelen.ovpay.nl.</li><li>Zorg dat er altijd <strong>genoeg geld op je rekening</strong> staat.</li><li>In- en uitchecken zonder te ontgrendelen? Zet de <strong>Express-instelling</strong> van je Wallet aan.</li><li>Je kunt nu ook <strong>leeftijdskorting</strong> toevoegen in de OVpay-app.</li><li>OVpay werkt met alle grote Nederlandse banken; vooraf aanmelden is niet nodig.</li><li>Saldo op de nieuwe <strong>OV-pas</strong> laad je via je OVpay-account, niet meer bij de automaat. Bij Primera kun je tijdelijk geen OV-pas met barcode kopen of opladen; opladen kan wel via ovpay.nl.</li><li>Houd voor de overstaphulp je OV-chipkaartnummer en de einddatum van je kaart bij de hand. <strong>Abonnementen en reisproducten worden niet altijd automatisch overgezet of stopgezet</strong>; soms moet je dat zelf doen.</li></ul>"),
 ("examples", "Voorbeelden", "<p><strong>Illustratief, geen echte personen.</strong> Prijzen uit de NS-prijslijst die geldt tot 1 juni 2027.</p><ul>"
  "<li><strong>Treinuitje met 5 personen:</strong> groepsticket: € 38,50 voor de eerste 3 + 2 × € 4,50 = <strong>€ 47,50</strong> voor de hele groep.</li>"
  "<li><strong>Op zaterdag je fiets mee:</strong> ook in het weekend heb je een Fietskaart Dal nodig: € 8,50 in de app, of € 10,10 als papieren kaartje bij de automaat (€ 8,50 + € 1,60).</li>"
  "<li><strong>Je kind van 15 reist in de daluren:</strong> NS Flex Dal Voordeel is gratis voor 12 tot 17 jaar, in plaats van € 6,35 per maand.</li>"
  "<li><strong>OV-chipkaart en betaalpas samen in je portemonnee:</strong> twee keer ingecheckt. Pas de reis aan op zelfregelen.ovpay.nl en houd voortaan alleen de pas die je wilt gebruiken tegen de lezer.</li>"
  "<li><strong>Student met een studentenreisproduct:</strong> blijft voorlopig met de OV-chipkaart reizen, zoals OV-chipkaart.nl en de overstaphulp aangeven, tot overstappen voor die situatie mogelijk is.</li>"
  "<li><strong>Kleine vouwfiets:</strong> helemaal opgevouwen kleiner dan 45 × 86 × 80 cm? Dan gratis de hele dag mee, het liefst in de bagageruimte.</li></ul>"),
]
NL["faq"] += [
 ("Tot wanneer gelden de huidige NS-prijzen?", "Volgens NS geldt de huidige prijslijst tot 1 juni 2027."),
 ("Wat kost een groepsticket?", "€ 38,50 voor 2 of 3 personen samen, en € 4,50 voor elke extra persoon van de 4e tot en met de 7e."),
 ("Waarom betaalde ik € 1,60 extra?", "Omdat je het product (bijvoorbeeld een Fietskaart Dal) als papieren kaartje bij de automaat of servicebalie kocht. Online of in de app betaal je die toeslag niet."),
 ("Reizen mijn tieners goedkoper?", "NS Flex Dal Voordeel is gratis voor 12 tot 17 jaar. Kids Vrij kost € 0 per maand, maar daarvoor is een persoonlijke OV-chipkaart nodig."),
 ("Ik ben twee keer ingecheckt. Wat nu?", "Meestal omdat je OV-chipkaart en betaalpas samen in je portemonnee zaten. Pas de reis zelf aan op zelfregelen.ovpay.nl."),
 ("Moet ik me aanmelden voor OVpay voordat ik met mijn betaalpas reis?", "Nee. Volgens OVpay hoef je je nergens voor aan te melden, en het werkt met alle grote Nederlandse banken. Een account is handig om je reizen te zien en aan te passen."),
 ("Kan ik inchecken met mijn telefoon zonder te ontgrendelen?", "Ja, als je de Express-instelling van je Wallet aanzet."),
 ("Mag mijn fiets mee in de NS-bus?", "Nee. Volgens NS is er in de NS-bus geen plek voor fietsen."),
 ("Kan ik mijn fiets bij het station stallen?", "Bij veel grote stations is een bewaakte stalling de eerste 24 uur gratis. Of huur een OV-fiets op meer dan 300 locaties."),
 ("Ik ben overgestapt op OVpay. Is mijn abonnement automatisch mee?", "Niet altijd. Volgens OVpay worden abonnementen en reisproducten niet altijd automatisch overgezet of stopgezet; volg het persoonlijke stappenplan van de overstaphulp."),
]
