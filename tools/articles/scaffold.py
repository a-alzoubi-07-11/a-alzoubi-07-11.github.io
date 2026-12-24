"""Turn legacy AR-only trend pages into full guide pages (AR + NL twin) and wire them
into sitemap, categories, article listings and language pairs.
Usage: python3 scaffold.py slug [slug...]   (config in NEW below)"""
import re, sys, json, glob, html
REPO = str(__import__('pathlib').Path(__file__).resolve().parents[2])
BASE = 'https://gidsnederland.nl'
from dates import DATE_ISO, DATE_AR, DATE_NL
CAT_NAME = {'money': ('المال والضرائب', 'Geld en belastingen'), 'housing': ('السكن والحياة اليومية', 'Wonen en dagelijks leven'),
            'benefits': ('الإعانات والمرتجعات الضريبية', 'Toeslagen en uitkeringen'), 'work': ('العمل والراتب', 'Werk en salaris'),
            'education': ('الدراسة والتعليم', 'Studie en onderwijs'), 'residence': ('الإقامة ولمّ الشمل', 'Verblijf en gezinshereniging')}
NEW = {
 'prinsjesdag-2026-changes': dict(tpl='annual-tax-return-2026', cat='money', listing='support',
   ar=('Prinsjesdag 2026: ما الذي يتغير لك في 2027؟', 'الضرائب، الخصومات، المرتجعات الضريبية، التأمين الصحي والطاقة في خطط ميزانية 2027، مع حالة كل إجراء: مقرر أم مقترح.'),
   nl=('Prinsjesdag 2026: wat verandert er voor jou in 2027?', 'Belasting, heffingskortingen, toeslagen, zorg en energie in de plannen voor 2027, met de status van elke maatregel.'),
   related=['toeslagen-income-update', 'health-insurance-2027', 'energy-contracts-saving-2026', 'annual-tax-return-2026']),
 'health-insurance-2027': dict(tpl='health-insurance-newcomers', cat='housing', listing='life',
   ar=('التأمين الصحي 2027: التبديل قبل 31 ديسمبر', 'المخاطرة الذاتية 400 يورو (مقترح)، القسط المتوقع، بدل الرعاية، قواعد التبديل، وما يحدث إن لم تكن مؤمَّناً.'),
   nl=('Zorgverzekering 2027: overstappen vóór 31 december', 'Eigen risico € 400 (voorstel), verwachte premie, zorgtoeslag, overstapregels en wat er gebeurt als je niet verzekerd bent.'),
   related=['health-insurance-newcomers', 'zorgtoeslag-guide', 'prinsjesdag-2026-changes', 'huisarts-registration']),
 'municipal-taxes-exemption-kwijtschelding': dict(tpl='annual-tax-return-2026', cat='money', listing='support',
   ar=('إعفاء ضرائب البلدية والمياه (Kwijtschelding)', 'من يستحق الإعفاء من ضريبة النفايات والصرف والمياه، حدود المال والسيارة، المستندات، مهلة الاعتراض 10 أيام، ومثال إنسخيدة.'),
   nl=('Kwijtschelding gemeentelijke en waterschapsbelastingen', 'Wie kwijtschelding krijgt voor afvalstoffen-, riool- en waterschapsbelasting, vermogensgrenzen, documenten, beroep binnen 10 dagen en het voorbeeld Enschede.'),
   related=['energy-contracts-saving-2026', 'toeslagen-income-update', 'housing-rent-allowance-2026', 'annual-tax-return-2026']),
 'energy-contracts-saving-2026': dict(tpl='annual-tax-return-2026', cat='money', listing='life',
   ar=('عقد الكهرباء والغاز: اختيار، تبديل، وتوفير', 'ثابت أم متغير أم ديناميكي، غرامة الإلغاء المبكر، ضريبة الطاقة 2026، نهاية المقاصة للألواح الشمسية 2027، وصندوق الطوارئ للطاقة.'),
   nl=('Energiecontract: kiezen, overstappen en besparen', 'Vast, variabel of dynamisch, de opzegvergoeding, energiebelasting 2026, einde salderen in 2027 en het Noodfonds Energie.'),
   related=['municipal-taxes-exemption-kwijtschelding', 'housing-rent-allowance-2026', 'prinsjesdag-2026-changes', 'toeslagen-income-update']),
}

NEW.update({
 'cbr-driving-license-netherlands': dict(tpl='health-insurance-newcomers', cat='housing', listing='life',
   ar=('رخصة القيادة في هولندا: CBR والتكاليف والتبديل', 'امتحان النظري والعملي وأسعار 2027، لغات الامتحان، 185 يوماً، أي رخص أجنبية تُبدَّل، ولماذا يحتاج السوريون للامتحان.'),
   nl=('Rijbewijs halen of omwisselen in Nederland', 'Theorie- en praktijkexamen en tarieven 2027, examentalen, de 185-dagenregel, welke buitenlandse rijbewijzen je kunt omwisselen.'),
   related=['bsn-municipality-registration', 'digid-registration-guide', 'change-address-netherlands', 'trending-jobs-2026']),
 'kvk-zzp-business-netherlands': dict(tpl='employment-contracts-labor-law-2026', cat='work', listing='work',
   ar=('العمل الحر في هولندا: التسجيل في KvK والضرائب', 'رسوم التسجيل، من يحق له العمل الحر، الضريبة المضافة وKOR، خصومات 2026 وما يتغير 2027، وقانون DBA.'),
   nl=('Zzp’er worden: inschrijven bij KVK en belastingen', 'Inschrijfvergoeding, wie zelfstandig mag werken, btw en KOR, ondernemersaftrek 2026 en 2027, en de Wet DBA.'),
   related=['employment-contracts-labor-law-2026', 'annual-tax-return-2026', 'toeslagen-income-update', 'dutch-payslip-explained']),
 'inburgering-integration-law-2026': dict(tpl='health-insurance-newcomers', cat='residence', listing='immigration',
   ar=('الاندماج (Inburgering) في 2026: المسارات والمهلة والتكاليف', 'المقابلة الشاملة وخطة PIP، مسارات B1 والتعليم وZ، مهلة 3 سنوات، الغرامات (لا غرامات على حاملي اللجوء)، والإقامة الدائمة والجنسية.'),
   nl=('Inburgeren in 2026: routes, termijn en kosten', 'Brede intake en PIP, B1-, onderwijs- en Z-route, termijn van 3 jaar, boetes (niet voor asielstatushouders), permanent verblijf en naturalisatie.'),
   related=['nt2-b1-exam-guide', 'dutch-naturalisation-guide', 'eu-permanent-residence-netherlands', 'mbo-dutch-language-options']),
 'trending-jobs-2026': dict(tpl='employment-contracts-labor-law-2026', cat='work', listing='work',
   ar=('المهن المطلوبة في هولندا 2026–2027', 'أرقام الشواغر من CBS، قائمة المهن الواعدة من UWV في الرعاية والتقنية والنقل والتعليم، توقعات تفينته، وطرق الدخول للقادمين الجدد.'),
   nl=('Kansrijke beroepen in Nederland 2026–2027', 'Vacaturecijfers van het CBS, kansrijke beroepen van UWV in zorg, techniek, transport en onderwijs, Twente en routes voor nieuwkomers.'),
   related=['diploma-evaluation-sbb', 'bol-bbl-comparison', 'mbo-conditions', 'employment-contracts-labor-law-2026']),
})

