"""Guide: cancelling internet / phone / TV subscriptions and returning equipment (AR + NL)."""
SLUG = "internet-phone-contract-cancel"
CATEGORY = {"ar": ("/categories/housing.html", "السكن والحياة اليومية"), "nl": ("/nl/categories/housing.html", "Wonen en dagelijks leven")}
VIDEOS = [("uyEeEzxhsh8", "إلغاء اشتراك إنترنت KPN في هولندا أونلاين | KPN internet opzeggen"),
          ("c8TiWKUVoNQ", "إرجاع راوتر الإنترنت في هولندا: KPN وOdido وZiggo | Modem terugsturen"),
          ("hVXmL_MESUs", "تطبيق Odido: تعديل باقة البيانات ومراجعة التكاليف | Odido-app")]
VIDEO_DATES = {"uyEeEzxhsh8": "2026-05-03", "c8TiWKUVoNQ": "2026-06-08", "hVXmL_MESUs": "2025-09-27"}
SOURCES = [
    ("telecom", "ACM ConsuWijzer — Telecomabonnement opzeggen", "https://consument.acm.nl/telefoon-internet-en-televisie/abonnementen/wanneer-abonnement-opzeggen"),
    ("cancel", "ACM ConsuWijzer — Abonnement opzeggen", "https://consument.acm.nl/aankoop-dienst-annuleren/abonnement-opzeggen"),
    ("letter", "ACM ConsuWijzer — Voorbeeldbrief abonnement opzeggen", "https://consument.acm.nl/voorbeeldbrieven/aankoop-dienst-annuleren/voorbeeldbrief-abonnement-opzeggen"),
    ("services", "ACM ConsuWijzer — Pas op voor opzegdiensten", "https://consument.acm.nl/opzeggen"),
    ("change", "ACM ConsuWijzer — Aanbieder verandert prijzen of voorwaarden", "https://consument.acm.nl/telefoon-internet-en-televisie/abonnementen/aanbieder-verandert-prijzen-of-algemene-voorwaarden"),
    ("fiber", "ACM ConsuWijzer — Glasvezelcontract afsluiten of opzeggen", "https://consument.acm.nl/telefoon-internet-en-televisie/abonnementen-en-diensten/glasvezel-contract-afgesloten"),
]

