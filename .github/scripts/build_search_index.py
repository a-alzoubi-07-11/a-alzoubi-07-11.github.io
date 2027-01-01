#!/usr/bin/env python3
"""Build assets/search-index.json for the site search.

Run after adding or renaming articles (the "Search index bot" workflow does this
automatically on every push that touches HTML pages):
    python3 .github/scripts/build_search_index.py            # rebuild + report changes
    python3 .github/scripts/build_search_index.py --check    # exit 1 if the index is stale

New articles need no manual step: their topic is read from the category pages that
link to them, and basic keywords come from the title, slug and Dutch terms. Hand-written
aliases (ALIASES below) improve results further for colloquial searches.

Each entry: u (url), l (ar|nl), y (guide|tool|topic|page), t (title), d (description),
h (headings), c (topic label), k (aliases: colloquial Arabic, Dutch terms,
transliterations and common misspellings that should find this page).
"""
from __future__ import annotations
import argparse, html, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# Topic of each guide (slug -> category file name)
TOPIC = {
 'bsn-municipality-registration':'housing سجل البلدية بي ار بي موعد البلدية تسجيل السكن عنوان بريدي BRP afspraak gemeente sofinummer burgerservicenummer','digid-registration-guide':'housing','health-insurance-newcomers':'housing',
 'huisarts-registration':'housing طبيب عام تسجيل عند طبيب طوارئ ليلاً خط الطوارئ 112 huisartsenpost spoed apotheek inschrijven huisarts','change-address-netherlands':'housing','health-insurance-2027':'housing',
 'cbr-driving-license-netherlands':'housing امتحان السواقة امتحان نظري امتحان عملي مدرسة سواقة دروس سواقة theorie-examen praktijkexamen rijschool','energy-contracts-saving-2026':'money',
 'family-reunification-mvv-ind':'residence','asylum-family-reunification':'residence','eu-permanent-residence-netherlands':'residence','permanent-residence-asylum-route':'residence','permanent-residence-regular-route':'residence',
 'dutch-naturalisation-guide':'residence جواز هولندي الجنسية بعد 5 سنوات حفل التجنيس التخلي عن الجنسية naturalisatieceremonie afstandsplicht','inburgering-integration-law-2026':'residence','nt2-b1-exam-guide':'residence',
 'employment-contracts-labor-law-2026':'work فصل من العمل فترة التجربة عقد مؤقت عقد دائم proeftijd ontslag transitievergoeding opzegtermijn','minimum-wage-netherlands':'work','dutch-payslip-explained':'work',
 'zero-hours-contract':'work عقد الطلب عقد بدون ساعات شغل بالاستدعاء ساعات قليلة عرض ساعات ثابتة بعد 12 شهر nulurencontract oproepkracht min-max contract 3 uur vaste uren aanbod','temporary-agency-work-rights':'work','kvk-zzp-business-netherlands':'work','trending-jobs-2026':'work',
 'mbo-hbo-wo-comparison':'education الفرق بين المعهد والجامعة جامعة تطبيقية جامعة بحثية بكالوريوس ماستر hogeschool universiteit bachelor master verschil mbo hbo wo','mbo-conditions':'education','bol-bbl-comparison':'education','student-finance':'education',
 'mbo-dutch-language-options':'education الدراسة بالإنجليزي معهد بدون هولندي تعلم الهولندي للدراسة لغة المعهد Nederlands als tweede taal mbo nieuwkomers taaleis entree','diploma-evaluation-sbb':'education','dutch-school-system-basisschool':'education',
 'zorgtoeslag-guide':'benefits','housing-rent-allowance-2026':'benefits','kinderbijslag-guide':'benefits',
 'kindgebonden-budget-guide':'benefits بدل الأطفال الإضافي فلوس الأولاد من الضرائب kindgebonden budget bedrag 2026','childcare-allowance-kinderopvangtoeslag':'benefits','toeslagpartner-guide':'benefits',
 'toeslagen-income-update':'benefits تحديث الدخل البدلات ارجاع البدلات دين البدلات inkomen doorgeven voorschot','annual-tax-return-2026':'money','municipal-taxes-exemption-kwijtschelding':'money',
 'essential-apps-netherlands':'تطبيقات تطبيق برامج الموبايل ابلكيشن ديجي دي ديجيد تطبيق digid تطبيق 9292 تطبيق ns تطبيق القطار ovpay mijnoverheid berichtenbox صندوق رسائل الحكومة thuisarts nl-alert ان ال الرت تطبيقات هولندا apps app downloaden handige apps nieuwkomers',
 'ind-income-requirement-bruto-netto':'شرط الدخل IND دخل كافي bruto netto sv-loon راتب اجمالي صافي لم الشمل inkomenseis normbedrag IND bruto of netto vakantiegeld',
 'netto-salaris':'حاسبة الراتب الصافي netto bruto راتب صافي اجمالي ضريبة loonheffing arbeidskorting heffingskorting netto salaris berekenen bruto netto calculator',
 'huisartsenpost-hap-out-of-hours-care':'دكتور بالليل طوارئ طبيب مناوب اسعاف سبت واحد huisartsenpost hap spoed seh weekend',
 'mijn-agenda':'مواعيد مواعيدي تقويم ايمتى تنزل الفلوس ايمتى بينزل متى تنزل الزورخ توسلاخ المرتجعات تاريخ الدفع نزلت كيندربايسلاخ دفعة اخر يوم betaaldatum betaaldatums betaaldag toeslagen wanneer uitbetaald zorgtoeslag huurtoeslag kinderbijslag duo aow 2027 agenda deadline payment dates',
 'bezwaartermijn':'مهلة الاعتراض bezwaar اعتراض طعن beroep آخر يوم مهلة 6 أسابيع رسالة البلدية الضرائب IND bezwaartermijn berekenen termijn bezwaar maken',
 'changes-1-january-2027':'تغييرات 2027 ماذا يتغير يناير السنة الجديدة eigen risico 400 huurverhoging salderen paspoort prijs wat verandert 1 januari 2027 nieuwe regels',
 'prinsjesdag-2026-changes':'money ميزانية الحكومة التغييرات القادمة قرارات الميزانية الضرائب الجديدة miljoenennota begroting 2027 wat verandert',
}
TOPIC_LABEL = {
 'ar': {'housing':'السكن والحياة اليومية','residence':'الإقامة ولمّ الشمل','work':'العمل والراتب','education':'الدراسة والتعليم','benefits':'الإعانات والمرتجعات الضريبية','money':'المال والضرائب'},
 'en': {'housing':'Housing and daily life','residence':'Residence and family reunification','work':'Work and salary','education':'Study and education','benefits':'Allowances and benefits','money':'Money and taxes'},
 'nl': {'housing':'Wonen en dagelijks leven','residence':'Verblijf en gezinshereniging','work':'Werk en salaris','education':'Studie en onderwijs','benefits':'Toeslagen en uitkeringen','money':'Geld en belastingen'},
}
TOPIC_ALIASES = {
 'childcare-gastouder-bso':'حضانة روضة مربية جليسة اطفال بعد المدرسة حضانة اطفال قبل المدرسة kinderopvang gastouder bso peuteropvang peuterspeelzaal creche kinderdagverblijf oppas childcare',
 'insurance-overview':'تأمينات كل التأمينات شو التأمينات الضرورية تأمين الزامي تأمين سفر تأمين قانوني تأمين جنازة verzekering verzekeringen reisverzekering rechtsbijstand opstal inboedel uitvaartverzekering welke verzekering insurance',
 'energy-moving-house-meters':'كهرباء غاز نقل بيت عداد كهرباء عداد غاز عداد ذكي قطع الكهرباء قطع الغاز ما قدرت ادفع الكهرباء slimme meter meterstand energie verhuizen afsluiten afgesloten netbeheerder stroom gas',
 'home-insulation-subsidies':'عزل البيت عزل شباك زجاج مزدوج مضخة حرارية الواح شمسية دعم العزل البيت بارد رطوبة isolatie isoleren warmtepomp subsidie isde dubbel glas zonnepanelen warmtefonds energielabel',
 'waste-recycling-municipality':'زبالة نفايات قمامة فرز الزبالة رمي عفش اثاث قديم حاوية بلاستيك زجاج ورق استرجاع قناني afval afvalscheiding grofvuil milieustraat statiegeld container afvalkalender vuilnis',
 'privacy-rights-avg':'خصوصية بيانات بياناتي نسخة الهوية نسخة الاقامة صورة الهوية رقم bsn مين بحقله حذف بياناتي privacy avg gdpr kopie id kopie paspoort gegevens verwijderen inzage datalek',
 'informal-care-mantelzorg':'رعاية ابي امي مريضة قريب مريض اهتم بوالدي اجازة رعاية ابني مريض والشغل mantelzorg mantelzorger zorgverlof calamiteitenverlof kortdurend langdurend respijtzorg pgb',
 'medicines-pharmacy':'صيدلية دواء ادوية وصفة طبية سفر مع دواء دوا مضاد حيوي apotheek medicijnen recept medicijn eigen bijdrage antibiotica paracetamol schengenverklaring opiumwet dienstapotheek',
 'flight-travel-rights':'طيارة طائرة تأخرت الطيارة الغاء رحلة تعويض طيران شنطة ضاعت شنطتي سفر مع الاولاد موافقة سفر جمارك مطار vlucht vertraagd geannuleerd vertraging bagage koffer kwijt toestemmingsformulier douane schiphol',
 'working-hours-breaks-nights':'ساعات العمل كم ساعة دوام استراحة شغل ليلي وردية ليل شغل الاحد ساعات اضافية اوفرتايم werktijden arbeidstijdenwet pauze nachtdienst overwerk overuren zondag werken rooster',
 'holiday-days-allowance':'اجازة سنوية ايام الاجازة عطلة بدل العطلة فلوس العطلة فاكانسي خيلد 8 بالمية اجازة العيد من الشغل vakantiedagen vakantiegeld vakantietoeslag verlof vrij vragen onbetaald verlof suikerfeest',
 'school-attendance-leave':'غياب المدرسة اجازة من المدرسة عيد الفطر المدرسة عيد الاضحى سفر وقت المدرسة غرامة المدرسة ابني ما بروح عالمدرسة leerplicht leerplichtambtenaar verlof school spijbelen suikerfeest offerfeest vrij schoolverzuim',
 'turning-18-checklist':'عمر 18 صار عمري 18 ابني صار 18 سن الرشد بلوغ 18 تأمين صحي عمر 18 18 worden 18 jaar achttien checklist volwassen zorgverzekering 18 kinderbijslag stopt donorregister turning 18',
 'parental-authority-foster':'سلطة ابوية وصاية وصي اعتراف بالطفل حماية الطفل اخذو الاولاد يوخد زورخ يوخدزورخ عائلة بديلة كفالة طفل ouderlijk gezag voogdij voogd erkenning erkennen jeugdzorg raad voor de kinderbescherming ots pleegzorg pleegouder gezagsregister',
 'benefits-abroad':'سفر مع المساعدة سافر وانا باخد مساعدة كم يوم مسموح سافر على سوريا اجازة مساعدة البلدية انتقل للعيش بالخارج uitkering buitenland vakantie bijstand 4 weken 13 weken aio emigreren export uitkering meenemen',
 'stage-vinden':'ستاج ستاجة ستاجه تدريب متدرب مكان تدريب لاقي ستاج لير بدرايف ليربدرايف شركات بتقبل متدربين مستشفى تدريب stage stageplaats stageplek leerbedrijf leerbedrijven erkend leerbaan bbl bpv stagemarkt ziekenhuis stagiair internship placement',
 'ind-recognised-sponsor-work-permit-route':'كفيل شركة كفالة سبونسر اقامة عمل دعوة شركة تأشيرة عمل فيزا عمل هولندا IND recognised sponsor erkend referent GVVA kennismigrant blauwe kaart zoekjaar',
 'pre-master-schakeljaar-ects-credits':'بري ماستر بريماستر ماستر ماجستير سنة تحضيرية سنة انتقالية سنة تحويلية نقاط نظام النقاط كريدت pre-master premaster schakeljaar schakelprogramma ects ec studiepunten bsa collegegeld master',
 'study-in-netherlands-universities-costs-international':'دراسة في هولندا جامعات معاهد ماجستير طلاب دوليين تكاليف رسوم دراسة collegegeld universiteit hogeschool studievisum اقامة دراسة',
 'uaf-study-work-programmes-refugees':'UAF لاجئين دراسة عمل اطباء مهندسين زورخ زورغ تحضير دراسي برامج مجانية vluchtelingstudent studiefinanciering',
 'enschede-twente-guide':'انسخيده انسخدة انشخيده إنسخيده اينسخيده بلدية انسخيده بلدية إنسخيده تونته توينتي تفينته twente enschede السكن في انسخيده بيت في انسخيده بيوت انسخيده woninghuren وونينغ هورن دومين domijn de woonplaats ons huis ستادسكانتور stadskantoor wijkwijzer فايكفايزر مساعدة البلدية انسخيده الاضافة الفردية انسخيده kindpakket gemeentepolis انسخيده الحياة في انسخيده gids enschede wonen enschede gemeente enschede inschrijven enschede huurwoning enschede hulp enschede minima enschede',
 'dental-care-children-adults':'طبيب الاسنان طبيب أسنان دكتور اسنان دكتور الأسنان الاسنان أسنان الأطفال اسنان ولادي سني بيوجعني ضرسي بيوجعني حشوة حشوات تلبيس اسنان تاج جسر زراعة اسنان زرعة طقم اسنان طقم أسنان سنان صناعية تقويم تقويم الاسنان تقويم ولادي سلك اسنان خلع ضرس ضرس العقل تنظيف الاسنان تنظيف الجير هل التأمين بيغطي الاسنان التأمين ما بيغطي الاسنان تأمين الاسنان تامين اسنان كم سعر طبيب الاسنان اسعار الاسنان tandarts tandartsverzekering aanvullende tandartsverzekering mondzorg kunstgebit gebitsprothese klikgebit beugel orthodontie orthodontist kaakchirurg verstandskies vulling kroon brug implantaat tandsteen mondhygiënist gebitsreiniging tandartskosten tandarts vergoeding tandarts kinderen tandarts gratis offerte tandarts NZa tarieven bijzondere tandheelkunde gemeentepolis',
 'housing':'سكن بيت بلدية gemeente wonen بداية وصول جديد قادم',
 'residence':'اقامة إقامة هجرة IND verblijf لجوء',
 'work':'شغل عمل وظيفة راتب معاش werk baan salaris',
 'education':'دراسة مدرسة جامعة معهد تعليم studie school opleiding',
 'benefits':'مرتجعات ضريبية بدل بدلات مساعدة مساعدات دعم فلوس الحكومة toeslag toeslagen uitkering',
 'money':'ضريبة ضرائب فلوس مال belasting geld',
}