NEW.update({
 'social-assistance-bijstand': dict(tpl='toeslagen-income-update', cat='benefits', listing='support',
   ar=('المساعدة الاجتماعية (Bijstand) 2026', 'من يستحقها، المبالغ من 1 يوليو 2026، حد المدخرات 8,000 يورو، الالتزامات وشرط اللغة 1F، وقواعد 2026 و2027 الجديدة.'),
   nl=('Bijstand in 2026: recht, bedragen en plichten', 'Wie recht heeft, normen per 1 juli 2026, vermogensgrens € 8.000, plichten en taaleis 1F, en nieuwe regels 2026 en 2027.'),
   related=['special-assistance-bijzondere-bijstand', 'debt-help-schuldhulp', 'municipal-taxes-exemption-kwijtschelding', 'toeslagen-income-update']),
 'special-assistance-bijzondere-bijstand': dict(tpl='toeslagen-income-update', cat='benefits', listing='support',
   ar=('المساعدة الخاصة وبدل الدخل الفردي من البلدية', 'Bijzondere bijstand للتكاليف الضرورية المفاجئة، وبدل الدخل الفردي السنوي (مثال إنسخيدة 2026: 120 يورو للشخص الوحيد)، وكيف تطلبهما.'),
   nl=('Bijzondere bijstand en individuele inkomenstoeslag', 'Bijzondere bijstand voor noodzakelijke onvoorziene kosten en de jaarlijkse inkomenstoeslag (voorbeeld Enschede 2026: € 120 alleenstaand).'),
   related=['social-assistance-bijstand', 'municipal-taxes-exemption-kwijtschelding', 'debt-help-schuldhulp', 'kindgebonden-budget-guide']),
 'debt-help-schuldhulp': dict(tpl='toeslagen-income-update', cat='money', listing='support',
   ar=('مساعدة الديون المجانية من البلدية', 'موعد خلال 4 أسابيع أو 3 أيام عمل عند الخطر، المهلة 6 أشهر، الحد المحمي من الحجز، تسوية الديون القانونية 18 شهراً، وحدود تكاليف التحصيل.'),
   nl=('Gratis schuldhulp van de gemeente', 'Gesprek binnen 4 weken of 3 werkdagen bij dreiging, adempauze, beslagvrije voet, Wsnp in 18 maanden en maximale incassokosten.'),
   related=['social-assistance-bijstand', 'toeslagen-income-update', 'municipal-taxes-exemption-kwijtschelding', 'energy-contracts-saving-2026']),
 'unemployment-benefit-ww': dict(tpl='employment-contracts-labor-law-2026', cat='work', listing='work',
   ar=('إعانة البطالة WW 2026', 'الشروط (26 من 36 أسبوعاً)، المدة حتى 24 شهراً، 75% ثم 70%، الطلب خلال أسبوع، 4 طلبات توظيف كل 4 أسابيع، والفصل بالتراضي.'),
   nl=('WW-uitkering in 2026', 'Voorwaarden (26 van 36 weken), duur tot 24 maanden, 75% dan 70%, aanvragen binnen een week, 4 sollicitatieactiviteiten per 4 weken, vaststellingsovereenkomst.'),
   related=['employment-contracts-labor-law-2026', 'social-assistance-bijstand', 'temporary-agency-work-rights', 'toeslagen-income-update']),
 'aow-aio-pension': dict(tpl='toeslagen-income-update', cat='benefits', listing='support',
   ar=('التقاعد AOW والتكملة AIO للمهاجرين', 'سن التقاعد 67 ثم 67 و3 أشهر في 2028، نقص 2% عن كل سنة خارج هولندا، وكيف تكمل AIO دخلك إلى الحد الاجتماعي.'),
   nl=('AOW en AIO-aanvulling voor migranten', 'AOW-leeftijd 67 en 67 jaar en 3 maanden in 2028, 2% korting per jaar buiten Nederland, en hoe de AIO-aanvulling werkt.'),
   related=['social-assistance-bijstand', 'zorgtoeslag-guide', 'housing-rent-allowance-2026', 'wmo-home-support']),
 'wmo-home-support': dict(tpl='health-insurance-newcomers', cat='benefits', listing='support',
   ar=('دعم البلدية في البيت (Wmo)', 'المساعدة المنزلية، الكرسي المتحرك، تعديل البيت، المرافقة والرعاية النهارية؛ الطلب والبحث خلال 6 أسابيع والمساهمة 21.80 يورو شهرياً.'),
   nl=('Wmo: hulp van de gemeente thuis', 'Huishoudelijke hulp, rolstoel, woningaanpassing, begeleiding en dagbesteding; melding, onderzoek binnen 6 weken en eigen bijdrage € 21,80 per maand.'),
   related=['aow-aio-pension', 'huisarts-registration', 'health-insurance-2027', 'special-assistance-bijzondere-bijstand']),
})

NEW.update({
 'single-parent-support': dict(tpl='kindgebonden-budget-guide', cat='benefits', listing='family',
   ar=('دعم الوالد الوحيد في هولندا 2026', 'ميزانية الأطفال وإضافة الوالد الوحيد، خصم الجمع بين العمل والأطفال حتى 3,032 يورو، بدل الحضانة 96%، والمساعدة الاجتماعية الأعلى منذ 2026، مع أمثلة محسوبة.'),
   nl=('Steun voor alleenstaande ouders in 2026', 'Kindgebonden budget met alleenstaande-ouderkop, IACK tot € 3.032, kinderopvangtoeslag 96% en hogere bijstand sinds 2026, met rekenvoorbeelden.'),
   related=['kindgebonden-budget-guide', 'childcare-allowance-kinderopvangtoeslag', 'social-assistance-bijstand', 'toeslagpartner-guide']),
 'birth-parental-leave': dict(tpl='employment-contracts-labor-law-2026', cat='work', listing='family',
   ar=('إجازة الحمل والولادة والأبوة 2026', '16 أسبوعاً للأم بأجر كامل، أسبوع للشريك ثم 5 أسابيع بـ70%، و9 أسابيع أبوة مدفوعة بـ70% في السنة الأولى، مع أمثلة محسوبة.'),
   nl=('Zwangerschaps-, geboorte- en ouderschapsverlof 2026', '16 weken voor de moeder op 100%, partner 1 week plus 5 weken op 70%, en 9 weken betaald ouderschapsverlof op 70% in het eerste jaar, met rekenvoorbeelden.'),
   related=['employment-contracts-labor-law-2026', 'single-parent-support', 'childcare-allowance-kinderopvangtoeslag', 'kinderbijslag-guide']),
 'energy-emergency-fund-2027': dict(tpl='energy-contracts-saving-2026', cat='money', listing='life',
   ar=('صندوق طوارئ الطاقة 2026–2027', 'التحضير من 1 ديسمبر والطلب من 4 يناير حتى 7 مايو 2027، الشروط 130% و200% من الحد الاجتماعي، دعم من 120 حتى 1,800 يورو، مع أمثلة محسوبة.'),
   nl=('Noodfonds Energie 2026–2027', 'Voorbereiden vanaf 1 december, aanvragen 4 januari t/m 7 mei 2027, grenzen 130% en 200% van het sociaal minimum, € 120 tot € 1.800 steun, met rekenvoorbeelden.'),
   related=['energy-contracts-saving-2026', 'debt-help-schuldhulp', 'social-assistance-bijstand', 'municipal-taxes-exemption-kwijtschelding']),
 'sick-pay-ziektewet-wia': dict(tpl='employment-contracts-labor-law-2026', cat='work', listing='work',
   ar=('الدخل عند المرض: Ziektewet وWIA', 'أجر المرض سنتين، إعانة Ziektewet 70% لمن لا صاحب عمل له، خطوات العودة للعمل، وWIA بعد سنتين (WGA وIVA)، مع أمثلة محسوبة.'),
   nl=('Inkomen bij ziekte: Ziektewet en WIA', 'Loondoorbetaling 2 jaar, Ziektewet 70% zonder werkgever, re-integratiestappen en WIA na 2 jaar (WGA en IVA), met rekenvoorbeelden.'),
   related=['employment-contracts-labor-law-2026', 'unemployment-benefit-ww', 'temporary-agency-work-rights', 'wmo-home-support']),
 'adult-learning-finance': dict(tpl='student-finance', cat='education', listing='education',
   ar=('تمويل الدراسة للكبار: قرض التعلم مدى الحياة', 'قرض DUO لمن هم حتى 56 سنة بفائدة 2.33% في 2026، ما انتهى (STAP) ولمن SLIM، وطرق العودة للدراسة مع أمثلة.'),
   nl=('Studeren als volwassene: levenlanglerenkrediet', 'DUO-krediet tot en met 56 jaar met 2,33% rente in 2026, wat stopte (STAP), voor wie SLIM is, en routes terug naar school met voorbeelden.'),
   related=['student-finance', 'mbo-dutch-language-options', 'diploma-evaluation-sbb', 'trending-jobs-2026']),
})