AR = dict(
    seo_title="إلغاء اشتراك الإنترنت أو الهاتف في هولندا: الموعد وإرجاع الراوتر",
    title="إلغاء اشتراك الإنترنت أو الهاتف في هولندا: مدة العقد وموعد الإلغاء وإرجاع الراوتر",
    desc="متى تستطيع إلغاء اشتراك الإنترنت أو الهاتف أو التلفاز في هولندا دون تكلفة؟ مدة الإشعار، الإلغاء المبكر، الانتقال لبيت جديد، وإرجاع الراوتر، بحسب ACM ConsuWijzer.",
    summary="بعد انتهاء المدة الثابتة للعقد (سنة أو سنتان غالباً) تستطيع الإلغاء مجاناً في أي وقت، ومدة الإشعار شهر واحد كحد أقصى تبدأ من يوم الإلغاء. الإلغاء قبل نهاية المدة يكلّف عادةً باقي الأشهر. ألغِ بنفسك كتابياً أو بنفس الطريقة التي اشتركت بها، واطلب تأكيداً، ثم أرجع الراوتر وأجهزة الشركة واحتفظ بإيصال الإرسال.",
    sections=[
        ("term", "اعرف نوع عقدك أولاً", "<p>بحسب <a href=\"#source-telecom\">صفحة ACM ConsuWijzer عن إلغاء اشتراكات الاتصالات</a> تكون العقود غالباً لسنة أو سنتين، وبعضها يمكن إلغاؤه في أي وقت. لا يجوز أن يربطك المزوّد أكثر من سنتين. ابحث في عقدك أو في حسابك على موقع الشركة عن تاريخ نهاية المدة الثابتة.</p>\n<p>إضافة خدمة جديدة من نفس الشركة أثناء العقد (مثل خط هاتف إضافي) لا تغيّر تاريخ نهاية عقدك الحالي، كما تذكر الصفحة نفسها.</p>\n<p>وإذا اتصل بك أحد يعرض «تخفيضاً» يحتاج بياناتك أو تمديد العقد، فاطلب العرض مكتوباً أولاً؛ انظر <a href=\"/articles/scams-phishing-netherlands.html\">دليل الاحتيال والتصيّد</a>.</p>"),
        ("after", "بعد نهاية المدة: إلغاء مجاني بإشعار شهر", "<p>بعد انتهاء المدة الثابتة يمكنك الإلغاء مجاناً في أي يوم، ومدة الإشعار <strong>شهر واحد كحد أقصى</strong> تبدأ من يوم الإلغاء. إذا لم تلغِ يستمر الاشتراك تلقائياً، ويبقى بإمكانك الإلغاء لاحقاً بنفس الإشعار.</p>\n<p>قبل نهاية المدة بشهر على الأقل يجب أن يخبرك المزوّد ويعرض عليك أرخص أسعاره الحالية. أنت غير ملزم بالقبول، وقبول العرض يبدأ غالباً عقداً جديداً لسنة أو سنتين.</p>"),
        ("early", "الإلغاء قبل نهاية المدة", "<p>الإلغاء المبكر ليس مجانياً في العادة: قد تدفع باقي أشهر العقد، أو ثمن جهاز (هاتف مثلاً) حصلت عليه مع الاشتراك. المبالغ الدقيقة مكتوبة في عقدك.</p>\n<p>إذا رفع المزوّد السعر أو غيّر الشروط أثناء العقد، فهناك قواعد خاصة تشرحها صفحة <a href=\"#source-change\">تغيير الأسعار أو الشروط</a>، وقد تمنحك حق الإلغاء في بعض الحالات.</p>\n<p>لعقود الكهرباء والغاز قواعد إلغاء وغرامات مختلفة؛ انظر <a href=\"/articles/energy-contracts-saving-2026.html\">دليل عقود الطاقة</a>.</p>"),
        ("how", "كيف تلغي بالطريقة الصحيحة", "<ol><li>ألغِ كتابياً على الأقل: رسالة، أو نموذج على الموقع، أو بريد إلكتروني. ويجب أن تستطيع الإلغاء بنفس الطريقة التي اشتركت بها؛ فإن اشتركت أونلاين فلك أن تلغي أونلاين.</li><li>استخدم <a href=\"#source-letter\">نموذج رسالة الإلغاء</a> من ACM إن أردت صياغة جاهزة.</li><li>اطلب تأكيد الإلغاء بالبريد أو برسالة. إذا لم يصلك تأكيد، فكّر في رسالة مسجّلة (<span lang=\"nl\">aangetekende brief</span>) كإثبات.</li><li>دوّن تاريخ الإلغاء وآخر يوم للخدمة.</li></ol>\n<p>لا تحتاج شركة «خدمة إلغاء» تأخذ أجراً؛ تحذّر ACM منها في صفحة <a href=\"#source-services\">الإلغاء تفعله بنفسك</a>.</p>"),
        ("equipment", "إرجاع الراوتر والأجهزة", "<p>الراوتر وجهاز التلفاز غالباً ملك للشركة ويجب إرجاعه بعد الإلغاء. تعليمات الإرجاع تأتيك من المزوّد نفسه (KPN أو Odido أو Ziggo وغيرها)، وعادةً مع ملصق أو رمز إرسال. شرحنا الطريقة في فيديو القناة.</p>\n<ul><li>أرجع كل القطع التي استلمتها: الراوتر، والمحوّل، وجهاز التلفاز، والريموت إن وُجد.</li><li>صوّر الجهاز والطرد قبل الإرسال.</li><li>احتفظ بإيصال الإرسال ورقم التتبع حتى يصلك تأكيد الاستلام. قد تُحسب عليك تكلفة إن لم يصل الجهاز.</li></ul>"),
        ("moving", "إذا انتقلت إلى بيت جديد", "<p>الانتقال لا يلغي العقد تلقائياً. بعض الشركات تطالب بباقي الأشهر، وبعضها لديها ترتيب انتقال يسمح بإنهاء العقد أو نقله إلى العنوان الجديد. راجع شروط شركتك قبل الانتقال، ولا تنسَ <a href=\"/articles/change-address-netherlands.html\">تغيير عنوانك لدى الجهات الأخرى</a>.</p>\n<p>لعقود الألياف الضوئية قواعد إضافية تشرحها صفحة <a href=\"#source-fiber\">عقد الألياف الضوئية</a>.</p>"),
        ("complaint", "إذا رفضت الشركة أو طالبتك بمبلغ خاطئ", "<p>أرسل رسالة أو بريداً إلكترونياً تشرح فيه المشكلة، واطلب حلاً حتى تاريخ محدد، واذكر خطوتك التالية إن لم يأتِ الحل. احتفظ بنسخ كل الرسائل وتأكيد الإلغاء وإيصال إرجاع الجهاز.</p>\n<p>إن لم تُحل المشكلة، يقدّم Juridisch Loket نصيحة مجانية لذوي الدخل المحدود؛ انظر <a href=\"/articles/legal-aid-lawyer-toevoeging.html\">دليل المساعدة القانونية</a>.</p>"),
        ("checklist", "قائمة سريعة قبل الإلغاء", "<ul><li>تاريخ نهاية المدة الثابتة معروف.</li><li>الإلغاء مكتوب، ومعك تأكيد منه.</li><li>آخر يوم للخدمة مسجّل عندك، وبديل الإنترنت جاهز إن احتجت.</li><li>الأجهزة أُرجعت بإيصال ورقم تتبع.</li><li>آخر فاتورة راجعتها بعد انتهاء الخدمة.</li></ul>"),
    ],
    faq=[
        ("كم مدة الإشعار بعد انتهاء العقد؟", "شهر واحد كحد أقصى، يبدأ من يوم الإلغاء، بحسب ACM ConsuWijzer."),
        ("هل أدفع إذا ألغيت قبل نهاية السنة؟", "غالباً نعم: باقي أشهر العقد أو ثمن جهاز مرتبط بالاشتراك. المبلغ في عقدك."),
        ("هل يمكنني الإلغاء عبر الإنترنت؟", "نعم إذا اشتركت عبر الإنترنت، فالقانون يتيح الإلغاء بنفس الطريقة التي اشتركت بها، وكتابياً على الأقل."),
        ("هل أحتاج شركة متخصصة للإلغاء؟", "لا. تنصح ACM بأن تلغي بنفسك وتحذّر من خدمات الإلغاء التي تأخذ أجراً."),
        ("ماذا إن لم تستلم الشركة الراوتر؟", "قدّم إيصال الإرسال ورقم التتبع. لذلك احتفظ بهما حتى يصلك تأكيد الاستلام."),
    ],
    related=[("/articles/change-address-netherlands.html", "تغيير العنوان في هولندا: من تخبر بعد الانتقال؟"), ("/articles/energy-contracts-saving-2026.html", "توفير فواتير الكهرباء والغاز"), ("/articles/tenant-rights-netherlands.html", "حقوق المستأجر في هولندا"), ("/articles/scams-phishing-netherlands.html", "الاحتيال والتصيّد في هولندا")],
)