# Words people actually type (colloquial Arabic, Dutch, transliterations, misspellings).
ALIASES = {
 'home-swap-find-rental-netherlands':'تبديل بيت تبديل بيوت بدي بدل بيتي مبادلة سكن كيف الاقي بيت ايجاد بيت بيت للايجار بيت اكبر woningruil ruilwoning huis ruilen huurwoning zoeken funda pararius kamernet woningnet',
 'buying-first-home-netherlands':'شراء بيت اشتري بيت قرض بيت رهن عقاري هيبوتيك hypotheek huis kopen koopwoning overdrachtsbelasting notaris NHG makelaar بيت ملك',
 'marriage-partnership-cohabitation':'زواج عرس كتب كتاب عقد قران زواج مدني زواج ديني تسجيل زواج زواج من سوريا trouwen huwelijk geregistreerd partnerschap samenwonen samenlevingscontract',
 'divorce-children-alimony-custody':'طلاق انفصال خلع نفقة حضانة الاولاد زيارة الاولاد طلقني بدي طلق scheiden echtscheiding alimentatie kinderalimentatie ouderschapsplan gezag omgang',
 'death-funeral-inheritance-anw':'وفاة موت دفن جنازة مقبرة اسلامية نقل جثمان ميراث ورثة راتب ارملة overlijden uitvaart begrafenis erfenis nabestaanden anw testament',
 'work-pension-netherlands':'معاش تقاعد بنسيون pensioen معاش الشغل صندوق التقاعد mijnpensioenoverzicht pensioenfonds uitvoerder تقاعد العمل',
 'consumer-rights-returns-warranty':'ارجاع غرض ارجاع بضاعة كفالة ضمان استرجاع فلوس طلبية اونلاين جهاز خربان retour retourneren garantie bedenktijd webwinkel klacht consument',
 'secondary-school-advice-2027':'مدرسة ثانوية اعدادي نصيحة المدرسة امتحان الصف الثامن سيتو cito doorstroomtoets schooladvies vmbo havo vwo gymnasium groep 8 brugklas middelbare school',
 'passport-id-refugee-travel-document':'جواز سفر جواز لاجئ وثيقة سفر باسبور هوية ضاع الجواز سعر الجواز paspoort vluchtelingenpaspoort vreemdelingenpaspoort identiteitskaart ID kaart reisdocument',
 'safety-police-discrimination-help':'شرطة بوليس بلاغ شكوى سرقة دراجة مسروقة عنف منزلي ضرب تهديد عنصرية تمييز تحرش جيران ازعاج politie aangifte melding 112 discriminatie veilig thuis huiselijk geweld slachtofferhulp burenoverlast',
 'car-rdw-apk-buy-register':'ار دي في ار دي دبليو اردي في اردي في الارديفي RDW سيارة شراء سيارة سيارة مستعملة تسجيل سيارة نقل ملكية نمرة لوحة فحص سيارة فحص تقني ا ب ك APK kenteken overschrijven tenaamstelling vrijwaring schorsen auto kopen verkopen wegenbelasting',
 'youth-jobs-internship-stage':'شغل طلاب شغل صغير شغل السبت شغل عمر 15 شغل عمر 16 تدريب ستاج ستاخ مكان تدريب bijbaan vakantiewerk stage stageplek stagemarkt leerbedrijf minimumjeugdloon stagevergoeding',
 'dismissal-rights-transitievergoeding':'فصل من الشغل طردوني من الشغل انطردت كحشوني تعويض نهاية الخدمة استقالة انهاء العقد ontslag ontslagen transitievergoeding opzegtermijn staande voet vaststellingsovereenkomst ontslag nemen',
 'social-life-volunteering-netherlands':'اصدقاء تعارف حياة اجتماعية وحدة تطوع عمل تطوعي عادات هولندا عيد ميلاد جيران نادي vrijwilligerswerk vrijwilliger vrienden maken taalcafe buurthuis maatje verjaardag',
 'mental-health-help-netherlands':'نفسي نفسية طبيب نفسي دكتور نفسي اكتئاب قلق خوف ارق ما بنام صدمة حرب انتحار psycholoog psychiater ggz depressie angst trauma ptss poh praktijkondersteuner 113 wijkteam',
 'dutch-websites-social-media-guide':'مواقع هولندا مواقع مهمة مواقع حكومية سوشيال ميديا فيسبوك واتساب تيك توك لينكد ان ماركت بلاتس mijnoverheid berichtenbox marktplaats funda facebook whatsapp linkedin instagram tiktok websites',
 'leerbedrijf-bbl-work-and-learn':'ليرب درايف ليربدرايف ليرب بدريف شركة تدريب تدريب مهني شغل ودراسة عمل مع دراسة ستاج stage bbl bol leerbedrijf leerwerkplek stagemarkt sbb opleiding praktijkovereenkomst',
 'fireworks-ban-new-year':'العاب نارية مفرقعات راس السنة ليلة راس السنة منع الالعاب غرامة vuurwerk vuurwerkverbod oud en nieuw jaarwisseling knalvuurwerk',
 'bicycle-ebike-fatbike-rules':'بسكليت بسكليته دراجة دراجه كهربائية فات بايك فاتبايك سكوتر خوذة ضو الدراجة سرقة الدراجة fiets elektrische fiets fatbike snorfiets helm fietslicht gestolen fiets fietsdepot',
 'solar-panels-after-2027':'الواح شمسية طاقة شمسية سولار بطارية ارجاع الكهربا salderen saldering zonnepanelen terugleverkosten terugleververgoeding thuisbatterij',
 'woz-value-objection-2027':'قيمة البيت ضريبة البيت ضريبة العقار رسالة البلدية woz ووز waarde aanslag ozb taxatieverslag bezwaar woz wozwaardeloket',
 'bank-account-cash-rules-2027':'حساب بنكي بنك كاش نقد نقدي 3000 يورو اغلاق الحساب البنك سكر حسابي تحويل مصاري حوالة bankrekening basisbetaalrekening contant geld bank weigert',
 'vog-certificate-of-conduct':'شهادة حسن سلوك لا حكم عليه غير محكوم سجل عدلي فوخ vog verklaring omtrent gedrag justis screening strafblad',
 'mbo-studentenfonds-studietoeslag':'مساعدة الطلاب صندوق الطلاب لابتوب كتب مبو طالب مريض طالب معاق studentenfonds mbo-studentenfonds studietoeslag schoolkosten laptop leermiddelen',
 'bbz-start-business-from-benefits':'افتح مشروع مشروع خاص شغل حر على المساعدة قرض مشروع خطة عمل bbz bijstand zelfstandigen bedrijfskrediet ondernemingsplan starter uitkering',
 'open-restaurant-cafe-permits':'افتح مطعم مطعم كافيه مقهى حلويات فرن محل تصريح رخصة المطعم هاسب نظافة exploitatievergunning horeca restaurant beginnen haccp nvwa alcoholvergunning terras',
 'professional-driver-taxi-truck-bus':'سواق سائق تكسي تاكسي شاحنة شاحنات كميون باص سواقة رخصة شحن اوبر code 95 chauffeur vrachtwagen taxi chauffeurskaart buschauffeur rijbewijs c d nascholing',
 'schengen-visa-family-visit':'فيزا زيارة زيارة الاهل شنغن دعوة كفالة كفيل ام اب زيارة هولندا رفض الفيزا schengenvisum bezoek familie garantstelling uitnodiging formulier 1310 kort verblijf',
 'travel-return-syria-home-country':'السفر الى سوريا زيارة سوريا ارجع على سوريا عودة طوعية سحب الاقامة نزول على سوريا رجعة terugkeer syrië reizen verblijfsvergunning intrekken dtenv iom remigratie',
 'job-search-step-by-step-netherlands':'بدي شغل دور شغل لاقي شغل بحث عن عمل مقابلة عمل رسالة تقديم سيرة ذاتية سي في werk zoeken solliciteren sollicitatiegesprek cv sollicitatiebrief werk.nl uwv',
 'correct-name-birth-date-brp':'تصحيح الاسم تغيير الاسم تاريخ الميلاد 1 يناير واحد واحد اسمي غلط كنية تغيير الكنية المواليد naam wijzigen geboortedatum brp correctie achternaam voornaam justis',
 'disability-work-wajong-support':'اعاقة معاق مرض مزمن فايونغ شغل للمعاقين عمل محمي wajong beperking beschut werk jobcoach arbeidsvermogen loonkostensubsidie banenafspraak',
 'special-education-passend-onderwijs':'مدرسة خاصة توحد فرط حركة صعوبة تعلم عسر قراءة دعم بالمدرسة باص المدرسة passend onderwijs speciaal onderwijs sbo so autisme adhd dyslexie leerlingenvervoer',
 'youth-help-jeugdhulp':'مساعدة الاولاد مشاكل الاولاد يوخت زورخ اخذ الاولاد السوسيال حماية الطفل تربية jeugdzorg jeugdhulp wijkteam cjg opvoeding kinderbescherming veilig thuis',
 'elderly-care-wlz-pgb':'رعاية المسنين دار المسنين كبار السن ابوي مريض امي مريضة راتب رعاية الاهل بي خي بي pgb wlz ciz verpleeghuis thuiszorg zorgkantoor svb',
 'help-children-low-income-kindpakket':'مساعدة ملابس الاولاد سباحة مجاني نادي مجاني لابتوب للاولاد دراجة للاولاد دخل قليل kindpakket leergeld jeugdfonds sport cultuur minimaregeling zwemles stadspas',
 'domestic-violence-forced-marriage':'عنف منزلي ضرب زوجي بيضربني تهديد زواج قسري زواج بالاجبار شرف ملجأ نساء حماية huiselijk geweld veilig thuis blijf van mijn lijf huwelijksdwang eergeweld opvang',
 'military-service-letter-dienstplicht':'رسالة الجيش تجنيد خدمة عسكرية عسكرية جيش هولندا استدعاء dienstplicht dienstplichtbrief defensie leger dienjaar dienmodel enquete',
 'homeless-briefadres-shelter':'بلا بيت ما عندي بيت مشرد عنوان بريدي بريف ادرس نوم عند اصدقاء طرد من البيت اخلاء briefadres dakloos daklozenopvang postadres uitzetting ontruiming',
 'organ-donor-register-choice':'تبرع بالاعضاء متبرع سجل المتبرعين رسالة دونور donor donorregister orgaandonatie geen bezwaar',
 'vaccinations-children-adults':'لقاح لقاحات تطعيم تطعيمات ابرة الانفلونزا كورونا لقاح السفر دفتر اللقاحات vaccinatie prik inenting griepprik rijksvaccinatieprogramma consultatiebureau ggd reisvaccinatie',
 'gifts-zakat-anbi-tax-savings-box-3':'زكاة صدقة تبرع مسجد جامع خصم ضريبي مدخرات ذهب بيت بسوريا عقار بالخارج box 3 anbi giften aftrekken zakat spaargeld vermogen buitenland',
 'voting-netherlands-march-2027':'انتخابات تصويت صوت انتخب حق التصويت بالاقامة 17 مارس verkiezingen stemmen stempas waterschap provinciale staten gemeenteraad machtigen',
 'changes-1-january-2027':'شو بيتغير 2027 ايش يتغير السنة الجديدة تغييرات يناير 2027 تغييرات كانون الثاني القوانين الجديدة 2027 زيادة الراتب الحد الادنى 2027 زيادة الايجار المخاطرة الذاتية 400 جواز السفر 2027 الالواح الشمسية salderen veranderingen 2027 wat verandert er 1 januari nieuwe regels 2027 what changes 2027 new rules january',
 'dental-care-children-adults':'طبيب اسنان دكتور اسنان سنان تامين الاسنان تأمين اسنان اضافي تقويم اسنان طقم اسنان تلبيس اسنان زراعة اسنان خلع ضرس حشوة اسنان الاطفال كم سعر طبيب الاسنان tandarts tandartsverzekering beugel kunstgebit orthodontist vergoeding tandarts dentist dental insurance braces',
 'essential-apps-netherlands':'تطبيقات مهمة برامج الموبايل تطبيقات هولندا تطبيقات للقادمين الجدد تطبيق المواصلات تطبيق ديجي دي تطبيق الحكومة تطبيق الطقس انذار NL-Alert 9292 mijnoverheid thuisarts handige apps nieuwkomers apps newcomers useful apps',
 'ind-income-requirement-bruto-netto':'شرط الدخل IND الدخل المطلوب للاقامة كم لازم راتبي للم الشمل الراتب المطلوب الاقامة الدائمة بروتو نيتو برتو نتو الراتب الاجمالي الصافي قسيمة الراتب IND normbedrag inkomenseis IND bruto netto sv-loon inkomen gezinshereniging income requirement IND gross net',
 'hbo-wo-university-newcomers':'الدراسة في الجامعة الجامعة في هولندا ادرس جامعة دراسة جامعية للاجئين بدي ادرس بالجامعة بدي كمل دراستي اكمال الدراسة هولندا كيف اسجل بالجامعة التسجيل بالجامعة ستوديلينك ستودي لينك studielink شروط القبول بالجامعة الجامعة التطبيقية هوخسخول hogeschool هبو hbo وو wo universiteit يونيفرستيت بكالوريوس ماستر ماجستير بالجامعة معادلة البكالوريا للجامعة الشهادة الثانوية للجامعة لغة الجامعة NT2 programma II B2 للجامعة امتحان 21 colloquium doctum toelatingsonderzoek numerus fixus نوميروس فيكسوس طب بهولندا اقساط الجامعة رسوم الجامعة قسط الجامعة collegegeld instellingscollegegeld UAF يو اي اف مساعدة الطلاب اللاجئين studiefinanciering جامعة فوق 30 levenlanglerenkrediet studiekeuzecheck matching aanmelden 1 mei hbo nieuwkomer studeren statushouder vluchteling studeren universiteit toelating buitenlands diploma',
 'ing-bank-app-card-guide':'تطبيق ING تطبيق البنك نقل تطبيق البنك لموبايل جديد نقل التطبيق لهاتف جديد غيرت موبايلي البنك تفعيل تطبيق ING حظر البطاقة سرقت بطاقتي ضاعت بطاقة البنك بطاقة البنك ضايعة حد السحب رفع حد السحب اشعارات البنك بنك آي إن جي اي ان جي ing app activeren overzetten nieuwe telefoon pas blokkeren opnamelimiet betaalpas kwijt mijn ing bankapp',
 'internet-phone-contract-cancel':'الغاء اشتراك الانترنت الغاء الانترنت الغاء عقد الهاتف الغاء خط الموبايل الغاء الاشتراك فسخ عقد الانترنت ارجاع الراوتر رجعت الراوتر المودم ziggo kpn odido t-mobile زيغو كي بي ان مدة العقد الغاء قبل نهاية العقد نقل الانترنت للبيت الجديد abonnement opzeggen internet opzeggen opzegtermijn modem terugsturen telefoonabonnement',
 'ns-train-ov-chipkaart-ovpay':'القطار المواصلات الباص الترام المترو تذكرة القطار تذكرة NS بطاقة المواصلات اوفي شيب كارت او في شيب اوف باي ovpay الدفع بالبطاقة البنكية بالمواصلات تشيك ان تشيك اوت نسيت اطلع تشيك اوت الدراجة بالقطار البسكليت بالقطار تذكرة البسكليت ov-chipkaart anoniem persoonlijk ns app treinkaartje inchecken uitchecken fietskaart dal ov-pas',
 'permanent-residence-asylum-route':'اقامة دائمة لاجئ اقامة دائمة للاجئين لجوء اقامة دائمة بعد 5 سنوات لجوء asiel onbepaalde tijd اقامة اوروبية للاجئ 6011 asielvergunning permanent verblijf statushouder',
 'permanent-residence-regular-route':'اقامة دائمة ريخولير regulier اقامة دائمة شريك لم شمل اقامة دائمة عمل kennismigrant onbepaalde tijd regulier 6009 اعفاء الدخل 10 سنوات permanent verblijf partner',
 'liability-home-insurance':'تأمين المسؤولية تامين مسؤولية تأمين ضد الغير تأمين الغير تأمين البيت تأمين العفش تأمين الأثاث تأمين المحتويات تأمين الشقة ابني كسر شباك الجيران كسرت تلفون صاحبي الكلب عض تسريب ماء للجيران مين بيدفع الضرر تعويض ضرر شكوى على شركة التأمين كيفيد AVP aansprakelijkheidsverzekering aansprakelijkheid WA-verzekering inboedelverzekering inboedel opstalverzekering opstal woonverzekering schade verzekering eigen risico Kifid schade buren kind aansprakelijk ouders hondenbeet fatbike onverzekerd',
 'diploma-recognition-by-education-level':'شهادتي تعادل ايش شهادتي تعادل ماذا معادلة البكالوريا معادلة الشهادة الثانوية معادلة الثانوية شهادة المعهد المتوسط معادلة الاجازة الجامعية معادلة الماجستير معادلة الدكتوراه تعديل الشهادة لقب دكتور بلا شهادة diploma waard diploma niveau buitenland havo gelijkwaardig nlqf niveau colloquium doctum 21+ toets isk schakelklas nederlandse titel',
 'dutch-government-terms-glossary':'قاموس مصطلحات مصطلحات هولندية كلمات الرسائل الحكومية معنى كلمة ترجمة رسالة بلاستينغ مصطلح glossary woordenlijst begrippen overheidstaal brief uitleg betekenis',
 'asylum-two-status-system-2026':'نظام الحالتين نظام الحالتين اللجوء لاجئ حماية ثانوية اقامة لجوء ثلاث سنوات اقامة مؤقتة اقامة غير محددة تغيير قوانين اللجوء 12 يونيو لم الشمل للحماية الثانوية انتظار سنتين جمع الشمل طلب لم الشمل موقوف IND ما بيبت بطلبي ستاتوس الحماية الاضافية تعديل الاقامة بطاقة اللجوء tweestatusstelsel twee statussen subsidiaire bescherming vluchteling asielvergunning bepaalde tijd onbepaalde tijd nareis nareistermijn migratiepact asielpas pasje statushouder wachttijd nareis IND beslist niet',
 'syrian-documents-legalisation-translation':'وثائق سورية تصديق الوثائق السورية ترجمة محلفة مترجم محلف ترجمة معتمدة شهادة ميلاد سورية عقد زواج سوري دفتر العائلة هوية سورية تصديق الخارجية السورية سفارة دمشق مغلقة تصديق شهادة تصديق اوراق تسجيل الوثائق في البلدية معادلة وثائق اوراق سورية legalisatie legaliseren Syrische documenten beëdigd vertaler beëdigde vertaling vertaling Arabisch geboorteakte huwelijksakte familieboekje Bureau Wbtv buitenlandse akte omzetten BRP inschrijven akte',
 'asylum-residence-hub':'اللجوء مركز اللجوء كل اللجوء مساعدة لاجئين مساعدة قانونية مجانية فلوختيلينغ فيرك VluchtelingenWerk جوريديش لوكيت Juridisch Loket مستشار اجتماعي sociaal raadslieden محقق وطني اومبودسمان ombudsman شكوى ضد IND اين اجد مساعدة منظمات اللاجئين اقامة لجوء اقامة دليل اللجوء asiel hub hulp vluchtelingen gratis juridische hulp klacht overheid nationale ombudsman sociaal raadsman asielzoeker verblijf',
 'bezwaar-objection-letter':'اعتراض رسالة اعتراض اعتراض على قرار اعتراض على التوسلاخ اعتراض على البلدية بيزوار بزوار رفض طلب قرار ظالم محكمة استئناف bezwaar bezwaarschrift bezwaar maken bezwaarbrief pro forma bezwaar ingebrekestelling dwangsom beroep rechtbank griffierecht',
 'legal-aid-lawyer-toevoeging':'محامي مجاني محامي ببلاش محامي على حساب الدولة محامي مدعوم مساعدة قانونية استشارة قانونية جوريديش لوكيت توفوخينغ toevoeging toevoeging advocaat gratis advocaat pro deo advocaat prodeo juridisch loket eigen bijdrage advocaat rechtsbijstand raad voor rechtsbijstand toevoging',
 'scams-phishing-netherlands':'احتيال نصب نصاب رسالة مزيفة رسالة الضرائب مزيفة هاي ماما تصيد فيشينغ سرقة حساب البنك oplichting phishing fishing oplichter hoi mam bankhelpdeskfraude geldezel nepwebshop tikkie fraude fraudehelpdesk quishing',
 'pregnancy-newborn-care':'حمل حامل ولادة قابلة الداية فرلوسكوندخه كرامزورخ ممرضة الولادة تسجيل المولود تسجيل الطفل الاعتراف بالطفل إيكو سونار verloskundige kraamzorg zwanger bevalling aangifte geboorte erkenning 20 wekenecho nipt hielprik kraampakket consultatiebureau',
 'social-housing-sociale-huurwoning':'بيت اجتماعي سكن اجتماعي بيت من البلدية بيت حكومي تسجيل بيت انتظار بيت قائمة انتظار اوخنتي urgentie sociale huurwoning woningcorporatie inschrijven woningnet woninghuren wachttijd loting statushouder woning',
 'tenant-rights-netherlands':'حقوق المستأجر زيادة الإيجار رفع الإيجار الكفالة التأمين المالك صاحب البيت إصلاحات تصليح عطل طرد إخلاء huurverhoging huurcommissie waarborgsom borg verhuurder reparatie gebreken huurrecht ontruiming huurcontract',
 'foreign-driving-license-exchange':'تبديل الرخصة تحويل الرخصة رخصة سورية رخصة عراقية رخصة تركية رخصة أجنبية شوفيرية سواقة 185 يوم معادلة رخصة القيادة رخصة أوروبية بلدية RDW rijbewijs omwisselen buitenlands rijbewijs 185 dagen 30%-regeling expatregeling gezondheidsverklaring rijbewijs inwisselen',
 'traffic-fines-cjib':'مخالفة مرور مخالفة سرعة غرامة كاميرا رادار فلاش مخالفة سير دفع المخالفة اعتراض على مخالفة تقسيط الغرامة انذار رسالة CJIB تضاعف الغرامة verkeersboete bekeuring flitsboete boete betalen betalingsregeling aanmaning beroep mulder cjib flitsfoto boetebase',
 'year-end-checklist-2026':'نهاية السنة قبل 31 ديسمبر تغيير التأمين قائمة مهام تغييرات 2027 السنة الجديدة jaareinde checklist overstappen zorgverzekering 2027 eigen risico 2027 wat verandert 2027',
 'adult-learning-finance':'قرض دراسة للكبار دراسة بعد الثلاثين دراسة بعد 30 قرض DUO قرض التعلم levenlang leven lang leren krediet levenlanglerenkrediet studeren na 30 lening opleiding volwassenen STAP SLIM تمويل الدراسة للكبار',
 'aow-aio-pension':'تقاعد معاش تقاعدي معاش الشيخوخة راتب تقاعد سن التقاعد اي او في aow aow leeftijd pensioen aio aanvulling ouderen SVB معاش الكبار شراء سنوات التقاعد شراء AOW سنوات ناقصة معاش ناقص تقاعد ناقص السفر مع AIO 13 أسبوع ابني ساكن معي inkoop AOW inkopen vrijwillig verzekeren onvolledige AOW AOW-gat kostendeler AIO buitenland 13 weken',
 'birth-parental-leave':'إجازة ولادة اجازة ولادة إجازة أمومة اجازة حمل إجازة أبوة إجازة الأب إجازة الشريك اجازة الوالدين zwangerschapsverlof bevallingsverlof geboorteverlof ouderschapsverlof verlof baby UWV ولادة',
 'debt-help-schuldhulp':'ديون دين مساعدة الديون حل الديون ديون كثيرة قروض غرامات تقسيط schulden schuldhulp schuldsanering wsnp beslag deurwaarder incasso betalingsregeling مأمور تنفيذ حجز',
 'energy-emergency-fund-2027':'صندوق الطاقة صندوق الطوارئ للطاقة فاتورة الكهرباء فاتورة الغاز مساعدة الطاقة دعم الكهرباء دعم الغاز نودفوندس noodfonds noodfonds energie energietoeslag energierekening stroom gas hulp صندوق الكهربا مساعدة فاتورة الطاقة 2027 noodfonds 2027 noodfonds aanvragen noodfonds-check energiefonds energie noodfonds inkomensgrens',
 'sick-pay-ziektewet-wia':'مرض مريض راتب المرض إعانة المرض اعانة مرض عجز عن العمل عاجز عن العمل زيكتيفت وي اي ا ziek ziektewet wia wga iva arbeidsongeschikt ziekmelden loondoorbetaling wajong UWV مرضت بالشغل مرضت وانا عالبطالة مرضت بعد ما خلص العقد خلص عقدي وانا مريض انا مريض مين بيدفعلي معاش المرض كم بيدفع UWV وقت المرض ايام الانتظار تقرير طبيب الشركة طبيب الشركة بدريفسارتس bedrijfsarts خطة العمل plan van aanpak سلفة WIA voorschot قرار WIA تأخر مرض طويل سنتين مرض عجز دائم عجز جزئي ziek uit dienst ziek in de ww wachtdagen maximumdagloon dagloon beslistermijn wia herbeoordeling loongerelateerde uitkering loonaanvulling vervolguitkering re-integratie re-integratieverslag loonsanctie',
 'single-parent-support':'أم وحيدة أب وحيد والد وحيد مطلقة مطلق أم عزباء طلاق انفصال دعم المطلقة alleenstaande ouder alleenstaande moeder kindgebonden budget alo kop iack kinderopvangtoeslag scheiding',
 'social-assistance-bijstand':'مساعدة اجتماعية مساعدة البلدية سوسيال بايستاند بيستاند راتب البلدية معونة دخل البلدية bijstand bijstandsuitkering participatiewet sociale dienst uitkering gemeente',
 'special-assistance-bijzondere-bijstand':'مساعدة خاصة مساعدة إضافية مساعدة طارئة مصاريف غير متوقعة ثلاجة غسالة أثاث بيزوندره bijzondere bijstand extra kosten gemeente hulp inrichting',
 'unemployment-benefit-ww':'بطالة إعانة البطالة اعانة بطالة فقدت عملي فصل من العمل طرد من العمل راتب البطالة ويه ويه ww ww uitkering werkloos ontslag werkloosheidswet UWV',
 'wmo-home-support':'رعاية منزلية مساعدة في البيت تنظيف البيت كرسي متحرك مساعدة كبار السن إعاقة وي ام او wmo huishoudelijke hulp thuiszorg mantelzorg rolstoel woningaanpassing gemeente',
 'zorgtoeslag-guide':'زورخ توسلاخ زورغ توسلاغ زورك زورخ توسلاق بدل التأمين بدل الصحة بدل التامين تعويض التأمين مساعدة التأمين الصحي دعم التأمين zorg toeslag zorgtoeslg zorgtoslag health allowance',
 'housing-rent-allowance-2026':'بدل السكن بدل الإيجار بدل الاجار بدل الايجار مساعدة الإيجار دعم الإيجار هور توسلاخ هورتوسلاخ huur toeslag huurtoesla huurtoeslg rent allowance ايجار اجار',
 'kinderbijslag-guide':'مخصصات الأطفال مخصصات الاولاد فلوس الاولاد فلوس الأطفال راتب الاطفال بدل الأطفال كيندربايسلاخ كيندر بايسلاخ كندر بيسلاخ SVB child benefit kinder bijslag',
 'kindgebonden-budget-guide':'كيندخبوندن بودجيت كيندخيبوندن ميزانية الطفل بدل الطفل الاضافي kindgebonden kind gebonden budget',
 'childcare-allowance-kinderopvangtoeslag':'الحضانة روضة حضانة الأطفال بدل الحضانة كيندروبفانغ kinderopvang opvang creche daycare BSO بدل الحضانة الساعات حضانة بعد المدرسة kinderopvangtoeslag uurprijs gastouder',
 'toeslagpartner-guide':'شريك المرتجعات الضريبية شريك البدلات شريك toeslag partner الزوج الزوجة المساكنة samenwonen شريك الحياة الزوج والزوجة بالبدلات مساكن صديقة صديق نسكن مع بعض عقد شراكة partnerschap fiscale partner gehuwd samenwonend medehuurder kind 18 ouder inwonend',
 'toeslagen-income-update':'تغيير الدخل تعديل الدخل ميين توسلاخن mijn toeslagen زاد راتبي ترجيع بدلات terugbetalen',
 'family-reunification-mvv-ind':'لم الشمل لمشمل لم شمل جمع الشمل لم شمل الزوجة لم شمل الزوج زوجتي خطيبتي MVV gezinshereniging partner IND دخل لم الشمل امتحان السفارة inburgering buitenland',
 'asylum-family-reunification':'لم شمل اللجوء نارايس nareis لاجئ لجوء asiel لم الشمل للاجئين لمشمل لاجئ لم شمل الأولاد لم شمل الزوجة لاجئ ثلاثة أشهر مهلة 3 أشهر وثائق DNA فحص الحمض nareisaanvraag verblijfsvergunning asiel gezinsleden',
 'eu-permanent-residence-netherlands':'اقامة دائمة إقامة دائمة دائمة اقامة طويلة onbepaalde tijd permanent verblijf langdurig ingezetene إقامة غير محدودة إقامة دائمة 5 سنوات verblijfsvergunning onbepaalde tijd EU-langdurig ingezetene',
 'dutch-naturalisation-guide':'الجنسية الجنسية الهولندية التجنس تجنيس تجنس التجنيس الجواز الهولندي باسبور هولندي جنسية هولندا naturalisatie nederlander worden nederlanderschap',
 'inburgering-integration-law-2026':'الاندماج اندماج انبورخرينغ انبرخرنغ inburgeren inburgering امتحان الاندماج DUO inburgering دورة الاندماج مدرسة اللغة PVT خطة الاندماج B1 route Z route onderwijsroute inburgeringsplicht',
 'nt2-b1-exam-guide':'امتحان اللغة امتحان الدولة NT2 B1 B2 staatsexamen لغة هولندية امتحان اللغة الهولندية امتحان الدولة نت تو ستاتس اكزامن مستوى بي ون مستوى بي تو تسجيل امتحان سعر الامتحان staatsexamen nt2 programma I II taalexamen',
 'employment-contracts-labor-law-2026':'عقد عقد العمل كونتراكت vast contract tijdelijk contract arbeidscontract ثابت مؤقت',
 'minimum-wage-netherlands':'اقل معاش معاش بالساعة الحد الادنى الحد الأدنى للأجور اقل راتب أقل راتب الاجر بالساعة كم الراتب minimumloon minimum loon',
 'dutch-payslip-explained':'ورقة المعاش كشف الراتب قسيمة الراتب ورقة الراتب سليب loonstrook صافي اجمالي bruto netto الضريبة على الراتب',
 'zero-hours-contract':'صفر ساعات نول اورن nul uren oproep min max عقد عند الطلب',
 'temporary-agency-work-rights':'مكتب عمل مكتب تشغيل وكالة توظيف اوتسيند اوتزيند uitzendbureau uitzend وكالة العمالة اوتسيندبورو اتسيند شركة تشغيل عقد A B C مرحلة عقد وكالة uitzendkracht fase A fase B uitzendovereenkomst inlener ABU NBBU',
 'kvk-zzp-business-netherlands':'شغل حر عمل حر فريلانسر شركة مشروع تسجيل شركة كاكافا KVK ZZP zelfstandige فتح شركة سجل تجاري رقم كي في كي ضريبة BTW عمل مستقل فري لانس بيزنس eenmanszaak btw-nummer ondernemer kleineondernemersregeling KOR',
 'trending-jobs-2026':'وظائف مطلوبة شغل مطلوب نقص العمال مهن مطلوبة شغل سريع وظائف كثيرة نقص عمالة شغل في التمريض شغل في البناء فنيين وظائف للأجانب kansberoepen tekortberoepen vacatures UWV beroepen werk zoeken',
 'student-debt-repayment-duo':'سداد قرض الدراسة رجع القرض ترجيع الستوفي دين الدراسة دين الستوفي قسط DUO كم ادفع لدوو تخفيض القسط ايقاف الدفع اعفاء من القرض شطب الدين فائدة القرض studieschuld terugbetalen aflossen DUO schuld aflosfase aanloopfase maandbedrag verlagen aflosvrije periode draagkracht SF35 SF15 rente studieschuld kwijtschelding studielening terugbetalen betalingsregeling DUO',
 'student-finance':'منحة قرض الدراسة قرض ستوفي ستودي studiefinanciering DUO دعم الطلاب تمويل الدراسة ستوفي فلوس الدراسة منحة أداء منحة إضافية تذكرة السفر للطلاب studiefinanciering aanvullende beurs studentenreisproduct',
 'mbo-conditions':'ام بي او امبو MBO شروط التسجيل معهد مهني التسجيل في المعهد شروط المعهد المهني MBO مستوى 1 2 3 4 انتري entree toelatingseisen mbo inschrijven mbo niveau 1 2 3 4 lesgeld',
 'mbo-hbo-wo-comparison':'جامعة هبو HBO WO الفرق بين MBO HBO',
 'bol-bbl-comparison':'دراسة مع عمل تدريب ستاج stage BOL BBL تدريب مهني دراسة وشغل عمل مع دراسة راتب أثناء الدراسة leerbaan beroepsopleidende leerweg beroepsbegeleidende leerweg stage leerbedrijf',
 'mbo-dutch-language-options':'اللغة الهولندية للدراسة لا اتكلم هولندي',
 'diploma-evaluation-sbb':'معادلة الشهادة تعديل الشهادة تقييم الشهادة IDW nuffic SBB diploma waardering معادلة شهادة جامعية الاعتراف بالشهادة تقييم الشهادة الأجنبية diplomawaardering IDW Nuffic buitenlands diploma',
 'dutch-school-system-basisschool':'مدرسة الأطفال ابتدائي بازيس سخول basisschool تسجيل الطفل في المدرسة مدرسة ابتدائية تسجيل الأولاد بالمدرسة المدرسة الإلزامية صف مدرسة الأطفال روضة leerplicht groep 1 schoolkeuze VO middelbare school',
 'bsn-municipality-registration':'رقم بي اس ان BSN البلدية خيمينته gemeente تسجيل العنوان inschrijven',
 'digid-registration-guide':'ديجي دي ديجيد ديجد DigiD دجي دي كلمة السر الحكومية رمز التفعيل رسالة التفعيل تطبيق ديجيد ID check ديجي دي ما وصلني activeringscode DigiD app sms-controle inloggen',
 'health-insurance-newcomers':'تأمين صحي تامين صحي zorgverzekering eigen risico الإيجار الذاتي تأمين تأمين للقادمين الجدد غرامة التأمين أربعة أشهر basisverzekering CAK boete zorgverzekeraar verplicht verzekeren تأمين بأثر رجعي الإقامة الجديدة تأمين بعد الإقامة حامل الإقامة تأمين صحي للاجئين تغيير التأمين تغيير شركة التأمين قبل 1 يناير ما دفعت التأمين متأخرات التأمين ديون التأمين الصحي تأمين البلدية رسالة CAK غرامة CAK statushouder terugwerkende kracht overstappen zorgverzekering premieachterstand wanbetaler bestuursrechtelijke premie gemeentepolis vrijwillig eigen risico eigen risico 2027',
 'health-insurance-2027':'تأمين 2027 تغيير التأمين zorgverzekering 2027 ارخص تأمين تأمين السنة الجديدة قسط التأمين التحمل الذاتي 2027 premie 2027 overstappen basispakket aanvullende verzekering',
 'huisarts-registration':'طبيب العائلة الدكتور طبيب هاوس ارتس huisarts دكتور',
 'change-address-netherlands':'تغيير العنوان انتقال نقل السكن verhuizen adres نقل العنوان تغيير البيت الانتقال لبيت جديد تسجيل العنوان الجديد verhuizing doorgeven adreswijziging gemeente',
 'cbr-exam-booking':'حجز امتحان السواقة حجز النظري حجز العملي موعد السواقة تغيير موعد الامتحان الغاء الامتحان استرداد تفويض مدرسة السواقة theorie-examen reserveren praktijkexamen verzetten opleider machtigen mijn cbr examengeld terug tussentijdse toets',
 'renew-manage-driving-licence':'تجديد الرخصة تجديد رخصة السواقة رخصة منتهية ضاعت الرخصة سرقة الرخصة نقاط السائق المبتدئ سحب الرخصة مقطورة كرفان فئات الرخصة rijbewijs verlengen rijbewijs kwijt gestolen verlopen beginnersrijbewijs punten aanhanger BE gezondheidsverklaring EMG LEMA',
 'cbr-driving-license-netherlands':'رخصة سواقة رخصة القيادة شوفيرية rijbewijs CBR',
 'energy-contracts-saving-2026':'كهرباء غاز فاتورة الطاقة energie stroom gas توفير الكهرباء توفير الغاز عقد ثابت عقد متغير فاتورة الطاقة الشهرية vast contract variabel contract energieleverancier besparen',
 'annual-tax-return-2026':'الضريبة الضرائب البلاستينغ بلاستينغ دينست belastingdienst aangifte الإقرار الضريبي ارجاع الضريبة إقرار ضريبي ارجاع ضريبة اعادة الضريبة blauwe envelop aangifte inkomstenbelasting voorlopige aanslag',
 'municipal-taxes-exemption-kwijtschelding':'إعفاء البلدية ضريبة البلدية فاتورة الزبالة فاتورة الماء kwijtschelding gemeentebelasting ضرائب البلدية إعفاء من الضرائب ضريبة النفايات waterschapsbelasting afvalstoffenheffing rioolheffing',
 'prinsjesdag-2026-changes':'ميزانية 2027 قرارات الحكومة prinsjesdag يوم الأمير',
}