NEW.update({
 'social-housing-sociale-huurwoning': dict(tpl='housing-rent-allowance-2026', cat='housing', listing='life',
   ar=('السكن الاجتماعي 2026: التسجيل والانتظار والأولوية', 'حدود الدخل 51,537 و56,910، الإيجار المناسب حتى 713 أو 764 يورو، التسجيل والقرعة، مدة الانتظار، والأولوية العاجلة والقانون الجديد.'),
   nl=('Sociale huurwoning 2026: inschrijven, wachttijd, urgentie', 'Inkomensgrenzen € 51.537 en € 56.910, passend toewijzen tot € 713/€ 764, inschrijven en loting, wachttijden en urgentie.'),
   related=['housing-rent-allowance-2026', 'tenant-rights-netherlands', 'bsn-municipality-registration', 'change-address-netherlands']),
 'tenant-rights-netherlands': dict(tpl='housing-rent-allowance-2026', cat='housing', listing='life',
   ar=('حقوق المستأجر 2026', 'زيادة الإيجار الاجتماعي 4.1% أو 25/50/100 يورو حسب الإيجار والدخل، 6.1% متوسط و4.4% حر، الاعتراض ومهله، الكفالة شهران، الإصلاحات ولجنة الإيجار، مع أمثلة.'),
   nl=('Huurrechten 2026', 'Sociale huurverhoging 4,1% of € 25/€ 50/€ 100 naar huur en inkomen, 6,1% midden, 4,4% vrij, bezwaartermijnen, borg max. 2 maanden, reparaties en Huurcommissie, met voorbeelden.'),
   related=['social-housing-sociale-huurwoning', 'housing-rent-allowance-2026', 'debt-help-schuldhulp', 'municipal-taxes-exemption-kwijtschelding']),
 'year-end-checklist-2026': dict(tpl='prinsjesdag-2026-changes', cat='money', listing='life',
   ar=('قائمة نهاية السنة 2026', 'التأمين الصحي قبل 31 ديسمبر، دخل 2027 في المرتجعات الضريبية، الدفعة المؤقتة للضرائب، وصندوق الطاقة من يناير — بالتواريخ.'),
   nl=('Checklist jaareinde 2026', 'Zorgverzekering vóór 31 december, inkomen 2027 bij Toeslagen, voorlopige aanslag en Noodfonds Energie vanaf januari — op datum.'),
   related=['health-insurance-2027', 'prinsjesdag-2026-changes', 'energy-emergency-fund-2027', 'toeslagen-income-update']),
})
NEW.update({
 'foreign-driving-license-exchange': dict(tpl='cbr-driving-license-netherlands', cat='housing', listing='life',
   ar=('تبديل رخصة القيادة الأجنبية 2026', 'من يحق له التبديل، 185 يوماً لرخص خارج أوروبا و15 سنة لرخص الاتحاد الأوروبي، قائمة RDW، الوثائق والخطوات في البلدية، ولماذا لا تُبدَّل الرخصة السورية.'),
   nl=('Buitenlands rijbewijs omwisselen 2026', 'Wie mag omwisselen, 185 dagen voor niet-EU en 15 jaar voor EU-rijbewijzen, de RDW-landenlijst, documenten en stappen bij de gemeente.'),
   related=['cbr-driving-license-netherlands', 'traffic-fines-cjib', 'bsn-municipality-registration', 'change-address-netherlands']),
 'traffic-fines-cjib': dict(tpl='cbr-driving-license-netherlands', cat='money', listing='life',
   ar=('المخالفات المرورية وCJIB: الدفع والاعتراض والتقسيط', 'مهلة 8 أسابيع وتذكير مجاني، الإنذار ×1.5 و×3، رسوم 9 يورو، الاعتراض خلال 6 أسابيع، والتقسيط من 75 يورو حتى 36 شهراً.'),
   nl=('Verkeersboete en CJIB: betalen, beroep en termijnen', '8 weken en gratis herinnering, aanmaning ×1,5 en ×3, € 9 administratiekosten, beroep binnen 6 weken en betalingsregeling vanaf € 75 tot 36 maanden.'),
   related=['foreign-driving-license-exchange', 'debt-help-schuldhulp', 'cbr-driving-license-netherlands', 'digid-registration-guide']),
 'bezwaar-objection-letter': dict(tpl='toeslagen-income-update', cat='money', listing='life',
   ar=('الاعتراض على قرار حكومي (bezwaar)', 'مهلة 6 أسابيع، ما يجب أن تحتويه رسالة الاعتراض مع نموذج جاهز، غرامة يومية حتى 1,442 يورو إن تأخرت الجهة، ورسوم المحكمة 54 أو 200 يورو في 2026.'),
   nl=('Bezwaar maken tegen een besluit', '6 weken termijn, wat in je bezwaarschrift moet met voorbeeldbrief, dwangsom tot € 1.442 bij te laat beslissen en griffierecht € 54 of € 200 in 2026.'),
   related=['legal-aid-lawyer-toevoeging','toeslagen-income-update','traffic-fines-cjib','social-assistance-bijstand']),
 'legal-aid-lawyer-toevoeging': dict(tpl='debt-help-schuldhulp', cat='money', listing='life',
   ar=('المحامي المدعوم (toevoeging) 2026', 'محامٍ بدعم حكومي إن كان دخلك حتى 35,400 يورو (أعزب) أو 50,000 (أسرة): مساهمة ذاتية من 257 يورو ناقص خصم 69، ونصيحة مجانية على 0800-8020.'),
   nl=('Advocaat met toevoeging 2026', 'Gesubsidieerde advocaat bij een inkomen t/m € 35.400 (alleenstaand) of € 50.000 (gezin): eigen bijdrage vanaf € 257 min € 69 korting, gratis advies via 0800-8020.'),
   related=['bezwaar-objection-letter','debt-help-schuldhulp','tenant-rights-netherlands','social-assistance-bijstand']),
 'scams-phishing-netherlands': dict(tpl='traffic-fines-cjib', cat='money', listing='life',
   ar=('الاحتيال والتصيّد في هولندا', 'رسائل Belastingdienst وDigiD المزيفة، «هاي ماما»، احتيال موظف البنك، الإيجار الوهمي وgeldezel — وماذا تفعل فوراً: البنك، الشرطة، Fraudehelpdesk 088 786 73 72.'),
   nl=('Oplichting en phishing', 'Valse berichten van Belastingdienst en DigiD, hoi-mam-fraude, bankhelpdeskfraude, nephuur en geldezels — en wat je direct doet: bank, aangifte, Fraudehelpdesk 088 786 73 72.'),
   related=['digid-registration-guide','tenant-rights-netherlands','debt-help-schuldhulp','legal-aid-lawyer-toevoeging']),
 'pregnancy-newborn-care': dict(tpl='birth-parental-leave', cat='benefits', listing='family',
   ar=('الحمل والولادة في هولندا', 'القابلة أولاً، NIPT وإيكو الأسبوع 20 مجاناً، الكرامزورخ 5.70 يورو للساعة (24–80 ساعة)، وتسجيل المولود خلال 3 أيام وتأمينه خلال 4 أشهر.'),
   nl=('Zwanger en bevallen in Nederland', 'Verloskundige eerst, NIPT en 20 wekenecho gratis, kraamzorg € 5,70 per uur (24–80 uur), aangifte binnen 3 dagen en baby verzekeren binnen 4 maanden.'),
   related=['birth-parental-leave','kinderbijslag-guide','kindgebonden-budget-guide','health-insurance-newcomers']),
})
NEW.update({
 'asylum-two-status-system-2026': dict(tpl='inburgering-integration-law-2026', cat='residence', listing='immigration',
   ar=('نظام الحالتين للجوء 2026: ماذا تغيّر منذ 12 يونيو؟', 'لاجئ أم حماية ثانوية، إقامة 3 سنوات وإلغاء الإقامة غير المحددة، شروط nareis لكل حالة، الطلبات الموقوفة مؤقتاً عند IND ومدد الانتظار، مع أمثلة توضيحية.'),
   nl=('Tweestatusstelsel asiel 2026: wat is er veranderd sinds 12 juni?', 'Vluchteling of subsidiair beschermd, vergunning van 3 jaar en geen onbepaalde tijd meer, nareisvoorwaarden per status, tijdelijk stilgelegde aanvragen bij de IND en wachttijden, met illustratieve voorbeelden.'),
   related=['asylum-family-reunification', 'family-reunification-mvv-ind', 'eu-permanent-residence-netherlands', 'asylum-residence-hub']),
 'syrian-documents-legalisation-translation': dict(tpl='inburgering-integration-law-2026', cat='residence', listing='immigration',
   ar=('الوثائق السورية: التصديق والترجمة المحلفة والتسجيل في البلدية', 'التصديق لدى الخارجية السورية لأن سفارة دمشق مغلقة، طريقتا الترجمة المحلفة، سجل المترجمين، تحويل الوثيقة عبر لاهاي، وثائق IND وBRP، مع أمثلة توضيحية.'),
   nl=('Syrische documenten: legaliseren, beëdigd vertalen en inschrijven bij de gemeente', 'Legalisatie via het Syrische ministerie omdat de ambassade in Damascus gesloten is, twee vertaalroutes, register beëdigde vertalers, akten omzetten via Den Haag, documenten voor IND en BRP, met illustratieve voorbeelden.'),
   related=['bsn-municipality-registration', 'diploma-evaluation-sbb', 'asylum-family-reunification', 'asylum-two-status-system-2026']),
 'asylum-residence-hub': dict(tpl='inburgering-integration-law-2026', cat='residence', listing='immigration',
   ar=('مركز أدلة اللجوء والإقامة + مساعدة بشرية مجانية', 'كل أدلة اللجوء ولمّ الشمل والوثائق والاندماج والإقامة الدائمة في مكان واحد، وروابط VluchtelingenWerk وJuridisch Loket وsociaal raadslieden وNationale ombudsman.'),
   nl=('Hub asiel en verblijf + gratis menselijke hulp', 'Alle gidsen over asiel, gezinshereniging, documenten, inburgering en permanent verblijf op één plek, plus VluchtelingenWerk, Juridisch Loket, sociaal raadslieden en de Nationale ombudsman.'),
   related=['asylum-two-status-system-2026', 'asylum-family-reunification', 'syrian-documents-legalisation-translation', 'legal-aid-lawyer-toevoeging']),
 'dutch-government-terms-glossary': dict(tpl='bsn-municipality-registration', cat='residence', listing='life',
   ar=('قاموس المصطلحات الحكومية الهولندية', '141 مصطلحاً من رسائل Belastingdienst وUWV والبلدية وIND مع النطق والمعنى وماذا تفعل.'),
   nl=('Overheidstaal uitgelegd', '141 begrippen uit brieven van de overheid in eenvoudig Nederlands, met het Arabische woord.'),
   related=['bezwaar-objection-letter','digid-registration-guide','bsn-municipality-registration','toeslagen-income-update']),
 'diploma-recognition-by-education-level': dict(tpl='diploma-evaluation-sbb', cat='education', listing='education',
   ar=('شهادتي تعادل ماذا في هولندا؟', 'دليل حسب مستواك: البكالوريا السورية تُقارَن بـhavo، المعهد بـMBO 4، الإجازة 4 سنوات بـHBO أو سنتين WO، والماجستير بماجستير سنة واحدة، مع من يقيّم والخطوة التالية.'),
   nl=('Buitenlands diploma per niveau', 'Per niveau: Syrisch eindexamen ≈ havo, instituut ≈ mbo 4, 4-jarige bachelor ≈ hbo-bachelor of 2 jaar wo, master ≈ 1-jarige master; met NLQF, wie waardeert en de volgende stap.'),
   related=['diploma-evaluation-sbb','mbo-hbo-wo-comparison','nt2-b1-exam-guide','mbo-conditions']),
})

