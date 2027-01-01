/* أنسب تأمين صحي 2027 / Zorgverzekering 2027 kiezen — short tap-only questions, then the cheapest basic policy
 * that fits the visitor, the yearly saving and practical advice (AR/NL).
 * Data: assets/zorg/premies-2027.json (published 2027 premiums, eigen risico EUR 400). Nothing is stored or sent.
 * Partner links: only programmes listed in APPROVED use a tracking link; all other buttons go to the insurer's own site.
 */
(function () {
  'use strict';
  var LANG = (function (l) { return l === 'nl' || l === 'en' ? l : 'ar'; })((document.documentElement.lang || 'ar').slice(0, 2));
  var AWIN_ID = '3113967';
  var APPROVED = [];          // Awin advertiser ids (awinmid) whose programme accepted gidsnederland.nl
  var DATA = null, A = {}, hist = [];
  var AR = LANG === 'ar', EN = LANG === 'en';
  function eur(x, d) {
    var n = Number(x), s = n.toFixed(d === 0 ? 0 : 2).split('.');
    s[0] = s[0].replace(/\B(?=(\d{3})+(?!\d))/g, (AR || EN) ? ',' : '.');
    return '<bdi dir="ltr" class="zk-eur">€ ' + s[0] + (s[1] ? ((AR || EN) ? '.' : ',') + s[1] : '') + '</bdi>';
  }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return '&#' + c.charCodeAt(0) + ';'; }); }
  var T = AR ? {
    qn: function (a, b) { return 'سؤال ' + a + ' من ' + b; }, back: '→ رجوع', next: 'التالي ←', priv: 'ما منحفظ أجوبتك',
    q: {
      adults: ['كم شخص عمره 18 أو أكتر رح يتأمّن؟', 'كل شخص فوق 18 بيدفع قسطه الخاص.'],
      kids: ['كم ولد عندك تحت 18 سنة؟', 'الأولاد تحت 18 تأمينهم الأساسي مجاني، بس بيأثروا على النصيحة.'],
      cur: ['مع أي شركة تأمين إنت هلق؟', ''],
      prem: ['قديش بتدفع هلق بالشهر للشخص الواحد؟', 'مكتوب برسالة شركتك أو بتطبيقها. إذا ما بتعرف، اختار «ما بعرف».'],
      needs: ['شو بتحتاج من العلاج بـ 2027؟', 'اختار كل اللي بينطبق عليكم، وبعدين اكبس «التالي».'],
      choice: ['مهم إلك تختار أي مستشفى أو طبيب، حتى لو ما عنده عقد مع شركتك؟', 'البوليصات الأرخص أحياناً ما بتدفع كامل المبلغ إذا رحت لجهة ما عندها عقد معها.'],
      service: ['كيف بتحب تحكي مع شركة التأمين؟', ''],
      risk: ['إذا احتجت علاج كبير، بتقدر تدفع لحد 900 يورو مرة وحدة؟', 'هاد بيحدد إذا بينفعك ترفع الـ eigen risico مقابل قسط أرخص.'],
      travel: ['بتسافر لزيارة الأهل أو بالعطلة برا هولندا؟', 'العلاج المستعجل برا مشمول، بس بحدود سعره بهولندا.'],
      income: ['دخلك محدود أو عم تاخد مساعدة من البلدية (bijstand)؟', 'في بلديات بتعطي تأمين جماعي أرخص أو مساعدة بتكاليف العلاج.']
    },
    o: {
      adults: [['1', 'شخص واحد'], ['2', 'شخصين'], ['3', '3 أشخاص'], ['4', '4 أو أكتر']],
      kids: [['0', 'ولا ولد'], ['1', 'ولد واحد'], ['2', 'ولدين'], ['3', '3 أو أكتر']],
      prem: [['145', 'أقل من 150 يورو'], ['158', '150 لـ 165 يورو'], ['172', '165 لـ 180 يورو'], ['190', '180 لـ 200 يورو'], ['205', 'أكتر من 200 يورو'], ['x', 'ما بعرف']],
      needs: [['dental', '🦷 أسنان للكبار', 'فحص، تنظيف، حشوات'], ['physio', '💪 علاج طبيعي (fysio)', ''], ['glasses', '👓 نظارات أو عدسات', ''], ['chronic', '🏥 مرض مزمن أو زيارات منتظمة للمستشفى', 'أخصائي، فحوصات، أدوية دائمة'], ['pregnancy', '🤰 حمل أو ولادة', ''], ['braces', '😁 تقويم أسنان للأولاد', 'beugel']],
      choice: [['yes', 'نعم، بدي حرية الاختيار'], ['no', 'لا، المهم السعر']],
      service: [['online', 'تطبيق وأونلاين بيكفيني'], ['phone', 'بدي تلفون وموظف يرد علي']],
      risk: [['yes', 'نعم، بقدر'], ['no', 'لا، صعب علي']],
      travel: [['no', 'لا، أو نادراً'], ['eu', 'نعم، جوّا أوروبا'], ['out', 'نعم، برا أوروبا', 'مثلاً لبلدي بالشرق الأوسط']],
      income: [['yes', 'نعم'], ['no', 'لا']]
    },
    none: 'ولا شي من هدول', newnl: 'ما عندي تأمين بعد', unsure: 'مش متأكد', typeIt: 'أو اكتب المبلغ:', ok: 'تمام',
    best: 'أنسب خيار إلك بـ 2027', alt: 'بدائل قريبة', top: function (n) { return 'ترتيب أرخص ' + n + ' شركات تأمين بتناسبك'; }, topSub: 'مرتّبة حسب السعر الشهري، بس البوليصات اللي بتناسب أجوبتك. السعر بالسنة لكل العيلة الكبار. الترتيب ما بيتغيّر بسبب أي عمولة.', more: 'أغلى بـ', yr: 'بالسنة', perMonth: 'بالشهر للشخص', perYear: 'بالسنة لكل العيلة',
    save: function (x) { return '💰 بتوفّر تقريباً ' + x + ' بالسنة مقارنة بقسطك الحالي.'; },
    noSave: 'قسطك الحالي قريب من الأرخص المناسب إلك. التغيير ما بيوفّر كتير، فقرارك حسب الخدمة والتغطية الإضافية.',
    cta: 'شوف السعر وسجّل ←', adviceH: 'نصايح على قد حالتك', allH: 'شوف كل البوليصات 2027 (مرتبة حسب السعر)',
    tag: { natura: 'natura: الجهات المتعاقدة', combinatie: 'combinatie: حرية أوسع', restricted: 'تقييد إضافي على الجهات', online: 'أونلاين بس' },
    th: ['الشركة والبوليصة', 'النوع', '2026', '2027'],
    adv: {
      basis: 'التأمين الأساسي (basisverzekering) نفسه بالقانون عند كل الشركات. الفرق بالسعر، وبالجهات اللي عندها عقد معها، وبالخدمة.',
      kids: function (n) { return 'الأولاد (' + n + ') تحت 18 تأمينهم الأساسي <b>مجاني</b> وما عليهم eigen risico. وأسنانهم (فحص وحشوات) مشمولة بالأساسي. سجّلهم على بوليصة واحد من الأهل.'; },
      braces: 'تقويم الأسنان (beugel) <b>مش مشمول</b> بالأساسي بالعادة. بدك تأمين إضافي فيه orthodontie، وانتبه لفترة الانتظار والحد الأقصى بالسنة.',
      dental: 'أسنان الكبار (من 18 وفوق) <b>مش مشمولة</b> بالأساسي. ضيف تأمين أسنان إضافي (aanvullende tandartsverzekering)، وقارن قديش بيرجعلك مقابل القسط السنوي.',
      physio: 'العلاج الطبيعي للكبار (فوق 18) بالأساسي بس لحالات معيّنة: إذا مرضك على القائمة الرسمية للأمراض المزمنة، الأساسي بيدفع من الجلسة رقم 21، والـ 20 الأولى عليك. الأولاد تحت 18 بياخدوا لحد 9 جلسات (وممكن 9 كمان). إذا بتحتاجه، خود تأمين إضافي فيه جلسات fysiotherapie كافية.',
      glasses: 'النظارات والعدسات للكبار مش بالأساسي. بعض التأمينات الإضافية بتدفع جزء منها، قارن المبلغ مع القسط.',
      chronic: 'لأنك بتحتاج علاج منتظم، اخترنالك بوليصة <b>بدون تقييد إضافي</b> على الجهات. تأكد إنو مستشفاك وصيدليتك عندهم عقد مع الشركة قبل ما تبدّل، وخلّي الـ eigen risico على 400.',
      pregnancy: 'الحمل والولادة (القابلة والولادة ورعاية ما بعد الولادة kraamzorg) مشمولين بالأساسي بدون eigen risico، بس في مساهمة صغيرة بالساعة للـ kraamzorg. بعض التأمينات الإضافية بتغطيها.',
      choiceYes: 'اخترت حرية الاختيار، فرشّحنالك بوليصة combinatie أو natura بدون تقييد. هدول أغلى شوي بس بيدفعوا أكتر إذا رحت لجهة ما عندها عقد.',
      onlineNote: 'هالشركة أونلاين بالأساس (تطبيق ودردشة). إذا بدك موظف على التلفون، شوف البدائل.',
      riskYes: 'إذا صحتكم منيحة ونادراً بتروحوا عالمستشفى، فيك ترفع الـ eigen risico (لحد 500 يورو زيادة) مقابل قسط أرخص. بس انتبه: بسنة فيها علاج كبير بتدفع لحد 900 يورو.',
      riskNo: 'خلّي الـ eigen risico على الحد الإلزامي 400 يورو، وإذا احتجت، اطلب من شركتك تقسيطه على أشهر.',
      extraCaution: 'لا تلغي تأمينك الإضافي القديم قبل ما الشركة الجديدة تقبلك، لأنو التأمين الإضافي (خصوصاً الأسنان) ممكن يطلب استمارة صحية.',
      toeslag: 'دخلك محدود؟ شوف إذا بتستحق <a href="/calculators/zorgtoeslag.html">المرتجعات الضريبية للتأمين الصحي zorgtoeslag</a>.',
      gemeente: 'لأنو دخلك محدود: اسأل بلديتك عن <b>تأمين البلدية الجماعي (gemeentepolis)</b> أو المساعدة بتكاليف العلاج، لأنو أحياناً بيكون أوفر وفيه تغطية أسنان أفضل. وشوف <a href="/calculators/zorgtoeslag.html">zorgtoeslag</a>. الشروط بتختلف من بلدية لبلدية.',
      travelEu: 'جوّا أوروبا خود معك <b>بطاقة التأمين الأوروبية (EHIC)</b>، بتطلبها مجاناً من شركة تأمينك. بتعطيك العلاج الضروري، وبتنحسب من الـ eigen risico.',
      travelOut: 'برا أوروبا (مثلاً لما تزور أهلك)، التأمين الأساسي بيدفعلك العلاج المستعجل بس <b>بحدود سعره بهولندا</b>. بمستشفى خاص ممكن تدفع الفرق، وأحياناً آلاف اليوروهات. خود <b>تأمين سفر</b> فيه تكاليف طبية، أو تأمين إضافي بيغطي الخارج.',
      deadline: '<b>المواعيد:</b> بدّل لحد <b>31 ديسمبر 2026</b> (الشركة الجديدة بتلغي القديمة عنك). وإذا لغيت قبل 31 ديسمبر، عندك لحد <b>1 فبراير 2027</b> تسجّل بالجديدة بأثر رجعي من 1 يناير.',
      newcomer: 'جديد بهولندا؟ لازم تسجّل خلال 4 أشهر من تاريخ بدء الإقامة أو الشغل. اقرأ <a href="/articles/health-insurance-newcomers.html">دليل التأمين للقادمين الجدد</a>.'
    },
    fresh: function (d) { return '✅ أسعار 2027 الرسمية · آخر تحديث ' + d; },
    partner: 'رابط شراكة: إذا سجّلت عن طريقه ممكن ناخد عمولة صغيرة، وما بيغيّر سعرك.',
    share: 'شارك النتيجة', copied: 'انتسخ الرابط', again: 'ابدأ من جديد',
    shareMsg: function (n, p) { return 'أرخص تأمين صحي مناسب إلي بـ 2027: ' + n + ' بـ ' + p + ' بالشهر. جرّب الفحص:'; }
  } : EN ? {
    qn: function (a, b) { return 'Question ' + a + ' of ' + b; }, back: '← Back', next: 'Next →', priv: 'We do not store your answers',
    q: {
      adults: ['How many people aged 18 or older are getting insured?', 'Everyone from 18 pays their own premium.'],
      kids: ['How many children under 18 do you have?', 'Children under 18 are insured for free, but they count towards the advice.'],
      cur: ['Which health insurer are you with now?', ''],
      prem: ['How much do you pay now per person per month?', 'It is in your insurer\'s letter or app. If you don\'t know, choose "I don\'t know".'],
      needs: ['What care do you expect in 2027?', 'Choose everything that applies, then tap "Next".'],
      choice: ['Do you want to freely choose which hospital or care provider you visit, even without a contract?', 'Cheap policies sometimes do not cover everything for non-contracted care.'],
      service: ['How do you want to contact your insurer?', ''],
      risk: ['Can you pay up to €900 at once if you need a lot of care?', 'Decides whether a higher voluntary deductible could be smart for you.'],
      travel: ['Do you travel abroad for family visits or holidays?', 'Emergency care abroad is covered, but only up to the Dutch rate.'],
      income: ['Do you have a low income or social assistance?', 'Many municipalities have a municipal policy or help with care costs.']
    },
    o: {
      adults: [['1', '1 person'], ['2', '2 people'], ['3', '3 people'], ['4', '4 or more']],
      kids: [['0', 'None'], ['1', '1 child'], ['2', '2 children'], ['3', '3 or more']],
      prem: [['145', 'Less than €150'], ['158', '€150 – €165'], ['172', '€165 – €180'], ['190', '€180 – €200'], ['205', 'More than €200'], ['x', "I don't know"]],
      needs: [['dental', '🦷 Dentist for adults', 'check-up, cleaning, fillings'], ['physio', '💪 Physiotherapy', ''], ['glasses', '👓 Glasses or lenses', ''], ['chronic', '🏥 Chronic care or frequent hospital visits', 'specialist, tests, regular medication'], ['pregnancy', '🤰 Pregnancy or childbirth', ''], ['braces', '😁 Braces for children', '']],
      choice: [['yes', 'Yes, free choice matters'], ['no', 'No, price matters']],
      service: [['online', 'App and online is enough'], ['phone', 'I want someone on the phone']],
      risk: [['yes', 'Yes, I can'], ['no', 'No, that is hard']],
      travel: [['no', 'No or rarely'], ['eu', 'Yes, within Europe'], ['out', 'Yes, outside Europe', 'for example to visit family in the Middle East']],
      income: [['yes', 'Yes'], ['no', 'No']]
    },
    none: 'None of these', newnl: 'Not insured yet', unsure: "I don't know", typeIt: 'Or type the amount:', ok: 'OK',
    best: 'Best choice for you in 2027', alt: 'Good alternatives', top: function (n) { return 'Top ' + n + ' cheapest insurers that fit you'; }, topSub: 'By monthly premium, only policies that fit your answers. Yearly amount for all adults. Commission never changes the order.', more: 'more expensive:', yr: 'per year', perMonth: 'per month per person', perYear: 'per year for the whole household',
    save: function (x) { return '💰 You save about ' + x + ' per year compared with your current premium.'; },
    noSave: 'Your current premium is close to the cheapest fitting policy. Switching gains little; choose on service and supplementary cover.',
    cta: 'See premium and sign up →', adviceH: 'Tips for your situation', allH: 'All basic policies 2027 (by price)',
    tag: { natura: 'in-kind: contracted care', combinatie: 'combination: more freedom', restricted: 'extra restrictions', online: 'online only' },
    th: ['Insurer and policy', 'Type', '2026', '2027'],
    adv: {
      basis: 'The basic insurance is legally the same at every insurer. The difference is in price, contracted care and service.',
      kids: function (n) { return 'Your children (' + n + ') under 18 are insured <b>for free</b> for the basic insurance and have no deductible. The dentist (check-ups, fillings) is in the basic package. Register them on a parent\'s policy.'; },
      braces: '<b>Braces</b> are usually not in the basic package. You need a supplementary insurance with orthodontics; watch the waiting period and the yearly maximum.',
      dental: 'The dentist for adults (18+) is <b>not</b> in the basic package. Take a supplementary dental insurance and compare the cover with the yearly premium.',
      physio: 'Physiotherapy from 18 is only in the basic package for certain conditions: if your condition is on the chronic list, you get cover from the 21st treatment (you pay the first 20 yourself). Children under 18 get at most 9 treatments (sometimes 9 more). Need it? Choose a supplementary insurance with enough treatments.',
      glasses: 'Glasses and lenses for adults are not in the basic package. Some supplementary insurances cover part of it.',
      chronic: 'Because you often need care, we chose a policy <b>without extra restrictions</b>. Before switching, check that your hospital and pharmacy are contracted, and keep the deductible at €400.',
      pregnancy: 'Midwife, childbirth and maternity care are in the basic package without a deductible; for maternity care you do pay a small own contribution per hour. Some supplementary insurances cover that.',
      choiceYes: 'You want free choice, so we show a combination or in-kind policy without extra restrictions. Slightly more expensive, but you get more covered for non-contracted care.',
      onlineNote: 'This insurer works mainly online (app and chat). If you want someone on the phone, look at the alternatives.',
      riskYes: 'If you are healthy and rarely go to hospital, you can raise the deductible to €500 for a lower premium. In a year with a lot of care you then pay up to €900.',
      riskNo: 'Keep the mandatory deductible of €400. Need it? Agree a payment arrangement with your insurer.',
      extraCaution: 'Only cancel your old supplementary insurance once the new one has accepted you: for supplementary cover (especially dental) a health declaration may be needed.',
      toeslag: 'Low income? Check whether you get <a href="/en/calculators/zorgtoeslag.html">healthcare allowance (zorgtoeslag)</a>.',
      gemeente: 'With a low income: ask your municipality about the <b>municipal policy</b> or help with care costs; it is sometimes cheaper and often covers more dental care. Also look at <a href="/en/calculators/zorgtoeslag.html">healthcare allowance (zorgtoeslag)</a>. Rules differ per municipality.',
      travelEu: 'Within Europe, take the <b>European Health Insurance Card (EHIC)</b>; you request it free from your insurer. You get medically necessary care; it counts towards the deductible.',
      travelOut: 'Outside Europe (for example on family visits) the basic insurance covers emergency care <b>up to the Dutch rate</b>. In a private clinic you can pay a lot extra, sometimes thousands of euros. Take a <b>travel insurance</b> with medical costs or a supplementary insurance with cover abroad.',
      deadline: '<b>Dates:</b> you can switch up to and including <b>31 December 2026</b> (the new insurer cancels your old one). If you cancelled before 31 December, you can take out a new policy until <b>1 February 2027</b> with retroactive effect to 1 January.',
      newcomer: 'New in the Netherlands? Take out health insurance within 4 months. Read the <a href="/en/articles/health-insurance-newcomers.html">health insurance guide for newcomers</a>.'
    },
    fresh: function (d) { return '✅ Official premiums 2027 · updated ' + d; },
    partner: 'Partner link: if you sign up through this link, we may receive a small fee. Your price does not change.',
    share: 'Share the result', copied: 'Link copied', again: 'Start over',
    shareMsg: function (n, p) { return 'Cheapest fitting health insurance for me in 2027: ' + n + ' for ' + p + ' per month. Do the check:'; }
  } : {
    qn: function (a, b) { return 'Vraag ' + a + ' van ' + b; }, back: '← Terug', next: 'Volgende →', priv: 'We bewaren je antwoorden niet',
    q: {
      adults: ['Hoeveel personen van 18 jaar of ouder verzekeren zich?', 'Iedereen vanaf 18 betaalt een eigen premie.'],
      kids: ['Hoeveel kinderen onder de 18 heb je?', 'Kinderen tot 18 zijn gratis verzekerd, maar ze tellen mee voor het advies.'],
      cur: ['Bij welke zorgverzekeraar zit je nu?', ''],
      prem: ['Hoeveel betaal je nu per persoon per maand?', 'Staat in de brief of app van je verzekeraar. Weet je het niet, kies dan «Weet ik niet».'],
      needs: ['Welke zorg verwacht je in 2027?', 'Kies alles wat past en tik daarna op «Volgende».'],
      choice: ['Wil je vrij kiezen welk ziekenhuis of welke zorgverlener je bezoekt, ook zonder contract?', 'Goedkope polissen vergoeden soms niet alles bij niet-gecontracteerde zorg.'],
      service: ['Hoe wil je contact met je verzekeraar?', ''],
      risk: ['Kun je bij veel zorg in één keer tot € 900 betalen?', 'Bepaalt of een hoger vrijwillig eigen risico voor jou slim kan zijn.'],
      travel: ['Reis je voor familiebezoek of vakantie naar het buitenland?', 'Spoedzorg in het buitenland is verzekerd, maar tot het Nederlandse tarief.'],
      income: ['Heb je een laag inkomen of bijstand?', 'Veel gemeenten hebben een gemeentepolis of hulp bij zorgkosten.']
    },
    o: {
      adults: [['1', '1 persoon'], ['2', '2 personen'], ['3', '3 personen'], ['4', '4 of meer']],
      kids: [['0', 'Geen'], ['1', '1 kind'], ['2', '2 kinderen'], ['3', '3 of meer']],
      prem: [['145', 'Minder dan € 150'], ['158', '€ 150 – € 165'], ['172', '€ 165 – € 180'], ['190', '€ 180 – € 200'], ['205', 'Meer dan € 200'], ['x', 'Weet ik niet']],
      needs: [['dental', '🦷 Tandarts volwassenen', 'controle, reiniging, vullingen'], ['physio', '💪 Fysiotherapie', ''], ['glasses', '👓 Bril of lenzen', ''], ['chronic', '🏥 Chronische zorg of vaak naar het ziekenhuis', 'specialist, onderzoek, vaste medicijnen'], ['pregnancy', '🤰 Zwangerschap of bevalling', ''], ['braces', '😁 Beugel voor kinderen', '']],
      choice: [['yes', 'Ja, vrije keuze is belangrijk'], ['no', 'Nee, de prijs telt']],
      service: [['online', 'App en online is genoeg'], ['phone', 'Ik wil iemand aan de telefoon']],
      risk: [['yes', 'Ja, dat kan'], ['no', 'Nee, dat is lastig']],
      travel: [['no', 'Nee of zelden'], ['eu', 'Ja, binnen Europa'], ['out', 'Ja, buiten Europa', 'bijvoorbeeld naar familie in het Midden-Oosten']],
      income: [['yes', 'Ja'], ['no', 'Nee']]
    },
    none: 'Geen van deze', newnl: 'Nog niet verzekerd', unsure: 'Weet ik niet', typeIt: 'Of typ het bedrag:', ok: 'Oké',
    best: 'Beste keuze voor jou in 2027', alt: 'Goede alternatieven', top: function (n) { return 'Top ' + n + ' goedkoopste verzekeraars die bij je passen'; }, topSub: 'Op maandpremie, alleen polissen die bij je antwoorden passen. Jaarbedrag voor alle volwassenen. Commissie verandert de volgorde nooit.', more: 'duurder:', yr: 'per jaar', perMonth: 'per maand per persoon', perYear: 'per jaar voor het hele huishouden',
    save: function (x) { return '💰 Je bespaart ongeveer ' + x + ' per jaar ten opzichte van je huidige premie.'; },
    noSave: 'Je huidige premie ligt dicht bij de goedkoopste passende polis. Overstappen levert weinig op; kies op service en aanvullende dekking.',
    cta: 'Bekijk premie en sluit af →', adviceH: 'Tips voor jouw situatie', allH: 'Alle basispolissen 2027 (op prijs)',
    tag: { natura: 'natura: gecontracteerde zorg', combinatie: 'combinatie: meer vrijheid', restricted: 'extra beperkingen', online: 'alleen online' },
    th: ['Verzekeraar en polis', 'Soort', '2026', '2027'],
    adv: {
      basis: 'De basisverzekering is bij elke verzekeraar wettelijk hetzelfde. Het verschil zit in prijs, gecontracteerde zorg en service.',
      kids: function (n) { return 'Je kinderen (' + n + ') onder 18 zijn <b>gratis</b> verzekerd voor de basisverzekering en hebben geen eigen risico. Tandarts (controle, vullingen) zit in het basispakket. Schrijf ze in op de polis van een ouder.'; },
      braces: 'Een <b>beugel</b> zit meestal niet in het basispakket. Je hebt een aanvullende verzekering met orthodontie nodig; let op wachttijd en maximum per jaar.',
      dental: 'Tandarts voor volwassenen (18+) zit <b>niet</b> in het basispakket. Neem een aanvullende tandartsverzekering en vergelijk de vergoeding met de jaarpremie.',
      physio: 'Fysiotherapie vanaf 18 zit alleen bij bepaalde aandoeningen in het basispakket: staat je aandoening op de chronische lijst, dan krijg je vanaf de 21e behandeling vergoeding (de eerste 20 betaal je zelf). Kinderen tot 18 krijgen maximaal 9 behandelingen (soms 9 extra). Nodig? Kies een aanvullende verzekering met genoeg behandelingen.',
      glasses: 'Bril en lenzen voor volwassenen zitten niet in het basispakket. Sommige aanvullende verzekeringen vergoeden een deel.',
      chronic: 'Omdat je vaak zorg nodig hebt, kozen we een polis <b>zonder extra beperkingen</b>. Controleer vóór het overstappen of je ziekenhuis en apotheek gecontracteerd zijn, en houd het eigen risico op € 400.',
      pregnancy: 'Verloskundige, bevalling en kraamzorg zitten in het basispakket zonder eigen risico; voor kraamzorg betaal je wel een kleine eigen bijdrage per uur. Sommige aanvullende verzekeringen vergoeden die.',
      choiceYes: 'Je wilt vrije keuze, dus we tonen een combinatie- of naturapolis zonder extra beperkingen. Iets duurder, maar je krijgt meer vergoed bij niet-gecontracteerde zorg.',
      onlineNote: 'Deze verzekeraar werkt vooral online (app en chat). Wil je iemand aan de telefoon, kijk dan bij de alternatieven.',
      riskYes: 'Ben je gezond en zelden bij het ziekenhuis, dan kun je het eigen risico tot € 500 verhogen voor een lagere premie. In een jaar met veel zorg betaal je dan tot € 900.',
      riskNo: 'Houd het verplichte eigen risico van € 400 aan. Nodig? Spreek met je verzekeraar een betalingsregeling af.',
      extraCaution: 'Zeg je oude aanvullende verzekering pas op als de nieuwe je heeft geaccepteerd: voor aanvullend (vooral tandarts) kan een gezondheidsverklaring nodig zijn.',
      toeslag: 'Laag inkomen? Kijk of je <a href="/nl/calculators/zorgtoeslag.html">zorgtoeslag</a> krijgt.',
      gemeente: 'Met een laag inkomen: vraag je gemeente naar de <b>gemeentepolis</b> of hulp bij zorgkosten; die is soms voordeliger en dekt vaak meer tandarts. Kijk ook naar <a href="/nl/calculators/zorgtoeslag.html">zorgtoeslag</a>. De regels verschillen per gemeente.',
      travelEu: 'Neem binnen Europa de <b>Europese zorgverzekeringskaart (EHIC)</b> mee; die vraag je gratis aan bij je verzekeraar. Je krijgt medisch noodzakelijke zorg; die valt onder het eigen risico.',
      travelOut: 'Buiten Europa (bijvoorbeeld bij familiebezoek) vergoedt de basisverzekering spoedzorg <b>tot het Nederlandse tarief</b>. In een privékliniek kun je flink bijbetalen, soms duizenden euro’s. Neem een <b>reisverzekering</b> met medische kosten of een aanvullende verzekering met buitenlanddekking.',
      deadline: '<b>Data:</b> overstappen kan tot en met <b>31 december 2026</b> (de nieuwe verzekeraar zegt je oude op). Heb je vóór 31 december opgezegd, dan kun je tot <b>1 februari 2027</b> een nieuwe polis afsluiten met terugwerkende kracht tot 1 januari.',
      newcomer: 'Nieuw in Nederland? Sluit binnen 4 maanden een zorgverzekering af. Lees de <a href="/nl/articles/health-insurance-newcomers.html">gids zorgverzekering voor nieuwkomers</a>.'
    },
    fresh: function (d) { return '✅ Officiële premies 2027 · bijgewerkt ' + d; },
    partner: 'Partnerlink: sluit je via deze link af, dan kunnen wij een kleine vergoeding krijgen. Jouw prijs verandert niet.',
    share: 'Deel de uitkomst', copied: 'Link gekopieerd', again: 'Opnieuw beginnen',
    shareMsg: function (n, p) { return 'Goedkoopste passende zorgverzekering voor mij in 2027: ' + n + ' voor ' + p + ' per maand. Doe de check:'; }
  };

  var FLOW = [
    { k: 'adults' }, { k: 'kids' }, { k: 'cur' },
    { k: 'prem', when: function () { return A.cur && A.cur !== 'new'; } },
    { k: 'needs', multi: true }, { k: 'choice' }, { k: 'service' }, { k: 'risk' }, { k: 'travel' }, { k: 'income' }
  ];
  function active(i) { return !FLOW[i].when || FLOW[i].when(); }
  function total() { var n = 0; FLOW.forEach(function (f, i) { if (active(i)) n++; }); return n; }
  function nextIdx(i) { for (var k = i + 1; k < FLOW.length; k++) if (active(k)) return k; return -1; }

  function link(p) {
    if (p.awin && APPROVED.indexOf(p.awin) >= 0)
      return { href: 'https://www.awin1.com/cread.php?awinmid=' + p.awin + '&awinaffid=' + AWIN_ID + '&clickref=zk2027&ued=' + encodeURIComponent(p.url), sp: true };
    return { href: p.url, sp: false };
  }
  function opts(key) {
    if (key !== 'cur') return T.o[key];
    var seen = {}, list = [];
    DATA.p.forEach(function (p) { if (!seen[p.ins]) { seen[p.ins] = 1; list.push([p.ins, p.ins]); } });
    list.sort(function (a, b) { return a[1].localeCompare(b[1]); });
    return list.concat([['new', T.newnl], ['x', T.unsure]]);
  }

  function ask(root, i) {
    var f = FLOW[i], q = T.q[f.k], n = hist.length + 1, tot = n + Math.max(0, total() - n);
    var o = opts(f.k), grid = f.k === 'cur' ? ' grid' : '';
    var h = '<div class="zk-top"><span>' + T.qn(n, tot) + '</span><span>🔒 ' + T.priv + '</span></div>'
      + '<div class="zk-bar"><span style="width:' + Math.round(n / tot * 100) + '%"></span></div>'
      + '<h3 class="zk-q" tabindex="-1">' + q[0] + '</h3>' + (q[1] ? '<p class="zk-h">' + q[1] + '</p>' : '')
      + '<div class="zk-opts' + grid + '">' + o.map(function (x) {
        var on = f.multi ? (A.needs || []).indexOf(x[0]) >= 0 : A[f.k] === x[0];
        return '<button type="button" class="zk-o' + (on ? ' on' : '') + '" data-v="' + esc(x[0]) + '" aria-pressed="' + on + '"><b>' + x[1] + '</b>' + (x[2] ? '<small>' + x[2] + '</small>' : '') + '</button>';
      }).join('') + (f.multi ? '<button type="button" class="zk-o zk-none" data-v="none"><b>' + T.none + '</b></button>' : '') + '</div>';
    if (f.k === 'prem') h += '<label class="zk-type">' + T.typeIt + ' <input type="number" inputmode="decimal" min="50" max="400" step="0.01" dir="ltr" placeholder="187"><button type="button" class="tool-button secondary zk-ok">' + T.ok + '</button></label>';
    if (f.multi) h += '<p><button type="button" class="tool-button zk-next">' + T.next + '</button></p>';
    if (hist.length) h += '<button type="button" class="zk-back">' + T.back + '</button>';
    root.innerHTML = h;
    function go() { hist.push(i); var nx = nextIdx(i); if (nx < 0) result(root); else ask(root, nx); }
    [].forEach.call(root.querySelectorAll('.zk-o'), function (b) {
      b.addEventListener('click', function () {
        var v = b.getAttribute('data-v');
        if (!f.multi) { A[f.k] = v; go(); return; }
        if (v === 'none') { A.needs = []; go(); return; }
        A.needs = A.needs || [];
        var ix = A.needs.indexOf(v); if (ix >= 0) A.needs.splice(ix, 1); else A.needs.push(v);
        b.classList.toggle('on', ix < 0); b.setAttribute('aria-pressed', ix < 0);
      });
    });
    var nb = root.querySelector('.zk-next'); if (nb) nb.addEventListener('click', function () { A.needs = A.needs || []; go(); });
    var ok = root.querySelector('.zk-ok');
    if (ok) ok.addEventListener('click', function () { var v = parseFloat(String(root.querySelector('.zk-type input').value).replace(',', '.')); if (v > 50 && v < 400) { A.prem = String(v); go(); } });
    var bk = root.querySelector('.zk-back'); if (bk) bk.addEventListener('click', function () { ask(root, hist.pop()); });
    if (hist.length) { var t = root.querySelector('.zk-q'); t.focus({ preventScroll: true }); root.scrollIntoView({ block: 'start', behavior: 'smooth' }); }
  }

  function pick() {
    var needs = A.needs || [], strict = needs.indexOf('chronic') >= 0 || A.choice === 'yes';
    var list = DATA.p.filter(function (p) {
      if (strict && p.restricted) return false;
      if (A.choice === 'yes' && p.type !== 'combinatie' && p.restricted) return false;
      return true;
    });
    if (A.choice === 'yes') {
      var c = list.filter(function (p) { return p.type === 'combinatie'; });
      if (c.length) list = c.concat(list.filter(function (p) { return p.type !== 'combinatie'; }));
    }
    list = list.slice().sort(function (a, b) { return (A.choice === 'yes' ? (a.type === 'combinatie' ? 0 : 1) - (b.type === 'combinatie' ? 0 : 1) : 0) || a.p27 - b.p27; });
    if (A.service === 'phone') { var off = list.filter(function (p) { return !p.online; }); if (off.length) list = off; }
    return list;
  }
  function card(p, best) {
    var l = link(p), adults = +A.adults || 1;
    return '<div class="zk-card' + (best ? ' best' : '') + '">'
      + '<p class="zk-name"><span dir="ltr">' + esc(p.ins) + '</span> <small dir="ltr">' + esc(p.pol) + '</small></p>'
      + '<p class="zk-tags"><span>' + T.tag[p.type] + '</span>' + (p.restricted ? '<span class="warn">' + T.tag.restricted + '</span>' : '') + (p.online ? '<span>' + T.tag.online + '</span>' : '') + '</p>'
      + '<p class="zk-price">' + eur(p.p27) + ' <small>' + T.perMonth + '</small></p>'
      + (best ? '<p class="zk-year">' + eur(p.p27 * 12 * adults) + ' <small>' + T.perYear + '</small></p>' : '')
      + '<a class="tool-button zk-cta" href="' + esc(l.href) + '" target="_blank" rel="' + (l.sp ? 'sponsored ' : '') + 'noopener">' + T.cta + '</a>'
      + (l.sp ? '<p class="zk-small">' + T.partner + '</p>' : '') + '</div>';
  }
  function result(root) {
    var list = pick(), best = list[0], adults = +A.adults || 1, kids = +A.kids || 0, needs = A.needs || [];
    var seen = {}, top = list.filter(function (p) { if (seen[p.ins]) return false; seen[p.ins] = 1; return true; }).slice(0, 5);
    var rank = '<h4>' + T.top(top.length) + '</h4><p class="zk-small">' + T.topSub + '</p><ol class="zk-rank">' + top.map(function (p, i) {
      var l = link(p), d = (p.p27 - top[0].p27) * 12 * adults;
      var inner = '<span class="zk-rank-n">' + (i + 1) + '</span><span class="zk-rank-m"><b dir="ltr">' + esc(p.ins) + ' · ' + esc(p.pol) + '</b><small>' + T.tag[p.type] + (p.restricted ? ' · ' + T.tag.restricted : '') + '</small></span>'
        + '<span class="zk-rank-p">' + eur(p.p27) + '<small>' + eur(p.p27 * 12 * adults, 0) + ' ' + T.yr + (i && d > 0 ? ' · ' + T.more + ' ' + eur(d, 0) : '') + '</small></span>';
      return '<li' + (i ? '' : ' class="first"') + '><a href="' + esc(l.href) + '" target="_blank" rel="' + (l.sp ? 'sponsored ' : '') + 'noopener">' + inner + '</a></li>';
    }).join('') + '</ol>';
    var h = '<div class="zk-res"><h3>' + T.best + '</h3><p class="zk-fresh">' + T.fresh(DATA.checked) + '</p>' + card(best, true) + rank;
    var cur = A.prem && A.prem !== 'x' ? parseFloat(A.prem) : null;
    if (cur) { var s = (cur - best.p27) * 12 * adults; h += '<p class="zk-save">' + (s > 30 ? T.save(eur(s, 0)) : T.noSave) + '</p>'; }
    var adv = [T.adv.basis];
    if (A.choice === 'yes') adv.push(T.adv.choiceYes);
    if (best.online) adv.push(T.adv.onlineNote);
    if (kids) adv.push(T.adv.kids(kids));
    needs.forEach(function (k) { if (T.adv[k]) adv.push(T.adv[k]); });
    if (needs.indexOf('dental') >= 0 || needs.indexOf('braces') >= 0 || needs.indexOf('physio') >= 0 || needs.indexOf('glasses') >= 0) adv.push(T.adv.extraCaution);
    adv.push(A.risk === 'yes' && needs.indexOf('chronic') < 0 && needs.indexOf('pregnancy') < 0 ? T.adv.riskYes : T.adv.riskNo);
    if (A.travel === 'eu') adv.push(T.adv.travelEu);
    if (A.travel === 'out') adv.push(T.adv.travelOut);
    if (A.cur === 'new') adv.push(T.adv.newcomer);
    adv.push(A.income === 'yes' ? T.adv.gemeente : T.adv.toeslag);
    h += '<div class="zk-deadline">⏰ ' + T.adv.deadline + '</div>';
    h += '<h4>' + T.adviceH + '</h4><ul class="zk-adv">' + adv.map(function (x) { return '<li>' + x + '</li>'; }).join('') + '</ul>';
    h += '<details class="zk-all"><summary>' + T.allH + '</summary><div class="table-scroll"><table><thead><tr>' + T.th.map(function (x) { return '<th>' + x + '</th>'; }).join('') + '</tr></thead><tbody>'
      + DATA.p.slice().sort(function (a, b) { return a.p27 - b.p27; }).map(function (p) {
        return '<tr' + (p === best ? ' class="hl"' : '') + '><td><span dir="ltr">' + esc(p.ins) + ' · ' + esc(p.pol) + '</span>' + (p.restricted ? ' *' : '') + '</td><td>' + p.type + '</td><td>' + eur(p.p26) + '</td><td><b>' + eur(p.p27) + '</b></td></tr>';
      }).join('') + '</tbody></table></div></details>';
    h += '<p class="tool-actions"><button type="button" class="tool-button secondary zk-share">' + T.share + '</button> <button type="button" class="tool-button secondary zk-again">' + T.again + '</button></p></div>';
    root.innerHTML = h;
    var msg = T.shareMsg(best.ins + ' ' + best.pol, '€' + best.p27.toFixed(2));
    var url = location.origin + location.pathname;
    if (window.gnShare) window.gnShare.set(msg, url);
    var sh = root.querySelector('.zk-share');
    sh.addEventListener('click', function () {
      if (navigator.share) { navigator.share({ title: document.title, text: msg, url: url }).catch(function () {}); return; }
      (navigator.clipboard ? navigator.clipboard.writeText(msg + '\n' + url) : Promise.reject()).then(function () { sh.textContent = '✅ ' + T.copied; }).catch(function () { window.prompt(T.share, url); });
    });
    root.querySelector('.zk-again').addEventListener('click', function () { A = {}; hist = []; ask(root, 0); });
    [].forEach.call(root.querySelectorAll('.zk-cta'), function (a) { a.addEventListener('click', function () { if (window.gtag) window.gtag('event', 'zk_click', { insurer: a.closest('.zk-card').querySelector('.zk-name span').textContent }); }); });
    root.scrollIntoView({ block: 'start', behavior: 'smooth' });
    if (window.gtag) window.gtag('event', 'zk_result', { insurer: best.ins });
  }

  function init() {
    var root = document.querySelector('#zorgkeuze .zk-app');
    if (!root) return;
    fetch('/assets/zorg/premies-2027.json?v=1').then(function (r) { return r.json(); }).then(function (d) { DATA = d; ask(root, 0); })
      .catch(function () { root.innerHTML = '<p class="notice">' + (AR ? 'تعذّر تحميل البيانات. حاول مرة تانية.' : EN ? 'The data could not be loaded.' : 'De gegevens konden niet worden geladen.') + '</p>'; });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