TOOLS = {
 'ar': [
  ('/calculators/werk-route.html','طريقك للشغل','خطوتك الجاية للشغل والبرامج والدعم حسب وضعك، مع رسالة جاهزة بالهولندي','شغل عمل وظيفة بدي شغل كيف لاقي شغل كيف الاقي شغل ابحث عن عمل دعم اللاجئين للعمل برامج العمل startbaan ستارت بان proefplaatsing werkcentrum TWV تصريح عمل لاجئ لجوء شغل اللاجئين'),
  ('/vacature-plaatsen.html','انشر فرصة عمل','لأصحاب العمل المسجّلين بـ KVK: إعلان وظيفة مجاني وبدون حساب','انشر وظيفة اعلان عمل صاحب عمل بدي موظف بدي عامل بدي شغيلة نشر فرصة عمل توظيف شاغر vacature plaatsen personeel gezocht'),
  ('/calculators/programmas-werk.html','برامج بتوصلك للشغل','برامج للاجئين بتنتهي بشغل، مع الشروط وآخر موعد للتسجيل','برامج عمل برنامج شغل دورة تدريب مجاني دورات للاجئين hackyourfuture برمجة energy skills كهربا accenture refugee talent hub make it work تدريب مدفوع stage traineeship'),
  ('/calculators/toeslagen-check.html','شو بيطلعلك من مرتجعات ضريبية؟','كل المرتجعات الضريبية بمكان واحد: التأمين الصحي والسكن والأطفال، والمبلغ بالشهر','مرتجعات ضريبية المرتجعات الضريبية بدلات البدلات كل البدلات توسلاخ تسلاخ toeslag toeslagen huurtoeslag بدل السكن حساب بدل السكن حاسبة البدلات zorgtoeslag كم بيطلعلي مساعدة مالية'),
  ('/calculators/zorgtoeslag.html','حاسبة zorgtoeslag 2027','قدّر المرتجعات الضريبية للتأمين الصحي حسب دخلك وأصولك','حاسبة بدل التأمين الصحي zorgtoeslag حساب بدل الصحة toeslag calculator'),
  ('/calculators/permanent-residence-check.html','فاحص الإقامة الدائمة والجنسية','متى تستحق الإقامة الدائمة أو الجنسية؟ تقييم ملفك وخريطة طريق بالتواريخ','فاحص اقامة دائمة جنسية تجنس الجنسية الهولندية naturalisatie اقامة اوروبية تقييم عقد العمل نسبة القبول IND لجوء ريخولير asiel regulier EU-langdurig onbepaalde tijd 6009 6011'),
  ('/calculators/energiecontract-vergelijken.html','أنسب عقد كهربا وغاز','قارن أسعار شركات الكهربا والغاز وشوف الأرخص لاستهلاكك','كهربا كهرباء غاز عقد طاقة شركة كهربا ارخص كهربا مقارنة energie energiecontract vergelijken eneco essent vattenfall budget thuis vandebron greenchoice'),
  ('/calculators/zorgverzekering-2027.html','أنسب تأمين صحي 2027','قارن أسعار التأمين الصحي 2027 وشوف أرخص بوليصة بتناسبك','تأمين صحي تامين صحي زورغ zorgverzekering 2027 ارخص تأمين مقارنة تأمين تبديل التأمين vinkvink menzis cz vgz zilveren kruis dsw fbto eigen risico اسنان'),
  ('/calculators/studentensoftware.html','عدّة الطالب','البرامج اللي بيحتاجها الطالب حسب اختصاصه ومن وين ياخدها ببلاش أو بخصم','طالب طلاب برامج برنامج ترخيص تفعيل ويندوز أوفيس office windows surfspot spss autocad adobe جامعة مدرسة software studenten'),
  ('/calculators/maandbudget.html','مخطط الميزانية الشهرية','احسب مصاريفك الشهرية والفائض ونصايح للتوفير','ميزانية مصروف مصاريف شهرية توفير ادخار حساب المصاريف budget maandbudget'),
  ('/calculators/schoolvakanties.html','العطل المدرسية في هولندا','مواعيد العطل المدرسية حسب منطقتك وبلديتك والعطلة الجاية','عطلة عطل مدرسية عطلة المدرسة عطلة الصيف عطلة الخريف عطلة الربيع عطلة الميلاد كريسماس مايو امتى العطلة schoolvakantie schoolvakanties herfstvakantie kerstvakantie voorjaarsvakantie meivakantie zomervakantie regio noord midden zuid'),
  ('/calculators/stroomprijs-vandaag.html','أرخص ساعات الكهرباء اليوم','سعر الكهرباء لكل ساعة اليوم وبكرا وأفضل وقت لتشغيل الغسالة','كهرباء كهربا سعر الكهرباء اليوم ارخص وقت للكهرباء غسالة نشافة شحن السيارة عقد ديناميكي dynamisch contract stroomprijs energieprijs per uur'),
  ('/calculators/mijn-gemeente.html','بلديتي: كل شي عن بلديتك','عنوان البلدية وتلفونها، أقرب محطة، وخطة أول 30 يوم من رمزك البريدي','بلديتي البلدية بلدية خيمينته خمينتة gemeente رقم البلدية تلفون البلدية عنوان البلدية رمز بريدي بوستكود postcode وصلت جديد لاجئ جديد اول شي اعمله انتقلت من الكامب azc'),
  ('/calculators/rijbewijs-omwisselen.html','رخصتي: تبديل أم امتحان؟','هل تبدّل رخصتك الأجنبية أم تقدّم امتحان CBR، وآخر يوم تقود فيه','رخصة القيادة تبديل الرخصة شهادة السواقة رخصة سورية عراقية 185 يوم rijbewijs omwisselen'),
  ('/calculators/brief-ontvangen.html','وصلتني رسالة رسمية: شو معناها وشو أعمل؟','اختار مين بعتها أو الصق كلامها: المعنى وآخر يوم للرد ورد جاهز بالهولندي','وصلتني رسالة بريد بلدية ضرائب بدلات غرامة مخالفة CJIB IND UWV SVB DUO انذار aanmaning dwangbevel herinnering incasso deurwaarder dagvaarding beslag beschikking besluit bezwaar اعتراض تقسيط رفض محكمة حجز strafbeschikking huurverhoging brief'),
  ('/calculators/aanvraag-versturen.html','ابعت طلب الإقامة لـ IND بالبريد الآمن','رسالة هولندية جاهزة وفحص حجم الملفات وخطوات الإرسال','ارسال طلب الاقامة الدائمة البريد الامن ايميل IND veilig mailen Zivver 6011 6009 aanvraag versturen تجديد الاقامة لم الشمل رسالة'),
  ('/calculators/autoverzekering.html','أرخص تأمين سيارة','أي تأمين بيناسب سيارتك ووين السعر، ومقارنة عروضك','تأمين السيارة تأمين سيارة ارخص تأمين autoverzekering WA beperkt casco allrisk اول ريسك سنوات بدون حوادث schadevrije jaren غرامة بدون تأمين مقارنة تأمين eigen risico'),
  ('/calculators/kenteken-check.html','فحص السيارة من رقم اللوحة','الفحص الدوري APK والعداد والاستدعاءات قبل شراء سيارة مستعملة','فحص سيارة رقم اللوحة نمرة السيارة كنتيكن kenteken check apk فحص دوري عداد الكيلومترات سيارة مستعملة شراء سيارة RDW ار دي في استدعاء تأمين السيارة tellerstand'),
  ('/calculators/ov-reiskosten.html','حاسبة المواصلات: القطار والباص','كم تكلّف رحلتك، أي شركة تشغّل كل جزء، وأي اشتراك يوفّر لك','مواصلات قطار قطارات باص ترام مترو تذكرة سعر التذكرة اشتراك NS ان اس OVpay اوفي باي OV-chipkaart اوف شيب كارت 9292 رحلة المدرسة طريق المدرسة توفير المواصلات ns abonnement reiskosten trein bus'),
  ('/calculators/kindgebonden-budget.html','حاسبة kindgebonden budget 2027','قدّر المرتجعات الضريبية للأطفال حسب الدخل وعدد الأطفال','حاسبة بدل الأطفال kindgebonden budget kgb حساب بدل اولاد'),
  ('/cv.html','السيرة الذاتية CV','سيرة هولندية في ست خطوات','سي في سيرة ذاتية cv curriculum'),
  ('/knm-oefenen.html','تدريب على امتحان KNM','أسئلة عن المجتمع الهولندي مع شرح لكل جواب','KNM كي ان ام امتحان الاندماج اسئلة الاندماج تدريب اسئلة معرفة المجتمع الهولندي اختبار تجريبي inburgering examen oefenen kennis nederlandse maatschappij oefenexamen'),
  ('/templates.html','نماذج رسائل هولندية','طلب موعد، طلب وثائق، سؤال للبلدية، إلغاء اشتراك، رسالة لصاحب العمل','نموذج رسالة نماذج رسائل رسالة بالهولندي رسالة للبلدية الغاء اشتراك الغاء عقد موعد طلب وثيقة رسالة لصاحب العمل voorbeeldbrief brief opzeggen afspraak'),
  ('/#pathway','مخطط المسار الدراسي','من وضعك الحالي إلى الشهادة','مسار دراسي'),
  ('/#levels','مستويات التعليم','VMBO وHAVO وMBO وHBO والجامعة','مستويات vmbo havo vwo'),
  ('/#compare','مقارنة المسارات','قارن مسارين جنباً إلى جنب','مقارنة'),
  ('/#transitions','الانتقال بين المستويات','كيف تنتقل من مستوى إلى آخر','انتقال'),
  ('/#exams','امتحانات القبول','الامتحانات المطلوبة وكيف تستعد','امتحان قبول'),
  ('/#salaries','الرواتب حسب المهنة','رواتب تقديرية بعد التخرج','رواتب'),
 ],
 'nl': [
  ('/nl/calculators/werk-route.html','Route naar werk','Je volgende stap naar werk, programma’s en hulp voor vluchtelingen','werk zoeken werk vinden baan vluchteling statushouder asielzoeker startbaan proefplaatsing werkcentrum TWV tewerkstellingsvergunning find a job refugee work permit'),
  ('/nl/vacature-plaatsen.html','Vacature plaatsen','Voor werkgevers met een KVK-nummer: gratis een vacature plaatsen, zonder account','vacature plaatsen gratis personeel gezocht werkgever medewerkers zoeken nieuwkomers statushouders aannemen post a job hire refugees'),
  ('/nl/calculators/programmas-werk.html','Werkprogramma’s voor nieuwkomers','Programma’s die eindigen in werk, met voorwaarden en aanmelddata','programma statushouder traject opleiding baangarantie hackyourfuture energy skills accenture refugee talent hub make it work omscholing stage traineeship'),
  ('/nl/calculators/toeslagen-check.html','Welke toeslagen krijg je?','Zorgtoeslag, huurtoeslag en kindgebonden budget in één check','toeslagen berekenen alle toeslagen toeslagencheck huurtoeslag berekenen proefberekening allowances calculator rent allowance'),
  ('/nl/calculators/zorgtoeslag.html','Zorgtoeslag berekenen 2027','Schat uw zorgtoeslag op basis van inkomen en vermogen','zorgtoeslag berekenen rekenhulp calculator'),
  ('/nl/calculators/permanent-residence-check.html','Check permanent verblijf en naturalisatie','Wanneer kun je permanent verblijf of het Nederlanderschap krijgen?','naturalisatie nederlanderschap permanent verblijf check EU-langdurig ingezetene onbepaalde tijd asiel regulier 6009 6011 arbeidscontract IND'),
  ('/nl/calculators/energiecontract-vergelijken.html','Energiecontract vergelijken','Vergelijk 20 energieleveranciers op jouw verbruik','energie vergelijken energiecontract goedkoopste leverancier stroom gas vast variabel'),
  ('/nl/calculators/zorgverzekering-2027.html','Zorgverzekering 2027 kiezen','Goedkoopste passende basispolis 2027 en je besparing','zorgverzekering 2027 vergelijken goedkoopste overstappen premie eigen risico'),
  ('/nl/calculators/studentensoftware.html','Studentensoftware per studie','Welke software je nodig hebt per studie en waar je die gratis of met korting krijgt','studentensoftware software studenten gratis korting surfspot office windows spss autodesk licentie'),
  ('/nl/calculators/maandbudget.html','Maandbudget planner','Maandbudget maken met overschot, tekort en bespaartips','budget maandbudget huishoudboekje besparen sparen'),
  ('/nl/calculators/schoolvakanties.html','Schoolvakanties per regio','Schoolvakanties per regio en gemeente, met aftelling en agenda','schoolvakanties 2026 2027 herfstvakantie kerstvakantie voorjaarsvakantie meivakantie zomervakantie regio noord midden zuid'),
  ('/nl/calculators/stroomprijs-vandaag.html','Stroomprijs vandaag','Stroomprijs per uur vandaag en morgen en het goedkoopste moment','stroomprijs vandaag morgen dynamische energieprijzen goedkoopste uur wasmachine laden'),
  ('/nl/calculators/mijn-gemeente.html','Mijn gemeente','Adres en telefoon van je gemeente, station en plan voor de eerste 30 dagen','gemeente postcode telefoonnummer gemeente adres gemeente nieuwkomer statushouder verhuisd azc eerste stappen'),
  ('/nl/calculators/rijbewijs-omwisselen.html','Rijbewijs: omwisselen of examen?','Kun je je buitenlandse rijbewijs omwisselen, en tot welke dag mag je rijden?','rijbewijs omwisselen buitenlands rijbewijs 185 dagen examen CBR RDW'),
  ('/nl/calculators/brief-ontvangen.html','Officiële brief ontvangen: wat nu?','Betekenis van je brief, laatste dag om te reageren en een antwoordbrief','brief ontvangen gemeente Belastingdienst Toeslagen CJIB IND UWV SVB DUO aanmaning dwangbevel herinnering incasso deurwaarder dagvaarding beslag beschikking besluit bezwaar betalingsregeling uitstel strafbeschikking huurverhoging nepbrief'),
  ('/nl/calculators/aanvraag-versturen.html','Aanvraag naar de IND versturen','Kant-en-klaar bericht, bestandscheck en stappen voor veilig mailen','aanvraag versturen IND veilig mailen Zivver digitaal 6011 6009 EU-langdurig ingezetene verlenging gezinshereniging bericht'),
  ('/nl/calculators/autoverzekering.html','Goedkoopste autoverzekering','Welke dekking past bij je auto en welke offerte is het goedkoopst','autoverzekering goedkoop vergelijken WA beperkt casco allrisk schadevrije jaren buitenland eigen risico boete onverzekerd offerte'),
  ('/nl/calculators/kenteken-check.html','Kentekencheck','APK, tellerstand en terugroepacties voordat u een auto koopt','kenteken check kentekencheck apk tellerstand terugroepactie tweedehands auto kopen RDW verzekerd'),
  ('/nl/calculators/ov-reiskosten.html','OV-reiskosten berekenen','Wat kost uw reis, welke vervoerder rijdt elk deel en welk abonnement bespaart?','ov reiskosten trein bus tram metro kaartje prijs NS abonnement OVpay OV-chipkaart 9292 reisplanner school werk besparen'),
  ('/nl/calculators/kindgebonden-budget.html','Kindgebonden budget berekenen 2027','Schat uw kindgebonden budget per jaar en maand','kindgebonden budget berekenen rekenhulp calculator'),
  ('/nl/cv.html','Maak je cv','Nederlands cv in zes stappen','cv curriculum sollicitatie'),
  ('/nl/knm-oefenen.html','KNM oefenen','Vragen over de Nederlandse maatschappij met uitleg','KNM oefenen oefenexamen inburgering examen kennis nederlandse maatschappij vragen'),
  ('/nl/templates.html','Voorbeeldbrieven','Afspraak, documenten opvragen, gemeente, opzeggen, werkgever','voorbeeldbrief brief schrijven opzeggen abonnement afspraak gemeente werkgever'),
 ],
}