NEW.update({
 'permanent-residence-asylum-route': dict(tpl='eu-permanent-residence-netherlands', cat='residence', listing='immigration',
   ar=('من إقامة اللجوء إلى الإقامة الدائمة 2026', 'منذ 12 يونيو 2026 لا يمكن طلب asiel onbepaalde tijd. الطريق إلى EU-langdurig ingezetene خطوة بخطوة: الاندماج، الدخل، 5 سنوات، والنموذج 6011، مع إنفوغرافيك.'),
   nl=('Van asielvergunning naar permanent verblijf 2026', 'Sinds 12 juni 2026 geen asiel onbepaalde tijd meer. De route naar EU-langdurig ingezetene stap voor stap: inburgering, inkomen, 5 jaar en formulier 6011, met infographic.'),
   related=['eu-permanent-residence-netherlands', 'asylum-two-status-system-2026', 'inburgering-integration-law-2026', 'dutch-naturalisation-guide']),
 'permanent-residence-regular-route': dict(tpl='eu-permanent-residence-netherlands', cat='residence', listing='immigration',
   ar=('الإقامة الدائمة لأصحاب إقامة regulier 2026', 'EU-langdurig ingezetene أم regulier onbepaalde tijd: الأغراض المؤقتة وغير المؤقتة، إعفاءات شرط الدخل، سنوات الدراسة، والاستمارة 6009 وملاحقها، مع إنفوغرافيك.'),
   nl=('Permanent verblijf met een reguliere vergunning 2026', 'EU-langdurig ingezetene of regulier onbepaalde tijd: tijdelijke en niet-tijdelijke doelen, vrijstellingen van de inkomenseis, studiejaren en formulier 6009 met bijlagen, met infographic.'),
   related=['eu-permanent-residence-netherlands', 'family-reunification-mvv-ind', 'inburgering-integration-law-2026', 'dutch-naturalisation-guide']),
})

NEW.update({
 'ind-income-requirement-bruto-netto': dict(tpl='energy-contracts-saving-2026', cat='residence', listing='immigration',
   ar=('شرط الدخل عند IND: bruto أو netto؟', 'IND تحسب الـsv-loon bruto وليس netto: 2,337 يورو للشريك، أموال العطلة، العقود المؤقتة، ما يُحسب وما لا يُحسب، والإعفاءات.'),
   nl=('Inkomenseis IND: bruto of netto?', 'De IND kijkt naar je bruto sv-loon, niet netto: € 2.337 voor een partner, vakantiegeld, tijdelijke contracten, wat meetelt en vrijstellingen.'),
   related=['family-reunification-mvv-ind', 'permanent-residence-regular-route', 'dutch-payslip-explained', 'eu-permanent-residence-netherlands']),
 'changes-1-january-2027': dict(tpl='energy-contracts-saving-2026', cat='money', listing='life',
   ar=('ماذا يتغيّر من 1 يناير 2027؟', 'eigen risico 400 يورو، زيادات الإيجار، نهاية salderen، أسعار الجواز، الإعانات والمنحة الدراسية، من المصدر الرسمي.'),
   nl=('Wat verandert er per 1 januari 2027?', 'Eigen risico € 400, huurverhoging, einde salderen, paspoorttarieven, uitkeringen en studiefinanciering, uit de officiële bron.'),
   related=['prinsjesdag-2026-changes', 'year-end-checklist-2026', 'health-insurance-2027', 'tenant-rights-netherlands']),
 'liability-home-insurance': dict(tpl='energy-contracts-saving-2026', cat='money', listing='life',
   ar=('تأمين المسؤولية وتأمين محتويات البيت', 'ما الإلزامي وما الاختياري، ماذا يغطي AVP، مسؤولية الأهل حسب عمر الطفل، المستأجر والمالك، الخروج من مركز COA، وخطوات المطالبة والشكوى عند Kifid، مع أمثلة.'),
   nl=('AVP en inboedelverzekering', 'Wat verplicht is, wat de AVP dekt, aansprakelijkheid van ouders per leeftijd, huurder en verhuurder, van azc naar eigen woning, schade claimen en klagen bij Kifid, met voorbeelden.'),
   related=['tenant-rights-netherlands', 'legal-aid-lawyer-toevoeging', 'traffic-fines-cjib', 'scams-phishing-netherlands']),
})

