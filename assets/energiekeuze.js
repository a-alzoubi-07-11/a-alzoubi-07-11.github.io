/* أنسب عقد طاقة / Energiecontract vergelijken — short tap questions (current supplier and contract, usage or
 * monthly payment, gas, solar panels, preference) -> the cheapest fitting contract for this usage, yearly saving,
 * alternatives, reasons and advice (AR/NL). Data: assets/energie/tarieven.json (tariffs per supplier incl. 2026
 * energy tax and VAT). Network costs and the tax reduction are equal for every supplier, so they do not change
 * the ranking. Nothing is stored or sent.
 */
(function () {
  'use strict';
  var LG = (document.documentElement.lang || 'ar').slice(0, 2), AR = LG !== 'nl' && LG !== 'en', EN = LG === 'en', P = AR ? '' : '/' + LG;
  var D = null, A = {}, hist = [];
  function eur(x, d) {
    var s = Number(x).toFixed(d == null ? 0 : d).split('.');
    s[0] = s[0].replace(/\B(?=(\d{3})+(?!\d))/g, (AR || EN) ? ',' : '.');
    return '<bdi dir="ltr" class="zk-eur">€ ' + s[0] + (s[1] ? ((AR || EN) ? '.' : ',') + s[1] : '') + '</bdi>';
  }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return '&#' + c.charCodeAt(0) + ';'; }); }
  var T = AR ? {
    qn: function (a, b) { return 'سؤال ' + a + ' من ' + b; }, back: '→ رجوع', priv: 'ما منحفظ أجوبتك', ok: 'تمام',
    type: { var: 'متغيّر (variabel)', vast1: 'ثابت سنة', vast2: 'ثابت سنتين', vast3: 'ثابت 3 سنين' },
    q: {
      cur: ['مع أي شركة كهربا وغاز إنت هلق؟', ''],
      ctype: ['شو نوع عقدك الحالي؟', 'مكتوب بعقدك أو بتطبيق الشركة.'],
      end: ['امتى بيخلص عقدك الثابت؟', 'إذا لغيته قبل وقته ممكن تدفع غرامة إلغاء.'],
      gas: ['عندك غاز بالبيت؟', 'للتدفئة أو الطبخ.'],
      know: ['بتعرف قديش بتصرف بالسنة؟', 'مكتوب على الفاتورة السنوية (jaarafrekening) أو بتطبيق الشركة.'],
      kwh: ['قديش كهربا بالسنة (kWh)؟', ''], m3: ['قديش غاز بالسنة (m³)؟', ''],
      hh: ['قديش شخص ساكن بالبيت؟', 'رح نستعمل تقدير تقريبي.'],
      pay: ['قديش بتدفع هلق بالشهر (termijnbedrag)؟', 'اختياري: بيساعدنا نقارن.'],
      solar: ['عندك ألواح شمسية؟', ''],
      pref: ['شو أهم شي إلك بالعقد؟', ''],
      income: ['وضعك المادي؟', 'بيساعدنا نقلّك عن مساعدات الطاقة.']
    },
    o: {
      ctype: [['var', 'متغيّر (variabel)', 'السعر بيتغيّر، وبتقدر تلغيه بأي وقت'], ['vast', 'ثابت (vast)', 'السعر ثابت لسنة أو أكتر'], ['dyn', 'ديناميكي', 'السعر حسب السوق كل ساعة'], ['x', 'ما بعرف', '']],
      end: [['soon', 'خلال 3 أشهر أو خلص'], ['later', 'بعد أكتر من 3 أشهر']],
      gas: [['yes', 'نعم'], ['no', 'لا، كل شي كهربا']],
      know: [['yes', 'نعم، بعرف الأرقام'], ['no', 'لا، قدّرلي']],
      kwh: [['1500', 'حوالي 1,500'], ['2300', 'حوالي 2,300'], ['3000', 'حوالي 3,000'], ['4000', 'حوالي 4,000'], ['5500', 'أكتر من 5,000']],
      m3: [['600', 'حوالي 600'], ['1000', 'حوالي 1,000'], ['1300', 'حوالي 1,300'], ['1700', 'حوالي 1,700'], ['2200', 'أكتر من 2,000']],
      hh: [['1', 'شخص واحد'], ['2', 'شخصين'], ['3', '3 أشخاص'], ['4', '4 أو أكتر']],
      pay: [['x', 'ما بعرف / تخطّى']],
      solar: [['no', 'لا'], ['yes', 'نعم']],
      pref: [['cheap', 'الأرخص هلق', 'أي نوع عقد'], ['fixed1', 'ثابت سنة واحدة', 'السعر ثابت 12 شهر، وبعدها بتقارن من جديد'], ['fixedlong', 'ثابت سنتين أو 3 سنين', 'سعر ثابت لمدة أطول وراحة بال'], ['flex', 'حرية الإلغاء', 'عقد متغيّر']],
      income: [['low', 'دخل محدود أو مساعدة (bijstand، uitkering)'], ['mid', 'دخل متوسط'], ['ok', 'دخلي منيح']]
    },
    best: 'أرخص العقود لاستهلاكك، حسب مدة العقد', allT: 'الكل',
    useLine: function (u) { return 'حسبنا على ' + u.kwh.toLocaleString('en') + ' kWh كهربا' + (u.m3 ? ' و' + u.m3.toLocaleString('en') + ' m³ غاز' : '') + ' بالسنة. السعر هو اللي بتدفعه فعلياً بالسنة بعد ما نطرح الكاش باك.'; },
    durH: function (t, n) { return { var: 'عقود متغيّرة (بتلغيها بأي وقت)', vast1: 'عقود ثابتة سنة', vast2: 'عقود ثابتة سنتين', vast3: 'عقود ثابتة 3 سنين' }[t] + ' · أرخص ' + Math.min(6, n) + ' من ' + n; },
    tier: { g: 'خيار ممتاز', o: 'خيار متوسط', r: 'أغلى' },
    cb: function (x, y) { return 'كاش باك ' + x + (y > 1 ? ' على ' + (y === 2 ? 'سنتين' : '3 سنين') : ''); },
    noCb: 'بلا كاش باك', askCb: 'اسأل عن العرض',
    pm: function (x) { return 'يعني ' + x + ' بالشهر'; }, without: function (x) { return 'بدون الكاش باك ' + x; },
    cbH: 'انتبه للكاش باك قبل ما توقّع',
    cbNote: ['الكاش باك (welkomstkorting) عادةً للزبون الجديد اللي بينقل للشركة، ومش للي هو زبون عندهم أصلاً.',
      'غالباً بينحسب بآخر العقد أو بالفاتورة السنوية. إذا لغيت العقد قبل وقته ممكن تخسره وتدفع غرامة إلغاء.',
      'المبلغ بيتغيّر حسب استهلاكك وبيتغيّر من يوم ليوم. قبل ما توقّع، افتح العرض على موقع الشركة وتأكد من المبلغ والشروط.',
      '«اسأل عن العرض» يعني ما لقينا مبلغ مؤكد من المصدر، فما حسبناه.'],
    cbSrc: function (a, d) { return 'مصدر الكاش باك: ' + a + ' عند استهلاك 2,300 kWh و900 m³، آخر فحص ' + d + '. الترتيب ما بيتغيّر بسبب أي عمولة.'; },
    save: function (x) { return '💰 بتوفّر تقريباً ' + x + ' بالسنة مقارنة بعقدك الحالي بنفس الشركة.'; },
    noSave: 'عقدك الحالي قريب من الأرخص المناسب. التغيير ما بيوفّر كتير هلق.',
    payCmp: function (now, est) { return 'إنت بتدفع ' + now + ' بالشهر. حسب هالعقد، تكلفة الاستهلاك تقريباً ' + est + ' بالشهر، وفوقها رسوم الشبكة والرسوم الثابتة ناقص خصم الضريبة (نفسها عند كل الشركات).'; },
    adviceH: 'نصايح على قد حالتك', allH: 'شوف كل العقود (مرتبة حسب تكلفتك بالسنة)', th: ['الشركة', 'العقد', 'كهربا/kWh', 'غاز/m³', 'كاش باك', 'بالسنة'],
    fresh: function (d) { return '✅ أسعار الشركات · آخر تحديث ' + d; },
    est: 'قدّرنا الاستهلاك تقريبياً. للنتيجة الأدق، شوف الأرقام على فاتورتك السنوية.',
    adv: {
      vastLater: 'عقدك الثابت لسا مطوّل: إذا لغيته هلق ممكن تدفع <b>غرامة إلغاء (opzegvergoeding)</b>. اطلب من شركتك قديش رح تكون الغرامة، وقارنها بالتوفير. أو استنى لقبل نهاية العقد بشهر لـ 3 أشهر وقارن وقتها.',
      varNow: 'عقدك متغيّر، يعني بتقدر <b>تبدّل هلق بدون غرامة</b>. والشركات المتغيّرة بتغيّر أسعارها عادةً بـ 1 يناير و1 يوليو.',
      fixedCost: 'الرسوم الثابتة (vaste leveringskosten) بتختلف بين الشركات، تقريباً بين 144 و240 يورو بالسنة للكهربا والغاز سوا، وهي مش محسوبة بهالمقارنة. شوفها على موقع الشركة قبل ما تقرر.',
      solar: 'عندك ألواح شمسية: من <b>1 يناير 2027 بتنتهي الـ salderingsregeling</b>. يعني الكهربا اللي بترجّعها ما عاد بتنشطب من استهلاكك، وبتاخد بدلها تعويض من الشركة. قارن <b>تعويض الإرجاع وتكاليفه (terugleverkosten)</b> بين الشركات، مش بس سعر الكيلوواط.',
      dyn: 'العقد الديناميكي بينفع إذا بتقدر تشغّل الغسالة أو تشحن السيارة بالأوقات الأرخص. شوف <a href="' + P + '/calculators/stroomprijs-vandaag.html">أرخص ساعات الكهربا اليوم</a>.',
      switchHow: 'التبديل سهل: بتسجّل بالشركة الجديدة بس، وهي بتلغي القديمة عنك. وعندك 14 يوم تتراجع إذا غيّرت رأيك. لا توقّع على عقد بمكالمة بيع على التلفون.',
      tax: 'الأسعار هون مع ضريبة الطاقة 2026 والـ BTW. ضريبة 2027 بتتغيّر لكل الشركات بنفس الشكل، فترتيب الشركات ما بيتغيّر.',
      fund: '<b>صندوق الطوارئ للطاقة (Noodfonds Energie):</b> التقديم من <b>4 يناير لحد 7 مايو 2027</b> على noodfondsenergie.nl، للأسر اللي دخلها لحد 200% من الحد الأدنى الاجتماعي وفاتورة الطاقة كبيرة نسبةً لدخلها. المساعدة بين 120 و1,800 يورو. اقرأ <a href="' + P + '/articles/energy-emergency-fund-2027.html">الشروط بالتفصيل</a>. وإذا عندك ديون عند شركة الطاقة، الشركة ما بتقدر تقطع عنك قبل ما تعرض عليك ترتيب دفع.',
      help: 'صعب عليك تدفع الفاتورة؟ اقرأ <a href="' + P + '/articles/energy-contracts-saving-2026.html">دليل التوفير بعقود الطاقة</a> و<a href="' + P + '/articles/energy-emergency-fund-2027.html">صندوق الطوارئ للطاقة</a>.'
    },
    share: 'شارك النتيجة', copied: 'انتسخ الرابط', again: 'ابدأ من جديد',
    shareMsg: function (n) { return 'أنسب عقد كهربا وغاز إلي هلق: ' + n + '. جرّب المقارنة:'; }
  } : EN ? {
    qn: function (a, b) { return 'Question ' + a + ' of ' + b; }, back: '← Back', priv: 'We do not store your answers', ok: 'OK',
    type: { var: 'Variable', vast1: '1 year fixed', vast2: '2 years fixed', vast3: '3 years fixed' },
    q: {
      cur: ['Which energy supplier are you with now?', ''],
      ctype: ['What kind of contract do you have now?', 'It is in your contract or in your supplier\'s app.'],
      end: ['When does your fixed contract end?', 'Cancelling early can cost a cancellation fee.'],
      gas: ['Do you have gas at home?', 'For heating or cooking.'],
      know: ['Do you know your yearly usage?', 'It is on your annual statement or in the app.'],
      kwh: ['How much electricity per year (kWh)?', ''], m3: ['How much gas per year (m³)?', ''],
      hh: ['How many people live with you?', 'We use a rough estimate.'],
      pay: ['What do you pay per month now (advance payment)?', 'Optional: it helps with the comparison.'],
      solar: ['Do you have solar panels?', ''],
      pref: ['What matters most to you?', ''],
      income: ['What is your financial situation?', 'So we can point you to help with energy costs.']
    },
    o: {
      ctype: [['var', 'Variable', 'price changes, can always be cancelled'], ['vast', 'Fixed', 'price fixed for 1 year or longer'], ['dyn', 'Dynamic', 'hourly market price'], ['x', "I don't know", '']],
      end: [['soon', 'Within 3 months or already ended'], ['later', 'In more than 3 months']],
      gas: [['yes', 'Yes'], ['no', 'No, all-electric']],
      know: [['yes', 'Yes, I know it'], ['no', 'No, estimate it for me']],
      kwh: [['1500', 'about 1,500'], ['2300', 'about 2,300'], ['3000', 'about 3,000'], ['4000', 'about 4,000'], ['5500', 'more than 5,000']],
      m3: [['600', 'about 600'], ['1000', 'about 1,000'], ['1300', 'about 1,300'], ['1700', 'about 1,700'], ['2200', 'more than 2,000']],
      hh: [['1', '1 person'], ['2', '2 people'], ['3', '3 people'], ['4', '4 or more']],
      pay: [['x', "I don't know / skip"]],
      solar: [['no', 'No'], ['yes', 'Yes']],
      pref: [['cheap', 'Cheapest now', 'any type of contract'], ['fixed1', '1 year fixed', 'price fixed for 12 months, then compare again'], ['fixedlong', '2 or 3 years fixed', 'longer certainty about your price'], ['flex', 'Cancel freely', 'variable contract']],
      income: [['low', 'Low income or benefits (social assistance, unemployment…)'], ['mid', 'Middle income'], ['ok', 'Good income']]
    },
    best: 'Cheapest contracts for your usage, per term', allT: 'All',
    useLine: function (u) { return 'Calculated for ' + u.kwh.toLocaleString('en') + ' kWh of electricity' + (u.m3 ? ' and ' + u.m3.toLocaleString('en') + ' m³ of gas' : '') + ' per year. The price is what you really pay per year, after deducting the cashback.'; },
    durH: function (t, n) { return { var: 'Variable contracts (can always be cancelled)', vast1: '1 year fixed', vast2: '2 years fixed', vast3: '3 years fixed' }[t] + ' · cheapest ' + Math.min(6, n) + ' of ' + n; },
    tier: { g: 'Excellent choice', o: 'Average choice', r: 'More expensive' },
    cb: function (x, y) { return 'cashback ' + x + (y > 1 ? ' over ' + y + ' years' : ''); },
    noCb: 'no cashback', askCb: 'ask about the offer',
    pm: function (x) { return 'so ' + x + ' per month'; }, without: function (x) { return 'without cashback ' + x; },
    cbH: 'Check the cashback before you sign',
    cbNote: ['The cashback (welcome discount) is usually only for new customers who switch, not for existing customers.',
      'You often get it only at the end of the contract or with the annual statement. If you cancel earlier it often lapses and you may pay a cancellation fee.',
      'The amount depends on your usage and changes almost daily. Open the offer at the supplier and check the amount and conditions before you sign.',
      '"Ask about the offer" means we found no confirmed amount; we then do not count it.'],
    cbSrc: function (a, d) { return 'Cashback source: ' + a + ' at 2,300 kWh and 900 m³, last checked ' + d + '. Commission never changes the order.'; },
    save: function (x) { return '💰 You save about ' + x + ' per year compared with your current contract at the same supplier.'; },
    noSave: 'Your current contract is close to the cheapest fitting contract. Switching gains little now.',
    payCmp: function (now, est) { return 'You now pay ' + now + ' per month. With this contract your usage costs about ' + est + ' per month, plus grid and fixed costs minus the tax reduction (the same at every supplier).'; },
    adviceH: 'Tips for your situation', allH: 'All contracts (by your yearly cost)', th: ['Supplier', 'Contract', 'Electricity/kWh', 'Gas/m³', 'Cashback', 'Per year'],
    fresh: function (d) { return '✅ Supplier rates · updated ' + d; },
    est: 'We are estimating your usage. For a more precise result, check your annual statement.',
    adv: {
      vastLater: 'Your fixed contract is still running: cancelling early can cost a <b>cancellation fee</b>. Ask your supplier how high it is and compare it with the saving, or compare 1 to 3 months before the end.',
      varNow: 'You have a variable contract: you can <b>switch now without a cancellation fee</b>. Variable rates often change on 1 January and 1 July.',
      fixedCost: 'Fixed delivery costs differ per supplier, roughly €144 to €240 per year for electricity and gas together, and are not in this comparison. Check them with the supplier.',
      solar: 'Solar panels: on <b>1 January 2027 the net-metering scheme ends</b>. Electricity you feed back is no longer netted off; you get a feed-in payment. So also compare the <b>feed-in payment and feed-in costs</b>.',
      dyn: 'A dynamic contract pays off if you can shift washing or charging. See <a href="' + P + '/calculators/stroomprijs-vandaag.html">the cheapest electricity hours today</a>.',
      switchHow: 'Switching: you only sign up with the new supplier; they cancel your old contract. You have a 14-day cooling-off period. Do not sign anything during a sales phone call.',
      tax: 'The rates include 2026 energy tax and VAT. The 2027 energy tax changes equally for all suppliers, so the order stays.',
      fund: '<b>Energy Emergency Fund (Noodfonds Energie):</b> apply from <b>4 January to 7 May 2027</b> at noodfondsenergie.nl, for households up to 200% of the social minimum with high energy costs relative to their income. Support between €120 and €1,800. Read <a href="' + P + '/articles/energy-emergency-fund-2027.html">the conditions</a>. Payment arrears? The supplier must first offer a payment arrangement before it may disconnect you.',
      help: 'Struggling to pay? Read <a href="' + P + '/articles/energy-contracts-saving-2026.html">saving on your energy contract</a> and <a href="' + P + '/articles/energy-emergency-fund-2027.html">the Energy Emergency Fund</a>.'
    },
    share: 'Share the result', copied: 'Link copied', again: 'Start over',
    shareMsg: function (n) { return 'Best electricity and gas contract for me now: ' + n + '. Compare yourself:'; }
  } : {
    qn: function (a, b) { return 'Vraag ' + a + ' van ' + b; }, back: '← Terug', priv: 'We bewaren je antwoorden niet', ok: 'Oké',
    type: { var: 'Variabel', vast1: '1 jaar vast', vast2: '2 jaar vast', vast3: '3 jaar vast' },
    q: {
      cur: ['Bij welke energieleverancier zit je nu?', ''],
      ctype: ['Wat voor contract heb je nu?', 'Staat in je contract of in de app van je leverancier.'],
      end: ['Wanneer loopt je vaste contract af?', 'Eerder opzeggen kan een opzegvergoeding kosten.'],
      gas: ['Heb je gas in huis?', 'Voor verwarming of koken.'],
      know: ['Weet je je jaarverbruik?', 'Staat op je jaarafrekening of in de app.'],
      kwh: ['Hoeveel stroom per jaar (kWh)?', ''], m3: ['Hoeveel gas per jaar (m³)?', ''],
      hh: ['Met hoeveel personen woon je?', 'We gebruiken een ruwe schatting.'],
      pay: ['Wat betaal je nu per maand (termijnbedrag)?', 'Optioneel: helpt bij het vergelijken.'],
      solar: ['Heb je zonnepanelen?', ''],
      pref: ['Wat vind je het belangrijkst?', ''],
      income: ['Wat is je financiële situatie?', 'Zo kunnen we je wijzen op hulp bij energiekosten.']
    },
    o: {
      ctype: [['var', 'Variabel', 'prijs wijzigt, altijd opzegbaar'], ['vast', 'Vast', 'prijs vast voor 1 jaar of langer'], ['dyn', 'Dynamisch', 'prijs per uur van de markt'], ['x', 'Weet ik niet', '']],
      end: [['soon', 'Binnen 3 maanden of al afgelopen'], ['later', 'Over meer dan 3 maanden']],
      gas: [['yes', 'Ja'], ['no', 'Nee, all-electric']],
      know: [['yes', 'Ja, ik weet het'], ['no', 'Nee, schat het voor mij']],
      kwh: [['1500', 'ongeveer 1.500'], ['2300', 'ongeveer 2.300'], ['3000', 'ongeveer 3.000'], ['4000', 'ongeveer 4.000'], ['5500', 'meer dan 5.000']],
      m3: [['600', 'ongeveer 600'], ['1000', 'ongeveer 1.000'], ['1300', 'ongeveer 1.300'], ['1700', 'ongeveer 1.700'], ['2200', 'meer dan 2.000']],
      hh: [['1', '1 persoon'], ['2', '2 personen'], ['3', '3 personen'], ['4', '4 of meer']],
      pay: [['x', 'Weet ik niet / overslaan']],
      solar: [['no', 'Nee'], ['yes', 'Ja']],
      pref: [['cheap', 'Nu het goedkoopst', 'elk type contract'], ['fixed1', '1 jaar vast', 'prijs 12 maanden vast, daarna opnieuw vergelijken'], ['fixedlong', '2 of 3 jaar vast', 'langer zekerheid over je prijs'], ['flex', 'Vrij opzeggen', 'variabel contract']],
      income: [['low', 'Laag inkomen of uitkering (bijstand, WW…)'], ['mid', 'Middeninkomen'], ['ok', 'Goed inkomen']]
    },
    best: 'Goedkoopste contracten voor jouw verbruik, per looptijd', allT: 'Alle',
    useLine: function (u) { return 'Berekend voor ' + u.kwh.toLocaleString(EN ? 'en' : 'nl') + ' kWh stroom' + (u.m3 ? ' en ' + u.m3.toLocaleString(EN ? 'en' : 'nl') + ' m³ gas' : '') + ' per jaar. De prijs is wat je echt per jaar betaalt, na aftrek van de cashback.'; },
    durH: function (t, n) { return { var: 'Variabele contracten (altijd opzegbaar)', vast1: '1 jaar vast', vast2: '2 jaar vast', vast3: '3 jaar vast' }[t] + ' · goedkoopste ' + Math.min(6, n) + ' van ' + n; },
    tier: { g: 'Uitstekende keuze', o: 'Gemiddelde keuze', r: 'Duurder' },
    cb: function (x, y) { return 'cashback ' + x + (y > 1 ? ' over ' + y + ' jaar' : ''); },
    noCb: 'geen cashback', askCb: 'vraag naar de actie',
    pm: function (x) { return 'dus ' + x + ' per maand'; }, without: function (x) { return 'zonder cashback ' + x; },
    cbH: 'Let op de cashback voordat je tekent',
    cbNote: ['De cashback (welkomstkorting) is meestal alleen voor nieuwe klanten die overstappen, niet voor wie al klant is.',
      'Je krijgt hem vaak pas aan het einde van het contract of bij de jaarafrekening. Zeg je eerder op, dan vervalt hij vaak en betaal je mogelijk een opzegvergoeding.',
      'Het bedrag hangt af van je verbruik en verandert bijna dagelijks. Open het aanbod bij de leverancier en controleer bedrag en voorwaarden voordat je tekent.',
      '«Vraag naar de actie» betekent dat we geen bevestigd bedrag vonden; we rekenen het dan niet mee.'],
    cbSrc: function (a, d) { return 'Bron cashback: ' + a + ' bij 2.300 kWh en 900 m³, laatst gecontroleerd ' + d + '. Commissie verandert de volgorde nooit.'; },
    save: function (x) { return '💰 Je bespaart ongeveer ' + x + ' per jaar ten opzichte van je huidige contract bij dezelfde leverancier.'; },
    noSave: 'Je huidige contract ligt dicht bij het goedkoopste passende contract. Overstappen levert nu weinig op.',
    payCmp: function (now, est) { return 'Je betaalt nu ' + now + ' per maand. Met dit contract kost je verbruik ongeveer ' + est + ' per maand, plus netbeheer- en vaste kosten min de belastingvermindering (bij elke leverancier gelijk).'; },
    adviceH: 'Tips voor jouw situatie', allH: 'Alle contracten (op jouw jaarkosten)', th: ['Leverancier', 'Contract', 'Stroom/kWh', 'Gas/m³', 'Cashback', 'Per jaar'],
    fresh: function (d) { return '✅ Tarieven leveranciers · bijgewerkt ' + d; },
    est: 'We schatten je verbruik. Voor een preciezere uitkomst: kijk op je jaarafrekening.',
    adv: {
      vastLater: 'Je vaste contract loopt nog: eerder opzeggen kan een <b>opzegvergoeding</b> kosten. Vraag je leverancier hoe hoog die is en vergelijk met de besparing, of vergelijk 1 tot 3 maanden voor het einde.',
      varNow: 'Je hebt een variabel contract: je kunt <b>nu overstappen zonder opzegvergoeding</b>. Variabele tarieven wijzigen vaak op 1 januari en 1 juli.',
      fixedCost: 'De vaste leveringskosten verschillen per leverancier, ongeveer € 144 tot € 240 per jaar voor stroom en gas samen, en zitten niet in deze vergelijking. Kijk ze na bij de leverancier.',
      solar: 'Zonnepanelen: per <b>1 januari 2027 stopt de salderingsregeling</b>. Teruggeleverde stroom wordt niet meer weggestreept; je krijgt een terugleververgoeding. Vergelijk dus ook <b>terugleververgoeding en terugleverkosten</b>.',
      dyn: 'Een dynamisch contract loont als je wassen of laden kunt verschuiven. Bekijk <a href="' + P + '/calculators/stroomprijs-vandaag.html">de goedkoopste stroomuren van vandaag</a>.',
      switchHow: 'Overstappen: meld je alleen aan bij de nieuwe leverancier; die zegt je oude contract op. Je hebt 14 dagen bedenktijd. Sluit niets af tijdens een telefonisch verkoopgesprek.',
      tax: 'De tarieven zijn inclusief energiebelasting 2026 en btw. De energiebelasting 2027 verandert voor alle leveranciers gelijk, dus de volgorde blijft.',
      fund: '<b>Noodfonds Energie:</b> aanvragen van <b>4 januari tot 7 mei 2027</b> via noodfondsenergie.nl, voor huishoudens tot 200% van het sociaal minimum met hoge energiekosten in verhouding tot hun inkomen. Steun tussen € 120 en € 1.800. Lees <a href="' + P + '/articles/energy-emergency-fund-2027.html">de voorwaarden</a>. Betalingsachterstand? De leverancier moet eerst een betalingsregeling aanbieden voordat hij mag afsluiten.',
      help: 'Moeite met betalen? Lees <a href="' + P + '/articles/energy-contracts-saving-2026.html">besparen op je energiecontract</a> en <a href="' + P + '/articles/energy-emergency-fund-2027.html">het Noodfonds Energie</a>.'
    },
    share: 'Deel de uitkomst', copied: 'Link gekopieerd', again: 'Opnieuw beginnen',
    shareMsg: function (n) { return 'Beste stroom- en gascontract voor mij nu: ' + n + '. Vergelijk zelf:'; }
  };
  var EST = { kwh: { 1: 1500, 2: 2300, 3: 3000, 4: 3600 }, gas: { 1: 800, 2: 1000, 3: 1200, 4: 1400 } };

  var FLOW = [
    { k: 'cur' }, { k: 'ctype' }, { k: 'end', when: function () { return A.ctype === 'vast'; } },
    { k: 'gas' }, { k: 'know' },
    { k: 'kwh', when: function () { return A.know === 'yes'; } }, { k: 'm3', when: function () { return A.know === 'yes' && A.gas === 'yes'; } },
    { k: 'hh', when: function () { return A.know === 'no'; } },
    { k: 'pay' }, { k: 'solar' }, { k: 'pref' }, { k: 'income' }
  ];
  function active(i) { return !FLOW[i].when || FLOW[i].when(); }
  function total() { var n = 0; FLOW.forEach(function (f, i) { if (active(i)) n++; }); return n; }
  function nextIdx(i) { for (var k = i + 1; k < FLOW.length; k++) if (active(k)) return k; return -1; }
  function opts(k) {
    if (k !== 'cur') return T.o[k];
    var seen = {}, l = [];
    D.c.forEach(function (c) { if (!seen[c.s]) { seen[c.s] = 1; l.push([c.s, c.s]); } });
    return l.concat([['other', AR ? 'شركة تانية' : EN ? 'Other supplier' : 'Andere leverancier'], ['x', AR ? 'ما بعرف' : EN ? "I don't know" : 'Weet ik niet']]);
  }
  function ask(root, i) {
    var f = FLOW[i], q = T.q[f.k], n = hist.length + 1, tot = n + Math.max(0, total() - n), o = opts(f.k);
    var h = '<div class="zk-top"><span>' + T.qn(n, tot) + '</span><span>🔒 ' + T.priv + '</span></div>'
      + '<div class="zk-bar"><span style="width:' + Math.round(n / tot * 100) + '%"></span></div>'
      + '<h3 class="zk-q" tabindex="-1">' + q[0] + '</h3>' + (q[1] ? '<p class="zk-h">' + q[1] + '</p>' : '')
      + '<div class="zk-opts' + (f.k === 'cur' ? ' grid' : '') + '">' + o.map(function (x) {
        return '<button type="button" class="zk-o' + (A[f.k] === x[0] ? ' on' : '') + '" data-v="' + esc(x[0]) + '"><b>' + x[1] + '</b>' + (x[2] ? '<small>' + x[2] + '</small>' : '') + '</button>';
      }).join('') + '</div>';
    if (f.k === 'kwh' || f.k === 'm3' || f.k === 'pay') h += '<label class="zk-type">' + (AR ? 'أو اكتب الرقم:' : EN ? 'Or type the number:' : 'Of typ het getal:') + ' <input type="number" inputmode="decimal" min="0" max="20000" dir="ltr" placeholder="' + (f.k === 'pay' ? '180' : f.k === 'kwh' ? '2300' : '1000') + '"><button type="button" class="tool-button secondary zk-ok">' + T.ok + '</button></label>';
    if (hist.length) h += '<button type="button" class="zk-back">' + T.back + '</button>';
    root.innerHTML = h;
    function go() { hist.push(i); var nx = nextIdx(i); if (nx < 0) result(root); else ask(root, nx); }
    [].forEach.call(root.querySelectorAll('.zk-o'), function (b) { b.addEventListener('click', function () { A[f.k] = b.getAttribute('data-v'); go(); }); });
    var ok = root.querySelector('.zk-ok');
    if (ok) ok.addEventListener('click', function () { var v = parseFloat(String(root.querySelector('.zk-type input').value).replace(',', '.')); if (v > 0) { A[f.k] = String(v); go(); } });
    var bk = root.querySelector('.zk-back'); if (bk) bk.addEventListener('click', function () { ask(root, hist.pop()); });
    if (hist.length) { root.querySelector('.zk-q').focus({ preventScroll: true }); root.scrollIntoView({ block: 'start', behavior: 'smooth' }); }
  }
  function use() {
    var hh = +A.hh || 2, gas = A.gas === 'yes';
    var k = A.know === 'yes' ? +A.kwh : EST.kwh[hh], g = gas ? (A.know === 'yes' ? +A.m3 : EST.gas[hh]) : 0;
    return { kwh: k || 2300, m3: g };
  }
  function cost(c, u) { return c.kwh * u.kwh + c.gas * u.m3; }
  function yrs(t) { return t === 'vast2' ? 2 : t === 'vast3' ? 3 : 1; }
  // what you really pay per year: tariffs minus the cashback spread over the contract years
  function net(c, u) { return cost(c, u) - (c.k || 0) / yrs(c.t); }
  function result(root) {
    var u = use(), pref = A.pref;
    var order = pref === 'flex' ? ['var', 'vast1', 'vast2', 'vast3'] : pref === 'fixedlong' ? ['vast2', 'vast3', 'vast1'] : ['vast1', 'vast2', 'vast3'];
    var blocks = order.map(function (t) {
      return { t: t, l: D.c.filter(function (c) { return c.t === t; }).sort(function (a, b) { return net(a, u) - net(b, u); }) };
    }).filter(function (b) { return b.l.length; });
    var best = blocks[0].l[0];
    var h = '<div class="zk-res"><h3>' + T.best + '</h3><p class="zk-fresh">' + T.fresh(D.checked) + '</p><p class="zk-small">' + T.useLine(u) + '</p>'
      + '<p class="zk-legend"><span class="g">' + T.tier.g + '</span><span class="o">' + T.tier.o + '</span><span class="r">' + T.tier.r + '</span></p>';
    h += blocks.map(function (b) {
      var n0 = net(b.l[0], u);
      return '<section class="zk-dur"><h4>' + T.durH(b.t, b.l.length) + '</h4><ol class="zk-rank">' + b.l.slice(0, 6).map(function (c, i) {
        var url = D.url[c.s], v = net(c, u), d = v - n0, tr = d <= 30 ? 'g' : d <= 100 ? 'o' : 'r';
        var cb = c.k > 0 ? '<span class="zk-cb">' + T.cb(eur(c.k), yrs(c.t)) + '</span>' : c.k === 0 ? '<span class="zk-cb no">' + T.noCb + '</span>' : '<span class="zk-cb ask">' + T.askCb + '</span>';
        var inner = '<span class="zk-rank-n">' + (i + 1) + '</span><span class="zk-rank-m"><b dir="ltr">' + esc(c.s) + '</b>' + cb + '</span>'
          + '<span class="zk-rank-p">' + eur(v) + '<small>' + T.pm(eur(v / 12)) + '</small><small>' + (c.k > 0 ? T.without(eur(cost(c, u))) : '') + '</small><em>' + T.tier[tr] + (i && d >= 1 ? ' · +' + eur(d) : '') + '</em></span>';
        return '<li class="zk-t' + tr + '">' + (url ? '<a href="' + esc(url) + '" target="_blank" rel="noopener">' + inner + '</a>' : '<div>' + inner + '</div>') + '</li>';
      }).join('') + '</ol></section>';
    }).join('');
    h += '<div class="zk-why"><b>' + T.cbH + '</b><ul>' + T.cbNote.map(function (r) { return '<li>' + r + '</li>'; }).join('') + '</ul><p class="zk-small">' + T.cbSrc(D.korting.source.map(function (x) { return '<a href="' + esc(x[1]) + '" target="_blank" rel="noopener">Energievergelijk.nl</a>'; }).slice(0, 1).join(''), D.korting.checked) + '</p></div>';
    // saving vs. current supplier's comparable contract
    var mine = D.c.filter(function (c) { return c.s === A.cur && (A.ctype === 'var' ? c.t === 'var' : A.ctype === 'vast' ? c.t !== 'var' : true); });
    if (mine.length) {
      var curCost = Math.min.apply(null, mine.map(function (c) { return cost(c, u); })), s = curCost - net(best, u);
      h += '<p class="zk-save">' + (s > 40 ? T.save(eur(s)) : T.noSave) + '</p>';
    }
    if (A.pay && A.pay !== 'x') h += '<p class="zk-small">' + T.payCmp(eur(+A.pay), eur(cost(best, u) / 12)) + '</p>';
    if (A.know !== 'yes') h += '<p class="zk-small">' + T.est + '</p>';
    var adv = [];
    if (A.ctype === 'vast' && A.end === 'later') adv.push(T.adv.vastLater);
    if (A.ctype === 'var') adv.push(T.adv.varNow);
    adv.push(T.adv.fixedCost);
    if (A.solar === 'yes') adv.push(T.adv.solar);
    if (A.solar === 'yes' || A.ctype === 'dyn') adv.push(T.adv.dyn);
    if (A.income === 'low' || A.income === 'mid') adv.unshift(T.adv.fund);
    adv.push(T.adv.switchHow, T.adv.tax);
    if (A.income !== 'ok') adv.push(T.adv.help);
    h += '<h4>' + T.adviceH + '</h4><ul class="zk-adv">' + adv.map(function (x) { return '<li>' + x + '</li>'; }).join('') + '</ul>';
    h += '<details class="zk-all"><summary>' + T.allH + '</summary><div class="zk-filt" role="group">' + ['all', 'var', 'vast1', 'vast2', 'vast3'].map(function (t) {
      return '<button type="button" data-t="' + t + '" aria-pressed="' + (t === 'all') + '">' + (t === 'all' ? T.allT : T.type[t]) + '</button>';
    }).join('') + '</div><div class="table-scroll"><table><thead><tr>' + T.th.map(function (x) { return '<th>' + x + '</th>'; }).join('') + '</tr></thead><tbody>'
      + D.c.slice().sort(function (a, b) { return net(a, u) - net(b, u); }).map(function (c) {
        return '<tr data-t="' + c.t + '"' + (c === best ? ' class="hl"' : '') + '><td dir="ltr">' + esc(c.s) + '</td><td>' + T.type[c.t] + '</td><td>' + eur(c.kwh, 3) + '</td><td>' + (u.m3 ? eur(c.gas, 3) : '—') + '</td><td>' + (c.k > 0 ? eur(c.k) : c.k === 0 ? '—' : '?') + '</td><td><b>' + eur(net(c, u)) + '</b></td></tr>';
      }).join('') + '</tbody></table></div><p class="zk-small">' + esc(D.tax_basis) + '</p></details>';
    h += '<p class="tool-actions"><button type="button" class="tool-button secondary zk-share">' + T.share + '</button> <button type="button" class="tool-button secondary zk-again">' + T.again + '</button></p></div>';
    root.innerHTML = h;
    [].forEach.call(root.querySelectorAll('.zk-filt button'), function (b) {
      b.addEventListener('click', function () {
        var t = b.getAttribute('data-t');
        [].forEach.call(root.querySelectorAll('.zk-filt button'), function (x) { x.setAttribute('aria-pressed', String(x === b)); });
        [].forEach.call(root.querySelectorAll('.zk-all tbody tr'), function (r) { r.hidden = t !== 'all' && r.getAttribute('data-t') !== t; });
      });
    });
    var msg = T.shareMsg(best.s + ' (' + T.type[best.t] + ')'), url = location.origin + location.pathname;
    if (window.gnShare) window.gnShare.set(msg, url);
    var sh = root.querySelector('.zk-share');
    sh.addEventListener('click', function () {
      if (navigator.share) { navigator.share({ title: document.title, text: msg, url: url }).catch(function () {}); return; }
      (navigator.clipboard ? navigator.clipboard.writeText(msg + '\n' + url) : Promise.reject()).then(function () { sh.textContent = '✅ ' + T.copied; }).catch(function () { window.prompt(T.share, url); });
    });
    root.querySelector('.zk-again').addEventListener('click', function () { A = {}; hist = []; ask(root, 0); });
    root.scrollIntoView({ block: 'start', behavior: 'smooth' });
    if (window.gtag) window.gtag('event', 'energy_result', { supplier: best.s, type: best.t });
  }
  function init() {
    var root = document.querySelector('#energiekeuze .zk-app');
    if (!root) return;
    fetch('/assets/energie/tarieven.json?v=4').then(function (r) { return r.json(); }).then(function (d) { D = d; ask(root, 0); })
      .catch(function () { root.innerHTML = '<p class="notice">' + (AR ? 'تعذّر تحميل البيانات.' : EN ? 'The data could not be loaded.' : 'De gegevens konden niet worden geladen.') + '</p>'; });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