# Public site pages outside articles/ and categories/. Read their current metadata
# from HTML, just like articles, and keep navigation pages distinct from guides.
# Each relative path is included in Arabic and Dutch when the file exists.
# every profession name on mbo-beroepen.html, so a search for "stukadoor" or "حلاق" finds the page
MBO_WORDS = ' '.join(sorted({w for j in json.loads((ROOT / 'assets/mbo-jobs.json').read_text(encoding='utf-8')) for w in re.findall(r'\w{4,}', (j[1] + ' ' + j[2]).lower())}))
SITE_PAGES = [
 ('index.html', 'page', 'الرئيسية الصفحة الرئيسية بداية دليل هولندا home homepage startpagina gids nederland'),
 ('articles.html', 'page', 'المقالات كل المقالات جميع الأدلة تصفح artikelen alle artikelen gidsen overzicht'),
 ('tools.html', 'page', 'الأدوات كل الأدوات جميع الحاسبات حاسبات الموقع tools hulpmiddelen rekenhulpen calculators'),
 ('beroep/index.html', 'tool', 'الطعن طعن رسالة الطعن طعن على رفض رفض الإقامة رفض الاقامة الدائمة رفض الإقامة الدائمة رفض اللجوء استئناف المحكمة beroep beroepschrift beroep instellen afwijzing asiel onbepaalde tijd rechtbank'),
 ('niveautest.html', 'page', 'تحديد مستوى امتحان تحديد المستوى هولندي لغة شو مستواي اختبار معهد جامعة niveautest niveau bepalen taalniveau plaatsingstoets instaptoets intaketoets placement test Dutch A1 A2 B1 B2 C1'),
 ('taal-oefenen.html', 'page', 'تعلم الهولندية تدريب هولندي اسئلة لغة امتحان ديو DUO A1 A2 B1 B2 C1 قواعد محادثة كتابة قراءة استماع سخرايفن سبريكن لاوسترن ليزن nederlands oefenen grammatica schrijven spreken luisteren lezen inburgering staatsexamen nt2 niveautest'),
 ('organisations.html', 'page', 'منظمات منظمة مساعدة لاجئين UAF VluchtelingenWerk Juridisch Loket organisaties hulp vluchtelingen nieuwkomers'),
 ('careers.html', 'page', 'خريطة طريق خرائط مهنة مهن شغل طبيب ممرض معلم مدرب قيادة معادلة شهادة beroep stappenplan career roadmap'),
 ('mbo-beroepen.html', 'tool', 'مهن مهنة كل المهن ام بي او شغل دراسة قائمة المهن كيس ام بي او راتب المهنة kiesmbo mbo beroepen beroep opleiding opleidingen entree bol bbl vakken lijst alle beroepen professions vocational trades ' + MBO_WORDS),
 ('careers/doctor.html', 'page', 'طبيب دكتور طب معادلة شهادة الطب بيغ BIG BI-toets assessment اطباء اجانب arts dokter geneeskunde buitenlandse arts doctor'),
 ('careers/nurse.html', 'page', 'ممرض ممرضة تمريض معادلة شهادة التمريض BIG VIG helpende verpleegkundige verzorgende zorg nurse nursing'),
 ('careers/teacher.html', 'page', 'معلم معلمة مدرس مدرسة استاذ تدريس تعليم معادلة شهادة leraar docent zij-instromer PDG lesbevoegdheid pabo teacher'),
 ('careers/driving-instructor.html', 'page', 'مدرب قيادة معلم سواقة مدرب سواقة مدرسة سواقة WRM IBKI rijinstructeur rijschool driving instructor'),
 ('exam-samples.html', 'page', 'نماذج امتحان نماذج امتحانات اسئلة امتحان تدريب امتحان اوفن اكسامن oefenexamen oefenexamens voorbeeldexamen A2 B1 B2 NT2 KNM IBKI CBR BI-toets practice exam sample'),
 ('about.html', 'page', 'من نحن عن الموقع صاحب الموقع أحمد الزعبي احمد الزعبي over ons over de website Ahmad Alzoubi'),
 ('contact.html', 'page', 'تواصل التواصل اتصل بنا مراسلة بريد إلكتروني ايميل اقتراح تصحيح contact contactformulier e-mail email bericht'),
 ('editorial-policy.html', 'page', 'سياسة المحتوى المصادر المراجعة تصحيح الأخطاء منهج المراجعة redactiebeleid bronnen correcties redactioneel beleid'),
 ('privacy.html', 'page', 'الخصوصية سياسة الخصوصية ملفات الارتباط الكوكيز بيانات privacy privacyverklaring cookies cookie-instellingen gegevens'),
 ('affiliate-disclosure.html', 'page', 'الإفصاح الإعلاني الإفصاح عن الإعلانات الروابط الإعلانية عمولة affiliate affiliate-verklaring advertenties reclame betaalde samenwerking'),
]