NEW.update({
 'hbo-wo-university-newcomers': dict(tpl='diploma-evaluation-sbb', cat='education', listing='education',
   ar=('الدراسة في HBO والجامعة للقادمين الجدد', 'من الشهادة الأجنبية إلى أول يوم دراسة: من يقيّم الشهادة، لغة NT2 برنامج II، Studielink حتى 1 مايو أو 15 يناير، رسوم 2,694 يورو، التمويل دون 30 سنة، ودعم UAF.'),
   nl=('Hbo of universiteit als nieuwkomer', 'Van buitenlands diploma tot eerste lesdag: wie waardeert, Nt2 programma II, Studielink vóór 1 mei of 15 januari, collegegeld € 2.694, studiefinanciering onder 30 en het UAF.'),
   related=['mbo-hbo-wo-comparison', 'diploma-recognition-by-education-level', 'student-finance', 'nt2-b1-exam-guide']),
})

NEW.update({
 'dental-care-children-adults': dict(tpl='health-insurance-2027', cat='housing', listing='life',
   ar=('طبيب الأسنان: ماذا يغطي التأمين للأطفال والكبار', 'مجاني تقريباً للأطفال دون 18 دون eigen risico، وللكبار فقط جراحة الفك وطقم الأسنان بمساهمة 25%، التقويم، أسعار NZa وعرض السعر فوق 250 يورو، التكميلي وتأمين البلدية، مع أمثلة.'),
   nl=('Tandarts: wat vergoedt de zorgverzekering?', 'Kinderen onder 18 grotendeels vergoed zonder eigen risico, volwassenen alleen kaakchirurgie en kunstgebit met 25% eigen bijdrage, beugel, NZa-tarieven en offerte boven € 250, aanvullend en gemeentepolis, met voorbeelden.'),
   related=['health-insurance-newcomers', 'health-insurance-2027', 'zorgtoeslag-guide', 'huisarts-registration']),
})

NEW.update({
 'enschede-twente-guide': dict(tpl='tenant-rights-netherlands', cat='housing', listing='life',
   ar=('دليل إنسخيده للقادمين الجدد', 'التسجيل في Stadskantoor بموعد، السكن عبر WoningHuren.nl بلا urgentie، حد الدخل المنخفض 120%، الإضافة الفردية وKindpakket وgemeentepolis، وأين تجد مساعدة مجانية، مع أمثلة.'),
   nl=('Gids Enschede voor nieuwkomers', 'Inschrijven op afspraak in het Stadskantoor, wonen via WoningHuren.nl zonder urgentie, laag inkomen tot 120%, inkomenstoeslag, Kindpakket, gemeentepolis en gratis hulp, met voorbeelden.'),
   related=['bsn-municipality-registration', 'social-housing-sociale-huurwoning', 'special-assistance-bijzondere-bijstand', 'municipal-taxes-exemption-kwijtschelding']),
})
NEW.update({
 'cbr-exam-booking': dict(tpl='cbr-driving-license-netherlands', cat='housing', listing='life',
   ar=('حجز امتحان القيادة CBR: النظري والعملي', 'حجز النظري بـ9 خطوات في Mijn CBR، تفويض المدرسة للعملي، تغيير الموعد، استرداد المبلغ، وماذا تأخذ معك يوم الامتحان.'),
   nl=('CBR-examen reserveren: theorie en praktijk', 'Theorie reserveren in 9 stappen, je rijschool machtigen, verzetten, geld terug en wat je meeneemt op de examendag.'),
   related=['cbr-driving-license-netherlands', 'renew-manage-driving-licence', 'foreign-driving-license-exchange', 'bsn-municipality-registration']),
 'renew-manage-driving-licence': dict(tpl='cbr-driving-license-netherlands', cat='housing', listing='life',
   ar=('تجديد رخصة القيادة وضياعها والنقاط والفئات', 'التجديد أونلاين خلال يومي عمل، الرخصة الضائعة أو المسروقة، إفادة الصحة، نقاط المبتدئ، سحب الرخصة، والمقطورات.'),
   nl=('Rijbewijs verlengen, kwijt, punten en categorieën', 'Online verlengen in 2 werkdagen, verlies en diefstal, Gezondheidsverklaring, beginnerspunten, invordering en aanhangers.'),
   related=['cbr-driving-license-netherlands', 'cbr-exam-booking', 'foreign-driving-license-exchange', 'traffic-fines-cjib']),
})

