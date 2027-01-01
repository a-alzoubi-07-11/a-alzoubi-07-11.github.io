/* Residence & citizenship checker (EU-langdurig ingezetene / regulier onbepaalde tijd / naturalisatie).
   Rules: IND pages, forms 6009 / 6011 / bijlage 7111 and naturalisation pages, checked 19-10-2026; asylum and naturalisation rules re-checked 30-12-2026.
   Independent tool — not from the IND. Everything runs in the browser; nothing is stored or sent. */
(function () {
  'use strict';
  var root = document.getElementById('prc');
  if (!root) return;
  var lang = (function (l) { return l === 'nl' || l === 'en' ? l : 'ar'; })((document.documentElement.lang || 'ar').slice(0, 2));
  var pre = lang === 'ar' ? '' : '/' + lang;
  var AR = lang === 'ar';

  // ---------- official figures (normbedragen 1 juli – 31 december 2026; leges 2026)
  var N = { single: 1635.90, singleVg: 1766.77, couple: 2337.00, coupleVg: 2523.96, zzp: 1766.77 };
  var LEGES = { adult: 254, minor: 85, tr: 85, trMinor: 46, nat: 1139, natPartner: 1454, natAsiel: 847, natAsielPartner: 1163 };
  var LY = 2026;
  if (new Date() >= new Date(2027, 0, 1)) { // IND 16-12-2026 (until 30 June 2027), Stcrt. 2026, 35174 and 31976
    LY = 2027; N = { single: 1669.50, singleVg: 1803.06, couple: 2385.00, coupleVg: 2575.80, zzp: 1803.06 };
    LEGES = { adult: 263, minor: 88, tr: 88, trMinor: 48, nat: 1180, natPartner: 1506, natAsiel: 877, natAsielPartner: 1205 };
  }
  var TEMP = ['studie', 'zoekjaar', 'aupair', 'seizoen', 'stage', 'ict', 'uitwisseling', 'medisch', 'humanitair_t', 'other_t'];
  var MONTHS = AR ? ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر']
    : lang === 'en' ? ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
    : ['januari', 'februari', 'maart', 'april', 'mei', 'juni', 'juli', 'augustus', 'september', 'oktober', 'november', 'december'];

  function eur(x) { var en = lang === 'en', p = x.toFixed(2).split('.'); return '<bdi dir="ltr">€' + (en ? '' : '\u00a0') + p[0].replace(/\B(?=(\d{3})+(?!\d))/g, en ? ',' : '.') + (en ? '.' : ',') + p[1] + '</bdi>'; }
  function yr(x) { var s = (Math.round(x * 10) / 10).toFixed(1); return AR || lang === 'en' ? s : s.replace('.', ','); }
  function nl(s) { return '<span lang="nl" dir="ltr">' + s + '</span>'; }
  var NOW = new Date(); var NOWM = NOW.getFullYear() * 12 + NOW.getMonth();
  function mdate(abs) { return MONTHS[abs % 12] + ' ' + Math.floor(abs / 12); }

  // ---------- texts
  var T = AR ? {
    next: 'التالي', back: 'السابق', again: 'ابدأ من جديد', print: 'اطبع أو احفظ PDF', req: 'أجب عن الأسئلة المطلوبة في هذه الخطوة.',
    step: 'الخطوة', of: 'من',
    fileH: 'ملفك كما يقرؤه موظف الملفات', fileSub: 'تقييم تقديري مستقل من دليل هولندا بالعربية، وليس من IND',
    checkH: 'تنبيهات على إجاباتك', routeH: 'الإقامة الدائمة: المساران', mapH: 'خريطة طريقك إلى الجنسية',
    adviceH: 'نصيحتنا لك', natH: 'التجنّس: فحص الشروط', contractH: 'تقييم عقد العمل', formH: 'الاستمارة والملاحق الصحيحة',
    docsH: 'الأوراق التي تجهّزها', todoH: 'ما المطلوب منك الآن، بالترتيب', rightsH: 'ما لك وما عليك',
    disclaimer: 'هذا ملخص لما تحقق وما ينقص وما هو غير محسوم من شروط IND المنشورة حسب إجاباتك، وليس نسبة قبول ولا قراراً، والأداة ليست تابعة لـ IND. IND وحده يقرر بعد فحص أوراقك.',
    ok: 'متحقق', warn: 'غير محسوم', fail: 'غير متحقق', na: 'لا ينطبق', done: 'لديك',
    ready: 'جاهز تقريباً للتقديم', close: 'قريب: عالج النقاط الصفراء', notyet: 'ليس بعد: عالج النقاط الحمراء أولاً',
    eu: 'الإقامة الأوروبية الدائمة', euSub: 'EU-langdurig ingezetene · النوع V',
    reg: 'الإقامة الدائمة العادية', regSub: 'regulier onbepaalde tijd · النوع II',
    nat: 'الجنسية الهولندية', natSub: 'naturalisatie',
    stars: 'من 5', today: 'اليوم', now: 'متاح الآن', from: 'من', closed: 'ليس بعد', unavail: 'غير متاح', have: 'لديك بالفعل',
    upgrade: 'تستوفي شروط الإقامة الأوروبية: يمكنك ترقية إقامتك الدائمة إليها (263 يورو) لتحصل على حقوق إضافية داخل الاتحاد الأوروبي. هذا اختياري.',
    years: 'سنوات محسوبة', ref: 'رقم المرجع', date: 'التاريخ',
    permit: {
      asiel_bt: { t: 'إقامة لجوء محددة المدة', code: 'verblijfsvergunning asiel bepaalde tijd · النوع III', d: 'إقامة على أساس الحماية. منذ 12 يونيو 2026 تُمنح وتُجدَّد لـ 3 سنوات، والتجديد مجاني. لم يعد ممكناً طلب asiel onbepaalde tijd، فطريقك إلى الإقامة الدائمة هو الإقامة الأوروبية (6011)، ولا تُطلب الجنسية بهذه الإقامة المؤقتة إلا في استثناءات.', work: 'العمل حر دون تصريح عمل (TWV).' },
      asiel_ot: { t: 'إقامة لجوء غير محددة المدة', code: 'asiel onbepaalde tijd · النوع IV', d: 'إقامتك دائمة ولا تحتاج تجديداً للحق نفسه، فقط البطاقة كل 5 سنوات. الخطوة الكبيرة التالية هي التجنّس، أو الإقامة الأوروبية إن أردت حقوق الاتحاد الأوروبي.', work: 'العمل حر دون TWV.' },
      reg_bt: { t: 'إقامة عادية محددة المدة', code: 'verblijfsvergunning regulier bepaalde tijd · النوع I', d: 'إقامة مرتبطة بغرض (شريك، عمل، دراسة…). كل شيء يتوقف على هذا الغرض: إن كان غير مؤقت فطريقك مفتوح إلى الإقامة الدائمة والجنسية، وإن كان مؤقتاً فالطريق مغلق حتى تغيّره.', work: 'حق العمل مكتوب على ظهر البطاقة ويختلف حسب الغرض.' },
      reg_ot: { t: 'إقامة عادية غير محددة المدة', code: 'regulier onbepaalde tijd · النوع II', d: 'إقامتك دائمة. يمكنك ترقيتها إلى الإقامة الأوروبية إن استوفيت شرط الدخل، والخطوة الكبيرة التالية هي التجنّس.', work: 'العمل حر دون TWV.' },
      eu_lt: { t: 'إقامة أوروبية دائمة', code: 'EU-langdurig ingezetene · النوع V', d: 'لديك أقوى إقامة لغير المواطنين: دائمة، ومعها تسهيلات داخل الاتحاد الأوروبي. الخطوة الوحيدة الباقية هي التجنّس.', work: 'العمل حر دون TWV.' },
      bluecard: { t: 'البطاقة الزرقاء الأوروبية', code: 'Europese blauwe kaart', d: 'غرضها غير مؤقت. لك قواعد أخف في حساب المدة للإقامة الأوروبية إن عشت ببطاقة زرقاء في دولة أوروبية أخرى.', work: 'العمل عند صاحب العمل وبالشروط المذكورة في إقامتك.' },
      chavez: { t: 'إقامة مع طفل هولندي قاصر', code: 'Chavez · verblijf bij minderjarig Nederlands kind', d: 'غرضها غير مؤقت، فطريقك مفتوح إلى الإقامة الدائمة والتجنّس.', work: 'العمل حر.' },
      eu_citizen: { t: 'مواطن من الاتحاد الأوروبي أو EER أو سويسرا', code: 'EU/EER-burger', d: 'لا تحتاج إقامة دائمة من هذا النوع: بعد 5 سنوات تطلب duurzaam verblijf برسوم 85 يورو. ويمكنك التجنّس بعد 5 سنوات، مع التخلي عن جنسيتك إلا في الاستثناءات.', work: 'العمل حر.' },
      none: { t: 'لا توجد إقامة سارية', code: '—', d: 'الإقامة الدائمة والتجنّس يحتاجان سنوات من الإقامة القانونية المتواصلة. ابدأ بتسوية إقامتك؛ استشر VluchtelingenWerk أو محامياً.', work: '' }
    },
    purposeTemp: 'غرض إقامتك <b>مؤقت</b> (' + nl('tijdelijk verblijfsdoel') + '): لا يمكنك بهذا الغرض طلب أي إقامة دائمة، ولا التجنّس.',
    purposeNonTemp: 'غرض إقامتك <b>غير مؤقت</b> (' + nl('niet-tijdelijk verblijfsdoel') + '): الطريق مفتوح أمامك.',
    groundRef: 'أنت <b>لاجئ</b> وفق قرارك: عند التجنّس تُعفى عادة من التخلي عن جنسيتك.',
    groundSub: 'لديك <b>حماية ثانوية</b>: عند التجنّس قد يُطلب منك التخلي عن جنسيتك، إلا إن كان ذلك مستحيلاً أو مكلفاً بشكل غير معقول.',
    groundUnk: 'افتح قرار IND (' + nl('beschikking') + ') وانظر إن كنت «vluchteling» أو «subsidiair beschermd»؛ هذا يحدد إن كنت ستتخلى عن جنسيتك عند التجنّس.',
    inc: {
      future: 'تاريخ بدء الإقامة في المستقبل. صحّح التاريخ.',
      beforeBirth: 'تاريخ بدء الإقامة قبل ولادتك حسب العمر الذي أدخلته. صحّح العمر أو التاريخ.',
      study: 'سنوات الدراسة أكثر من مدة إقامتك؛ اعتبرناها تساوي المدة كلها.',
      abs: 'أطول غياب أكبر من مجموع الغياب؛ اعتبرنا المجموع يساوي أطول غياب على الأقل.',
      otShort: 'لديك إقامة غير محددة المدة لكن مدة إقامتك أقل من 5 سنوات. هذه الإقامة تُمنح عادة بعد 5 سنوات؛ تحقق من تاريخ البدء.',
      asielOt: 'إقامة لجوء غير محددة المدة تُمنح بعد 5 سنوات على الأقل؛ تحقق من تاريخ البدء.',
      total: 'مجموع سنواتك في هولندا أقل من مدة الإقامة المتواصلة؛ تجاهلنا المجموع.',
      dp: 'سنوات السكن مع الشريك أكثر من مدة إقامتك؛ احتسبنا مدة إقامتك فقط.',
      minor: 'عمرك أقل من 18: الإقامة الدائمة والتجنّس يطلبهما عادة والداك معك. النتائج هنا للإرشاد فقط.',
      crimeNote: 'السوابق أو القضايا الجارية تؤثر على كل الطلبات، وفترات الانتظار بعدها قد تمتد سنوات.'
    },
    c: { permit: 'نوع الإقامة وغرضها', years: 'مدة الإقامة المتواصلة', absence: 'الغياب عن هولندا', gap: 'لا فجوة في الإقامة', brp: 'التسجيل في BRP', order: 'النظام العام والسوابق', inb: 'شرط الاندماج', zelf: 'دخل مستقل (zelfstandig)', duur: 'دخل مستدام (duurzaam)', vold: 'دخل كافٍ (voldoende)', age: 'العمر 18 أو أكثر', renounce: 'التخلي عن الجنسية الأصلية', income: 'شرط الدخل' },
    n: {
      permitAsielReg: 'غير متاحة لحاملي إقامة اللجوء: IND يفحص الاستمارة 6011 للإقامة الأوروبية فقط، وإن رُفضت يُفحص تجديد إقامة اللجوء.',
      permitHasReg: 'لديك هذه الإقامة بالفعل.',
      permitHasEU: 'لديك الإقامة الأوروبية بالفعل، وهي أقوى.',
      permitTemp: 'الغرض المؤقت لا يؤهل. غيّر غرض إقامتك (مثلاً إلى عمل أو kennismigrant).',
      yearsEU: function (e, d) { return 'المحسوب للإقامة الأوروبية: <b>' + yr(e) + '</b> من 5 سنوات (الدراسة بالنصف)' + (d ? '. تكتمل في <b>' + d + '</b>.' : '.'); },
      yearsREG: function (e, d) { return 'المحسوب للإقامة العادية: <b>' + yr(e) + '</b> من 5 سنوات (الدراسة كاملة، وما قبل سن 8 لا يُحسب)' + (d ? '. تكتمل في <b>' + d + '</b>.' : '.'); },
      yearsSoon: 'ينقصك أقل من 3 أشهر: يمكنك التقديم قبل اكتمال المدة بثلاثة أشهر كحد أقصى.',
      yearsBeLu: 'الجنسية البلجيكية أو اللوكسمبورغية معفاة من شرط الخمس سنوات في الإقامة العادية الدائمة.',
      child: 'الأطفال يقدّمون على الإقامة العادية الدائمة من سن 13 فقط.',
      absLong: 'غياب واحد أطول من 6 أشهر متتالية يقطع الإقامة المتواصلة، وتبدأ المدة غالباً من جديد بعد عودتك.',
      absTotalEU: 'أكثر من 10 أشهر غياب إجمالاً خلال 5 سنوات يُسقط شرط الإقامة الأوروبية.',
      absTotalREG: 'غياب طويل متكرر قد يعني أن مركز حياتك ليس في هولندا.',
      absOk: 'غيابك ضمن الحدود.',
      gap: 'فجوة في الإقامة (تجديد متأخر) قد تبدأ عدّ السنوات من جديد بعد الفجوة.',
      brpNo: 'سجّل عنوانك في البلدية (BRP) قبل التقديم.',
      crime: 'السوابق قد تؤدي للرفض. استشر محامياً قبل التقديم.',
      inbOk: 'شهادتك تكفي.', inbExempt: 'الإعفاء ممكن، لكن يجب إثباته بالملحق 7116 مع وثائق مصدّقة، وIND يقرر.',
      inbAge: 'معفى بسبب العمر (دون 18 أو سن AOW).', inbBeLu: 'معفى بالجنسية البلجيكية أو اللوكسمبورغية.',
      inbBusy: 'أكمل الاندماج أولاً؛ دون الشهادة أو إعفاء يُرفض الطلب.',
      inbRegOt: 'حامل الإقامة العادية الدائمة لا يحتاج شرط الاندماج للأوروبية (إلا إن حصل عليها قبل 2007).',
      bijstand: 'bijstand وParticipatiewet وWajong ليست دخلاً مستقلاً.',
      noIncome: 'لا يوجد دخل يُحسب.',
      exemptREG: 'معفى من شرط الدخل هنا (10 سنوات إقامة، أو وُلدت في هولندا، أو وصلت قبل سن 3، أو إقامة قاصر عند الوالدين).',
      durOk: 'عقدك أو دخلك مستدام وفق قواعد IND.',
      durT6: 'عقد 6–12 شهراً مقبول لأن دخلك كان كافياً في آخر 12 شهراً أو 3 سنوات.',
      durFlex: 'عقد مرن أو قصير مقبول بسجل دخل كافٍ لآخر 3 سنوات دون bijstand.',
      durFail: 'العقد لا يُعتبر مستداماً: تحتاج عقداً متبقياً منه 12 شهراً، أو سجل دخل كافٍ لآخر 12 شهراً (لعقد 6–12 شهراً) أو 3 سنوات.',
      faseA: 'عقد Fase A لا يُعامل كعقد مؤقت إلا إذا بقي منه 12 شهراً، وuitzendbeding مستثنى صراحةً، وفيه loondoorbetalingsverplichting.',
      zzpShort: 'العمل الحر يُحسب فقط بعد 18 شهراً من الدخل.',
      benShort: 'الإعانة تُحسب فقط إذا بقي منها 12 شهراً على الأقل.',
      dga: 'مدير الشركة (DGA) يحتاج عقد عمل مع الـ BV.',
      sufOwn: function (a, n) { return 'دخلك ' + a + ' والمطلوب ' + n + '.'; },
      sufCouple: function (a, n) { return 'دخلكما معاً ' + a + ' والمطلوب للزوجين ' + n + '.'; },
      sufLow: 'الدخل أقل من المطلوب.',
      partnerNot: 'دخل الشريك يُحسب فقط إذا كان مستداماً.',
      natNoIncome: 'التجنّس لا يشترط أي دخل.',
      natYears: function (rule, d) { return 'القاعدة التي تنطبق عليك: <b>' + rule + '</b>' + (d ? '. تستوفيها في <b>' + d + '</b>.' : '.'); },
      rule5: '5 سنوات إقامة متواصلة', rule3p: '3 سنوات سكن مع شريك هولندي + 3 سنوات إقامة', rule2: 'سنتان إقامة متواصلة + 10 سنوات إجمالاً', rule3s: '3 سنوات (بلا جنسية)',
      natAsiel: 'إقامة اللجوء المؤقتة تُعدّ إقامة <b>مؤقتة</b>، فلا يمكنك طلب الجنسية بها الآن (صفحة IND، 17 سبتمبر 2026). الطريق المعتاد: احصل أولاً على الإقامة الأوروبية الدائمة (الاستمارة 6011)، ثم تجنّس.',
      natPermitTemp: 'التجنّس يحتاج يوم التقديم إقامة دائمة أو بغرض غير مؤقت. غيّر غرضك أولاً.',
      natAge: 'التجنّس للبالغين؛ القاصر يتجنّس مع والديه (مجاناً تقريباً: 168 يورو لكل طفل).',
      renRef: 'معفى: لديك إقامة لجوء، فلا يطلب IND التخلي عن جنسيتك.', renMarried: 'معفى إن بقيت متزوجاً من هولندي أو شريكاً مسجلاً له يوم توقيع المرسوم الملكي.', renBorn: 'معفى: وُلدت في المملكة الهولندية وتسكن فيها.',
      renSub: 'معفى: لديك إقامة لجوء (والحماية الثانوية مشمولة)، فلا يطلب IND التخلي عن جنسيتك.',
      renUnk: 'معفى: لديك إقامة لجوء، فلا يطلب IND التخلي عن جنسيتك.',
      renDefault: 'غير محسوم: يجب عادة التخلي عن جنسيتك بعد التجنس. لا يُطلب ذلك إن كان قانون بلدك يمنعه، أو كانت جنسيتك لدولة لا تعترف بها هولندا (مثل الأراضي الفلسطينية)، أو حصلت على إعفاء بسبب ضرر جدي تثبته بوثائق.',
      renStateless: 'لا جنسية لديك لتتخلى عنها.',
      renEU: 'غير محسوم: يجب عادة التخلي عن جنسيتك الأوروبية، إلا في استثناءات IND (مثل الزواج من هولندي يوم توقيع المرسوم الملكي).'
    },
    adv: {
      asielNat: 'طريقك إلى الجنسية يمرّ عبر <b>الإقامة الأوروبية الدائمة</b>: لا تتجنّس بإقامة اللجوء المؤقتة. ركّز على الاندماج والدخل. (الحكومة تعلن أنها تعمل في 2027 على قانون يسمح بالتجنّس بإقامة مؤقتة بعد 6 سنوات في الأصل وبمستوى B1؛ ليس قانوناً بعد.)',
      natBetter: function (d) { return '<b>طريقك الأذكى قد يكون الجنسية مباشرة:</b> دخلك لا يكفي للإقامة الدائمة، لكن التجنّس لا يشترط دخلاً. ركّز على الاندماج (A2) وقدّم للتجنّس عبر البلدية' + (d ? ' من <b>' + d + '</b>' : '') + '.'; },
      both: 'تستوفي شروط الإقامة الدائمة، فاطلبها الآن: هي أرخص وأسرع، وتحميك إن طالت إجراءات التجنّس أو تغيّرت قواعدها.',
      asielRenew: function (d) { return 'جدّد إقامة اللجوء قبل انتهائها دائماً' + (d ? '؛ أقرب موعد مهم لك: <b>' + d + '</b>' : '') + '. فجوة واحدة قد تعيد عدّ السنوات من الصفر.'; },
      partner: function (d) { return '<b>شريكك هولندي:</b> يمكنك التجنّس بعد 3 سنوات سكن معاً' + (d ? '، أي من <b>' + d + '</b>' : '') + '، دون انتظار 5 سنوات.'; },
      contract: 'عقدك هو نقطة الضعف: اطلب من صاحب العمل تمديده إلى 12 شهراً أو عقداً دائماً قبل التقديم، فيصبح ملفك قوياً.',
      inb: 'الاندماج هو المفتاح: بدونه لا إقامة دائمة ولا جنسية. اجعله أولويتك الأولى.',
      temp: 'غرضك المؤقت يغلق كل الأبواب. أول خطوة: غيّر الغرض (مثلاً من zoekjaar إلى kennismigrant، أو من الدراسة إلى عمل).',
      absence: 'سفرك الطويل قطع المدة على الأرجح. احسب السنوات من تاريخ عودتك، وتجنّب أي غياب أطول من 6 أشهر.',
      haveOT: 'إقامتك دائمة بالفعل، فلا تدفع رسوماً لطلب إقامة دائمة أخرى إلا إن أردت حقوق الاتحاد الأوروبي. الخطوة المنطقية التالية هي التجنّس.',
      wait: function (d) { return 'لم تكتمل المدة بعد. واصل التجديد في وقته، وجهّز الاندماج والعقد الآن، لتقدّم مباشرة في <b>' + d + '</b>.'; },
      tenYears: 'عشت 10 سنوات أو أكثر: أنت معفى من شرط الدخل في الإقامة العادية الدائمة، حتى لو لم يكفِ دخلك للأوروبية.'
    },
    map: {
      now: function (t) { return 'اليوم: ' + t; },
      eu: 'الإقامة الأوروبية الدائمة', reg: 'الإقامة الدائمة العادية', nat: 'الجنسية الهولندية',
      euNote: 'الدخل + الاندماج + 5 سنوات', regNote: 'الدخل (أو إعفاء) + A2 + 5 سنوات', natNote: 'A2 + لا شرط دخل',
      renew: 'جدّد الإقامة في وقتها', change: 'غيّر غرض الإقامة إلى غير مؤقت', closed: 'غير متاح لنوع إقامتك',
      asiel: 'الإقامة الأوروبية أولاً', missing: 'ينقصك: ', inb: 'الاندماج', income: 'الدخل', years: 'المدة', absence: 'الغياب', brp: 'BRP', permit: 'الغرض'
    },
    contract: {
      vast: 'عقد دائم (vast)', t12: 'عقد مؤقت متبقٍّ منه 12 شهراً أو أكثر', t6: 'عقد متبقٍّ منه 6–12 شهراً',
      t0: 'عقد متبقٍّ منه أقل من 6 أشهر', faseA: 'عقد uitzend Fase A', flex: 'عقد مرن (uitzend/oproep/nuluren/min-max)',
      tip5: 'عقد قوي، لا يحتاج سجل دخل سابق.', tip4: 'مقبول بشرط سجل الدخل. الأفضل تمديد العقد إلى 12 شهراً قبل التقديم.',
      tip3: 'مقبول فقط بسجل 3 سنوات كامل؛ أي انقطاع أو bijstand يُسقطه.', tip1: 'ضعيف: بهذا العقد سيُرفض الطلب على الأرجح. اطلب تمديداً إلى 12 شهراً أو عقداً دائماً.',
      low: 'الراتب أقل من المطلوب، فخُصم من التقييم.'
    },
    form: {
      f6011: '<b>للإقامة الدائمة: الاستمارة 6011</b> (' + nl('Aanvraag EU verblijfsvergunning langdurig ingezetene, asiel') + '). بالبريد إلى ' + nl('IND, Postbus 9, 9560 AA Ter Apel') + ' أو <b>ديجيتال</b> عبر <a href="/calculators/aanvraag-versturen.html">البريد الآمن</a>.',
      f6009: '<b>للإقامة الدائمة: الاستمارة 6009</b> (' + nl('EU langdurig ingezetene of regulier onbepaalde tijd') + '). <b>عبر الإنترنت بـ DigiD</b> (iDEAL | Wero)، أو ورقياً إلى ' + nl('IND, Postbus 9, 9560 AA Ter Apel') + '.',
      f6009check: 'استمارة واحدة للمسارين: IND يفحص الأوروبية أولاً، ثم العادية الدائمة، ثم تمديد إقامتك الحالية.',
      f503: 'اختر في القسم 2 المسار 503 («لديّ إقامة دائمة وأريد الأوروبية»). إن لم تستوفِ الشروط يُرفض دون فحص آخر.',
      f6011after: 'إن رُفض الطلب بسبب الدخل أو الاندماج، يفحص IND تلقائياً تجديد إقامة اللجوء.',
      natForm: '<b>للجنسية:</b> لا استمارة تحمّلها؛ تحجز موعداً في <b>البلدية</b>، والموظف يملأ الطلب معك ويرسله إلى IND. تدفع عند التقديم، والقرار خلال 12 شهراً، ثم حفل التجنّس خلال سنة.',
      a7101: '<b>7101 Antecedentenverklaring</b>: إلزامي لكل من عمره 12 فأكثر.',
      a7110: '<b>7110 Werkgeversverklaring</b>: واحدة لكل صاحب عمل، لا يزيد عمرها عن 3 أشهر.',
      a7112: '<b>7112 Verklaring inkomen zelfstandig ondernemer</b>: يوقّعها محاسب برقم BECON.',
      a7116: '<b>7116 Bijlage inburgeringsvereiste</b>: إثبات الاندماج أو الإعفاء (نسخ مصدّقة، إلا نسخة شهادة الاندماج).',
      a7111: '<b>7111 Bewijsmiddelen inkomen</b>: قائمة إرشادية بأوراق الدخل. <b>لا ترسلها</b>.',
      cover: 'ورقة الغلاف (voorblad) بحجم A4، ونسخ واضحة فقط دون دبابيس، ورقم V على كل نسخة.',
      leges: function (x) { return 'رسوم الإقامة الدائمة ' + LY + ': <b>' + x + ' يورو</b>، ولا تُعاد عند الرفض.'; },
      natLeges: function (x, y) { return 'رسوم التجنّس ' + LY + ': <b>' + x + ' يورو</b> وحدك، أو <b>' + y + ' يورو</b> مع الشريك.'; },
      timing: 'قدّم <b>قبل انتهاء إقامتك الحالية</b>، ولا تقدّم قبل اكتمال الخمس سنوات بأكثر من 3 أشهر. القرار عادة خلال 6 أشهر.'
    },
    docs: {
      vast: 'العقد الحالي + Werkgeversverklaring + قسائم آخر 3 أشهر (12 شهراً إن كان لديك ساعات إضافية).',
      t6: 'العقد أو تصريح بأن العمل مستمر 6 أشهر + Werkgeversverklaring + عن آخر 12 شهراً: كل القسائم وjaaropgave وكل العقود.',
      flex: 'العقد الحالي + Werkgeversverklaring + عن آخر 3 سنوات: كل jaaropgaven وكل عقود العمل والـ uitzend وقرارات الإعانات.',
      dga: 'إثبات نسبة الملكية + عقد العمل مع الـ BV + Werkgeversverklaring مختومة + إثبات دفع الراتب لآخر 3 أشهر + إثبات تحويل ضريبة الأجور.',
      zzp: 'الملحق 7112 مع بيانات الربح والوثائق الضريبية.', ben: 'قرار منح الإعانة + أحدث كشف لها.', aow: 'كشف AOW أو التقاعد الأحدث.',
      partner: 'أوراق دخل الشريك بالطريقة نفسها + عقد الزواج أو الشراكة المسجلة.',
      id: 'نسخة جواز السفر أو وثيقة السفر، وبطاقة الإقامة الحالية؛ وإن لم يكن لديك جواز ساري: شرح السبب.',
      inb: 'شهادة الاندماج أو إثبات الإعفاء مع الملحق 7116.',
      nat: 'للتجنّس: جواز سفر ساري أو وثيقة سفر، شهادة الميلاد (مصدّقة ومترجمة إن طُلبت)، شهادة الاندماج، وإثبات التخلي عن الجنسية أو الإعفاء منه.'
    },
    rights: [
      'لك مع الإقامة الدائمة: إقامة بلا تاريخ انتهاء، والعمل بحرية دون TWV.',
      'لك مع الجنسية: جواز سفر هولندي، وحق التصويت، والسفر بحرية، ولا تحتاج إقامة بعد ذلك.',
      'عليك: إبلاغ IND بأي تغيير في وضعك (informatieplicht)، وإلا قد تُفرض غرامة.',
      'عليك: تجديد بطاقة الإقامة الدائمة كل 5 سنوات (85 يورو).',
      'انتبه: الإقامة الأوروبية قد تسقط بعد غياب 12 شهراً متتالية خارج الاتحاد الأوروبي.'
    ],
    todo: {
      permitTemp: 'غيّر غرض إقامتك إلى غرض غير مؤقت؛ السنوات بالغرض المؤقت لا تفتح لك الإقامة الدائمة.',
      years: function (d) { return 'انتظر حتى تكتمل المدة في <b>' + d + '</b>. واصل تجديد إقامتك في وقتها.'; },
      absence: 'لا تسافر أكثر من 6 أشهر متتالية.', gap: 'اجمع كل بطاقاتك وقرارات IND القديمة، واسأل عن تاريخ بدء العدّ بعد الفجوة.',
      brp: 'سجّل عنوانك في BRP لدى بلديتك.', crime: 'استشر محامياً (يمكن بمساعدة قانونية toevoeging) قبل التقديم.',
      inb: 'أكمل الاندماج (شهادة أو certificaat أو Z-route) أو جهّز إثبات الإعفاء.',
      income: 'ارفع دخلك إلى المبلغ المطلوب: ساعات أكثر، أو احسب دخل الشريك المتزوج الساكن معك.',
      dur: 'اطلب تمديد العقد إلى 12 شهراً أو عقداً دائماً قبل التقديم.', bijstand: 'يجب أن يأتي الدخل من عمل أو WW/ZW، لا من bijstand.',
      natAsiel: 'للجنسية: اطلب أولاً الإقامة الأوروبية الدائمة (6011) عندما تستوفي شروطها.',
      asylumKeep: 'جدّد إقامة اللجوء في وقتها (مجاناً) لتبقى إقامتك قانونية.', regKeep: 'جدّد إقامتك الحالية قبل انتهائها.',
      ready: 'جهّز الأوراق وقدّم بالاستمارة الصحيحة أدناه.', natReady: 'احجز موعداً في البلدية لطلب التجنّس.'
    }
  } : lang === 'en' ? {
    next: 'Next', back: 'Previous', again: 'Start over', print: 'Print or save as pdf', req: 'Answer the required questions in this step.',
    step: 'Step', of: 'of',
    fileH: 'Your file as a case officer reads it', fileSub: 'Independent indicative assessment by Gids Nederland, not by the IND',
    checkH: 'Remarks on your answers', routeH: 'Permanent residence: the two routes', mapH: 'Your roadmap to Dutch nationality',
    adviceH: 'Our advice', natH: 'Naturalisation: the conditions', contractH: 'Assessment of employment contract', formH: 'The right form and appendices',
    docsH: 'Documents to have ready', todoH: 'What to do now, in order', rightsH: 'Rights and duties',
    disclaimer: 'This is an overview of which published IND conditions are met, not met or still uncertain according to your answers. It is not a chance of success and not a decision, and this aid is not from the IND. Only the IND decides after assessing your documents.',
    ok: 'Met', warn: 'Still uncertain', fail: 'Not met', na: 'N/A', done: 'You already have',
    ready: 'Almost ready to apply', close: 'Close: fix the yellow points', notyet: 'Not yet: fix the red points first',
    eu: 'EU long-term resident', euSub: 'type V', reg: 'Regular indefinite residence', regSub: 'type II', nat: 'Dutch nationality', natSub: 'naturalisation',
    stars: 'out of 5', today: 'Today', now: 'Possible now', from: 'From', closed: 'Not yet', unavail: 'Not possible', have: 'You already have',
    upgrade: 'You meet the EU long-term conditions: you can convert your permanent permit to it (€263) for extra EU rights. That is optional.',
    years: 'years count', ref: 'Reference', date: 'Date',
    permit: {
      asiel_bt: { t: 'Asylum, fixed term', code: 'type III', d: 'Residence on the ground of protection. Since 12 June 2026 granted and extended for 3 years, free of charge. Applying for indefinite asylum is no longer possible; your route to permanent residence is EU long-term (6011), and you cannot apply for Dutch nationality on this temporary permit, apart from a few exceptions.', work: 'Work freely allowed, no TWV needed.' },
      asiel_ot: { t: 'Asylum, indefinite', code: 'type IV', d: 'Your residence is permanent; you only renew the document every 5 years. The next big step is naturalisation, or EU long-term for extra EU rights.', work: 'Work free, no TWV.' },
      reg_bt: { t: 'Regular, fixed term', code: 'type I', d: 'Residence linked to a purpose (partner, work, study…). Everything depends on that purpose: non-temporary opens the road to permanent residence and naturalisation, temporary closes it until you change the purpose.', work: 'Your right to work is on the back of your card and depends on the purpose.' },
      reg_ot: { t: 'Regular, indefinite', code: 'type II', d: 'Your residence is permanent. You can apply for EU long-term if you meet the income requirement; the next big step is naturalisation.', work: 'Work free, no TWV.' },
      eu_lt: { t: 'EU long-term resident', code: 'type V', d: 'The strongest permit for non-Dutch people: permanent and with EU benefits. Only naturalisation is a step further.', work: 'Work free, no TWV.' },
      bluecard: { t: 'European Blue Card', code: 'blue card', d: 'Non-temporary purpose, with more generous periods for EU long-term if you lived in another EU country with a Blue Card.', work: 'Work according to the conditions of your permit.' },
      chavez: { t: 'Residence with a minor Dutch child', code: 'Chavez', d: 'Non-temporary purpose: the road to permanent residence and naturalisation is open.', work: 'Work free.' },
      eu_citizen: { t: 'EU/EEA citizen or Swiss', code: 'EU law', d: 'You do not need this permanent residence: after 5 years you apply for permanent residence status (€85). You can naturalise after 5 years, renouncing your nationality except in exceptions.', work: 'Work free.' },
      none: { t: 'No valid permit', code: '—', d: 'Permanent residence and naturalisation require years of uninterrupted lawful residence. Sort out your residence first; ask VluchtelingenWerk or a lawyer.', work: '' }
    },
    purposeTemp: 'Your residence purpose is <b>temporary</b>: with it you cannot apply for permanent residence or naturalise.',
    purposeNonTemp: 'Your residence purpose is <b>non-temporary</b>: the road is open.',
    groundRef: 'You are a <b>refugee</b> according to your decision: for naturalisation you usually do not have to renounce your nationality.',
    groundSub: 'You have <b>subsidiary protection</b>: for naturalisation renouncing may be needed, unless that is impossible or unreasonably expensive.',
    groundUnk: 'Check in your IND decision whether you are a "refugee" or "subsidiary protection"; that decides whether you must renounce on naturalisation.',
    inc: {
      future: 'The start date is in the future. Adjust the date.', beforeBirth: 'The start date is before your birth according to your age. Adjust age or date.',
      study: 'More study years than residence years; we take the whole period as study.', abs: 'Longest absence is greater than the total; we take the total as at least equal.',
      otShort: 'You have indefinite residence but less than 5 years of stay. That permit usually comes after 5 years; check the start date.',
      asielOt: 'Indefinite asylum comes after at least 5 years; check the start date.',
      total: 'Total number of years is lower than your uninterrupted stay; we ignore the total.',
      dp: 'More years living together than residence years; we calculate with your length of stay.',
      minor: 'You are under 18: permanent residence and naturalisation are usually applied for together with your parents. The result is indicative.',
      crimeNote: 'Criminal offences affect all applications; waiting periods afterwards can last years.'
    },
    c: { permit: 'Permit and residence purpose', years: 'Uninterrupted length of stay', absence: 'Absence from the Netherlands', gap: 'No residence gap', brp: 'Registration in the BRP', order: 'Public order', inb: 'Civic integration requirement', zelf: 'Independent income', duur: 'Lasting income', vold: 'Sufficient income', age: '18 years or older', renounce: 'Renouncing old nationality', income: 'Income requirement' },
    n: {
      permitAsielReg: 'Not possible with an asylum permit: form 6011 only tests EU long-term and, if rejected, extension of your asylum permit.',
      permitHasReg: 'You already have this permit.', permitHasEU: 'You already have EU long-term; it is stronger.',
      permitTemp: 'A temporary purpose gives no right. Change your residence purpose (e.g. employment or highly skilled migrant).',
      yearsEU: function (e, d) { return 'Counts for EU long-term: <b>' + yr(e) + '</b> of 5 years (study half)' + (d ? '. Full on <b>' + d + '</b>.' : '.'); },
      yearsREG: function (e, d) { return 'Counts for regular: <b>' + yr(e) + '</b> of 5 years (study fully, not before you turned 8)' + (d ? '. Full on <b>' + d + '</b>.' : '.'); },
      yearsSoon: 'You are missing less than 3 months: you may apply up to 3 months before the deadline.',
      yearsBeLu: 'With Belgian or Luxembourgish nationality the 5-year requirement does not apply to regular indefinite residence.',
      child: 'Children apply for regular indefinite residence only from age 13.',
      absLong: 'One absence of more than 6 months interrupts the stay; the period then often starts again.',
      absTotalEU: 'More than 10 months away in total in 5 years: not met for EU long-term.',
      absTotalREG: 'Repeated long absences can mean your main residence is not in the Netherlands.', absOk: 'Your absence is within the limits.',
      gap: 'A residence gap (renewed too late) can make the period start again.', brpNo: 'Register with the municipality (BRP) before your application.',
      crime: 'Criminal offences can lead to rejection. Ask a lawyer.',
      inbOk: 'Your diploma or certificate is sufficient.', inbExempt: 'An exemption is possible, but prove it with appendix 7116 and certified copies; the IND decides.',
      inbAge: 'Exempt because of your age (under 18 or state pension age).', inbBeLu: 'Exempt because of Belgian or Luxembourgish nationality.',
      inbBusy: 'Finish your civic integration first; otherwise your application is rejected.',
      inbRegOt: 'With regular indefinite residence the integration requirement does not apply to EU long-term (unless you received it before 2007).',
      bijstand: 'Social assistance, the Participation Act and Wajong are not independent income.', noIncome: 'There is no income that counts.',
      exemptREG: 'Exempt from the income requirement here (10 years of residence, born in NL, came before you turned 3, or as a minor with your parents).',
      durOk: 'Your contract or income is lasting according to the IND.', durT6: 'Contract of 6–12 months: lasting because your income in the last 12 months or 3 years was sufficient.',
      durFlex: 'Flexible or short contract: lasting with sufficient income in the last 3 years without social assistance.',
      durFail: 'Not lasting: you need a contract with 12 months left, or sufficient income in the last 12 months (contract of 6–12 months) or 3 years.',
      faseA: 'Phase A only counts as a temporary contract if it still runs 12 months, the temp clause is excluded and there is an obligation to continue paying wages.',
      zzpShort: 'Self-employment income only counts after 18 months.', benShort: 'A benefit only counts if you will receive it for another 12 months.', dga: 'A director-major shareholder needs an employment contract with the bv.',
      sufOwn: function (a, n) { return 'Your income ' + a + ', needed ' + n + '.'; }, sufCouple: function (a, n) { return 'Together ' + a + ', needed for a couple ' + n + '.'; },
      sufLow: 'The income is below the standard amount.', partnerNot: 'Your partner\'s income only counts if it is lasting.',
      natNoIncome: 'Naturalisation has no income requirement.',
      natYears: function (rule, d) { return 'The rule that applies to you: <b>' + rule + '</b>' + (d ? '. You reach it on <b>' + d + '</b>.' : '.'); },
      rule5: '5 years of uninterrupted residence', rule3p: '3 years living together with a Dutch partner + 3 years of residence', rule2: '2 years uninterrupted + 10 years in total', rule3s: '3 years (stateless)',
      natAsiel: 'A temporary asylum permit counts as <b>temporary</b> residence, so you cannot apply for Dutch nationality with it now (IND page of 17 September 2026). The usual route: first get EU long-term residence (form 6011), then naturalise.',
      natPermitTemp: 'For naturalisation you need a permanent or non-temporary permit on the application date. Change your purpose first.',
      natAge: 'Naturalisation is for adults; a child naturalises together with a parent (€168 per child).',
      renRef: 'Exempt: with an asylum residence permit the IND does not ask you to renounce.', renMarried: 'Exempt if on the date of the Royal Decree you are married to, or a registered partner of, a Dutch person.', renBorn: 'Exempt: born in the Kingdom and you live there now.',
      renSub: 'Exempt: you have an asylum residence permit (also subsidiary protection), so the IND does not ask you to renounce.',
      renUnk: 'Exempt: with an asylum residence permit the IND does not ask you to renounce.',
      renDefault: 'Still uncertain: usually you must renounce after naturalisation. Not if your country does not allow it, if your nationality is of a state not recognised by the Netherlands (such as the Palestinian Territories), or if you get an exemption because of serious consequences that you prove with documents.',
      renStateless: 'You have no nationality to renounce.', renEU: 'Still uncertain: usually you must renounce your EU nationality, except for IND exceptions (such as marriage to a Dutch person on the date of the Royal Decree).'
    },
    adv: {
      asielNat: 'Your road to Dutch nationality goes through <b>EU long-term residence</b>: you cannot naturalise on a temporary asylum permit. Focus on civic integration and income. (The government says it will work in 2027 on a law allowing naturalisation on a temporary permit, in principle after 6 years and at level B1; it is not law yet.)',
      natBetter: function (d) { return '<b>Your smartest route may be naturalisation directly:</b> your income is too low for permanent residence, but naturalisation has no income requirement. Focus on civic integration (A2) and apply through the municipality' + (d ? ' from <b>' + d + '</b>' : '') + '.'; },
      both: 'You meet permanent residence: apply for it now. It is cheaper and faster, and protects you if naturalisation takes long or the rules change.',
      asielRenew: function (d) { return 'Always renew your asylum permit before the expiry date' + (d ? '; most important date: <b>' + d + '</b>' : '') + '. One gap can make the period start again.'; },
      partner: function (d) { return '<b>Your partner is Dutch:</b> you can naturalise after 3 years of living together' + (d ? ', so from <b>' + d + '</b>' : '') + ', without waiting 5 years.'; },
      contract: 'Your contract is the weak point: ask for an extension to 12 months or a permanent contract before your application.',
      inb: 'Civic integration is the key: without it no permanent residence and no naturalisation. Make it your first priority.',
      temp: 'Your temporary purpose closes all doors. First step: change the purpose (e.g. orientation year → highly skilled migrant, study → employment).',
      absence: 'Your long absence has probably interrupted the period. Count from your return and never stay away longer than 6 months.',
      haveOT: 'Your residence is already permanent; do not pay for another permanent permit unless you want the EU rights. The logical next step is naturalisation.',
      wait: function (d) { return 'The period is not yet complete. Keep renewing on time and sort out civic integration and contract now, so you can apply straight away on <b>' + d + '</b>.'; },
      tenYears: 'You have lived here 10 years or longer: exempt from the income requirement for regular indefinite residence, even if your income is too low for EU long-term.'
    },
    map: {
      now: function (t) { return 'Today: ' + t; }, eu: 'EU long-term resident', reg: 'Regular indefinite residence', nat: 'Dutch nationality',
      euNote: 'income + integration + 5 years', regNote: 'income (or exemption) + A2 + 5 years', natNote: 'A2 + no income requirement',
      renew: 'Renew on time', change: 'Change to a non-temporary purpose', closed: 'Not possible with your permit',
      asiel: 'EU long-term residence first', missing: 'You are missing: ', inb: 'integration', income: 'income', years: 'duration', absence: 'absence', brp: 'BRP', permit: 'purpose'
    },
    contract: {
      vast: 'Permanent contract', t12: 'Temporary, 12 months or more left', t6: 'Contract with 6–12 months left', t0: 'Contract shorter than 6 months', faseA: 'Phase A temp contract', flex: 'Flexible contract',
      tip5: 'Strong contract; no income history needed.', tip4: 'Lasting with sufficient income history. Better: first extend to 12 months.',
      tip3: 'Only lasting with 3 full years of income; any interruption or social assistance breaks it.', tip1: 'Weak: with this contract rejection is likely. Ask for an extension to 12 months or a permanent contract.',
      low: 'The salary is below the standard amount; so it is rated lower.'
    },
    form: {
      f6011: '<b>Permanent residence: form 6011</b> (EU long-term resident, asylum). By post to IND, Postbus 9, 9560 AA Ter Apel, or <b>digitally</b> by <a href="/en/calculators/aanvraag-versturen.html">secure email</a>.',
      f6009: '<b>Permanent residence: form 6009</b> (EU long-term resident or regular indefinite residence). <b>Online with DigiD</b> (iDEAL | Wero) or on paper to IND, Postbus 9, 9560 AA Ter Apel.',
      f6009check: 'One form for both routes: first EU long-term, then regular indefinite residence, otherwise extension.',
      f503: 'In part 2 choose route 503 ("I have indefinite residence and want EU long-term"). If you do not qualify, you are rejected without further assessment.',
      f6011after: 'If rejected on income or integration, the IND assesses an extension of your asylum permit.',
      natForm: '<b>Dutch nationality:</b> no form to download; you make an appointment at the <b>municipality</b>, which fills in the request with you and sends it to the IND. You pay at the application; decision within 12 months, then the ceremony within a year.',
      a7101: '<b>7101 Statement on criminal record</b>: mandatory from age 12.', a7110: '<b>7110 Employer\'s statement</b>: one per employer, not older than 3 months.',
      a7112: '<b>7112 Statement of income of self-employed entrepreneur</b>: signed by an accountant with a BECON number.',
      a7116: '<b>7116 Appendix integration requirement</b>: proof of integration or exemption (certified copies, except the diploma).',
      a7111: '<b>7111 Evidence of income</b>: list of income evidence. <b>Do not send it in</b>.', cover: 'Cover sheet on A4, clear copies without staples, V-number on every copy.',
      leges: function (x) { return 'Fee for permanent residence ' + LY + ': <b>€' + x + '</b>; no refund if rejected.'; },
      natLeges: function (x, y) { return 'Fee for naturalisation ' + LY + ': <b>€' + x + '</b> alone or <b>€' + y + '</b> with partner.'; },
      timing: 'Make sure the IND has your application <b>before your permit expires</b>, and not earlier than 3 months before you reach 5 years. Decision usually within 6 months.'
    },
    docs: {
      vast: 'Current contract + Employer\'s statement + 3 months of payslips (12 with overtime).', t6: 'Contract or statement that the work continues for 6 more months + Employer\'s statement + over 12 months: payslips, annual statement and contracts.',
      flex: 'Current contract + Employer\'s statement + over 3 years: all annual statements, contracts and benefit decisions.',
      dga: 'Proof of shareholding + employment contract with the bv + Employer\'s statement with company stamp + proof of salary payment for 3 months + payment of payroll tax.',
      zzp: 'Appendix 7112 with profit figures and tax documents.', ben: 'Award decision + recent benefit statement.', aow: 'Recent state pension or pension statement.',
      partner: 'Your partner\'s income evidence + marriage certificate or proof of registered partnership.', id: 'Copy of passport or travel document and residence card; no valid passport? Explain why.',
      inb: 'Integration diploma or proof of exemption with appendix 7116.',
      nat: 'Naturalisation: valid passport or travel document, birth certificate (legalised and translated if needed), integration diploma, and proof of renunciation or exemption.'
    },
    rights: [
      'With permanent residence: no end date and free to work without TWV.', 'With Dutch nationality: Dutch passport, right to vote, free travel and no residence permit needed any more.',
      'Duty: report changes to the IND (duty to inform), otherwise you risk a fine.', 'Duty: renew your permanent residence document every 5 years (€85).',
      'Note: EU long-term can lapse after 12 months in a row outside the EU.'
    ],
    todo: {
      permitTemp: 'Change your residence purpose to a non-temporary purpose.', years: function (d) { return 'Wait until the period is complete on <b>' + d + '</b>. Keep renewing on time.'; },
      absence: 'Do not stay away for more than 6 months in a row.', gap: 'Collect old cards and IND decisions and ask from when the period counts after the gap.',
      brp: 'Register with your municipality (BRP).', crime: 'Ask a lawyer (possibly with legal aid) before your application.',
      inb: 'Finish your civic integration or collect proof for an exemption.', income: 'Raise your income to the standard amount or count your partner\'s income.',
      dur: 'Ask for an extension to at least 12 months or a permanent contract.', bijstand: 'Your income must come from work or WW/ZW, not from social assistance.',
      natAsiel: 'For Dutch nationality: first apply for EU long-term residence (6011) once you meet its conditions.',
      asylumKeep: 'Renew your asylum permit on time (free).', regKeep: 'Renew your current permit before it expires.',
      ready: 'Collect the documents and submit with the right form below.', natReady: 'Make an appointment at the municipality for naturalisation.'
    }
  } : {
    next: 'Volgende', back: 'Vorige', again: 'Opnieuw beginnen', print: 'Afdrukken of opslaan als pdf', req: 'Beantwoord de verplichte vragen in deze stap.',
    step: 'Stap', of: 'van',
    fileH: 'Je dossier zoals een behandelaar het leest', fileSub: 'Onafhankelijke indicatieve beoordeling door Gids Nederland, niet door de IND',
    checkH: 'Opmerkingen bij je antwoorden', routeH: 'Permanent verblijf: de twee routes', mapH: 'Je routekaart naar het Nederlanderschap',
    adviceH: 'Ons advies', natH: 'Naturalisatie: de voorwaarden', contractH: 'Beoordeling arbeidscontract', formH: 'Het juiste formulier en de bijlagen',
    docsH: 'Documenten die je klaarlegt', todoH: 'Wat je nu moet doen, op volgorde', rightsH: 'Rechten en plichten',
    disclaimer: 'Dit is een overzicht van welke gepubliceerde IND-voorwaarden volgens jouw antwoorden voldaan, niet voldaan of nog onzeker zijn. Het is geen slagingskans en geen besluit, en deze hulp is niet van de IND. Alleen de IND beslist na beoordeling van je documenten.',
    ok: 'Voldaan', warn: 'Nog onzeker', fail: 'Niet voldaan', na: 'N.v.t.', done: 'Heb je al',
    ready: 'Bijna klaar om aan te vragen', close: 'Dichtbij: los de gele punten op', notyet: 'Nog niet: los eerst de rode punten op',
    eu: 'EU-langdurig ingezetene', euSub: 'type V', reg: 'Regulier onbepaalde tijd', regSub: 'type II', nat: 'Nederlanderschap', natSub: 'naturalisatie',
    stars: 'van 5', today: 'Vandaag', now: 'Nu mogelijk', from: 'Vanaf', closed: 'Nog niet', unavail: 'Niet mogelijk', have: 'Heb je al',
    upgrade: 'Je voldoet aan EU-langdurig: je kunt je permanente vergunning daarnaar omzetten (€ 263) voor extra EU-rechten. Dat is optioneel.',
    years: 'jaar telt', ref: 'Kenmerk', date: 'Datum',
    permit: {
      asiel_bt: { t: 'Asiel bepaalde tijd', code: 'type III', d: 'Verblijf op grond van bescherming. Sinds 12 juni 2026 voor 3 jaar verleend en verlengd, gratis. Asiel onbepaalde tijd aanvragen kan niet meer; je route naar permanent verblijf is EU-langdurig (6011), en met deze tijdelijke vergunning kun je niet naturaliseren, op enkele uitzonderingen na.', work: 'Arbeid vrij toegestaan, geen TWV nodig.' },
      asiel_ot: { t: 'Asiel onbepaalde tijd', code: 'type IV', d: 'Je verblijf is permanent; alleen het document vernieuw je elke 5 jaar. De volgende grote stap is naturalisatie, of EU-langdurig voor extra EU-rechten.', work: 'Arbeid vrij, geen TWV.' },
      reg_bt: { t: 'Regulier bepaalde tijd', code: 'type I', d: 'Verblijf gekoppeld aan een doel (partner, werk, studie…). Alles hangt van dat doel af: niet-tijdelijk opent de weg naar permanent verblijf en naturalisatie, tijdelijk sluit hem tot je het doel wijzigt.', work: 'Je arbeidsrecht staat op de achterkant van je pas en hangt van het doel af.' },
      reg_ot: { t: 'Regulier onbepaalde tijd', code: 'type II', d: 'Je verblijf is permanent. Je kunt EU-langdurig aanvragen als je aan de inkomenseis voldoet; de volgende grote stap is naturalisatie.', work: 'Arbeid vrij, geen TWV.' },
      eu_lt: { t: 'EU-langdurig ingezetene', code: 'type V', d: 'De sterkste vergunning voor niet-Nederlanders: permanent en met EU-voordelen. Alleen naturalisatie is nog een stap verder.', work: 'Arbeid vrij, geen TWV.' },
      bluecard: { t: 'Europese blauwe kaart', code: 'blue card', d: 'Niet-tijdelijk doel, met ruimere termijnen voor EU-langdurig als je met een blauwe kaart in een ander EU-land woonde.', work: 'Werk volgens de voorwaarden van je vergunning.' },
      chavez: { t: 'Verblijf bij minderjarig Nederlands kind', code: 'Chavez', d: 'Niet-tijdelijk doel: de weg naar permanent verblijf en naturalisatie ligt open.', work: 'Arbeid vrij.' },
      eu_citizen: { t: 'EU/EER-burger of Zwitser', code: 'EU-recht', d: 'Je hebt dit permanente verblijf niet nodig: na 5 jaar vraag je duurzaam verblijf aan (€ 85). Naturaliseren kan na 5 jaar, met afstand van je nationaliteit behalve bij uitzonderingen.', work: 'Arbeid vrij.' },
      none: { t: 'Geen geldige vergunning', code: '—', d: 'Permanent verblijf en naturalisatie vragen jaren onafgebroken rechtmatig verblijf. Regel eerst je verblijf; vraag VluchtelingenWerk of een advocaat.', work: '' }
    },
    purposeTemp: 'Je verblijfsdoel is <b>tijdelijk</b>: daarmee kun je geen permanent verblijf aanvragen en niet naturaliseren.',
    purposeNonTemp: 'Je verblijfsdoel is <b>niet-tijdelijk</b>: de weg ligt open.',
    groundRef: 'Je bent <b>vluchteling</b> volgens je beschikking: bij naturalisatie hoef je meestal geen afstand te doen van je nationaliteit.',
    groundSub: 'Je hebt <b>subsidiaire bescherming</b>: bij naturalisatie kan afstand doen nodig zijn, tenzij dat onmogelijk of onredelijk duur is.',
    groundUnk: 'Kijk in je IND-beschikking of je «vluchteling» of «subsidiair beschermd» bent; dat bepaalt of je bij naturalisatie afstand moet doen.',
    inc: {
      future: 'De startdatum ligt in de toekomst. Pas de datum aan.', beforeBirth: 'De startdatum ligt vóór je geboorte volgens je leeftijd. Pas leeftijd of datum aan.',
      study: 'Meer studiejaren dan verblijfsjaren; we nemen de hele periode als studie.', abs: 'Langste afwezigheid is groter dan het totaal; we nemen het totaal minimaal gelijk.',
      otShort: 'Je hebt onbepaalde tijd maar minder dan 5 jaar verblijf. Die vergunning komt meestal na 5 jaar; controleer de startdatum.',
      asielOt: 'Asiel onbepaalde tijd komt na minstens 5 jaar; controleer de startdatum.',
      total: 'Totaal aantal jaren is lager dan je onafgebroken verblijf; we negeren het totaal.',
      dp: 'Meer jaren samenwonen dan verblijfsjaren; we rekenen met je verblijfsduur.',
      minor: 'Je bent jonger dan 18: permanent verblijf en naturalisatie vragen je ouders meestal mee aan. De uitkomst is indicatief.',
      crimeNote: 'Strafbare feiten raken alle aanvragen; wachttijden daarna kunnen jaren duren.'
    },
    c: { permit: 'Vergunning en verblijfsdoel', years: 'Onafgebroken verblijfsduur', absence: 'Afwezigheid uit Nederland', gap: 'Geen verblijfsgat', brp: 'Inschrijving in de BRP', order: 'Openbare orde', inb: 'Inburgeringsvereiste', zelf: 'Zelfstandig inkomen', duur: 'Duurzaam inkomen', vold: 'Voldoende inkomen', age: '18 jaar of ouder', renounce: 'Afstand van oude nationaliteit', income: 'Inkomenseis' },
    n: {
      permitAsielReg: 'Niet mogelijk met een asielvergunning: formulier 6011 toetst alleen EU-langdurig en bij afwijzing verlenging van je asielvergunning.',
      permitHasReg: 'Deze vergunning heb je al.', permitHasEU: 'Je hebt EU-langdurig al; die is sterker.',
      permitTemp: 'Een tijdelijk doel geeft geen recht. Wijzig je verblijfsdoel (bijv. arbeid of kennismigrant).',
      yearsEU: function (e, d) { return 'Telt voor EU-langdurig: <b>' + yr(e) + '</b> van 5 jaar (studie half)' + (d ? '. Vol in <b>' + d + '</b>.' : '.'); },
      yearsREG: function (e, d) { return 'Telt voor regulier: <b>' + yr(e) + '</b> van 5 jaar (studie volledig, vóór je 8e niet)' + (d ? '. Vol in <b>' + d + '</b>.' : '.'); },
      yearsSoon: 'Je mist minder dan 3 maanden: je mag tot 3 maanden vóór de termijn aanvragen.',
      yearsBeLu: 'Met de Belgische of Luxemburgse nationaliteit geldt de 5-jaarseis niet voor regulier onbepaalde tijd.',
      child: 'Kinderen vragen regulier onbepaalde tijd pas vanaf 13 jaar aan.',
      absLong: 'Eén afwezigheid van meer dan 6 maanden onderbreekt het verblijf; de termijn begint dan vaak opnieuw.',
      absTotalEU: 'Meer dan 10 maanden weg in totaal in 5 jaar: niet voldaan voor EU-langdurig.',
      absTotalREG: 'Herhaald lang weg kan betekenen dat je hoofdverblijf niet in Nederland ligt.', absOk: 'Je afwezigheid valt binnen de grenzen.',
      gap: 'Een verblijfsgat (te laat verlengd) kan de termijn opnieuw laten beginnen.', brpNo: 'Schrijf je in bij de gemeente (BRP) vóór je aanvraag.',
      crime: 'Strafbare feiten kunnen tot afwijzing leiden. Vraag een advocaat.',
      inbOk: 'Je diploma of certificaat is voldoende.', inbExempt: 'Vrijstelling is mogelijk, maar bewijs het met bijlage 7116 en gewaarmerkte kopieën; de IND beslist.',
      inbAge: 'Vrijgesteld door je leeftijd (onder 18 of AOW-leeftijd).', inbBeLu: 'Vrijgesteld door de Belgische of Luxemburgse nationaliteit.',
      inbBusy: 'Rond eerst je inburgering af; anders wordt je aanvraag afgewezen.',
      inbRegOt: 'Met regulier onbepaalde tijd geldt de inburgeringseis niet voor EU-langdurig (behalve als je die vóór 2007 kreeg).',
      bijstand: 'Bijstand, Participatiewet en Wajong zijn geen zelfstandig inkomen.', noIncome: 'Er is geen inkomen dat meetelt.',
      exemptREG: 'Hier vrijgesteld van de inkomenseis (10 jaar verblijf, geboren in NL, vóór je 3e gekomen, of als minderjarige bij je ouders).',
      durOk: 'Je contract of inkomen is duurzaam volgens de IND.', durT6: 'Contract 6–12 maanden: duurzaam omdat je inkomen de laatste 12 maanden of 3 jaar voldoende was.',
      durFlex: 'Flexibel of kort contract: duurzaam met voldoende inkomen in de laatste 3 jaar zonder bijstand.',
      durFail: 'Niet duurzaam: je hebt een contract met nog 12 maanden nodig, of voldoende inkomen in de laatste 12 maanden (contract 6–12 maanden) of 3 jaar.',
      faseA: 'Fase A telt alleen als tijdelijk contract als het nog 12 maanden loopt, het uitzendbeding is uitgesloten en er een loondoorbetalingsverplichting is.',
      zzpShort: 'Zzp-inkomen telt pas na 18 maanden.', benShort: 'Een uitkering telt alleen als je die nog 12 maanden krijgt.', dga: 'Een DGA heeft een arbeidsovereenkomst met de bv nodig.',
      sufOwn: function (a, n) { return 'Jouw inkomen ' + a + ', nodig ' + n + '.'; }, sufCouple: function (a, n) { return 'Samen ' + a + ', nodig voor een stel ' + n + '.'; },
      sufLow: 'Het inkomen ligt onder het normbedrag.', partnerNot: 'Inkomen van je partner telt alleen als het duurzaam is.',
      natNoIncome: 'Naturalisatie heeft geen inkomenseis.',
      natYears: function (rule, d) { return 'De regel die voor jou geldt: <b>' + rule + '</b>' + (d ? '. Je haalt die in <b>' + d + '</b>.' : '.'); },
      rule5: '5 jaar onafgebroken verblijf', rule3p: '3 jaar samenwonen met een Nederlandse partner + 3 jaar verblijf', rule2: '2 jaar onafgebroken + 10 jaar in totaal', rule3s: '3 jaar (staatloos)',
      natAsiel: 'Een tijdelijke asielvergunning geldt als <b>tijdelijk</b> verblijf: daarmee kun je nu geen Nederlander worden (IND-pagina van 17 september 2026). De gewone route: eerst EU-langdurig ingezetene (formulier 6011), dan naturaliseren.',
      natPermitTemp: 'Bij naturalisatie heb je op de aanvraagdatum een permanente of niet-tijdelijke vergunning nodig. Wijzig eerst je doel.',
      natAge: 'Naturalisatie is voor volwassenen; een kind naturaliseert mee met een ouder (€ 168 per kind).',
      renRef: 'Vrijgesteld: met een verblijfsvergunning asiel vraagt de IND geen afstand.', renMarried: 'Vrijgesteld als je op de datum van het Koninklijk Besluit getrouwd of geregistreerd partner bent van een Nederlander.', renBorn: 'Vrijgesteld: geboren in het Koninkrijk en je woont er nu.',
      renSub: 'Vrijgesteld: je hebt een verblijfsvergunning asiel (ook subsidiaire bescherming), dus de IND vraagt geen afstand.',
      renUnk: 'Vrijgesteld: met een verblijfsvergunning asiel vraagt de IND geen afstand.',
      renDefault: 'Nog onzeker: meestal moet je na naturalisatie afstand doen. Niet als je land dat niet toestaat, als je nationaliteit van een door Nederland niet erkende staat is (zoals de Palestijnse Gebieden), of als je vrijstelling krijgt wegens ernstige gevolgen die je met documenten aantoont.',
      renStateless: 'Je hebt geen nationaliteit om afstand van te doen.', renEU: 'Nog onzeker: meestal afstand van je EU-nationaliteit, behalve bij IND-uitzonderingen (zoals huwelijk met een Nederlander op de datum van het Koninklijk Besluit).'
    },
    adv: {
      asielNat: 'Je weg naar het Nederlanderschap loopt via <b>EU-langdurig ingezetene</b>: met een tijdelijke asielvergunning kun je niet naturaliseren. Richt je op inburgering en inkomen. (Het kabinet zegt in 2027 te werken aan een wet die naturalisatie met een tijdelijke vergunning mogelijk maakt, in beginsel na 6 jaar en op niveau B1; dat is nog geen wet.)',
      natBetter: function (d) { return '<b>Je slimste route is misschien direct naturalisatie:</b> je inkomen is te laag voor permanent verblijf, maar naturalisatie heeft geen inkomenseis. Focus op inburgering (A2) en vraag aan via de gemeente' + (d ? ' vanaf <b>' + d + '</b>' : '') + '.'; },
      both: 'Je voldoet aan permanent verblijf: vraag dat nu aan. Het is goedkoper en sneller, en beschermt je als naturalisatie lang duurt of de regels veranderen.',
      asielRenew: function (d) { return 'Verleng je asielvergunning altijd vóór de vervaldatum' + (d ? '; belangrijkste datum: <b>' + d + '</b>' : '') + '. Eén gat kan de termijn opnieuw laten beginnen.'; },
      partner: function (d) { return '<b>Je partner is Nederlander:</b> je kunt na 3 jaar samenwonen naturaliseren' + (d ? ', dus vanaf <b>' + d + '</b>' : '') + ', zonder 5 jaar te wachten.'; },
      contract: 'Je contract is het zwakke punt: vraag verlenging tot 12 maanden of een vast contract vóór je aanvraag.',
      inb: 'Inburgering is de sleutel: zonder geen permanent verblijf en geen naturalisatie. Maak het je eerste prioriteit.',
      temp: 'Je tijdelijke doel sluit alle deuren. Eerste stap: wijzig het doel (bijv. zoekjaar → kennismigrant, studie → arbeid).',
      absence: 'Je lange afwezigheid heeft de termijn waarschijnlijk onderbroken. Reken vanaf je terugkeer en blijf nooit langer dan 6 maanden weg.',
      haveOT: 'Je verblijf is al permanent; betaal niet voor nog een permanente vergunning tenzij je de EU-rechten wilt. De logische volgende stap is naturalisatie.',
      wait: function (d) { return 'De termijn is nog niet vol. Blijf op tijd verlengen en regel nu inburgering en contract, zodat je direct in <b>' + d + '</b> kunt aanvragen.'; },
      tenYears: 'Je woont hier 10 jaar of langer: vrijgesteld van de inkomenseis voor regulier onbepaalde tijd, ook als je inkomen te laag is voor EU-langdurig.'
    },
    map: {
      now: function (t) { return 'Vandaag: ' + t; }, eu: 'EU-langdurig ingezetene', reg: 'Regulier onbepaalde tijd', nat: 'Nederlanderschap',
      euNote: 'inkomen + inburgering + 5 jaar', regNote: 'inkomen (of vrijstelling) + A2 + 5 jaar', natNote: 'A2 + geen inkomenseis',
      renew: 'Verleng op tijd', change: 'Wijzig naar een niet-tijdelijk doel', closed: 'Niet mogelijk met jouw vergunning',
      asiel: 'eerst EU-langdurig', missing: 'Je mist: ', inb: 'inburgering', income: 'inkomen', years: 'duur', absence: 'afwezigheid', brp: 'BRP', permit: 'doel'
    },
    contract: {
      vast: 'Vast contract', t12: 'Tijdelijk, nog 12 maanden of langer', t6: 'Contract nog 6–12 maanden', t0: 'Contract korter dan 6 maanden', faseA: 'Fase A-uitzendcontract', flex: 'Flexibel contract',
      tip5: 'Sterk contract; geen inkomensverleden nodig.', tip4: 'Duurzaam met voldoende inkomensverleden. Beter: eerst verlengen tot 12 maanden.',
      tip3: 'Alleen duurzaam met 3 volledige jaren inkomen; elke onderbreking of bijstand breekt het.', tip1: 'Zwak: met dit contract volgt waarschijnlijk afwijzing. Vraag verlenging tot 12 maanden of een vast contract.',
      low: 'Het salaris ligt onder het normbedrag; daarom lager beoordeeld.'
    },
    form: {
      f6011: '<b>Permanent verblijf: formulier 6011</b> (EU langdurig ingezetene, asiel). Per post naar IND, Postbus 9, 9560 AA Ter Apel, of <b>digitaal</b> via <a href="/nl/calculators/aanvraag-versturen.html">veilig mailen</a>.',
      f6009: '<b>Permanent verblijf: formulier 6009</b> (EU langdurig ingezetene of regulier onbepaalde tijd). <b>Online met DigiD</b> (iDEAL | Wero) of schriftelijk naar IND, Postbus 9, 9560 AA Ter Apel.',
      f6009check: 'Eén formulier voor beide routes: eerst EU-langdurig, dan regulier onbepaalde tijd, anders verlenging.',
      f503: 'Kies in deel 2 route 503 («ik heb onbepaalde tijd en wil EU-langdurig»). Voldoe je niet, dan volgt afwijzing zonder verdere toets.',
      f6011after: 'Bij afwijzing op inkomen of inburgering beoordeelt de IND verlenging van je asielvergunning.',
      natForm: '<b>Nederlanderschap:</b> geen formulier om te downloaden; je maakt een afspraak bij de <b>gemeente</b>, die het verzoek met je invult en naar de IND stuurt. Je betaalt bij de aanvraag; besluit binnen 12 maanden, daarna de ceremonie binnen een jaar.',
      a7101: '<b>7101 Antecedentenverklaring</b>: verplicht vanaf 12 jaar.', a7110: '<b>7110 Werkgeversverklaring</b>: één per werkgever, niet ouder dan 3 maanden.',
      a7112: '<b>7112 Verklaring inkomen zelfstandig ondernemer</b>: ondertekend door een accountant met BECON-nummer.',
      a7116: '<b>7116 Bijlage inburgeringsvereiste</b>: bewijs van inburgering of vrijstelling (gewaarmerkte kopieën, behalve het diploma).',
      a7111: '<b>7111 Bewijsmiddelen inkomen</b>: lijst met inkomensbewijzen. <b>Niet meesturen</b>.', cover: 'Voorblad op A4, duidelijke kopieën zonder nietjes, V-nummer op elke kopie.',
      leges: function (x) { return 'Leges permanent verblijf ' + LY + ': <b>€ ' + x + '</b>; geen terugbetaling bij afwijzing.'; },
      natLeges: function (x, y) { return 'Leges naturalisatie ' + LY + ': <b>€ ' + x + '</b> alleen of <b>€ ' + y + '</b> met partner.'; },
      timing: 'Zorg dat de IND je aanvraag heeft <b>vóór je vergunning verloopt</b>, en niet eerder dan 3 maanden vóór je 5 jaar haalt. Beslissing meestal binnen 6 maanden.'
    },
    docs: {
      vast: 'Huidig contract + Werkgeversverklaring + loonstroken van 3 maanden (12 bij overwerk).', t6: 'Contract of verklaring dat het werk nog 6 maanden doorloopt + Werkgeversverklaring + over 12 maanden: loonstroken, jaaropgave en contracten.',
      flex: 'Huidig contract + Werkgeversverklaring + over 3 jaar: alle jaaropgaven, contracten en uitkeringsbesluiten.',
      dga: 'Bewijs aandelenbelang + arbeidsovereenkomst met de bv + Werkgeversverklaring met firmastempel + bewijs salarisbetaling 3 maanden + afdracht loonbelasting.',
      zzp: 'Bijlage 7112 met winstcijfers en belastingstukken.', ben: 'Toekenningsbesluit + recente uitkeringsspecificatie.', aow: 'Recente AOW- of pensioenspecificatie.',
      partner: 'Inkomensbewijzen van je partner + huwelijksakte of bewijs geregistreerd partnerschap.', id: 'Kopie paspoort of reisdocument en verblijfspas; geen geldig paspoort? Leg uit waarom.',
      inb: 'Inburgeringsdiploma of bewijs van vrijstelling met bijlage 7116.',
      nat: 'Naturalisatie: geldig paspoort of reisdocument, geboorteakte (gelegaliseerd en vertaald als dat nodig is), inburgeringsdiploma, en bewijs van afstand of vrijstelling.'
    },
    rights: [
      'Met permanent verblijf: geen einddatum en vrij werken zonder TWV.', 'Met het Nederlanderschap: Nederlands paspoort, stemrecht, vrij reizen en geen verblijfsvergunning meer nodig.',
      'Plicht: wijzigingen doorgeven aan de IND (informatieplicht), anders riskeer je een boete.', 'Plicht: je permanente verblijfsdocument elke 5 jaar vernieuwen (€ 85).',
      'Let op: EU-langdurig kan vervallen na 12 maanden achter elkaar buiten de EU.'
    ],
    todo: {
      permitTemp: 'Wijzig je verblijfsdoel naar een niet-tijdelijk doel.', years: function (d) { return 'Wacht tot de termijn vol is in <b>' + d + '</b>. Blijf op tijd verlengen.'; },
      absence: 'Ga niet langer dan 6 maanden achter elkaar weg.', gap: 'Verzamel oude pasjes en IND-besluiten en vraag vanaf wanneer de termijn na het gat telt.',
      brp: 'Schrijf je in bij je gemeente (BRP).', crime: 'Vraag een advocaat (eventueel met toevoeging) vóór je aanvraag.',
      inb: 'Rond je inburgering af of verzamel bewijs voor vrijstelling.', income: 'Verhoog je inkomen tot het normbedrag of tel het inkomen van je partner mee.',
      dur: 'Vraag verlenging tot minimaal 12 maanden of een vast contract.', bijstand: 'Je inkomen moet uit werk of WW/ZW komen, niet uit bijstand.',
      natAsiel: 'Voor het Nederlanderschap: vraag eerst EU-langdurig (6011) aan zodra je aan de voorwaarden voldoet.',
      asylumKeep: 'Verleng je asielvergunning op tijd (gratis).', regKeep: 'Verleng je huidige vergunning vóór die verloopt.',
      ready: 'Verzamel de documenten en dien in met het juiste formulier hieronder.', natReady: 'Maak een afspraak bij de gemeente voor naturalisatie.'
    }
  };

  // ---------- wizard
  var form = root.querySelector('form');
  var steps = [].slice.call(form.querySelectorAll('fieldset[data-step]'));
  var out = root.querySelector('.prc-result');
  var bar = root.querySelector('.prc-progress span');
  var lbl = root.querySelector('.prc-steplabel');
  var cur = 0;

  function val(n) {
    var el = form.elements[n];
    if (!el) return '';
    if (el.type === 'checkbox') return el.checked;
    if (el.length && !el.tagName) { for (var i = 0; i < el.length; i++) if (el[i].checked) return el[i].value; return ''; }
    return el.value;
  }
  function num(n) { var v = parseFloat(String(val(n)).replace(',', '.')); return isNaN(v) ? null : v; }

  function refresh() {
    var p = val('permit'), src = val('src'), ct = val('contract');
    var reg = p === 'reg_bt' || p === 'reg_ot' || p === 'bluecard' || p === 'chavez' || p === 'eu_lt';
    var show = {
      ground: p === 'asiel_bt' || p === 'asiel_ot', how: p === 'asiel_bt', purpose: p === 'reg_bt', studyYears: reg,
      origin: p !== 'none' && p !== '', dpartner: p !== 'none' && p !== '', dpyears: val('dpartner') === 'married' || val('dpartner') === 'cohab',
      contract: src === 'loon' || src === 'uitzend' || src === 'dga',
      fasea: (src === 'loon' || src === 'uitzend') && ct === 'faseA',
      hist: (src === 'loon' || src === 'uitzend' || src === 'dga') && (ct === 't6' || ct === 't0' || ct === 'flex' || ct === 'faseA'),
      salary: ['loon', 'uitzend', 'dga', 'ww_zw', 'wia', 'aow'].indexOf(src) >= 0, zzp: src === 'zzp', ben: src === 'ww_zw' || src === 'wia',
      partnerinc: val('partner') === 'yes'
    };
    [].forEach.call(form.querySelectorAll('[data-show]'), function (el) {
      var on = !!show[el.getAttribute('data-show')];
      el.hidden = !on;
      [].forEach.call(el.querySelectorAll('input,select'), function (i) { i.disabled = !on; });
    });
  }

  function go(i) {
    cur = Math.max(0, Math.min(steps.length - 1, i));
    steps.forEach(function (s, k) { s.hidden = k !== cur; });
    bar.style.width = ((cur + 1) / steps.length * 100) + '%';
    lbl.textContent = T.step + ' ' + (cur + 1) + ' ' + T.of + ' ' + steps.length;
    root.querySelector('.prc-back').hidden = cur === 0;
    root.querySelector('.prc-next').hidden = cur === steps.length - 1;
    root.querySelector('.prc-go').hidden = cur !== steps.length - 1;
  }
  function stepValid() {
    var bad = null;
    [].forEach.call(steps[cur].querySelectorAll('[required]'), function (el) {
      if (el.disabled || bad) return;
      if (el.type === 'radio') { if (!val(el.name)) bad = el; } else if (!String(el.value).trim()) bad = el;
    });
    root.querySelector('.prc-msg').textContent = bad ? T.req : '';
    if (bad) bad.focus();
    return !bad;
  }
  function top() { root.scrollIntoView({ block: 'start', behavior: 'smooth' }); }
  form.addEventListener('change', refresh);
  form.addEventListener('input', refresh);
  root.querySelector('.prc-next').addEventListener('click', function () { if (stepValid()) { go(cur + 1); top(); } });
  root.querySelector('.prc-back').addEventListener('click', function () { go(cur - 1); top(); });
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (!stepValid()) return;
    out.innerHTML = render(evaluate());
    out.hidden = false; form.hidden = true; root.querySelector('.prc-nav').hidden = true;
    root.querySelector('.prc-head').hidden = true; root.querySelector('.prc-progress').hidden = true;
    out.querySelector('.prc-again').addEventListener('click', function () {
      out.hidden = true; out.innerHTML = ''; form.hidden = false; root.querySelector('.prc-nav').hidden = false;
      root.querySelector('.prc-head').hidden = false; root.querySelector('.prc-progress').hidden = false; go(0); top();
    });
    out.querySelector('.prc-print').addEventListener('click', function () { window.print(); });
    top();
  });

  // ---------- engine
  function crit(id, st, note) { return { id: id, st: st, note: note || '' }; }

  function evaluate() {
    var R = { alerts: [], advice: [] };
    var p = val('permit'), purpose = val('purpose'), nat = val('nat') || 'other', ground = val('ground');
    var age = num('age'); if (age === null) age = 30;
    var origin = val('origin') || 'adult', dpart = val('dpartner') || 'no';
    var sm = parseInt(val('startMonth'), 10) - 1, sy = parseInt(val('startYear'), 10);
    var startAbs = sy * 12 + sm;
    var lived = NOWM - startAbs;
    if (lived < 0) { R.alerts.push(T.inc.future); lived = 0; startAbs = NOWM; }
    var years = lived / 12;
    if (age - years < -0.1) R.alerts.push(T.inc.beforeBirth);
    var study = Math.max(0, num('studyYears') || 0);
    if (study > years) { R.alerts.push(T.inc.study); study = years; }
    var total = num('totalYears');
    if (total !== null && total < years - 0.1) { R.alerts.push(T.inc.total); total = null; }
    var absLong = num('absLong') || 0, absTotal = num('absTotal') || 0;
    if (absLong > absTotal) { R.alerts.push(T.inc.abs); absTotal = absLong; }
    var dpYears = (dpart !== 'no') ? (num('dpYears') || 0) : 0;
    if (dpYears > years + 0.01 && p !== 'eu_citizen') { R.alerts.push(T.inc.dp); dpYears = years; }
    if ((p === 'reg_ot') && years < 4.75) R.alerts.push(T.inc.otShort);
    if (p === 'asiel_ot' && years < 4.75) R.alerts.push(T.inc.asielOt);
    if (age < 18) R.alerts.push(T.inc.minor);
    var gap = val('gap') === 'yes', brp = val('brp') !== 'no', crime = val('crime') === 'yes', inb = val('inb');
    if (crime) R.alerts.push(T.inc.crimeNote);
    var src = val('src'), ct = val('contract'), sal = num('salary') || 0, vgm = val('vg') === 'monthly';
    var h12 = val('hist12') === 'yes', h36 = val('hist36') === 'yes', bij3 = val('bij3') === 'yes';
    var fa = val('fa1') && val('fa2') && val('fa3');
    var zzpM = num('zzpMonths') || 0, zzpP = num('zzpProfit') || 0, benM = num('benMonths') || 0;
    var partner = val('partner') === 'yes', pDur = val('pDur') !== 'no', pInc = partner && pDur ? (num('pIncome') || 0) : 0;
    var asylum = p === 'asiel_bt' || p === 'asiel_ot';
    var tempPurpose = p === 'reg_bt' && TEMP.indexOf(purpose) >= 0;
    // IND: a temporary asylum permit is temporary residence; no naturalisation except stateless adults and some family members of refugees
    var natAsiel = p === 'asiel_bt' && !(nat === 'stateless' && age >= 18) && val('how') !== 'nareis_ok';
    var permanent = p === 'reg_ot' || p === 'asiel_ot' || p === 'eu_lt';
    R.p = p; R.asylum = asylum; R.age = age; R.nat = nat; R.src = src; R.partner = partner; R.tempPurpose = tempPurpose; R.ground = ground;
    R.permanent = permanent; R.startAbs = startAbs; R.years = years;
    if (absLong > 6) R.restart = true;
    if (p === 'eu_citizen' || p === 'none') { R.stop = p === 'none'; }

    // --- years & dates
    var ageAtStart = age - years;
    var regM = lived - Math.max(0, (8 - ageAtStart) * 12);
    var euM = lived - study * 6;
    var euDue = NOWM + Math.max(0, Math.ceil(60 - euM));
    var regDue = NOWM + Math.max(0, Math.ceil(60 - regM));
    R.euDue = euDue; R.regDue = regDue;
    function yearsCrit(m, route, due) {
      if (route === 'reg' && nat === 'be_lu') return crit('years', 'ok', T.n.yearsBeLu);
      var e = m / 12, note = route === 'eu' ? T.n.yearsEU(e, e < 5 ? mdate(due) : '') : T.n.yearsREG(e, e < 5 ? mdate(due) : '');
      if (route === 'reg' && age < 13) return crit('years', 'fail', note + ' ' + T.n.child);
      if (e >= 5) return crit('years', 'ok', note);
      if (e >= 4.75) return crit('years', 'warn', note + ' ' + T.n.yearsSoon);
      return crit('years', 'fail', note);
    }
    function absCrit(route) {
      if (absLong > 6) return crit('absence', 'fail', T.n.absLong);
      if (absTotal > 10) return crit('absence', route === 'eu' ? 'fail' : 'warn', route === 'eu' ? T.n.absTotalEU : T.n.absTotalREG);
      return crit('absence', 'ok', T.n.absOk);
    }
    function inbCrit(route) {
      if (route === 'eu' && p === 'reg_ot') return crit('inb', 'ok', T.n.inbRegOt);
      if (age < 18 || age >= 67) return crit('inb', 'ok', T.n.inbAge);
      if (nat === 'be_lu' && route !== 'nat') return crit('inb', 'ok', T.n.inbBeLu);
      if (inb === 'diploma' || inb === 'cert2021' || inb === 'zroute') return crit('inb', 'ok', T.n.inbOk);
      if (inb.indexOf('exempt') === 0) return crit('inb', 'warn', T.n.inbExempt);
      return crit('inb', 'fail', T.n.inbBusy);
    }

    // --- income
    var regExempt = (total !== null ? total : years) >= 10 || ((origin === 'born' || origin === 'before3' || origin === 'minor') && age >= 18);
    var own = { zelf: 'ok', duur: 'ok', notes: [], amount: 0, durNote: '' }, cscore = null;
    if (src === 'bijstand') { own.zelf = 'fail'; own.duur = 'fail'; own.notes.push(T.n.bijstand); }
    else if (src === 'none') { own.zelf = 'fail'; own.duur = 'fail'; own.notes.push(T.n.noIncome); }
    else if (src === 'zzp') { own.amount = zzpP; if (zzpM < 18) { own.duur = 'fail'; own.notes.push(T.n.zzpShort); } else own.durNote = T.n.durOk; }
    else if (src === 'ww_zw' || src === 'wia') { own.amount = sal; if (benM < 12) { own.duur = 'fail'; own.notes.push(T.n.benShort); } else own.durNote = T.n.durOk; }
    else if (src === 'aow') { own.amount = sal; own.durNote = T.n.durOk; }
    else {
      own.amount = sal; var c = ct;
      if (c === 'faseA' && !fa) { own.notes.push(T.n.faseA); c = 'flex'; }
      if (src === 'dga') own.notes.push(T.n.dga);
      if (c === 'vast' || c === 't12' || c === 'faseA') { own.durNote = T.n.durOk; cscore = 5; }
      else if (c === 't6') { if (h12 || h36) { own.durNote = T.n.durT6; cscore = 4; } else { own.duur = 'fail'; own.notes.push(T.n.durFail); cscore = 1; } }
      else { if (h36 && !bij3) { own.durNote = T.n.durFlex; cscore = 3; } else { own.duur = 'fail'; own.notes.push(T.n.durFail); cscore = 1; } }
    }
    var normOwn = src === 'zzp' ? N.zzp : (vgm ? N.singleVg : N.single), normCpl = vgm ? N.coupleVg : N.couple;
    var ownCounts = own.zelf === 'ok' && own.duur === 'ok', ownAmt = ownCounts ? own.amount : 0;
    var sufOwn = own.amount >= normOwn && own.zelf === 'ok';
    var sufCpl = partner && pDur && (ownAmt + pInc) >= normCpl;
    var vold, voldNote;
    if (sufOwn) { vold = 'ok'; voldNote = T.n.sufOwn(eur(own.amount), eur(normOwn)); }
    else if (sufCpl) { vold = 'ok'; voldNote = T.n.sufCouple(eur(ownAmt + pInc), eur(normCpl)); }
    else {
      vold = 'fail';
      voldNote = (partner ? T.n.sufCouple(eur(ownAmt + pInc), eur(normCpl)) : T.n.sufOwn(eur(own.amount), eur(normOwn))) + ' ' + T.n.sufLow;
      if (partner && !pDur) voldNote += ' ' + T.n.partnerNot;
    }
    var zelfSt = own.zelf, duurSt = own.duur;
    if ((zelfSt === 'fail' || duurSt === 'fail') && sufCpl) { if (zelfSt === 'fail') zelfSt = 'warn'; if (duurSt === 'fail') duurSt = 'warn'; }
    if (cscore !== null && own.amount < normOwn && !sufCpl) cscore = Math.max(1, cscore - 1);
    R.contract = cscore === null ? null : { score: cscore, type: ct === 'faseA' && !fa ? 'flex' : ct, low: own.amount < normOwn };
    function incomeCrits(route) {
      if (route === 'reg' && regExempt) return [crit('zelf', 'ok', T.n.exemptREG), crit('duur', 'ok', T.n.exemptREG), crit('vold', 'ok', T.n.exemptREG)];
      return [crit('zelf', zelfSt, own.zelf === 'fail' ? own.notes.join(' ') : ''),
        crit('duur', duurSt, own.duur === 'fail' ? own.notes.join(' ') : (own.durNote + (own.notes.length ? ' ' + own.notes.join(' ') : ''))),
        crit('vold', vold, voldNote)];
    }
    function common(route) {
      return [crit('gap', gap ? 'warn' : 'ok', gap ? T.n.gap : ''), crit('brp', brp ? 'ok' : 'fail', brp ? '' : T.n.brpNo),
        crit('order', crime ? 'warn' : 'ok', crime ? T.n.crime : ''), inbCrit(route)];
    }
    function score(r) {
      var W = { permit: 15, years: 15, absence: 10, gap: 5, brp: 5, order: 5, inb: 15, zelf: 10, duur: 10, vold: 10, age: 5, renounce: 5, income: 5 };
      var tot = 0, got = 0, fails = 0, warns = 0;
      r.list.forEach(function (c) { var w = W[c.id] || 5; tot += w; got += c.st === 'ok' ? w : c.st === 'warn' ? w * 0.6 : 0; if (c.st === 'fail') fails++; if (c.st === 'warn') warns++; });
      var pct = Math.round(got / tot * 100);
      if (fails) pct = Math.min(pct, 40 - Math.min(30, (fails - 1) * 10)); else if (warns) pct = Math.min(pct, 85);
      r.pct = pct; r.fails = fails; r.warns = warns; r.stars = Math.round(pct / 10) / 2; r.avail = true;
      return r;
    }

    // --- EU route
    if (p === 'eu_lt') R.eu = { avail: false, have: true, why: T.n.permitHasEU };
    else if (p === 'eu_citizen' || p === 'none') R.eu = { avail: false, why: T.permit[p].d };
    else {
      var eu = { list: [] };
      eu.list.push(crit('permit', tempPurpose ? 'fail' : 'ok', tempPurpose ? T.n.permitTemp : ''));
      eu.list.push(permanent ? crit('years', 'ok', '') : yearsCrit(euM, 'eu', euDue));
      eu.list.push(absCrit('eu'));
      eu.list = eu.list.concat(common('eu'), incomeCrits('eu'));
      R.eu = score(eu);
    }
    // --- REG route
    if (asylum) R.reg = { avail: false, why: T.n.permitAsielReg };
    else if (p === 'reg_ot') R.reg = { avail: false, have: true, why: T.n.permitHasReg };
    else if (p === 'eu_lt') R.reg = { avail: false, why: T.n.permitHasEU };
    else if (p === 'eu_citizen' || p === 'none') R.reg = { avail: false, why: T.permit[p].d };
    else {
      var reg = { list: [] };
      reg.list.push(crit('permit', tempPurpose ? 'fail' : 'ok', tempPurpose ? T.n.permitTemp : ''));
      reg.list.push(yearsCrit(regM, 'reg', regDue));
      reg.list.push(absCrit('reg'));
      reg.list = reg.list.concat(common('reg'), incomeCrits('reg'));
      R.reg = score(reg);
    }

    // --- naturalisation
    if (p === 'none') R.nat = { avail: false, why: T.permit.none.d };
    else {
      var cands = [{ m: Math.max(0, 60 - lived), rule: T.n.rule5 }];
      if (dpart !== 'no') cands.push({ m: Math.max(0, 36 - lived, Math.ceil(36 - dpYears * 12)), rule: T.n.rule3p });
      if (total !== null && total >= 10) cands.push({ m: Math.max(0, 24 - lived), rule: T.n.rule2 });
      else if (total !== null) cands.push({ m: Math.max(0, 24 - lived, Math.ceil((10 - total) * 12)), rule: T.n.rule2 });
      if (nat === 'stateless') cands.push({ m: Math.max(0, 36 - lived), rule: T.n.rule3s });
      cands.sort(function (a, b) { return a.m - b.m; });
      var best = cands[0]; R.natDue = NOWM + best.m; R.natRule = best.rule;
      var nl1 = [];
      nl1.push(crit('age', age >= 18 ? 'ok' : 'fail', age >= 18 ? '' : T.n.natAge));
      nl1.push(crit('permit', tempPurpose || natAsiel ? 'fail' : 'ok', natAsiel ? T.n.natAsiel : tempPurpose ? T.n.natPermitTemp : ''));
      nl1.push(crit('years', best.m === 0 ? 'ok' : (best.m <= 3 ? 'warn' : 'fail'), T.n.natYears(best.rule, best.m ? mdate(R.natDue) : '')));
      nl1.push(absCrit('nat'));
      nl1.push(crit('gap', gap ? 'warn' : 'ok', gap ? T.n.gap : ''));
      nl1.push(crit('brp', brp ? 'ok' : 'fail', brp ? '' : T.n.brpNo));
      nl1.push(crit('order', crime ? 'warn' : 'ok', crime ? T.n.crime : ''));
      nl1.push(inbCrit('nat'));
      nl1.push(crit('income', 'ok', T.n.natNoIncome));
      var ren;
      if (nat === 'stateless') ren = crit('renounce', 'ok', T.n.renStateless);
      else if (dpart === 'married') ren = crit('renounce', 'ok', T.n.renMarried);
      else if (origin === 'born') ren = crit('renounce', 'ok', T.n.renBorn);
      else if (asylum && ground === 'refugee') ren = crit('renounce', 'ok', T.n.renRef);
      else if (asylum && ground === 'subsidiary') ren = crit('renounce', 'ok', T.n.renSub);
      else if (asylum) ren = crit('renounce', 'ok', T.n.renUnk);
      else if (p === 'eu_citizen') ren = crit('renounce', 'warn', T.n.renEU);
      else ren = crit('renounce', 'warn', T.n.renDefault);
      nl1.push(ren);
      R.nat = score({ list: nl1 });
      R.nat.asiel = natAsiel;
    }
    R.best = R.eu.avail && !R.eu.fails ? 'eu' : (R.reg.avail && !R.reg.fails ? 'reg' : null);

    // --- advice (most important first)
    var permFailsOnlyIncome = function (r) { return r.avail && r.fails && r.list.every(function (c) { return c.st !== 'fail' || ['zelf', 'duur', 'vold'].indexOf(c.id) >= 0; }); };
    if (tempPurpose) R.advice.push(T.adv.temp);
    if (natAsiel && age >= 18) R.advice.push(T.adv.asielNat);
    if (R.restart) R.advice.push(T.adv.absence);
    if (permanent && p !== 'eu_lt') R.advice.push(T.adv.haveOT);
    if (inbCrit('nat').st === 'fail') R.advice.push(T.adv.inb);
    if (dpart !== 'no' && R.nat.avail !== false && R.natRule === T.n.rule3p && !tempPurpose && !natAsiel) R.advice.push(T.adv.partner(R.natDue > NOWM ? mdate(R.natDue) : ''));
    if ((permFailsOnlyIncome(R.eu) || (asylum && R.eu.avail && R.eu.fails)) && !(R.reg.avail && !R.reg.fails) && R.nat.avail !== false && !tempPurpose && !natAsiel && age >= 18)
      R.advice.push(T.adv.natBetter(R.natDue > NOWM ? mdate(R.natDue) : ''));
    if (R.best && !tempPurpose && !permanent) R.advice.push(T.adv.both);
    if (p === 'reg_ot' && R.best === 'eu') R.advice.push(T.upgrade);
    if (regExempt && !asylum && R.eu.avail && R.eu.fails && R.reg.avail && !R.reg.fails) R.advice.push(T.adv.tenYears);
    if (R.contract && R.contract.score <= 3) R.advice.push(T.adv.contract);
    var wait = Math.min(R.eu.avail ? euDue : 9e9, R.reg.avail ? regDue : 9e9);
    if (!permanent && wait > NOWM + 3 && wait < 9e9 && !tempPurpose) R.advice.push(T.adv.wait(mdate(wait)));
    if (p === 'asiel_bt') R.advice.push(T.adv.asielRenew(''));
    return R;
  }

  // ---------- render
  function stars(s) {
    var h = '';
    for (var i = 1; i <= 5; i++) h += '<span class="' + (s >= i ? 'on' : s >= i - 0.5 ? 'half' : '') + '">★</span>';
    return '<span class="prc-stars" aria-hidden="true">' + h + '</span>';
  }
  function tally(r) {
    var ok = r.list.filter(function (c) { return c.st === 'ok'; }).length;
    return '<p class="prc-tally"><span class="ok">' + T.ok + ': ' + ok + '</span><span class="warn">' + T.warn + ': ' + r.warns + '</span><span class="fail">' + T.fail + ': ' + r.fails + '</span></p>';
  }
  function badge(st) { return '<span class="prc-badge ' + st + '">' + T[st] + '</span>'; }
  function verdict(r) { return r.fails ? T.notyet : r.warns ? T.close : T.ready; }
  function card(r, name, sub, best) {
    if (!r.avail) return '<div class="prc-route ' + (r.have ? 'ok have' : 'na') + '"><h4>' + name + ' <small lang="nl" dir="ltr">' + sub + '</small></h4><p>' + badge(r.have ? 'ok' : 'na') + ' ' + (r.have ? T.done + '. ' : '') + r.why + '</p></div>';
    var cl = r.fails ? 'fail' : r.warns ? 'warn' : 'ok';
    return '<div class="prc-route ' + cl + (best ? ' best' : '') + '"><h4>' + name + ' <small lang="nl" dir="ltr">' + sub + '</small></h4>'
      + tally(r)
      + '<p class="prc-verdict">' + verdict(r) + '</p><ul class="prc-crit">' + r.list.map(function (c) {
        return '<li class="' + c.st + '">' + badge(c.st) + ' <b>' + T.c[c.id] + '</b>' + (c.note ? '<br><span>' + c.note + '</span>' : '') + '</li>';
      }).join('') + '</ul></div>';
  }
  function list(a) { return '<ul class="prc-list">' + a.map(function (x) { return '<li>' + x + '</li>'; }).join('') + '</ul>'; }
  function missing(r) {
    if (!r.avail || !r.list) return '';
    var map = { permit: r.asiel ? T.map.asiel : T.map.permit, years: T.map.years, absence: T.map.absence, brp: T.map.brp, inb: T.map.inb, zelf: T.map.income, duur: T.map.income, vold: T.map.income, age: '18+' };
    var m = []; r.list.forEach(function (c) { if (c.st === 'fail' && map[c.id] && m.indexOf(map[c.id]) < 0) m.push(map[c.id]); });
    return m.length ? T.map.missing + m.join('، '.replace('، ', AR ? '، ' : ', ')) : '';
  }

  function node(cls, title, when, note) {
    return '<li class="prc-node ' + cls + '"><span class="dot" aria-hidden="true"></span><div><b>' + title + '</b>'
      + (when ? '<span class="when">' + when + '</span>' : '') + (note ? '<small>' + note + '</small>' : '') + '</div></li>';
  }
  function roadmap(R) {
    var P = T.permit[R.p];
    var h = '<ol class="prc-map">';
    h += node('start', T.map.now(P.t), '', R.tempPurpose ? T.map.change : (R.permanent ? T.have : T.map.renew));
    function stepFor(r, name, note, due) {
      if (!r.avail) return node(r.have ? 'have' : 'closed', name, r.have ? T.have : T.unavail, r.have ? '' : T.map.closed);
      var ready = !r.fails && due <= NOWM + 3;
      var onlyYears = r.fails && r.list.every(function (c) { return c.st !== 'fail' || c.id === 'years'; });
      var when = ready ? T.now : (onlyYears && due > NOWM ? T.from + ' ' + mdate(due) : (r.fails ? T.closed : T.from + ' ' + mdate(Math.max(due, NOWM))));
      var miss = missing(r);
      return node(ready ? 'ready' : (r.fails ? 'blocked' : 'later'), name, when, note + (miss ? ' · ' + miss : ''));
    }
    if (R.p !== 'eu_citizen') {
      h += '<li class="prc-fork"><ol>' + stepFor(R.eu, T.map.eu, T.map.euNote, R.permanent ? NOWM : R.euDue) + stepFor(R.reg, T.map.reg, T.map.regNote, R.regDue) + '</ol></li>';
    }
    h += stepFor(R.nat, T.map.nat, T.map.natNote, R.natDue);
    return h + '</ol>';
  }

  function render(R) {
    var P = T.permit[R.p];
    var ref = 'GN-' + (R.p || 'x').toUpperCase().replace('_', '') + '-' + (NOW.getFullYear()) + ('0' + (NOW.getMonth() + 1)).slice(-2);
    var h = '<div class="prc-out" tabindex="-1">';
    // dossier header
    h += '<section class="prc-file"><div class="prc-file-top"><div><p class="prc-file-sub">' + T.fileSub + '</p><h3>' + T.fileH + '</h3></div>'
      + '<dl><div><dt>' + T.ref + '</dt><dd dir="ltr">' + ref + '</dd></div><div><dt>' + T.date + '</dt><dd>' + NOW.getDate() + ' ' + MONTHS[NOW.getMonth()] + ' ' + NOW.getFullYear() + '</dd></div></dl></div>'
      + '<div class="prc-permit"><b>' + P.t + '</b><span>' + P.code + '</span></div><p>' + P.d + '</p>'
      + (P.work ? '<p class="prc-small"><i class=gi-briefcase aria-hidden=true></i> ' + P.work + '</p>' : '')
      + (R.p === 'reg_bt' ? '<p>' + (R.tempPurpose ? T.purposeTemp : T.purposeNonTemp) + '</p>' : '')
      + (R.asylum ? '<p>' + (R.ground === 'refugee' ? T.groundRef : R.ground === 'subsidiary' ? T.groundSub : T.groundUnk) + '</p>' : '')
      + (R.p !== 'none' ? '<p class="prc-small"><i class=gi-calendar aria-hidden=true></i> ' + (AR ? 'بدأت إقامتك المتواصلة في ' : lang === 'en' ? 'Uninterrupted residence since ' : 'Onafgebroken verblijf sinds ') + '<b>' + mdate(R.startAbs) + '</b> · ' + yr(R.years) + ' ' + (AR ? 'سنة' : lang === 'en' ? 'years' : 'jaar') + '</p>' : '')
      + '</section>';
    if (R.alerts.length) h += '<section class="prc-alerts"><h3><i class=gi-alert aria-hidden=true></i> ' + T.checkH + '</h3>' + list(R.alerts) + '</section>';
    if (R.p === 'none') return h + '<p class="prc-note">' + T.disclaimer + '</p>' + actions() + '</div>';

    // roadmap + advice
    h += '<section><h3><i class=gi-compass aria-hidden=true></i> ' + T.mapH + '</h3>' + roadmap(R) + '</section>';
    if (R.advice.length) h += '<section class="prc-advice"><h3><i class=gi-bulb aria-hidden=true></i> ' + T.adviceH + '</h3>' + list(R.advice) + '</section>';

    // routes
    if (R.p !== 'eu_citizen') h += '<section><h3>' + T.routeH + '</h3><div class="prc-routes">' + card(R.eu, T.eu, T.euSub, R.best === 'eu') + card(R.reg, T.reg, T.regSub, R.best === 'reg') + '</div></section>';
    if (R.nat.avail) h += '<section><h3> ' + T.natH + '</h3><div class="prc-routes one">' + card(R.nat, T.nat, T.natSub, false) + '</div></section>';
    h += '<p class="prc-note">' + T.disclaimer + '</p>';

    // contract
    if (R.contract) {
      var cs = R.contract.score, tip = cs >= 5 ? T.contract.tip5 : cs === 4 ? T.contract.tip4 : cs === 3 ? T.contract.tip3 : T.contract.tip1;
      h += '<section><h3>' + T.contractH + '</h3><div class="prc-contract"><b>' + T.contract[R.contract.type] + '</b><p>' + tip + (R.contract.low ? ' ' + T.contract.low : '') + '</p></div></section>';
    }

    // todo
    var todo = [], main = R.best ? R[R.best] : (R.eu.avail ? R.eu : (R.reg.avail ? R.reg : R.nat));
    if (main && main.list) main.list.forEach(function (c) {
      if (c.st === 'ok') return;
      var map = { permit: T.todo.permitTemp, years: T.todo.years(mdate(main === R.reg ? R.regDue : main === R.eu ? R.euDue : R.natDue)), absence: T.todo.absence, gap: T.todo.gap, brp: T.todo.brp, order: T.todo.crime, inb: T.todo.inb,
        zelf: R.src === 'bijstand' ? T.todo.bijstand : T.todo.income, duur: T.todo.dur, vold: T.todo.income };
      if (map[c.id] && todo.indexOf(map[c.id]) < 0) todo.push(map[c.id]);
    });
    if (R.best) todo.push(T.todo.ready);
    else if (!R.permanent) todo.push(R.asylum ? T.todo.asylumKeep : T.todo.regKeep);
    if (R.nat.asiel) todo.push(T.todo.natAsiel);
    if (R.nat.avail && !R.nat.fails) todo.push(T.todo.natReady);
    if (!todo.length) todo.push(T.todo.ready);
    h += '<section><h3><i class=gi-check aria-hidden=true></i> ' + T.todoH + '</h3><ol class="prc-todo">' + todo.map(function (t) { return '<li>' + t + '</li>'; }).join('') + '</ol></section>';

    // forms
    var f = [];
    if (R.p !== 'eu_citizen' && R.p !== 'eu_lt') {
      if (R.asylum) { f.push(T.form.f6011); f.push(T.form.f6011after); } else { f.push(T.form.f6009); f.push(R.p === 'reg_ot' ? T.form.f503 : T.form.f6009check); }
      if (R.age >= 12) f.push(T.form.a7101);
      if (['loon', 'uitzend', 'dga'].indexOf(R.src) >= 0 || R.partner) f.push(T.form.a7110);
      if (R.src === 'zzp') f.push(T.form.a7112);
      if (R.p !== 'reg_ot') f.push(T.form.a7116);
      f.push(T.form.a7111); f.push(T.form.cover);
      f.push(T.form.leges(R.nat === 'tr' ? (R.age < 18 ? LEGES.trMinor : LEGES.tr) : (R.age < 18 ? LEGES.minor : LEGES.adult)));
      f.push(T.form.timing);
    }
    f.push(T.form.natForm);
    f.push(R.asylum ? T.form.natLeges(LEGES.natAsiel, LEGES.natAsielPartner) : T.form.natLeges(LEGES.nat, LEGES.natPartner));
    h += '<section><h3><i class=gi-doc aria-hidden=true></i> ' + T.formH + '</h3>' + list(f) + '</section>';

    // docs
    var d = [T.docs.id], ctp = R.contract ? R.contract.type : '';
    if (R.p !== 'eu_citizen' && R.p !== 'eu_lt') {
      if (R.src === 'dga') d.push(T.docs.dga);
      else if (['loon', 'uitzend'].indexOf(R.src) >= 0) d.push(ctp === 'vast' || ctp === 't12' || ctp === 'faseA' ? T.docs.vast : ctp === 't6' ? T.docs.t6 : T.docs.flex);
      if (R.src === 'zzp') d.push(T.docs.zzp);
      if (R.src === 'ww_zw' || R.src === 'wia') d.push(T.docs.ben);
      if (R.src === 'aow') d.push(T.docs.aow);
      if (R.partner) d.push(T.docs.partner);
      if (R.p !== 'reg_ot') d.push(T.docs.inb);
    }
    d.push(T.docs.nat);
    h += '<section><h3><i class=gi-clipboard aria-hidden=true></i> ' + T.docsH + '</h3>' + list(d) + '</section>';
    h += '<section><h3><i class=gi-scale aria-hidden=true></i> ' + T.rightsH + '</h3>' + list(T.rights) + '</section>';
    return h + actions() + '</div>';
  }
  function actions() { return '<div class="tool-actions"><button type="button" class="tool-button prc-again">' + T.again + '</button><button type="button" class="tool-button primary prc-print">' + T.print + '</button></div>'; }

  // ---------- quick check: one question per screen, big buttons, no typing. Fills the detailed form and reuses the same engine.
  var Y0 = NOW.getFullYear();
  var Q = AR ? {
    title: 'الفحص السريع', sub: 'أسئلة قصيرة، كبسة وحدة لكل سؤال. ما في كتابة.', qn: function (a, b) { return 'سؤال ' + a + ' من ' + b; },
    back: '→ رجوع', full: 'بدك فحص مفصّل وأدق؟ افتح الفحص الكامل', quick: '← ارجع للفحص السريع', private: 'ما منحفظ أجوبتك',
    resH: 'النتيجة باختصار', approx: 'هاي نتيجة تقريبية حسب أجوبتك. لنتيجة أدق (مثلاً إذا عندك جنسية تركية، أو بلا جنسية، أو عندك حكم أو قضية) استعمل الفحص الكامل.',
    have: '✅ عندك ياها', na: '🚫 مش متاحة لنوع إقامتك', ready: '✅ تقريباً جاهز، بتقدر تقدّم هلق', from: function (d) { return '⏳ بتقدر تقدّم من ' + d; },
    notyet: '❌ لسا', close: '🟡 قريب، في نقاط لازم تتأكد منها', miss: 'ناقصك: ', also: '، والمدة بتكتمل في ',
    todoH: 'شو لازم تعمل هلق؟', more: 'شوف التقرير الكامل (الشروط، الاستمارات، الأوراق)', again: 'ابدأ من جديد', print: 'اطبع أو احفظ PDF',
    monthNote: 'ما حددت الشهر، فحسبنا البداية من آخر السنة احتياطاً. التاريخ الحقيقي ممكن يكون أبكر.',
    rows: { eu: 'الإقامة الدائمة الأوروبية', reg: 'الإقامة الدائمة العادية', nat: 'الجنسية الهولندية' },
    months: ['كانون الثاني (1)', 'شباط (2)', 'آذار (3)', 'نيسان (4)', 'أيار (5)', 'حزيران (6)', 'تموز (7)', 'آب (8)', 'أيلول (9)', 'تشرين الأول (10)', 'تشرين الثاني (11)', 'كانون الأول (12)'],
    q: {
      permit: ['شو نوع إقامتك هلق؟', 'شوف بطاقة الإقامة (verblijfsdocument). النوع مكتوب عليها.'],
      how: ['كيف أخدت إقامة اللجوء؟', 'بيفرق كتير بطلب الجنسية.'],
      purpose: ['ليش أعطوك هالإقامة؟', 'مكتوب على البطاقة تحت «verblijfsdoel» أو بالرسالة من IND.'],
      year: ['من أي سنة عندك إقامة بهولندا بدون انقطاع؟', 'السنة اللي بلشت فيها أول إقامة، وما انقطعت بعدها.'],
      month: ['بأي شهر تقريباً؟', 'إذا ما بتذكر، اكبس «ما بتذكر».'],
      age: ['قديش عمرك؟', ''],
      travel: ['سافرت برا هولندا خلال السنين الأخيرة؟', 'احسب كل السفرات من وقت ما أخدت الإقامة.'],
      gap: ['صار مرة انتهت إقامتك وما جددتها بالوقت؟', ''],
      inb: ['شو وضعك بالاندماج (inburgering)؟', ''],
      src: ['من وين دخلك الأساسي؟', ''],
      contract: ['شو نوع عقد الشغل؟', ''],
      hist: ['كان راتبك كافي آخر 3 سنين بدون ولا شهر فاضي؟', 'يعني اشتغلت كل الوقت وما نزل راتبك تحت الحد.'],
      dur: ['صرلك أكتر من سنة ونص على هالدخل؟', ''],
      salary: ['قديش راتبك الإجمالي بالشهر (brutto)؟', 'المبلغ قبل الضرايب، بدون بدل العطلة (vakantiegeld). مكتوب على قسيمة الراتب.'],
      partner: ['عايش مع زوج أو زوجة أو شريك؟', ''],
      dpYears: ['صرلكم ساكنين سوا قديش؟', ''],
      pInc: ['زوجك أو شريكك بيشتغل؟ قديش راتبه الإجمالي بالشهر؟', 'بيساعد إذا راتبك لحالك ما بيكفي. لازم يكون عقده سنة أو أكتر.']
    },
    o: {
      permit: [['asiel_bt', 'إقامة لجوء مؤقتة', 'asiel bepaalde tijd · النوع III'], ['asiel_ot', 'إقامة لجوء دائمة', 'asiel onbepaalde tijd · النوع IV'],
        ['reg_bt', 'إقامة لمّ شمل أو زواج أو شغل أو دراسة', 'regulier bepaalde tijd · النوع I'], ['reg_ot', 'إقامة عادية دائمة', 'regulier onbepaalde tijd · النوع II'],
        ['eu_lt', 'إقامة أوروبية دائمة', 'EU-langdurig ingezetene · النوع V'], ['none', 'ما عندي إقامة هلق', '']],
      how: [['self', 'قدّمت طلب اللجوء بنفسي', ''], ['nareis', 'جيت لمّ شمل، ومن لحقته لسا بإقامة لجوء مؤقتة', 'nareis'], ['nareis_ok', 'جيت لمّ شمل على لاجئ، وهو اليوم هولندي أو إقامته دائمة وأنا ساكن معه', 'أو إقامته عادية لغرض غير مؤقت']],
      purpose: [['partner', 'لأعيش مع زوجي أو عيلتي', 'verblijf bij partner / gezinslid'], ['arbeid', 'للشغل', 'arbeid in loondienst / kennismigrant'],
        ['studie', 'للدراسة', 'studie'], ['other_t', 'سبب تاني مؤقت', 'مثلاً علاج أو تدريب أو au pair']],
      age: [['16', 'أقل من 18', ''], ['35', 'من 18 لـ 66', ''], ['70', '67 أو أكبر', '']],
      travel: [['ok', 'لا، أو سفرات قصيرة بس', 'كلها مع بعض أقل من 10 أشهر'], ['tot', 'سفرات كتير', 'مع بعض أكتر من 10 أشهر بآخر 5 سنين'], ['long', 'غبت أكتر من 6 أشهر ورا بعض', 'مرة وحدة على الأقل']],
      gap: [['no', 'لا، دايماً جددت بالوقت', ''], ['yes', 'نعم، صار فترة بلا إقامة', '']],
      inb: [['diploma', 'نجحت وأخدت الشهادة', 'inburgeringsdiploma أو certificaat أو Z-route'], ['exempt_other', 'معفى', 'إعفاء طبي أو غيره من DUO'], ['busy', 'عم أدرس هلق', ''], ['none', 'لسا ما بلشت', '']],
      src: [['loon', 'شغل بعقد عند شركة', ''], ['uitzend', 'شغل عن طريق وكالة', 'uitzendbureau'], ['zzp', 'شغل حر', 'zzp / eenmanszaak'], ['ww_zw', 'إعانة بطالة أو مرض', 'WW أو ZW'],
        ['aow', 'تقاعد', 'AOW أو pensioen'], ['bijstand', 'مساعدة من البلدية', 'bijstand / uitkering gemeente'], ['none', 'ما عندي دخل', 'زوجي أو شريكي بيشتغل']],
      contract: [['vast', 'عقد دائم', 'vast / onbepaalde tijd'], ['t12', 'عقد مؤقت باقي منه سنة أو أكتر', ''], ['t6', 'عقد مؤقت باقي منه أقل من سنة', ''], ['flex', 'عقد ساعات متغيرة أو صفر ساعات', 'oproep / nuluren / min-max']],
      hist: [['yes', 'نعم', ''], ['no', 'لا، أو ما بعرف', '']],
      dur: [['yes', 'نعم', ''], ['no', 'لا', '']],
      salary: [['1500', 'أقل من 1,600 يورو', ''], ['1700', 'من 1,600 لـ 1,750 يورو', ''], ['2000', 'من 1,750 لـ 2,300 يورو', ''], ['2500', 'أكتر من 2,300 يورو', '']],
      partner: [['no', 'لا', ''], ['married', 'نعم، متزوج من شخص هولندي الجنسية', ''], ['cohab', 'نعم، ساكن مع شريك هولندي بدون زواج', ''], ['other', 'نعم، شريكي مش هولندي', '']],
      dpYears: [['0.5', 'أقل من سنة', ''], ['1', 'سنة', ''], ['2', 'سنتين', ''], ['3', '3 سنين أو أكتر', '']],
      pInc: [['0', 'لا، ما بيشتغل', ''], ['700', 'نعم، أقل من 1,000 يورو', ''], ['1500', 'نعم، من 1,000 لـ 2,000 يورو', ''], ['2200', 'نعم، أكتر من 2,000 يورو', '']]
    }
  } : lang === 'en' ? {
    title: 'Quick check', sub: 'Short questions, one tap per question. No typing.', qn: function (a, b) { return 'Question ' + a + ' of ' + b; },
    back: '← Back', full: 'Prefer a detailed, more precise check? Open the full check', quick: '← Back to the quick check', private: 'We do not store your answers',
    resH: 'The result in brief', approx: 'This is an estimate based on your answers. For a more precise result (for example with Turkish nationality, stateless, or with a conviction or pending case) use the full check.',
    have: '✅ You already have it', na: '🚫 Not possible with your permit', ready: '✅ Almost ready, you can apply now', from: function (d) { return '⏳ Apply from ' + d; },
    notyet: '❌ Not yet', close: '🟡 Close, a few points you need to check', miss: 'You are missing: ', also: ', and the period is complete on ',
    todoH: 'What should you do now?', more: 'See the full report (conditions, forms, documents)', again: 'Start over', print: 'Print or save as pdf',
    monthNote: 'You did not choose a month; to be safe we count from the end of that year. The real date may be earlier.',
    rows: { eu: 'EU long-term resident', reg: 'Regular indefinite residence', nat: 'Dutch nationality' },
    months: ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'],
    q: {
      permit: ['Which residence permit do you have now?', 'Look at your residence document; the type is on it.'],
      how: ['How did you get your asylum permit?', 'It matters a lot for Dutch nationality.'],
      purpose: ['What did you get this permit for?', 'This is on your card under residence purpose or in the IND letter.'],
      year: ['Since which year have you lived legally in the Netherlands without interruption?', 'The year of your first permit, with no break after it.'],
      month: ['Roughly which month?', 'Don\'t remember? Tap "I don\'t know".'],
      age: ['How old are you?', ''],
      travel: ['Have you been abroad in recent years?', 'Count all trips since your permit.'],
      gap: ['Has your permit ever expired before you renewed it?', ''],
      inb: ['How is your civic integration going?', ''],
      src: ['Where does your income mainly come from?', ''],
      contract: ['What kind of employment contract do you have?', ''],
      hist: ['Was your income enough in each of the last 3 years, with no empty months?', 'You worked the whole time and your pay never fell below the standard.'],
      dur: ['Have you had this income for more than a year and a half?', ''],
      salary: ['What is your gross salary per month?', 'Before tax, without holiday pay. It is on your payslip.'],
      partner: ['Do you live with a partner?', ''],
      dpYears: ['How long have you lived together?', ''],
      pInc: ['Does your partner work? How much gross per month?', 'Counts if your income alone is not enough. The contract must be a year or longer.']
    },
    o: {
      permit: [['asiel_bt', 'Asylum, fixed term', 'type III'], ['asiel_ot', 'Asylum, indefinite', 'type IV'], ['reg_bt', 'Family reunification, partner, work or study', 'regular fixed term · type I'],
        ['reg_ot', 'Regular, indefinite', 'type II'], ['eu_lt', 'EU long-term resident', 'type V'], ['none', 'I have no permit now', '']],
      how: [['self', 'I applied for asylum myself', ''], ['nareis', 'I joined family, and that person still has a temporary asylum permit', 'nareis'], ['nareis_ok', 'I joined a refugee who is now Dutch or has a permanent permit, and I live with them', 'or a regular permit with a non-temporary purpose']],
      purpose: [['partner', 'With my partner or family', 'stay with partner / family member'], ['arbeid', 'Work', 'employment / highly skilled migrant'], ['studie', 'Study', ''], ['other_t', 'Another temporary purpose', 'e.g. medical treatment, internship, au pair']],
      age: [['16', 'Under 18', ''], ['35', '18 to 66', ''], ['70', '67 or older', '']],
      travel: [['ok', 'No, or only short trips', 'together less than 10 months'], ['tot', 'A lot of travel', 'together more than 10 months in the last 5 years'], ['long', 'Ever away for more than 6 months in a row', '']],
      gap: [['no', 'No, always renewed on time', ''], ['yes', 'Yes, there was a period without a permit', '']],
      inb: [['diploma', 'Passed', 'integration diploma, certificate or Z-route'], ['exempt_other', 'Exempt', 'medical or otherwise, via DUO'], ['busy', 'I am working on it', ''], ['none', 'Not started yet', '']],
      src: [['loon', 'Employment with an employer', ''], ['uitzend', 'Work through a temp agency', ''], ['zzp', 'Self-employed', 'zzp / sole proprietorship'], ['ww_zw', 'WW or ZW benefit', ''],
        ['aow', 'State pension or pension', ''], ['bijstand', 'Social assistance', ''], ['none', 'No income', 'my partner works']],
      contract: [['vast', 'Permanent contract', ''], ['t12', 'Temporary, 12 months or more left', ''], ['t6', 'Temporary, less than 12 months left', ''], ['flex', 'On-call, zero-hours or min-max', '']],
      hist: [['yes', 'Yes', ''], ['no', 'No or I don\'t know', '']],
      dur: [['yes', 'Yes', ''], ['no', 'No', '']],
      salary: [['1500', 'Less than €1,600', ''], ['1700', '€1,600 to €1,750', ''], ['2000', '€1,750 to €2,300', ''], ['2500', 'More than €2,300', '']],
      partner: [['no', 'No', ''], ['married', 'Yes, married to a Dutch person', ''], ['cohab', 'Yes, unmarried and living with a Dutch person', ''], ['other', 'Yes, my partner is not Dutch', '']],
      dpYears: [['0.5', 'Shorter than a year', ''], ['1', 'One year', ''], ['2', 'Two years', ''], ['3', 'Three years or longer', '']],
      pInc: [['0', 'No', ''], ['700', 'Yes, less than €1,000', ''], ['1500', 'Yes, €1,000 to €2,000', ''], ['2200', 'Yes, more than €2,000', '']]
    }
  } : {
    title: 'Snelle check', sub: 'Korte vragen, één tik per vraag. Niets typen.', qn: function (a, b) { return 'Vraag ' + a + ' van ' + b; },
    back: '← Terug', full: 'Liever een uitgebreide, preciezere check? Open de volledige check', quick: '← Terug naar de snelle check', private: 'We bewaren je antwoorden niet',
    resH: 'De uitkomst in het kort', approx: 'Dit is een schatting op basis van je antwoorden. Voor een preciezere uitkomst (bijvoorbeeld met de Turkse nationaliteit, staatloos, of met een veroordeling of lopende zaak) gebruik je de volledige check.',
    have: '✅ Heb je al', na: '🚫 Niet mogelijk met jouw vergunning', ready: '✅ Bijna klaar, je kunt nu aanvragen', from: function (d) { return '⏳ Aanvragen vanaf ' + d; },
    notyet: '❌ Nog niet', close: '🟡 Dichtbij, een paar punten moet je nagaan', miss: 'Je mist: ', also: ', en de termijn is vol in ',
    todoH: 'Wat moet je nu doen?', more: 'Bekijk het volledige rapport (voorwaarden, formulieren, documenten)', again: 'Opnieuw beginnen', print: 'Print of bewaar als pdf',
    monthNote: 'Je koos geen maand; we rekenen voor de zekerheid vanaf eind dat jaar. De echte datum kan eerder zijn.',
    rows: { eu: 'EU-langdurig ingezetene', reg: 'Regulier onbepaalde tijd', nat: 'Nederlanderschap' },
    months: ['januari', 'februari', 'maart', 'april', 'mei', 'juni', 'juli', 'augustus', 'september', 'oktober', 'november', 'december'],
    q: {
      permit: ['Welke verblijfsvergunning heb je nu?', 'Kijk op je verblijfsdocument; het type staat erop.'],
      how: ['Hoe kreeg je je asielvergunning?', 'Dat maakt veel uit voor het Nederlanderschap.'],
      purpose: ['Waarvoor kreeg je deze vergunning?', 'Dit staat op je pas bij het verblijfsdoel of in de brief van de IND.'],
      year: ['Sinds welk jaar woon je onafgebroken legaal in Nederland?', 'Het jaar van je eerste vergunning, zonder onderbreking daarna.'],
      month: ['In welke maand ongeveer?', 'Weet je het niet meer? Tik op «Weet ik niet».'],
      age: ['Hoe oud ben je?', ''],
      travel: ['Ben je de laatste jaren in het buitenland geweest?', 'Tel alle reizen sinds je vergunning.'],
      gap: ['Is je vergunning ooit verlopen voordat je verlengde?', ''],
      inb: ['Hoe staat het met je inburgering?', ''],
      src: ['Waar komt je inkomen vooral vandaan?', ''],
      contract: ['Wat voor arbeidscontract heb je?', ''],
      hist: ['Was je inkomen de laatste 3 jaar steeds genoeg, zonder lege maanden?', 'Je werkte de hele tijd en je loon zakte niet onder de norm.'],
      dur: ['Heb je dit inkomen al langer dan anderhalf jaar?', ''],
      salary: ['Hoeveel is je brutoloon per maand?', 'Vóór belasting, zonder vakantiegeld. Staat op je loonstrook.'],
      partner: ['Woon je samen met een partner?', ''],
      dpYears: ['Hoe lang wonen jullie al samen?', ''],
      pInc: ['Werkt je partner? Hoeveel bruto per maand?', 'Telt mee als jouw inkomen alleen niet genoeg is. Het contract moet een jaar of langer zijn.']
    },
    o: {
      permit: [['asiel_bt', 'Asiel bepaalde tijd', 'type III'], ['asiel_ot', 'Asiel onbepaalde tijd', 'type IV'], ['reg_bt', 'Gezinshereniging, partner, werk of studie', 'regulier bepaalde tijd · type I'],
        ['reg_ot', 'Regulier onbepaalde tijd', 'type II'], ['eu_lt', 'EU-langdurig ingezetene', 'type V'], ['none', 'Ik heb nu geen vergunning', '']],
      how: [['self', 'Ik heb zelf asiel aangevraagd', ''], ['nareis', 'Ik kwam via nareis; die persoon heeft nog een tijdelijke asielvergunning', 'nareis'], ['nareis_ok', 'Ik kwam bij een vluchteling die nu Nederlander is of permanent verblijf heeft, en ik woon bij die persoon', 'of een reguliere vergunning met niet-tijdelijk doel']],
      purpose: [['partner', 'Bij mijn partner of gezin', 'verblijf bij partner / gezinslid'], ['arbeid', 'Werk', 'arbeid in loondienst / kennismigrant'], ['studie', 'Studie', ''], ['other_t', 'Ander tijdelijk doel', 'bijv. medische behandeling, stage, au pair']],
      age: [['16', 'Jonger dan 18', ''], ['35', '18 tot en met 66', ''], ['70', '67 of ouder', '']],
      travel: [['ok', 'Nee, of alleen korte reizen', 'samen minder dan 10 maanden'], ['tot', 'Veel reizen', 'samen meer dan 10 maanden in de laatste 5 jaar'], ['long', 'Ooit langer dan 6 maanden aaneen weg', '']],
      gap: [['no', 'Nee, altijd op tijd verlengd', ''], ['yes', 'Ja, er was een periode zonder vergunning', '']],
      inb: [['diploma', 'Geslaagd', 'inburgeringsdiploma, certificaat of Z-route'], ['exempt_other', 'Vrijgesteld', 'medisch of anders, via DUO'], ['busy', 'Ik ben bezig', ''], ['none', 'Nog niet begonnen', '']],
      src: [['loon', 'Werk in loondienst', ''], ['uitzend', 'Werk via een uitzendbureau', ''], ['zzp', 'Zelfstandige', 'zzp / eenmanszaak'], ['ww_zw', 'WW- of ZW-uitkering', ''],
        ['aow', 'AOW of pensioen', ''], ['bijstand', 'Bijstand', ''], ['none', 'Geen inkomen', 'mijn partner werkt']],
      contract: [['vast', 'Vast contract', ''], ['t12', 'Tijdelijk, nog 12 maanden of langer', ''], ['t6', 'Tijdelijk, nog korter dan 12 maanden', ''], ['flex', 'Oproep, nuluren of min-max', '']],
      hist: [['yes', 'Ja', ''], ['no', 'Nee of weet ik niet', '']],
      dur: [['yes', 'Ja', ''], ['no', 'Nee', '']],
      salary: [['1500', 'Minder dan € 1.600', ''], ['1700', '€ 1.600 tot € 1.750', ''], ['2000', '€ 1.750 tot € 2.300', ''], ['2500', 'Meer dan € 2.300', '']],
      partner: [['no', 'Nee', ''], ['married', 'Ja, getrouwd met een Nederlander', ''], ['cohab', 'Ja, ongehuwd samen met een Nederlander', ''], ['other', 'Ja, mijn partner is geen Nederlander', '']],
      dpYears: [['0.5', 'Korter dan een jaar', ''], ['1', 'Een jaar', ''], ['2', 'Twee jaar', ''], ['3', 'Drie jaar of langer', '']],
      pInc: [['0', 'Nee', ''], ['700', 'Ja, minder dan € 1.000', ''], ['1500', 'Ja, € 1.000 tot € 2.000', ''], ['2200', 'Ja, meer dan € 2.000', '']]
    }
  };
  (function () {
    var years = []; for (var y = Y0; y > Y0 - 15; y--) years.push([String(y), String(y), '']);
    years.push([String(Y0 - 16), AR ? 'قبل ' + (Y0 - 14) : (lang === 'en' ? 'Before ' : 'Vóór ') + (Y0 - 14), '']);
    Q.o.year = years;
    Q.o.month = Q.months.map(function (m, i) { return [String(i + 1), m, '']; }).concat([['x', AR ? 'ما بتذكر' : lang === 'en' ? "I don't know" : 'Weet ik niet', '']]);
  })();
  var A = {};
  var FLOW = [
    ['permit'], ['how', function () { return A.permit === 'asiel_bt'; }], ['purpose', function () { return A.permit === 'reg_bt'; }],
    ['year', function () { return A.permit !== 'none'; }], ['month', function () { return A.permit !== 'none'; }],
    ['age', function () { return A.permit !== 'none'; }], ['travel', function () { return A.permit !== 'none'; }], ['gap', function () { return A.permit !== 'none'; }],
    ['inb', function () { return A.permit !== 'none'; }], ['src', function () { return A.permit !== 'none'; }],
    ['contract', function () { return A.src === 'loon' || A.src === 'uitzend'; }],
    ['hist', function () { return (A.src === 'loon' || A.src === 'uitzend') && (A.contract === 't6' || A.contract === 'flex'); }],
    ['dur', function () { return A.src === 'zzp' || A.src === 'ww_zw'; }],
    ['salary', function () { return ['loon', 'uitzend', 'zzp', 'ww_zw', 'aow'].indexOf(A.src) >= 0; }],
    ['partner', function () { return A.permit !== 'none'; }],
    ['dpYears', function () { return A.partner === 'married' || A.partner === 'cohab'; }],
    ['pInc', function () { return A.partner && A.partner !== 'no'; }]
  ];
  var hist = [];
  var qbox = document.createElement('div'); qbox.className = 'prq';
  root.insertBefore(qbox, root.querySelector('.prc-head'));
  var toFull = document.createElement('p'); toFull.className = 'prq-switch';
  toFull.innerHTML = '<button type="button" class="prq-link">' + Q.full + '</button>';
  root.insertBefore(toFull, root.querySelector('.prc-head'));
  function active(k) { return !FLOW[k][1] || FLOW[k][1](); }
  function nextIdx(i) { for (var k = i + 1; k < FLOW.length; k++) if (active(k)) return k; return -1; }
  function total() { var n = 0; for (var k = 0; k < FLOW.length; k++) if (active(k)) n++; return n; }
  function setv(n, v) {
    var el = form.elements[n]; if (!el) return;
    if (el.length && !el.tagName) { for (var i = 0; i < el.length; i++) el[i].checked = el[i].value === v; }
    else if (el.type === 'checkbox') el.checked = !!v; else el.value = v;
  }
  function fill() {
    form.reset();
    var abs = { ok: [1, 2], tot: [3, 11], long: [7, 7] }[A.travel || 'ok'];
    var m = A.month === 'x' || !A.month ? 12 : +A.month, yv = A.year || String(Y0);
    if (+yv === Y0 && m > NOW.getMonth() + 1) m = NOW.getMonth() + 1;
    var V = { permit: A.permit, how: A.how || 'self', purpose: A.purpose || '', nat: 'other', age: A.age || '35', origin: 'adult', startMonth: String(m), startYear: yv,
      studyYears: A.purpose === 'studie' ? '0' : '0', absLong: String(abs[0]), absTotal: String(abs[1]), gap: A.gap || 'no', brp: 'yes', crime: 'no',
      inb: A.inb || 'none', src: A.src || 'none', contract: A.contract || 'vast', hist12: A.hist || 'no', hist36: A.hist || 'no', bij3: 'no',
      salary: A.salary || '0', vg: 'yearly', zzpMonths: A.dur === 'yes' ? '24' : '6', zzpProfit: A.salary || '0', benMonths: A.dur === 'yes' ? '24' : '6',
      dpartner: A.partner === 'married' || A.partner === 'cohab' ? A.partner : 'no', dpYears: A.dpYears || '0',
      partner: A.pInc && A.pInc !== '0' ? 'yes' : 'no', pDur: 'yes', pIncome: A.pInc || '0' };
    if (V.purpose === 'other_t') V.purpose = 'medisch';
    Object.keys(V).forEach(function (k) { setv(k, V[k]); });
    refresh();
  }
  function ask(i) {
    var key = FLOW[i][0], q = Q.q[key], opts = Q.o[key], n = hist.length + 1;
    qbox.innerHTML = '<div class="prq-top"><span>' + Q.qn(n, n + Math.max(0, total() - n)) + '</span><span><i class=gi-lock aria-hidden=true></i> ' + Q.private + '</span></div>'
      + '<div class="prc-progress prq-bar" aria-hidden="true"><span style="width:' + Math.round(n / total() * 100) + '%"></span></div>'
      + '<h3 class="prq-q" tabindex="-1">' + q[0] + '</h3>' + (q[1] ? '<p class="prq-h">' + q[1] + '</p>' : '')
      + '<div class="prq-opts' + (key === 'year' || key === 'month' ? ' grid' : '') + '">' + opts.map(function (o) {
        return '<button type="button" class="prq-o' + (A[key] === o[0] ? ' on' : '') + '" data-v="' + o[0] + '"><b>' + o[1] + '</b>' + (o[2] ? '<small>' + o[2] + '</small>' : '') + '</button>';
      }).join('') + '</div>'
      + (hist.length ? '<button type="button" class="prq-back">' + Q.back + '</button>' : '');
    [].forEach.call(qbox.querySelectorAll('.prq-o'), function (b) {
      b.addEventListener('click', function () {
        A[key] = b.getAttribute('data-v'); hist.push(i);
        var nx = nextIdx(i);
        if (nx < 0) finish(); else ask(nx);
      });
    });
    var bk = qbox.querySelector('.prq-back');
    if (bk) bk.addEventListener('click', function () { ask(hist.pop()); });
    var h = qbox.querySelector('.prq-q'); if (hist.length) { h.focus({ preventScroll: true }); qbox.scrollIntoView({ block: 'start', behavior: 'smooth' }); }
  }
  function row(r, name, due) {
    var t;
    if (!r.avail) t = r.have ? Q.have : Q.na;
    else {
      var onlyYears = r.fails && r.list.every(function (c) { return c.st !== 'fail' || c.id === 'years'; });
      var yearsFail = r.list.some(function (c) { return c.id === 'years' && c.st === 'fail'; });
      var miss = []; var mp = { permit: r.asiel ? T.map.asiel : T.map.permit, absence: T.map.absence, brp: T.map.brp, inb: T.map.inb, zelf: T.map.income, duur: T.map.income, vold: T.map.income, age: '18+' };
      r.list.forEach(function (c) { if (c.st === 'fail' && mp[c.id] && miss.indexOf(mp[c.id]) < 0) miss.push(mp[c.id]); });
      if (!r.fails && due <= NOWM + 3) t = r.warns ? Q.close : Q.ready;
      else if (onlyYears) t = Q.from(mdate(due));
      else if (!r.fails) t = Q.from(mdate(due));
      else t = Q.notyet + ' · ' + Q.miss + miss.join(AR ? '، ' : ', ') + (yearsFail && due > NOWM ? Q.also + mdate(due) : '');
    }
    var cl = !r.avail ? (r.have ? 'ok' : 'na') : (t === Q.ready ? 'ok' : t === Q.close || t.indexOf('⏳') === 0 ? 'warn' : 'fail');
    return '<li class="prq-r ' + cl + '"><b>' + name + '</b><span>' + t + '</span></li>';
  }
  function finish() {
    fill();
    var R = evaluate();
    var h = '<section class="prq-res"><h3>' + Q.resH + '</h3>';
    if (R.p === 'none') h += '<p class="prq-big">' + T.permit.none.d + '</p>';
    else {
      h += '<ul class="prq-rows">';
      if (R.eu) h += row(R.eu, Q.rows.eu, R.permanent ? NOWM : R.euDue);
      if (R.reg) h += row(R.reg, Q.rows.reg, R.regDue);
      if (R.nat) h += row(R.nat, Q.rows.nat, R.natDue);
      h += '</ul>';
      if (A.month === 'x') h += '<p class="prc-small">' + Q.monthNote + '</p>';
      if (R.advice.length) h += '<h4>' + Q.todoH + '</h4><ol class="prq-todo">' + R.advice.slice(0, 3).map(function (x) { return '<li>' + x + '</li>'; }).join('') + '</ol>';
    }
    h += '<p class="prc-note">' + Q.approx + '</p>'
      + '<div class="tool-actions"><button type="button" class="tool-button prq-again">' + Q.again + '</button><button type="button" class="tool-button secondary prq-print">' + Q.print + '</button></div>'
      + '<details class="prq-more"><summary>' + Q.more + '</summary>' + render(R) + '</details></section>';
    qbox.innerHTML = h;
    var more = qbox.querySelector('.prq-more .tool-actions'); if (more) more.remove();
    qbox.querySelector('.prq-again').addEventListener('click', function () { A = {}; hist = []; ask(0); qbox.scrollIntoView({ block: 'start', behavior: 'smooth' }); });
    qbox.querySelector('.prq-print').addEventListener('click', function () { var d = qbox.querySelector('.prq-more'); if (d) d.open = true; window.print(); });
    qbox.scrollIntoView({ block: 'start', behavior: 'smooth' });
    if (window.gtag) window.gtag('event', 'permres_quick_result');
  }
  function showFull(on) {
    qbox.hidden = on;
    form.hidden = !on; root.querySelector('.prc-nav').hidden = !on; root.querySelector('.prc-head').hidden = !on; root.querySelector('.prc-progress:not(.prq-bar)').hidden = !on;
    out.hidden = true;
    toFull.firstChild.textContent = on ? Q.quick : Q.full;
    if (on) { go(0); top(); }
  }
  toFull.firstChild.addEventListener('click', function () { showFull(qbox.hidden === false); });

  refresh(); go(0);
  showFull(false);
  ask(0);
})();