NL = dict(
    seo_title="Internet- of telefoonabonnement opzeggen: opzegtermijn en modem",
    title="Internet- of telefoonabonnement opzeggen: contractduur, opzegtermijn en modem terugsturen",
    desc="Internet-, telefoon- of tv-abonnement kosteloos opzeggen? Opzegtermijn, eerder opzeggen, verhuizen en modem terugsturen, volgens ACM ConsuWijzer.",
    summary="Na de vaste contractperiode (meestal 1 of 2 jaar) kun je altijd kosteloos opzeggen, met een opzegtermijn van maximaal 1 maand vanaf de dag van opzeggen. Eerder opzeggen kost meestal de resterende maanden. Zeg zelf schriftelijk op, of op dezelfde manier als je je aanmeldde, vraag om een bevestiging en stuur de modem en andere apparatuur terug met een verzendbewijs.",
    sections=[
        ("term", "Ken eerst je contract", "<p>Volgens <a href=\"#source-telecom\">ACM ConsuWijzer over het opzeggen van een telecomabonnement</a> duren contracten meestal 1 of 2 jaar en zijn sommige altijd opzegbaar. Een aanbieder mag je niet langer dan 2 jaar binden. Zoek de einddatum van de vaste periode in je contract of je online account.</p>\n<p>Neem je tijdens het contract een extra dienst af bij dezelfde aanbieder, dan verandert de einddatum van je huidige contract niet.</p>\n<p>Belt iemand met een ‘korting’ waarvoor je gegevens of een verlenging nodig zijn? Vraag het aanbod eerst op papier; zie <a href=\"/nl/articles/scams-phishing-netherlands.html\">Oplichting en phishing herkennen</a>.</p>"),
        ("after", "Na de vaste periode: kosteloos opzeggen met maximaal 1 maand", "<p>Na de vaste periode kun je op elk moment kosteloos opzeggen. De opzegtermijn is <strong>maximaal 1 maand</strong> vanaf de dag dat je opzegt. Zeg je niet op, dan loopt het abonnement door en kun je later met dezelfde termijn opzeggen.</p>\n<p>Minstens 1 maand voor het einde moet de aanbieder je informeren en zijn goedkoopste actuele tarieven aanbieden. Je hoeft niet in te gaan op dat aanbod; accepteren betekent meestal een nieuw contract van 1 of 2 jaar.</p>"),
        ("early", "Eerder opzeggen", "<p>Tussentijds opzeggen is meestal niet gratis: je betaalt dan bijvoorbeeld de resterende maanden of een toestel dat je bij het abonnement kreeg. De bedragen staan in je contract.</p>\n<p>Verandert de aanbieder prijzen of voorwaarden tijdens het contract, dan gelden aparte regels; zie <a href=\"#source-change\">Aanbieder verandert prijzen of voorwaarden</a>.</p>\n<p>Voor stroom en gas gelden andere opzegregels en boetes: zie <a href=\"/nl/articles/energy-contracts-saving-2026.html\">Energiecontracten</a>.</p>"),
        ("how", "Zo zeg je goed op", "<ol><li>Zeg minstens schriftelijk op: per brief, webformulier of e-mail. Je moet ook kunnen opzeggen op dezelfde manier als je je aanmeldde; online afgesloten is online opzeggen.</li><li>Gebruik zo nodig de <a href=\"#source-letter\">voorbeeldbrief van ACM</a>.</li><li>Vraag om een bevestiging per e-mail of brief. Krijg je die niet, overweeg dan een aangetekende brief als bewijs.</li><li>Noteer de opzegdatum en de laatste dag van de dienst.</li></ol>\n<p>Een betaalde opzegdienst is niet nodig; ACM waarschuwt ervoor op <a href=\"#source-services\">Abonnement opzeggen? Dat doe je gewoon zelf</a>.</p>"),
        ("equipment", "Modem en apparatuur terugsturen", "<p>De modem en tv-ontvanger zijn vaak eigendom van de aanbieder en moeten na het opzeggen terug. De instructies krijg je van je aanbieder (KPN, Odido, Ziggo en andere), meestal met een verzendlabel of retourcode. In de video op ons kanaal laten we zien hoe dat gaat.</p>\n<ul><li>Stuur alle onderdelen terug: modem, adapter, tv-ontvanger en afstandsbediening.</li><li>Maak foto's van de apparatuur en het pakket.</li><li>Bewaar het verzendbewijs en de track-and-tracecode tot je een ontvangstbevestiging hebt; anders kunnen er kosten volgen.</li></ul>"),
        ("moving", "Verhuizen", "<p>Verhuizen beëindigt je contract niet automatisch. Sommige aanbieders rekenen de resterende maanden, andere hebben een verhuisregeling. Lees de voorwaarden vóór de verhuizing en denk aan <a href=\"/nl/articles/change-address-netherlands.html\">je adreswijziging bij andere instanties</a>.</p>\n<p>Voor glasvezel gelden extra punten; zie <a href=\"#source-fiber\">Een glasvezelcontract afsluiten of opzeggen</a>.</p>"),
        ("complaint", "Als de aanbieder niet meewerkt", "<p>Stuur een brief of e-mail, beschrijf het probleem, vraag om een oplossing binnen een redelijke termijn en noem wat je daarna doet. Bewaar kopieën van alle berichten, de opzegbevestiging en het retourbewijs.</p>\n<p>Kom je er niet uit? Het Juridisch Loket geeft gratis advies als je een lager inkomen hebt; zie <a href=\"/nl/articles/legal-aid-lawyer-toevoeging.html\">Juridische hulp en toevoeging</a>.</p>"),
        ("checklist", "Korte checklist", "<ul><li>Einddatum van de vaste periode bekend.</li><li>Schriftelijk opgezegd, met bevestiging.</li><li>Laatste dienstdag genoteerd en zo nodig een nieuw abonnement klaar.</li><li>Apparatuur teruggestuurd met verzendbewijs.</li><li>Laatste factuur gecontroleerd.</li></ul>"),
    ],
    faq=[
        ("Hoe lang is de opzegtermijn na de contractperiode?", "Maximaal 1 maand vanaf de dag van opzeggen, volgens ACM ConsuWijzer."),
        ("Moet ik betalen als ik eerder opzeg?", "Meestal wel: de resterende maanden of een toestel dat bij het abonnement hoort. Het bedrag staat in je contract."),
        ("Kan ik online opzeggen?", "Ja, als je online hebt afgesloten. Je moet kunnen opzeggen op dezelfde manier als je je aanmeldde, en in elk geval schriftelijk."),
        ("Heb ik een opzegdienst nodig?", "Nee. ACM raadt aan zelf op te zeggen en waarschuwt voor betaalde opzegdiensten."),
        ("Wat als de aanbieder mijn modem niet heeft ontvangen?", "Laat je verzendbewijs en track-and-tracecode zien. Bewaar die dus tot je een ontvangstbevestiging hebt."),
    ],
    related=[("/nl/articles/change-address-netherlands.html", "Adreswijziging: wie moet je informeren?"), ("/nl/articles/energy-contracts-saving-2026.html", "Besparen op energie"), ("/nl/articles/tenant-rights-netherlands.html", "Huurdersrechten in Nederland"), ("/nl/articles/scams-phishing-netherlands.html", "Oplichting en phishing in Nederland")],
)