NEW.update({
 'home-swap-find-rental-netherlands': dict(tpl='housing-rent-allowance-2026', cat='housing', listing='life',
   ar=('تبديل البيت (woningruil) وإيجاد سكن', 'أفضل الطرق لتبديل بيتك أو إيجاد بيت: خطوات woningruil وشروط شركة السكن، متى يوافق القاضي، البحث الاجتماعي والحر، ورسائل جاهزة.'),
   nl=('Woningruil en een huurwoning vinden', 'Woning ruilen stap voor stap, voorwaarden van de verhuurder, wanneer de rechter helpt, sociaal en vrij zoeken en voorbeeldberichten.'),
   related=['social-housing-sociale-huurwoning', 'tenant-rights-netherlands', 'housing-rent-allowance-2026', 'buying-first-home-netherlands']),
 'buying-first-home-netherlands': dict(tpl='housing-rent-allowance-2026', cat='housing', listing='life',
   ar=('شراء أول بيت في هولندا', 'كم تستطيع أن تقترض، المصاريف من جيبك، ضريبة الشراء والإعفاء، العرض والعقد ومهلة التراجع، وخطوات الشراء مع أمثلة.'),
   nl=('Je eerste huis kopen', 'Hoeveel je kunt lenen, eigen geld, overdrachtsbelasting en vrijstelling, bod, koopcontract en bedenktijd, met voorbeelden.'),
   related=['home-swap-find-rental-netherlands', 'housing-rent-allowance-2026', 'liability-home-insurance', 'energy-contracts-saving-2026']),
 'marriage-partnership-cohabitation': dict(tpl='birth-parental-leave', cat='benefits', listing='family',
   ar=('الزواج والشراكة المسجّلة والعيش معاً', 'الفرق بين الثلاثة، أوراق الزواج في البلدية، تسجيل زواج من الخارج، المال والديون، والزواج الديني بعد المدني.'),
   nl=('Trouwen, partnerschap of samenwonen', 'De verschillen, trouwen bij de gemeente, een buitenlands huwelijk inschrijven, geld en schulden, en religieus trouwen na het burgerlijk huwelijk.'),
   related=['divorce-children-alimony-custody', 'toeslagpartner-guide', 'family-reunification-mvv-ind', 'syrian-documents-legalisation-translation']),
 'divorce-children-alimony-custody': dict(tpl='single-parent-support', cat='benefits', listing='family',
   ar=('الطلاق: الأولاد والنفقة والبيت', 'خطوات الطلاق، خطة الأهل، الحضانة والزيارة، النفقة وزيادتها في 2027، البيت والمساعدات والإقامة، مع أمثلة.'),
   nl=('Scheiden: kinderen, alimentatie en huis', 'Stappen bij scheiding, ouderschapsplan, gezag en omgang, alimentatie en indexering 2027, woning, toeslagen en verblijf.'),
   related=['single-parent-support', 'marriage-partnership-cohabitation', 'legal-aid-lawyer-toevoeging', 'toeslagpartner-guide']),
 'death-funeral-inheritance-anw': dict(tpl='single-parent-support', cat='benefits', listing='family',
   ar=('الوفاة والدفن والميراث وANW', 'ماذا تفعل في أول أيام الوفاة، مواعيد الدفن، الدفن الإسلامي، نقل الجثمان، ديون الميراث، وراتب ANW.'),
   nl=('Overlijden, uitvaart, erfenis en Anw', 'Wat je de eerste dagen regelt, termijnen voor de uitvaart, islamitisch begraven, repatriëring, schulden in een erfenis en Anw.'),
   related=['aow-aio-pension', 'marriage-partnership-cohabitation', 'social-assistance-bijstand', 'legal-aid-lawyer-toevoeging']),
 'work-pension-netherlands': dict(tpl='aow-aio-pension', cat='benefits', listing='support',
   ar=('معاش الشغل في هولندا', 'كيف يتجمّع معاشك من العمل، أين ترى المبلغ، تبديل الشغل، النظام الجديد حتى 2028، المعاشات الصغيرة، وماذا يحصل عند الوفاة.'),
   nl=('Pensioen via je werk', 'Hoe je pensioen opbouwt, waar je het bekijkt, van baan wisselen, de nieuwe regels tot 2028, klein pensioen en nabestaanden.'),
   related=['aow-aio-pension', 'dutch-payslip-explained', 'employment-contracts-labor-law-2026', 'death-funeral-inheritance-anw']),
 'consumer-rights-returns-warranty': dict(tpl='traffic-fines-cjib', cat='money', listing='life',
   ar=('حقوق المستهلك: الإرجاع والضمان', 'حق الإرجاع خلال 14 يوماً، الضمان القانوني، البائع يرفض، الاشتراكات والبيع عند الباب، ورسالة شكوى جاهزة.'),
   nl=('Consumentenrecht: retour en garantie', '14 dagen bedenktijd, wettelijke garantie, als de winkel weigert, abonnementen, verkoop aan de deur en een voorbeeldbrief.'),
   related=['scams-phishing-netherlands', 'internet-phone-contract-cancel', 'legal-aid-lawyer-toevoeging', 'debt-help-schuldhulp']),
 'secondary-school-advice-2027': dict(tpl='dutch-school-system-basisschool', cat='education', listing='education',
   ar=('المدرسة الثانوية: النصيحة والاختبار 2027', 'مواعيد schooladvies والاختبار والتسجيل في 2027، مستويات vmbo وhavo وvwo، متى تُرفع النصيحة، والمصاريف.'),
   nl=('Middelbare school: advies en doorstroomtoets 2027', 'Data voor schooladvies, toets en aanmelding in 2027, vmbo, havo en vwo, bijstellen van het advies en kosten.'),
   related=['dutch-school-system-basisschool', 'mbo-hbo-wo-comparison', 'mbo-conditions', 'youth-jobs-internship-stage']),
 'passport-id-refugee-travel-document': dict(tpl='bsn-municipality-registration', cat='residence', listing='immigration',
   ar=('الجواز والهوية ووثيقة سفر اللاجئ', 'أي وثيقة لك، الأسعار في 2026 و2027، المدة، الأولاد، الضياع، السفر، ونسخة هوية آمنة.'),
   nl=('Paspoort, ID en vluchtelingenpaspoort', 'Welk document past bij jou, tarieven 2026 en 2027, geldigheid, kinderen, verlies, reizen en een veilige kopie.'),
   related=['permanent-residence-asylum-route', 'dutch-naturalisation-guide', 'bsn-municipality-registration', 'voting-netherlands-march-2027']),
 'safety-police-discrimination-help': dict(tpl='traffic-fines-cjib', cat='housing', listing='life',
   ar=('الشرطة والتمييز والعنف المنزلي', 'بمن تتصل: 112 و0900-8844 وVeilig Thuis و0800-0880، كيف تقدّم بلاغاً، حقوق الضحية والتعويض، ومشاكل الجيران.'),
   nl=('Politie, discriminatie en geweld thuis', 'Wie je belt: 112, 0900-8844, Veilig Thuis en 0800-0880, aangifte doen, rechten van slachtoffers en burenoverlast.'),
   related=['legal-aid-lawyer-toevoeging', 'scams-phishing-netherlands', 'mental-health-help-netherlands', 'divorce-children-alimony-custody']),
 'car-rdw-apk-buy-register': dict(tpl='cbr-driving-license-netherlands', cat='housing', listing='life',
   ar=('RDW والسيارة: الشراء والتسجيل وAPK', 'فحص سيارة مستعملة، التسجيل بـ13.10 يورو، مواعيد APK، غرامة 500 يورو بلا تأمين، الإيقاف المؤقت، البيع والاستيراد.'),
   nl=('RDW en je auto: kopen, op naam en APK', 'Tweedehands auto checken, overschrijven voor € 13,10, APK-termijnen, € 500 boete zonder verzekering, schorsen, verkopen en invoeren.'),
   related=['foreign-driving-license-exchange', 'traffic-fines-cjib', 'cbr-driving-license-netherlands', 'renew-manage-driving-licence']),
 'youth-jobs-internship-stage': dict(tpl='mbo-conditions', cat='work', listing='work',
   ar=('شغل الشباب والتدريب (stage)', 'الساعات والأعمال المسموحة من عمر 13، الأجر الأدنى للشباب، استرجاع الضريبة، وكيف تجد تدريب MBO مع رسالة جاهزة.'),
   nl=('Bijbaan en stage voor jongeren', 'Uren en werk vanaf 13 jaar, minimumjeugdloon, belasting terugvragen en een mbo-stage vinden, met voorbeeldbericht.'),
   related=['bol-bbl-comparison', 'minimum-wage-netherlands', 'mbo-conditions', 'annual-tax-return-2026']),
 'dismissal-rights-transitievergoeding': dict(tpl='unemployment-benefit-ww', cat='work', listing='work',
   ar=('الفصل من العمل والتعويض', 'ماذا تفعل في أول يوم، متى يُسمح بالفصل، حساب transitievergoeding بأمثلة، مدة الإشعار، والفصل الفوري.'),
   nl=('Ontslag en transitievergoeding', 'Wat je vandaag doet, wanneer ontslag mag, de transitievergoeding met voorbeelden, opzegtermijn en ontslag op staande voet.'),
   related=['unemployment-benefit-ww', 'employment-contracts-labor-law-2026', 'sick-pay-ziektewet-wia', 'legal-aid-lawyer-toevoeging']),
 'social-life-volunteering-netherlands': dict(tpl='essential-apps-netherlands', cat='housing', listing='life',
   ar=('الحياة الاجتماعية والتطوع', 'أين تلتقي بالناس، التطوع مع المساعدات وحتى 2200 يورو في السنة بلا ضريبة، عادات هولندية، وجمل جاهزة.'),
   nl=('Sociaal leven en vrijwilligerswerk', 'Waar je mensen ontmoet, vrijwilligerswerk naast een uitkering, tot € 2.200 per jaar belastingvrij, gewoontes en handige zinnen.'),
   related=['mental-health-help-netherlands', 'inburgering-integration-law-2026', 'dutch-websites-social-media-guide', 'social-assistance-bijstand']),
 'mental-health-help-netherlands': dict(tpl='health-insurance-2027', cat='housing', listing='life',
   ar=('الصحة النفسية: كيف تطلب المساعدة', 'من طبيب الأسرة إلى الأخصائي، ماذا يدفع التأمين، المترجم، تسريع قائمة الانتظار، ومساعدة الأولاد عبر البلدية.'),
   nl=('Psychische hulp vinden', 'Van huisarts tot specialist, wat de verzekering betaalt, tolk, kortere wachttijd en hulp voor kinderen via de gemeente.'),
   related=['huisarts-registration', 'health-insurance-2027', 'safety-police-discrimination-help', 'social-life-volunteering-netherlands']),
 'dutch-websites-social-media-guide': dict(tpl='essential-apps-netherlands', cat='housing', listing='life',
   ar=('مواقع هولندا المهمة والسوشيال ميديا', 'أي موقع لأي شيء: الحكومة والسكن والشغل والمواصلات والسوشيال ميديا، وكيف تعرف الموقع المزيف.'),
   nl=('Nederlandse websites en sociale media', 'Welke site waarvoor: overheid, wonen, werk, vervoer en sociale media, en hoe je een nepsite herkent.'),
   related=['essential-apps-netherlands', 'digid-registration-guide', 'scams-phishing-netherlands', 'dutch-government-terms-glossary']),
 'voting-netherlands-march-2027': dict(tpl='bsn-municipality-registration', cat='residence', listing='life',
   ar=('التصويت في 17 مارس 2027 بالإقامة', 'من عنده إقامة سارية يستطيع التصويت لمجلس المياه. الشروط وبطاقة التصويت والتواريخ وكيف تصوّت.'),
   nl=('Stemmen op 17 maart 2027', 'Met een geldige verblijfsvergunning stem je voor het waterschap. Voorwaarden, stempas, data en zo stem je.'),
   related=['dutch-naturalisation-guide', 'bsn-municipality-registration', 'municipal-taxes-exemption-kwijtschelding', 'passport-id-refugee-travel-document']),
})

