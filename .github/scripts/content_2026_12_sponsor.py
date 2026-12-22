"""Guide: recognised sponsors (employers and schools that can bring you to the Netherlands) + permit routes and IND fees (AR + NL).
Facts only from the IND/UWV-independent official pages in SOURCES (read 2026-12-22)."""
SLUG = "ind-recognised-sponsor-work-permit-route"
CATEGORY = {"ar": ("/categories/residence.html", "الإقامة ولمّ الشمل"), "nl": ("/nl/categories/residence.html", "Verblijf en gezinshereniging")}
VIDEOS = []
VIDEO_DATES = {}
SOURCES = [
    ("ind-register", "IND — Public register recognised sponsors", "https://ind.nl/en/public-register-recognised-sponsors"),
    ("ind-system", "IND — Recognised sponsor, system for quick and efficient admission", "https://ind.nl/en/about-us/background-articles/recognised-sponsor-system-for-quick-and-efficient-admission"),
    ("ind-recognition", "IND — Apply for recognition as sponsor", "https://ind.nl/en/residence-permits/work/apply-for-recognition-as-sponsor"),
    ("ind-fees", "IND — Fees: costs of an application", "https://ind.nl/en/fees-costs-of-an-application"),
    ("ind-gvva", "IND — Single Permit: GVVA", "https://ind.nl/en/residence-permits/work/single-permit-gvva"),
    ("ind-orientation", "IND — Residence permit for orientation year", "https://ind.nl/en/residence-permits/work/residence-permit-for-orientation-year"),
]