def topics_from_categories():
    """slug -> topic key, read from categories/*.html (a new article only has to be linked there)."""
    found = {}
    for cat in sorted((ROOT / 'categories').glob('*.html')):
        for slug in re.findall(r'href="/articles/([a-z0-9-]+)\.html"', cat.read_text(encoding='utf-8')):
            found.setdefault(slug, cat.stem)
    return found

def auto_keywords(slug, title, desc):
    """Fallback keywords for guides without hand-written aliases."""
    words = set(slug.replace('-', ' ').split())
    words |= set(re.findall(r'[A-Za-z][A-Za-z0-9]{2,}', title + ' ' + desc))
    return ' '.join(sorted(w for w in words if not w.isdigit()))

def text(s):
    s = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', s, flags=re.S)
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', html.unescape(s)).strip()

def entry(path, lang, slug, *, url=None, kind='guide', keywords=None):
    s = path.read_text(encoding='utf-8')
    h1s = re.findall(r'<h1[^>]*>(.*?)</h1>', s, re.S)
    title = text(h1s[-1]) if h1s else ''
    title = re.sub(r'^ترند عاجل\s*', '', title)
    if not title:
        m = re.search(r'<title>(.*?)</title>', s, re.S); title = text(m.group(1)).split('|')[0].strip()
    d = re.search(r'<meta name="description" content="([^"]*)"', s)
    heads = [text(h) for h in re.findall(r'<h2[^>]*>(.*?)</h2>', s, re.S)]
    SKIP = {'في هذا الدليل','In deze gids','الأسئلة الشائعة','Veelgestelde vragen','المصادر','Bronnen','المصادر الرسمية','Officiële bronnen','مسرد','Begrippen'}
    heads = [h for h in heads if h and len(h) < 90 and h not in SKIP][:14]
    raw = TOPIC.get(slug, '')  # value = topic key, optionally followed by extra search words
    topic, _, extra_kw = raw.partition(' ')
    topic = topic or AUTO_TOPIC.get(slug)
    desc = html.unescape(d.group(1)) if d else ''
    return {
        'u': url if url is not None else ('' if lang == 'ar' else '/' + lang) + f'/articles/{slug}.html', 'l': lang, 'y': kind,
        't': title, 'd': desc, 'h': ' | '.join(heads),
        'c': TOPIC_LABEL[lang].get(topic or '', ''), 'k': keywords if keywords is not None else ' '.join(x for x in ((ALIASES.get(slug) or auto_keywords(slug, title, desc)), extra_kw, TOPIC_ALIASES.get(topic or '', '')) if x),
    }