NEW.update({
 'childcare-gastouder-bso': dict(tpl='birth-parental-leave', cat='benefits', listing='family',
   ar=('الحضانة والمربية وبعد المدرسة', 'الفرق بين kinderopvang وgastouder وbso وpeuteropvang، كيف تختار مكاناً آمناً، ماذا تدفع بعد الدعم، وماذا تفعل عند الشكوى.'),
   nl=('Kinderopvang, gastouder en bso kiezen', 'Het verschil tussen dagopvang, gastouder, bso en peuteropvang, veilig kiezen, wat je zelf betaalt en wat je doet bij een klacht.'),
   related=['childcare-allowance-kinderopvangtoeslag', 'birth-parental-leave', 'dutch-school-system-basisschool', 'kindgebonden-budget-guide']),
 'insurance-overview': dict(tpl='housing-rent-allowance-2026', cat='money', listing='life',
   ar=('كل التأمينات في هولندا: ماذا تحتاج؟', 'الإلزامي والمفيد وما لا تحتاجه: الصحي والسيارة والمسؤولية والأثاث والمبنى والسفر والقانوني، مع قائمة حسب وضعك.'),
   nl=('Welke verzekeringen heb je nodig?', 'Verplicht, nuttig of overbodig: zorg, auto, aansprakelijkheid, inboedel, opstal, reis en rechtsbijstand, per situatie op een rij.'),
   related=['liability-home-insurance', 'health-insurance-2027', 'car-rdw-apk-buy-register', 'consumer-rights-returns-warranty']),
 'energy-moving-house-meters': dict(tpl='housing-rent-allowance-2026', cat='money', listing='life',
   ar=('الغاز والكهرباء عند الانتقال والعداد الذكي', 'ماذا تفعل بعقد الطاقة عندما تنتقل، قراءة العداد، العداد الذكي، والقطع عند عدم الدفع: الخطوات والمهل.'),
   nl=('Energie bij verhuizen, slimme meter en afsluiting', 'Wat je met je energiecontract doet bij verhuizing, meterstanden, de slimme meter en wat er gebeurt als je niet kunt betalen.'),
   related=['energy-contracts-saving-2026', 'energy-emergency-fund-2027', 'change-address-netherlands', 'home-insulation-subsidies']),
 'home-insulation-subsidies': dict(tpl='housing-rent-allowance-2026', cat='housing', listing='life',
   ar=('العزل والمضخة الحرارية والدعم', 'تقليل فاتورة التدفئة: للمستأجر والمالك، دعم العزل والمضخة الحرارية، القرض من Warmtefonds، والضريبة المخفّضة.'),
   nl=('Isoleren, warmtepomp en subsidie', 'Lagere stookkosten voor huurders en eigenaren: subsidie voor isolatie en warmtepomp, lenen bij het Warmtefonds en het lage btw-tarief.'),
   related=['energy-contracts-saving-2026', 'buying-first-home-netherlands', 'tenant-rights-netherlands', 'energy-moving-house-meters']),
 'waste-recycling-municipality': dict(tpl='housing-rent-allowance-2026', cat='housing', listing='life',
   ar=('النفايات وفرزها والأغراض الكبيرة', 'أين ترمي كل شيء: البلاستيك والورق والزجاج والأجهزة والدواء والأثاث القديم، التأمين على القناني، وكيف تتجنب الغرامة.'),
   nl=('Afval scheiden en grofvuil', 'Waar gooi je alles weg: plastic, papier, glas, apparaten, medicijnen en meubels, statiegeld op flessen en hoe je een boete voorkomt.'),
   related=['municipal-taxes-exemption-kwijtschelding', 'change-address-netherlands', 'essential-apps-netherlands', 'bsn-municipality-registration']),
 'privacy-rights-avg': dict(tpl='traffic-fines-cjib', cat='money', listing='life',
   ar=('بياناتك وحقوقك: BSN ونسخة الهوية', 'من يحق له أن يطلب رقم BSN أو نسخة هويتك، كيف تعمل نسخة آمنة، وكيف تطلب رؤية بياناتك أو حذفها.'),
   nl=('Privacy: BSN, kopie ID en je rechten', 'Wie je BSN of een kopie van je ID mag vragen, hoe je een veilige kopie maakt en hoe je gegevens inziet of laat verwijderen.'),
   related=['scams-phishing-netherlands', 'digid-registration-guide', 'passport-id-refugee-travel-document', 'consumer-rights-returns-warranty']),
 'informal-care-mantelzorg': dict(tpl='wmo-home-support', cat='benefits', listing='family',
   ar=('رعاية قريب مريض (mantelzorg)', 'إجازة الرعاية والأجر، المساعدة من البلدية، الراحة المؤقتة، والأثر على المساعدات والسكن عندما ترعى أباك أو أمك أو طفلك.'),
   nl=('Mantelzorg: verlof, hulp en geld', 'Zorgverlof en loon, hulp van de gemeente, even vrij van zorgen en gevolgen voor uitkering en wonen als je voor familie zorgt.'),
   related=['wmo-home-support', 'sick-pay-ziektewet-wia', 'birth-parental-leave', 'mental-health-help-netherlands']),
 'medicines-pharmacy': dict(tpl='health-insurance-2027', cat='housing', listing='life',
   ar=('الصيدلية والدواء والوصفات', 'كيف تحصل على الدواء، ماذا يدفع التأمين والمساهمة الشخصية، الدواء بلا وصفة، والسفر مع أدوية تحتاج ورقة.'),
   nl=('Apotheek, recepten en medicijnen', 'Hoe je medicijnen krijgt, wat de verzekering betaalt, de eigen bijdrage, medicijnen zonder recept en op reis met een verklaring.'),
   related=['huisarts-registration', 'health-insurance-2027', 'huisartsenpost-hap-out-of-hours-care', 'flight-travel-rights']),
 'flight-travel-rights': dict(tpl='traffic-fines-cjib', cat='money', listing='life',
   ar=('حقوق المسافر: تأخر الطائرة والأمتعة', 'تعويض 250 حتى 600 يورو عند التأخير أو الإلغاء، الشنطة الضائعة، السفر مع الأولاد ونموذج الموافقة، والجمارك.'),
   nl=('Reisrechten: vertraagde vlucht en bagage', '€ 250 tot € 600 bij vertraging of annulering, kwijtgeraakte bagage, reizen met kinderen en toestemmingsformulier, en de douane.'),
   related=['passport-id-refugee-travel-document', 'consumer-rights-returns-warranty', 'school-attendance-leave', 'benefits-abroad']),
 'working-hours-breaks-nights': dict(tpl='employment-contracts-labor-law-2026', cat='work', listing='work',
   ar=('ساعات العمل والاستراحة والليل', 'الحد الأقصى 12 ساعة في الوردية، الاستراحة، 11 ساعة راحة، قواعد الليل والأحد، والشكوى عند Arbeidsinspectie.'),
   nl=('Werktijden, pauzes en nachtdienst', 'Maximaal 12 uur per dienst, pauzes, 11 uur rust, regels voor nacht en zondag, en melden bij de Arbeidsinspectie.'),
   related=['holiday-days-allowance', 'employment-contracts-labor-law-2026', 'temporary-agency-work-rights', 'dutch-payslip-explained']),
 'holiday-days-allowance': dict(tpl='employment-contracts-labor-law-2026', cat='work', listing='work',
   ar=('أيام الإجازة وvakantiegeld', '20 يوماً على الأقل للدوام الكامل، 8% بدل عطلة، متى تنتهي أيام 2026، الإجازة عند المرض، وعيد الفطر والأضحى.'),
   nl=('Vakantiedagen en vakantiegeld', 'Minstens 20 dagen bij een volle week, 8% vakantiegeld, wanneer je dagen van 2026 vervallen, ziekte en vrij voor het Suikerfeest.'),
   related=['working-hours-breaks-nights', 'employment-contracts-labor-law-2026', 'dutch-payslip-explained', 'sick-pay-ziektewet-wia']),
 'school-attendance-leave': dict(tpl='dutch-school-system-basisschool', cat='education', listing='education',
   ar=('الدوام المدرسي وإجازة العيد والسفر', 'المدرسة إلزامية من 5 سنوات، كيف تبلّغ عن العيد، متى يُسمح بالسفر خارج العطلة، والغرامة عند الغياب.'),
   nl=('Leerplicht: vrij voor Suikerfeest of reis', 'Leerplicht vanaf 5 jaar, vrij melden voor het Suikerfeest, wanneer reizen buiten de vakantie mag en wanneer je een boete krijgt.'),
   related=['dutch-school-system-basisschool', 'secondary-school-advice-2027', 'flight-travel-rights', 'kinderbijslag-guide']),
 'turning-18-checklist': dict(tpl='single-parent-support', cat='benefits', listing='family',
   ar=('صار عمرك 18: ماذا ترتّب؟', 'تأمين صحي باسمك، zorgtoeslag، دعم الدراسة، الضريبة، التبرع بالأعضاء، وما يتوقف عند الأهل، حسب الترتيب الزمني.'),
   nl=('18 worden: checklist', 'Eigen zorgverzekering, zorgtoeslag, studiegeld, belasting, donorregister en wat er voor je ouders stopt, op volgorde van tijd.'),
   related=['student-finance', 'zorgtoeslag-guide', 'youth-jobs-internship-stage', 'parental-authority-foster']),
 'parental-authority-foster': dict(tpl='single-parent-support', cat='benefits', listing='family',
   ar=('السلطة الأبوية وpleegzorg', 'من يقرر عن الطفل، الاعتراف به، اختيار وصي مجاناً، ماذا يحدث عند Raad voor de Kinderbescherming، وتعويض العائلة البديلة.'),
   nl=('Ouderlijk gezag, voogd en pleegzorg', 'Wie over een kind beslist, erkennen, gratis een voogd aanwijzen, wat de Raad voor de Kinderbescherming doet en de pleegvergoeding.'),
   related=['divorce-children-alimony-custody', 'marriage-partnership-cohabitation', 'legal-aid-lawyer-toevoeging', 'turning-18-checklist']),
 'benefits-abroad': dict(tpl='social-assistance-bijstand', cat='benefits', listing='support',
   ar=('السفر أو الانتقال مع المساعدات', 'كم تستطيع أن تسافر مع bijstand وWW وWIA وAIO وAOW، كيف تبلّغ، وماذا يحدث للمساعدة إذا انتقلت للخارج.'),
   nl=('Uitkering en buitenland', 'Hoe lang je weg mag met bijstand, WW, WIA, AIO of AOW, hoe je dat meldt en wat er gebeurt als je naar het buitenland verhuist.'),
   related=['social-assistance-bijstand', 'aow-aio-pension', 'unemployment-benefit-ww', 'change-address-netherlands']),
})