AR = dict(
    seo_title="الشركات الكفيلة في هولندا (recognised sponsor): كيف تحصل على إقامة عمل ودعوة",
    title="الشركات والجهات الكفيلة في هولندا (Recognised Sponsor): كيف تتحقق منها وكيف تحصل على إقامة عمل أو دراسة",
    desc="ما هو الكفيل المعتمد لدى IND، كيف تتأكد أن شركتك أو جامعتك مسجلة في السجل الرسمي، مدة القرار، أنواع الإقامة والرسوم الرسمية (عمل 423 يورو، دراسة 254 يورو، سنة بحث عن عمل 254 يورو).",
    summary="في معظم حالات العمل والدراسة لا تقدّم أنت طلب الإقامة بل <strong>جهة كفيلة معتمدة لدى IND</strong>: شركة أو جامعة أو منظمة. قبل أي اتفاق <strong>تحقق من اسمها في السجل الرسمي</strong> (يتحدث شهرياً). عندما تقدّم الكفيلة المعتمدة الطلب يكون القرار عادةً خلال أسبوعين.",
    sections=[
        ("answer", "الجواب أولاً: كيف أعرف أن الشركة تستطيع فعلاً أن تكفلني؟", '''<ol><li>افتح <a href="#source-ind-register">السجل العام للكفلاء المعتمدين عند IND</a> واختر القسم: <strong>Work</strong> (عمل) أو <strong>Study</strong> (دراسة) أو <strong>Research</strong> (بحث) أو <strong>Exchange</strong> (تبادل).</li><li>ابحث عن اسم الشركة أو رقمها في غرفة التجارة (KVK).</li><li>إن لم تجدها فقد تكون أضيفت بعد آخر تحديث، والسجل يتحدث <strong>مرة في الشهر</strong>. اطلب منها إثبات الاعتماد.</li></ol>
<p>لا تدفع أي مبلغ لأي شخص مقابل «ضمان إقامة». الرسوم الرسمية أدناه تُدفع لـ IND وليس لوسيط.</p>'''),
        ("what", "ما هو الكفيل المعتمد (recognised sponsor)؟", '''<p>تقول <a href="#source-ind-system">IND</a> إنه شركة أو مدرسة أو منظمة اعتمدتها IND لتقديم طلبات الإقامة نيابة عن الموظف أو الطالب أو الباحث أو العامل الماهر أو au pair. الفكرة تسريع القبول.</p>
<ul><li><strong>القرار:</strong> عندما تقدّم الكفيلة المعتمدة الطلب فالقرار عادةً خلال <strong>أسبوعين</strong>، ونسبة القبول عملياً نحو <strong>99%</strong> لأن الكفيلة تتحقق مسبقاً من استيفائك الشروط.</li><li><strong>المستندات:</strong> لا تُرسل معظم الأوراق مع الطلب، بل تحتفظ بها الكفيلة (الشهادات وعقد العمل وإثبات الدخل أو قدرة الطالب على دفع الرسوم).</li><li><strong>مدة الإقامة:</strong> غالباً أطول: للموظف والباحث بمدة العقد، وللطالب بمدة الدراسة.</li></ul>
<h3>التزامات الكفيلة تجاهك</h3>
<ul><li>إبلاغ IND بالتغييرات (ترك الوظيفة، ترك الدراسة).</li><li>الاحتفاظ بالمستندات.</li><li><strong>واجب الرعاية:</strong> إعلامك بحقوقك والتزاماتك، مثل التسجيل في البلدية وأخذ التأمين الصحي.</li></ul>
<p>من يوظف عاملاً ماهراً تتابع IND الأجور بدقة لأن الراتب شرط للإقامة. وفي التعليم تتابع IND ترك الطلاب للدراسة مبكراً.</p>'''),
        ("types", "أنواع الإقامة والرسوم الرسمية", '''<p>الرسوم أخذناها من <a href="#source-ind-fees">صفحة رسوم IND</a> يوم 22 ديسمبر 2026:</p>
<div class="table-scroll"><table><thead><tr><th>الغرض</th><th>الطلب الأول</th><th>التمديد</th></tr></thead><tbody>
<tr><td>عامل ماهر (Highly skilled migrant)</td><td>423 €</td><td>423 €</td></tr>
<tr><td>بطاقة أوروبية زرقاء (Blue Card)</td><td>423 €</td><td>423 €</td></tr>
<tr><td>عمل بعقد (تصريح واحد GVVA يجمع الإقامة والعمل)</td><td>423 €</td><td>423 €</td></tr>
<tr><td>باحث (توجيه الاتحاد الأوروبي 2016/801)</td><td colspan="2">254 €</td></tr>
<tr><td>سنة البحث عن عمل بعد الدراسة (orientation year)</td><td>254 €</td><td>—</td></tr>
<tr><td>دراسة (كل المستويات)</td><td>254 €</td><td>254 €</td></tr></tbody></table></div>
<p>تتغير الرسوم، فراجع الصفحة الرسمية قبل الدفع. لم نقرأ هنا شروط الراتب لكل نوع، ولذلك لا نذكر أرقاماً لها؛ ستجدها في صفحة كل نوع عند IND.</p>'''),
        ("gvva", "التصريح الموحد GVVA وسنة البحث عن عمل", '''<ul><li><strong>GVVA (gecombineerde vergunning verblijf en arbeid):</strong> يجمع إقامتك وإذن العمل في تصريح واحد لمن يعمل بعقد في هولندا (<a href="#source-ind-gvva">IND</a>). تسأل IND أسئلة عن جنسيتك ووضعك لتعرض لك الشروط التي تخصك.</li><li><strong>سنة البحث عن عمل (orientation year):</strong> لمن تخرّج أو أنهى الدكتوراه أو بحثاً علمياً ويريد البحث عن عمل في هولندا، ويحتاج إقامة لذلك (<a href="#source-ind-orientation">IND</a>). الرسم 254 يورو.</li><li>الطالب أثناء دراسته يستطيع العمل بحد أقصى <strong>16 ساعة أسبوعياً</strong> أو في أشهر الصيف فقط، ويحتاج لذلك تصريح عمل من UWV (<a href="https://ind.nl/en/about-us/background-articles/international-students-and-the-ind">IND</a>).</li></ul>'''),
        ("steps", "الخطوات من العرض إلى الوصول", '''<ol><li>عرض عمل أو قبول جامعي من جهة <strong>موجودة في السجل</strong>.</li><li>تقدّم الجهة طلب الإقامة (ومعه MVV عند الحاجة) إلى IND. لا تقدّم أنت إن كانت هي الكفيلة.</li><li>قرار IND، غالباً خلال أسبوعين للكفيلة المعتمدة.</li><li>تستلم MVV من السفارة الهولندية وتسافر.</li><li>بعد الوصول: تسجيل في البلدية والحصول على BSN (<a href="/articles/bsn-municipality-registration.html">دليل BSN</a>) والتأمين الصحي (<a href="/articles/health-insurance-newcomers.html">دليل التأمين</a>). الكفيلة ملزمة بإعلامك بها.</li></ol>'''),
        ("recognition", "إن كنت صاحب شركة وتريد أن تصبح كفيلاً", '''<p>تشرح <a href="#source-ind-recognition">IND</a> أن الاعتماد فئات: <strong>الدراسة</strong> و<strong>العمل</strong> (عامل ماهر، عمل بعقد، موسمي، خبرة عمل، نقل داخل الشركة، بطاقة زرقاء) وغيرها. الاعتماد <strong>إلزامي</strong> أحياناً (للدراسة وللعامل الماهر)، واختياري لغيرها. لكل فئة شروط إضافية، وفي الطلب رسوم وخطوات. للتفاصيل اقرأ صفحة IND.</p>'''),
        ("mistakes", "أخطاء شائعة", '''<ol><li>الاعتماد على كلام الشركة دون فحص السجل.</li><li>دفع مبالغ لوسطاء بوعد «إقامة مضمونة».</li><li>الاعتقاد أن الرسم 423 يورو يدفعه الموظف دائماً: اسأل صاحب العمل من يدفعه قبل التوقيع.</li><li>الوصول بدون تسجيل في البلدية وتأمين صحي.</li><li>الاعتماد على راتب أو شرط منشور في موقع غير رسمي: راجع صفحة IND الخاصة بنوع إقامتك.</li></ol>
<p><strong>ما لم نتحقق منه بعد:</strong> حدّ الراتب لكل نوع، وقوائم الشركات بالاسم (السجل رسمي ويتغير شهرياً فنحيلك إليه ولا ننسخه).</p>'''),
    ],
    faq=[
        ("ما هو الكفيل المعتمد؟", "شركة أو مدرسة أو منظمة اعتمدتها IND لتقديم طلبات الإقامة نيابة عنك."),
        ("كم يستغرق القرار؟", "عندما يقدّم الكفيل المعتمد الطلب فالقرار عادةً خلال أسبوعين، بحسب IND."),
        ("أين أتحقق من أن شركتي كفيلة؟", "في السجل العام للكفلاء المعتمدين على موقع IND، قسم Work أو Study أو Research أو Exchange. يتحدث شهرياً."),
        ("كم رسوم الإقامة للعمل؟", "423 يورو للعامل الماهر والبطاقة الزرقاء والعمل بعقد (GVVA)، بحسب صفحة رسوم IND."),
        ("كم رسوم إقامة الدراسة؟", "254 يورو للطلب الأول وللتمديد."),
        ("كم رسوم سنة البحث عن عمل؟", "254 يورو للطلب الأول."),
        ("ما هو GVVA؟", "تصريح موحد يجمع الإقامة وإذن العمل لمن يعمل بعقد في هولندا."),
        ("هل يعمل الطالب الأجنبي؟", "بحد أقصى 16 ساعة أسبوعياً أو في أشهر الصيف، ويحتاج تصريح عمل من UWV."),
        ("هل تحتفظ الكفيلة بأوراقي؟", "نعم، تحتفظ الكفيلة بالمستندات مثل الشهادات والعقد وإثبات الدخل ولا ترسلها غالباً مع الطلب."),
        ("ما واجب الرعاية؟", "على الكفيلة أن تعلمك بحقوقك والتزاماتك، مثل التسجيل في البلدية والتأمين الصحي."),
        ("هل أدفع لوسيط ليضمن لي الإقامة؟", "لا. الرسوم الرسمية تُدفع لـ IND، وتحقق من الجهة في السجل قبل أي اتفاق."),
    ],
    related=[("/articles/study-in-netherlands-universities-costs-international.html", "الدراسة في هولندا: الجامعات والتكاليف"), ("/articles/bsn-municipality-registration.html", "التسجيل في البلدية وBSN"), ("/articles/health-insurance-newcomers.html", "التأمين الصحي للقادمين"), ("/organisations.html", "دليل المنظمات"), ("/articles/unemployment-benefit-ww.html", "إعانة البطالة WW")],
)