#deepen-2026-12-15 (ACM ConsuWijzer pages re-read 15-12-2026)
_i = [x[0] for x in AR["sections"]].index("checklist")
AR["sections"][_i:_i] = [
 ("pricechange", "رفعت الشركة السعر؟ قد تلغي مجاناً حتى أثناء العقد", "<p>بحسب <a href=\"#source-change\">صفحة ACM عن تغيير الأسعار والشروط</a>:</p><ul>"
  "<li>إذا كان التغيير <strong>في غير صالحك</strong> (مثلاً رفع السعر أو حذف قنوات تلفاز) يحق لك <strong>الإلغاء دون تكلفة</strong>، حتى لو لم تنته مدة العقد. لديك <strong>شهر واحد</strong> بعد أن تخبرك الشركة.</li>"
  "<li>إذا كان عندك باقة (إنترنت وتلفاز وهاتف) وتغيّرت خدمة واحدة منها، يحق لك إلغاء <strong>الباقة كلها</strong> مجاناً.</li>"
  "<li>يجب أن تخبرك الشركة <strong>قبل شهر</strong>، وبشكل شخصي قدر الإمكان (رسالة أو بريد إلكتروني أو SMS)؛ الإعلان في الجريدة وحده لا يكفي.</li>"
  "<li><strong>لا يحق لك الإلغاء المجاني</strong> إذا جاء التغيير بسبب قاعدة أو قانون حكومي (مثل رفع الـBTW)، أو كان رفعاً بنسبة التضخم (inflatiecorrectie) مكتوباً بوضوح في الشروط العامة.</li></ul>"),
 ("fiber2", "عقد الألياف الضوئية: متى تخرج منه مجاناً؟", "<p>بحسب <a href=\"#source-fiber\">صفحة ACM عن عقود الألياف</a>:</p><ul>"
  "<li>إذا وقّعت بالهاتف أو عند الباب أو في الشارع أو عبر الإنترنت، لك <strong>14 يوماً مهلة تفكير</strong> تلغي فيها دون سبب ودون تكلفة.</li>"
  "<li>خلال <strong>سنة</strong> من التوقيع يجب أن تخبرك الشركة شخصياً: هل ستمدّ الكابلات، وهل ستلتزم بتاريخ التسليم المتفق عليه؟ إن لم تلتزم يمكنها اقتراح تاريخ جديد، ولك أن تقبله أو تنهي العقد.</li>"
  "<li>إن أعطتك الشركة معلومات خاطئة أو ناقصة أو ضغطت عليك، فقد يكون ذلك تضليلاً أو بيعاً عدوانياً، والعقد غير صالح أو يمكنك إبطاله.</li></ul>"),
 ("examples", "أمثلة توضيحية", "<p><strong>أمثلة توضيحية وليست حالات أشخاص حقيقيين.</strong> القواعد من ACM ConsuWijzer.</p><ul>"
  "<li><strong>عقد إنترنت 12 شهراً، وتريد الإلغاء بعد 8 أشهر:</strong> بحسب ACM يجوز للشركة أن تطالبك بالأشهر الأربعة الباقية. يمكنك الآن أن تخبرهم أنك تريد إنهاء العقد عند نهاية المدة.</li>"
  "<li><strong>انتهت المدة الثابتة في 1 مارس واستمر العقد تلقائياً، وألغيت في 10 يونيو:</strong> مدة الإشعار شهر واحد كحد أقصى، فينتهي العقد في 10 يوليو على الأكثر. وإن كانت مدة الإشعار في شروطك أقصر (مثلاً 14 يوماً) فالشركة ملزمة بها.</li>"
  "<li><strong>وصلتك رسالة: سعر الباقة يرتفع الشهر القادم:</strong> تغيير في غير صالحك، فلك شهر واحد بعد الرسالة لإلغاء الباقة كلها مجاناً، حتى أثناء المدة الثابتة.</li>"
  "<li><strong>ارتفع السعر لأن الحكومة رفعت الـBTW:</strong> ليس قرار الشركة، فلا يحق لك الإلغاء المجاني لهذا السبب.</li>"
  "<li><strong>وقّعت عقد ألياف عند الباب قبل 5 أيام وندمت:</strong> ما زلت في مهلة التفكير (14 يوماً). ألغِ كتابياً الآن دون تكلفة.</li>"
  "<li><strong>بحثت عن «KPN opzeggen» ودفعت لموقع إلغاء:</strong> هذه «خدمة إلغاء» (opzegdienst)، وقد تكلّف حتى 50 يورو تقريباً بحسب ACM. لك عادةً 14 يوماً مهلة تفكير لإلغاء هذه الخدمة نفسها. في المرة القادمة ابحث باسم الشركة فقط وألغِ من حسابك.</li></ul>"),
]
AR["faq"] += [
 ("هل يجوز أن يكون عقدي لسنتين؟", "نعم، لكن ليس أكثر من سنتين، ويجب أن يكون للشركة سبب جيد لذلك، مثل تخفيض في السعر."),
 ("أضفت التلفاز إلى اشتراك الإنترنت، هل تغيّر تاريخ نهاية عقدي؟", "لا. بحسب ACM يبقى تاريخ نهاية العقد الحالي كما هو عند إضافة خدمة من نفس الشركة."),
 ("رفعت الشركة السعر أثناء العقد، هل ألغي مجاناً؟", "غالباً نعم، إن كان التغيير في غير صالحك. لديك شهر واحد بعد إخبارك. الاستثناء: رفع بسبب قانون حكومي مثل الـBTW، أو تصحيح بنسبة التضخم مكتوب بوضوح في الشروط."),
 ("تغيّرت خدمة واحدة في باقتي، هل ألغي الباقة كلها؟", "نعم. إن كان التغيير في غير صالحك يحق لك إلغاء الباقة كاملة (الإنترنت والتلفاز والهاتف) دون تكلفة."),
 ("لا توجد مدة إشعار في الشروط العامة، متى ينتهي الاشتراك؟", "في يوم الإلغاء نفسه، بحسب ACM."),
 ("كيف أعرف أنني في موقع «خدمة إلغاء» وليس موقع الشركة؟", "عنوان الموقع لا يخص الشركة وغالباً فيه كلمة opzeggen، ويُطلب منك دفع مال أو بياناتك البنكية. ابحث باسم الشركة فقط، وألغِ من حسابك عندها مجاناً."),
 ("لم تؤكد الشركة إلغائي، ماذا أفعل؟", "أرسل رسالة مسجّلة (aangetekende brief)؛ فهي دليل أنك ألغيت حتى لو لم ترد الشركة."),
 ("وقّعت عقد ألياف ولم يُمدّ الكابل حتى الآن، هل أنا مقيّد؟", "يجب أن تخبرك الشركة خلال سنة هل ستلتزم بتاريخ التسليم. إن لم تلتزم واقترحت تاريخاً جديداً، فلك أن تقبله أو تنهي العقد."),
 ("هل لي مهلة تفكير بعد التوقيع عند الباب أو بالهاتف؟", "نعم، 14 يوماً تلغي فيها دون سبب ودون تكلفة، كما تذكر ACM لعقود الألياف المبرمة بالهاتف أو عند الباب أو في الشارع أو عبر الإنترنت."),
 ("لم تحل الشركة مشكلتي، أين أبلّغ؟", "اكتب للشركة واطلب حلاً حتى تاريخ معقول. إن لم تحلها يمكنك إبلاغ ACM ConsuWijzer، فبلاغك يساعدهم على رؤية الشركات المخالفة. ولذوي الدخل المحدود يقدّم Juridisch Loket نصيحة مجانية."),
]
_i = [x[0] for x in NL["sections"]].index("checklist")
NL["sections"][_i:_i] = [
 ("pricechange", "Prijsverhoging? Soms gratis opzeggen, ook tijdens het contract", "<p>Volgens <a href=\"#source-change\">ACM ConsuWijzer over wijzigingen in prijs of voorwaarden</a>:</p><ul>"
  "<li>Is de wijziging <strong>in je nadeel</strong> (bijvoorbeeld een hogere prijs of tv-zenders die verdwijnen), dan mag je <strong>zonder kosten opzeggen</strong>, ook als de looptijd nog niet voorbij is. Je hebt daarvoor <strong>1 maand</strong> nadat de aanbieder je informeerde.</li>"
  "<li>Heb je een pakket (internet, tv en telefonie) en verandert één dienst, dan mag je het <strong>hele pakket</strong> kosteloos opzeggen.</li>"
  "<li>De aanbieder moet je <strong>een maand van tevoren</strong> en zo veel mogelijk persoonlijk informeren (brief, e-mail of sms); alleen een advertentie in de krant is niet genoeg.</li>"
  "<li><strong>Niet gratis opzeggen</strong> kan als de wijziging komt door een nieuwe regel of wet van de overheid (zoals een btw-verhoging), of bij een inflatiecorrectie die duidelijk in de algemene voorwaarden staat.</li></ul>"),
 ("fiber2", "Glasvezelcontract: wanneer kom je er kosteloos vanaf?", "<p>Volgens <a href=\"#source-fiber\">ACM ConsuWijzer over glasvezel</a>:</p><ul>"
  "<li>Afgesloten telefonisch, aan de deur, op straat of online? Dan heb je <strong>14 dagen bedenktijd</strong>: zonder reden en kosteloos opzeggen.</li>"
  "<li>Binnen <strong>een jaar</strong> na ondertekening moet de aanbieder je persoonlijk laten weten of hij aanlegt en of hij de afgesproken leverdatum haalt. Zo niet, dan mag hij een nieuwe datum voorstellen; jij kiest of je akkoord gaat of het contract beëindigt.</li>"
  "<li>Kreeg je verkeerde of te weinig informatie of voelde je je onder druk gezet? Dan kan het om misleiding of agressieve verkoop gaan: het contract is dan niet geldig of je kunt het ongedaan maken.</li></ul>"),
 ("examples", "Voorbeelden", "<p><strong>Illustratief, geen echte personen.</strong> De regels komen van ACM ConsuWijzer.</p><ul>"
  "<li><strong>Internetabonnement van 12 maanden, na 8 maanden opzeggen:</strong> volgens ACM mag de aanbieder je de resterende 4 maanden laten betalen. Je kunt wel alvast laten weten dat je wilt stoppen aan het einde van de looptijd.</li>"
  "<li><strong>Vaste looptijd afgelopen op 1 maart, abonnement loopt door, opgezegd op 10 juni:</strong> de opzegtermijn is maximaal 1 maand, dus het stopt uiterlijk op 10 juli. Staat er een kortere termijn in je voorwaarden (bijvoorbeeld 14 dagen), dan moet de aanbieder zich daaraan houden.</li>"
  "<li><strong>Bericht: je pakket wordt volgende maand duurder:</strong> een wijziging in je nadeel, dus je hebt 1 maand na het bericht om het hele pakket kosteloos op te zeggen, ook tijdens de vaste looptijd.</li>"
  "<li><strong>Prijs omhoog omdat de overheid de btw verhoogt:</strong> geen eigen keuze van de aanbieder, dus daarom kun je niet kosteloos opzeggen.</li>"
  "<li><strong>5 dagen geleden aan de deur een glasvezelcontract getekend en spijt:</strong> je zit nog in de bedenktijd van 14 dagen. Zeg nu schriftelijk en kosteloos op.</li>"
  "<li><strong>Gezocht op «KPN opzeggen» en betaald bij een opzegsite:</strong> dat is een opzegdienst; volgens ACM soms wel 50 euro. Meestal heb je 14 dagen bedenktijd om van die dienst af te komen. Zoek voortaan alleen op de naam van het bedrijf en zeg op via je eigen account.</li></ul>"),
]
NL["faq"] += [
 ("Mag een contract 2 jaar duren?", "Ja, maar niet langer dan 2 jaar, en de aanbieder moet er een goede reden voor hebben, zoals een korting."),
 ("Ik nam tv erbij op mijn internetabonnement. Verandert mijn einddatum?", "Nee. Volgens ACM blijft de einddatum van je huidige contract hetzelfde als je een dienst van dezelfde aanbieder toevoegt."),
 ("Mijn aanbieder verhoogt de prijs tijdens het contract. Mag ik gratis opzeggen?", "Meestal wel, als de wijziging in je nadeel is; je hebt 1 maand nadat je bent geïnformeerd. Uitzondering: een wijziging door een wet van de overheid, zoals de btw, of een inflatiecorrectie die duidelijk in de voorwaarden staat."),
 ("Er verandert één dienst in mijn pakket. Mag ik alles opzeggen?", "Ja. Is de wijziging in je nadeel, dan mag je het hele pakket (internet, tv en telefonie) kosteloos opzeggen."),
 ("Er staat geen opzegtermijn in de voorwaarden. Wanneer stopt het?", "Op de dag dat je opzegt, volgens ACM."),
 ("Hoe herken ik een opzegdienst?", "Het webadres is niet van het bedrijf en bevat vaak ‘opzeggen’, en je moet betalen of je bankgegevens geven. Zoek alleen op de naam van het bedrijf en zeg gratis op via je account."),
 ("Ik krijg geen bevestiging van mijn opzegging. Wat nu?", "Stuur een aangetekende brief; dan heb je bewijs dat je hebt opgezegd, ook als de aanbieder niet reageert."),
 ("Ik tekende voor glasvezel, maar er is nog niets aangelegd. Zit ik vast?", "De aanbieder moet je binnen een jaar laten weten of hij de leverdatum haalt. Zo niet en stelt hij een nieuwe datum voor, dan kies je: akkoord gaan of het contract beëindigen."),
 ("Heb ik bedenktijd na een contract aan de deur of telefoon?", "Ja, 14 dagen om zonder reden en kosteloos op te zeggen, zoals ACM noemt voor glasvezelcontracten die telefonisch, aan de deur, op straat of online zijn gesloten."),
 ("De aanbieder lost mijn probleem niet op. Waar meld ik dat?", "Schrijf de aanbieder en vraag een oplossing binnen een redelijke termijn. Lukt het niet, meld het dan bij ACM ConsuWijzer. Met een laag inkomen geeft het Juridisch Loket gratis advies."),
]