def short_titles():
    m = {}
    for lang, pat in (('ar', 'categories/*.html'), ('nl', 'nl/categories/*.html')):
        for f in glob.glob(f'{REPO}/{pat}'):
            for s, t in re.findall(r'<a href="/(?:nl/)?articles/([a-z0-9-]+)\.html">(.*?)</a>', open(f, encoding='utf-8').read()):
                m.setdefault((s, lang), re.sub('<[^>]+>', '', t))
    for s, c in NEW.items():
        m[(s, 'ar')], m[(s, 'nl')] = c['ar'][0], c['nl'][0]
    return m


def clone(slug, lang, c, st):
    pre = 'nl/' if lang == 'nl' else ''
    t = open(f"{REPO}/{pre}articles/{c['tpl']}.html", encoding='utf-8').read().replace(c['tpl'] + '.html', slug + '.html')
    # drop page-specific correction notices (dated "— تصحيح/correctie" asides) right after the meta block
    t = re.sub(r'<aside class="notice"><span>[^<]*(تصحيح|[Cc]orrectie|[Hh]erstel)[^<]*</span></aside>', '', t)
    href = (lambda s: f'/{pre}articles/{s}.html')
    items = ''.join(f'<li><a href="{href(s)}"><span>{html.escape(st[(s, lang)])}</span></a></li>' for s in c['related'])
    t = re.sub(r'(<section><h2><span>(?:أدلة مرتبطة|Gerelateerde gidsen|[^<]*)</span></h2><ul>).*?(</ul></section>)',
               lambda m: m.group(1) + items + m.group(2), t, 1, re.S)
    cat_ar, cat_nl = CAT_NAME[c['cat']]
    items2 = ''.join(f'<li><a href="{href(s)}">{html.escape(st[(s, lang)])}</a></li>' for s in c['related'])
    all_lbl = (f'جميع أدلة: {cat_ar}' if lang == 'ar' else f'Alle gidsen: {cat_nl}')
    t = re.sub(r'(<section class="related-guides"><h2>[^<]*</h2><ul>).*?</ul><a href="[^"]*">[^<]*</a>',
               lambda m: m.group(1) + items2 + f'</ul><a href="/{pre}categories/{c["cat"]}.html">{all_lbl}</a>', t, 1, re.S)
    open(f"{REPO}/{pre}articles/{slug}.html", 'w', encoding='utf-8').write(t)


def sitemap_add(slug):
    p = f'{REPO}/sitemap.xml'; s = open(p, encoding='utf-8').read()
    def entry(loc):
        return (f'  <url>\n    <loc>{BASE}{loc}</loc>\n    <lastmod>{DATE_ISO}</lastmod>\n'
                f'    <xhtml:link rel="alternate" hreflang="ar" href="{BASE}/articles/{slug}.html"/>\n'
                f'    <xhtml:link rel="alternate" hreflang="nl" href="{BASE}/nl/articles/{slug}.html"/>\n'
                f'    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE}/articles/{slug}.html"/>\n  </url>\n')
    for loc in (f'/articles/{slug}.html', f'/nl/articles/{slug}.html'):
        if f'<loc>{BASE}{loc}</loc>' not in s:
            s = s.replace('</urlset>', entry(loc) + '</urlset>')
    open(p, 'w', encoding='utf-8').write(s)


def category_add(slug, c):
    for lang in ('ar', 'nl'):
        pre = 'nl/' if lang == 'nl' else ''
        p = f"{REPO}/{pre}categories/{c['cat']}.html"; s = open(p, encoding='utf-8').read()
        if f'/{pre}articles/{slug}.html' in s:
            continue
        title, desc = c[lang]
        card = f'<article class="topic-card"><h2><a href="/{pre}articles/{slug}.html">{html.escape(title)}</a></h2><p>{html.escape(desc)}</p></article>'
        i = s.rfind('</div></main>')
        if i < 0:  # Dutch pages: cards live in the first topic grid (h3 cards)
            card = card.replace('h2>', 'h3>'); g = s.find('<div class="topic-grid">'); i = s.find('</div></section>', g); assert 0 < g < i, p
        s = s[:i] + card + s[i:]
        open(p, 'w', encoding='utf-8').write(s)


def listing_move(slug, c):
    for lang in ('ar', 'nl'):
        pre = 'nl/' if lang == 'nl' else ''
        p = f'{REPO}/{pre}articles.html'; s = open(p, encoding='utf-8').read()
        # remove old legacy card if present
        s = re.sub(r'<article class="guide-card"[^>]*>(?:(?!</article>).)*?/' + pre + 'articles/' + slug + r'\.html.*?</article>', '', s, flags=re.S)
        title, desc = c[lang]
        chk = f'تحقق من المصادر: {DATE_AR}' if lang == 'ar' else f'Broncontrole: {DATE_NL}'
        card = (f'<article class="guide-card" data-guide-card data-topic="{c["listing"]}" data-search="{html.escape(title + " " + desc + chk)}">'
                f'<h3><a href="/{pre}articles/{slug}.html"><span>{html.escape(title)}</span></a></h3><p><span>{html.escape(desc)}</span></p>'
                f'<p class="muted"><span>{chk}</span></p></article>')
        m = re.search(r'<section id="' + c['listing'] + r'" data-cluster>.*?(</div></section>)', s, re.S); assert m, (p, c['listing'])
        s = s[:m.start(1)] + card + s[m.start(1):]
        open(p, 'w', encoding='utf-8').write(s)


def pairs_add(slug):
    p = f'{REPO}/docs/language-pairs.json'; d = json.load(open(p, encoding='utf-8'))
    if f'articles/{slug}.html' not in d:
        d.append(f'articles/{slug}.html')
        json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)


if __name__ == '__main__':
    st = short_titles()
    for slug in sys.argv[1:]:
        c = NEW[slug]
        for lang in ('ar', 'nl'):
            clone(slug, lang, c, st)
        sitemap_add(slug); category_add(slug, c); listing_move(slug, c); pairs_add(slug)
        print('scaffolded', slug)