NL = dict(
    seo_title="Erkend referent (recognised sponsor): werk- of studieverblijf regelen",
    title="Erkend referent (recognised sponsor): zo controleer je je werkgever of school en regel je een verblijfsvergunning voor werk of studie",
    desc="Wat een erkend referent is, hoe je in het openbare IND-register controleert of je werkgever of school erkend is, beslistermijn, soorten vergunningen en officiële leges (werk € 423, studie € 254, zoekjaar € 254).",
    summary="Bij werk en studie vraagt vaak niet jij maar een <strong>door de IND erkende referent</strong> (bedrijf, school of organisatie) de verblijfsvergunning aan. <strong>Controleer de naam eerst in het openbare register</strong>, dat maandelijks wordt bijgewerkt. Dient een erkend referent de aanvraag in, dan beslist de IND doorgaans binnen twee weken.",
    sections=[
        ("answer", "Eerst het antwoord: hoe weet ik dat het bedrijf mij kan sponsoren?", '''<ol><li>Open het <a href="#source-ind-register">openbare register erkende referenten van de IND</a> en kies <strong>Work</strong>, <strong>Study</strong>, <strong>Research</strong> of <strong>Exchange</strong>.</li><li>Zoek op de naam of het KVK-nummer.</li><li>Staat het er niet? Het register wordt <strong>eens per maand</strong> bijgewerkt; vraag het bedrijf om bewijs van erkenning.</li></ol>
<p>Betaal niemand voor een “gegarandeerde vergunning”. De officiële leges hieronder betaal je aan de IND, niet aan een tussenpersoon.</p>'''),
        ("what", "Wat is een erkend referent?", '''<p>Volgens <a href="#source-ind-system">de IND</a> is het een bedrijf, school of organisatie die de IND heeft erkend om namens een werknemer, student, onderzoeker, kennismigrant of au pair een verblijfsaanvraag in te dienen. Het systeem moet toelating sneller en efficiënter maken.</p>
<ul><li><strong>Beslistermijn:</strong> bij een aanvraag van een erkend referent doorgaans <strong>twee weken</strong>; in de praktijk wordt zo’n <strong>99%</strong> toegekend, omdat de referent vooraf controleert of je aan de voorwaarden voldoet.</li><li><strong>Documenten:</strong> meestal niet meegestuurd; de referent bewaart ze zelf (diploma’s, arbeidscontract, bewijs van inkomen of dat een student het collegegeld kan betalen).</li><li><strong>Geldigheid:</strong> vaak langer: voor werknemers en onderzoekers de duur van het contract, voor studenten de duur van de opleiding.</li></ul>
<h3>Plichten van de referent</h3>
<ul><li>Wijzigingen doorgeven aan de IND (vertrek van een werknemer, student die stopt).</li><li>Documenten bewaren.</li><li><strong>Zorgplicht:</strong> je informeren over je rechten en plichten, zoals inschrijven bij de gemeente en een zorgverzekering.</li></ul>
<p>Bij bedrijven met kennismigranten let de IND scherp op onderbetaling, omdat het salaris een voorwaarde voor verblijf is; in het onderwijs op studenten die vroegtijdig stoppen.</p>'''),
        ("types", "Vergunningen en officiële leges", '''<p>De bedragen komen van <a href="#source-ind-fees">de leges-pagina van de IND</a>, bekeken op 22 december 2026:</p>
<div class="table-scroll"><table><thead><tr><th>Doel</th><th>Eerste aanvraag</th><th>Verlenging</th></tr></thead><tbody>
<tr><td>Kennismigrant (Highly skilled migrant)</td><td>€ 423</td><td>€ 423</td></tr>
<tr><td>Europese blauwe kaart</td><td>€ 423</td><td>€ 423</td></tr>
<tr><td>Arbeid in loondienst (gecombineerde vergunning GVVA)</td><td>€ 423</td><td>€ 423</td></tr>
<tr><td>Onderzoeker (richtlijn (EU) 2016/801)</td><td colspan="2">€ 254</td></tr>
<tr><td>Zoekjaar hoogopgeleiden (orientation year)</td><td>€ 254</td><td>—</td></tr>
<tr><td>Studie (alle niveaus)</td><td>€ 254</td><td>€ 254</td></tr></tbody></table></div>
<p>Leges veranderen, dus controleer de officiële pagina vóór je betaalt. We hebben de salariseisen per type niet gelezen en noemen daarom geen bedragen; die staan op de IND-pagina van het type verblijf.</p>'''),
        ("gvva", "GVVA en zoekjaar", '''<ul><li><strong>GVVA:</strong> de gecombineerde vergunning verblijf en arbeid voor werk in loondienst (<a href="#source-ind-gvva">IND</a>). De IND stelt eerst vragen over je nationaliteit en situatie om de regels te tonen die voor jou gelden.</li><li><strong>Zoekjaar (orientation year):</strong> na afstuderen, promoveren of wetenschappelijk onderzoek heb je een verblijfsvergunning nodig om werk te zoeken (<a href="#source-ind-orientation">IND</a>). Leges € 254.</li><li>Studenten mogen naast hun studie maximaal <strong>16 uur per week</strong> werken of alleen in de zomermaanden; daarvoor is een tewerkstellingsvergunning van UWV nodig (<a href="https://ind.nl/en/about-us/background-articles/international-students-and-the-ind">IND</a>).</li></ul>'''),
        ("steps", "Stappen van aanbod tot aankomst", '''<ol><li>Een aanbod of toelating van een organisatie die <strong>in het register staat</strong>.</li><li>De organisatie dient de aanvraag in bij de IND (met mvv waar nodig). Jij dient niet zelf in als zij de referent is.</li><li>Besluit van de IND, doorgaans binnen twee weken bij een erkend referent.</li><li>Je haalt de mvv op bij de Nederlandse ambassade en reist naar Nederland.</li><li>Na aankomst: inschrijven bij de gemeente en bsn (<a href="/nl/articles/bsn-municipality-registration.html">gids bsn</a>) en een zorgverzekering (<a href="/nl/articles/health-insurance-newcomers.html">gids zorgverzekering</a>). De referent moet je hierover informeren.</li></ol>'''),
        ("recognition", "Eigen bedrijf en erkenning aanvragen", '''<p><a href="#source-ind-recognition">De IND</a> kent categorieën van erkenning: <strong>studie</strong> en <strong>werk</strong> (kennismigrant, arbeid in loondienst, seizoensarbeid, werkervaring, overplaatsing binnen het concern, blauwe kaart) en andere. Erkenning is soms <strong>verplicht</strong> (studie, kennismigrant) en soms vrijwillig. Per categorie gelden extra voorwaarden; kosten en stappen staan op de IND-pagina.</p>'''),
        ("mistakes", "Veelgemaakte fouten", '''<ol><li>Op de woorden van het bedrijf vertrouwen zonder het register te controleren.</li><li>Betalen aan tussenpersonen voor een “gegarandeerde vergunning”.</li><li>Aannemen dat de werknemer de € 423 betaalt: vraag vóór je tekent wie de leges betaalt.</li><li>Aankomen zonder inschrijving bij de gemeente en zorgverzekering.</li><li>Een salaris- of andere eis van een niet-officiële site overnemen: lees de IND-pagina voor jouw type verblijf.</li></ol>
<p><strong>Nog niet gecontroleerd:</strong> de salarisgrens per type en lijsten met bedrijfsnamen (het register is officieel en verandert maandelijks, daarom verwijzen we ernaar in plaats van het te kopiëren).</p>'''),
    ],
    faq=[
        ("Wat is een erkend referent?", "Een bedrijf, school of organisatie die de IND heeft erkend om namens jou een verblijfsaanvraag in te dienen."),
        ("Hoe lang duurt het besluit?", "Bij een aanvraag door een erkend referent doorgaans twee weken, volgens de IND."),
        ("Waar controleer ik of mijn werkgever erkend is?", "In het openbare register erkende referenten van de IND, onderdeel Work, Study, Research of Exchange. Het wordt maandelijks bijgewerkt."),
        ("Wat kost een verblijfsvergunning voor werk?", "€ 423 voor kennismigrant, blauwe kaart en arbeid in loondienst (GVVA), volgens de leges-pagina van de IND."),
        ("Wat kost een verblijfsvergunning voor studie?", "€ 254 voor de eerste aanvraag en voor verlenging."),
        ("Wat kost het zoekjaar?", "€ 254 voor de eerste aanvraag."),
        ("Wat is de GVVA?", "De gecombineerde vergunning voor verblijf en arbeid voor werk in loondienst."),
        ("Mag een buitenlandse student werken?", "Maximaal 16 uur per week of alleen in de zomermaanden, met een tewerkstellingsvergunning van UWV."),
        ("Bewaart de referent mijn documenten?", "Ja, de referent bewaart onder meer diploma’s, contract en bewijs van inkomen en stuurt ze meestal niet mee met de aanvraag."),
        ("Wat is de zorgplicht?", "De referent informeert je over je rechten en plichten, zoals inschrijven bij de gemeente en een zorgverzekering."),
        ("Moet ik een tussenpersoon betalen voor een vergunning?", "Nee. De leges betaal je aan de IND; controleer de organisatie in het register vóór je iets afspreekt."),
    ],
    related=[("/nl/articles/study-in-netherlands-universities-costs-international.html", "Studeren in Nederland: instellingen en kosten"), ("/nl/articles/bsn-municipality-registration.html", "Inschrijven en bsn"), ("/nl/articles/health-insurance-newcomers.html", "Zorgverzekering voor nieuwkomers"), ("/nl/organisations.html", "Organisaties die helpen"), ("/nl/articles/unemployment-benefit-ww.html", "WW-uitkering")],
)