AUTO_TOPIC = {}

def build():
    global AUTO_TOPIC
    AUTO_TOPIC = topics_from_categories()
    out, problems = [], []
    for f in sorted((ROOT / 'articles').glob('*.html')):
        e = entry(f, 'ar', f.stem); out.append(e)
        if not e['t']: problems.append(f'{e["u"]}: no title found')
        if not e['c']: problems.append(f'{e["u"]}: not linked from any category page (topic unknown)')
        nl = ROOT / 'nl' / 'articles' / f.name
        if nl.exists():
            out.append(entry(nl, 'nl', f.stem))
        en = ROOT / 'en' / 'articles' / f.name
        if en.exists():
            out.append(entry(en, 'en', f.stem))
    for lang, tools in TOOLS.items():
        for u, t, d, k in tools:
            out.append({'u': u, 'l': lang, 'y': 'tool', 't': t, 'd': d, 'h': '', 'c': 'أداة' if lang == 'ar' else 'Hulpmiddel', 'k': k})
    for u, t, d, k in TOOLS['nl']:
        ep = ROOT / ('en' + u[len('/nl'):])
        if ep.exists():
            e = entry(ep, 'en', ep.stem, url='/en' + u[len('/nl'):], kind='tool', keywords=k)
            e['c'] = ''; out.append(e)
    for lang in ('ar', 'nl', 'en'):
        for key, label in TOPIC_LABEL[lang].items():
            if lang == 'en' and not (ROOT / 'en' / 'categories' / f'{key}.html').exists():
                continue
            out.append({'u': ('' if lang == 'ar' else '/' + lang) + f'/categories/{key}.html', 'l': lang, 'y': 'topic', 't': label,
                        'd': {'ar': 'كل الأدلة في هذا القسم', 'nl': 'Alle gidsen in dit onderwerp', 'en': 'All guides in this topic'}[lang], 'h': '', 'c': '', 'k': TOPIC_ALIASES[key]})
    for lang in ('ar', 'nl', 'en'):
        for relative, kind, keywords in SITE_PAGES:
            path = ROOT / ('' if lang == 'ar' else lang) / relative
            if not path.exists() and lang == 'en':
                continue
            if not path.exists():
                problems.append(f'{path.relative_to(ROOT)}: site page is missing')
                continue
            url = '/' + path.relative_to(ROOT).as_posix()
            if url.endswith('/index.html'):
                url = url[:-len('index.html')]
            e = entry(path, lang, path.stem, url=url, kind=kind, keywords=keywords)
            out.append(e)
            if not e['t']:
                problems.append(f'{url}: no title found')
    # every other tool of the one tools list (tools/tool_tiles.py)
    have = {e['u'] for e in out}
    for r in json.loads((ROOT / 'assets/tools-menu.json').read_text(encoding='utf-8')):
        for lang in ('ar', 'nl', 'en'):
            u, t, d = r[lang]
            if u not in have and u.startswith('/en/') == (lang == 'en'):
                page = {'ar': 'أداة', 'nl': 'Hulpmiddel', 'en': ''}[lang]
                out.append({'u': u, 'l': lang, 'y': 'tool', 't': t, 'd': d, 'h': '', 'c': page, 'k': ' '.join((r['ar'][1], r['nl'][1], r['en'][1], ALIASES.get(u.rsplit('/', 1)[-1].removesuffix('.html'), '')))})
    no_alias = sorted({e['u'] for e in out if e['y'] == 'guide' and e['l'] == 'ar' and e['u'].split('/')[-1][:-5] not in ALIASES})
    return {'v': 1, 'items': out}, problems, no_alias

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true', help='exit 1 if the committed index is out of date')
    args = ap.parse_args()
    path = ROOT / 'assets' / 'search-index.json'
    data, problems, no_alias = build()
    new = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
    old = path.read_text(encoding='utf-8') if path.exists() else '{"items":[]}'
    old_urls = {(e['u'], e['l']) for e in json.loads(old).get('items', [])}
    new_urls = {(e['u'], e['l']) for e in data['items']}
    added, removed = sorted(new_urls - old_urls), sorted(old_urls - new_urls)
    changed = new != old
    print(f"entries: {len(data['items'])} | added: {len(added)} | removed: {len(removed)} | changed: {changed}")
    for u, l in added: print(f'  + [{l}] {u}')
    for u, l in removed: print(f'  - [{l}] {u}')
    for p in problems: print(f'  ! {p}')
    if no_alias: print('  i guides using automatic keywords only (add ALIASES for better colloquial search): ' + ', '.join(no_alias))
    if args.check:
        sys.exit(1 if changed else 0)
    if changed:
        path.write_text(new, encoding='utf-8')
        print('wrote', path.relative_to(ROOT))

if __name__ == '__main__':
    main()
    import runpy, pathlib
    runpy.run_path(str(pathlib.Path(__file__).with_name('build_llms_txt.py')), run_name='__main__')
    runpy.run_path(str(pathlib.Path(__file__).with_name('build_feeds.py')), run_name='__main__')
