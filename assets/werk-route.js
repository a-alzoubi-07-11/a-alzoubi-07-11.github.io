/* Route to work for refugees (AR/NL/EN): situation -> next step, programmes and a ready Dutch message. Runs in the browser, sends nothing.
 * Sources (read on 23 December 2026) are listed on the page: tools/pages/make_werk_route.py */
(function (root) {
  'use strict';

  /* s: {who: 'asiel'|'status', wait: 'lt6'|'ge6', inc: 'bijstand'|'geen'|'uwv'|'werk', ib: inburgering not finished, study: 10+ years of school, b1: Dutch B1 started, kids: young children}
   * returns the cards in order; the first one is the next step */
  function plan(s) {
    var r = [];
    if (s.who === 'asiel') {
      r = s.wait === 'lt6' ? ['wait', 'azc', 'volunteer'] : ['twv', 'bsn', 'azc', 'volunteer'];
      if (s.study) r.push('academy');
      return r;
    }
    if (s.inc === 'uwv') r.push('proef', 'werkcentrum');
    else if (s.inc === 'werk') r.push(s.ib ? 'time' : 'werkcentrum');
    else r.push(s.ib ? 'startbaan' : 'gemeente');
    if (s.ib && s.inc !== 'werk') r.push('time');
    if (s.study) r.push('idw');
    if (s.study && s.b1) r.push('uaf');
    if (s.study && !s.b1 && s.ib) r.push('academy');
    if (r.indexOf('werkcentrum') < 0) r.push('werkcentrum');
    r.push('vwn');
    if (s.kids && (s.ib || s.inc === 'bijstand' || s.inc === 'geen')) r.push('kids');
    if (s.inc === 'werk') r.push('toeslagen');
    return r;
  }

  /* COA contribution: 25% of net income is not counted, at most 285 a month; 563.49 is the maximum in the government's example */
  function keep(net) {
    var c = Math.min(563.49, Math.max(0, net - Math.min(net * 0.25, 285)));
    return { pay: Math.round(c * 100) / 100, keep: Math.round((net - c) * 100) / 100 };
  }

  /* Dutch message that goes with the next step */
  function message(s) {
    var end = '\n\nMet vriendelijke groet,\n[je naam]\n[je telefoonnummer]';
    if (s.who === 'asiel') return s.wait === 'lt6' ? null : { to: 'employer', text: 'Beste heer/mevrouw,\n\nIk wil graag bij u werken als [functie].\n\nIk ben asielzoeker en mijn aanvraag loopt langer dan 6 maanden. Ik mag werken als u een tewerkstellingsvergunning (TWV) voor mij aanvraagt bij UWV. De uitleg staat op uwv.nl/nl/werkvergunning/asielzoeker.\n\nZullen we een afspraak maken om kennis te maken?' + end };
    if (s.inc === 'uwv') return { to: 'employer', text: 'Beste heer/mevrouw,\n\nIk wil graag bij u werken als [functie].\n\nIk krijg een uitkering van UWV. Daarom kunt u mij misschien eerst 2 maanden laten proefdraaien met een proefplaatsing: u betaalt dan geen loon en ik houd mijn uitkering. De voorwaarde is dat u van plan bent mij daarna minimaal 6 maanden in dienst te nemen. UWV moet vooraf toestemming geven.\n\nZullen we een afspraak maken om kennis te maken?' + end };
    if (s.inc === 'werk' && !s.ib) return { to: 'werkcentrum', text: 'Beste heer/mevrouw,\n\nIk werk nu als [functie], maar ik zoek werk dat beter past bij mijn opleiding en ervaring.\n\nKunt u met mij kijken naar loopbaanadvies, scholing of een leerwerkplek in deze regio? Ik kom graag langs voor een gesprek.' + end };
    if (s.inc === 'werk') return { to: 'gemeente', text: 'Beste heer/mevrouw,\n\nIk ben bezig met mijn inburgering en ik werk [aantal] uur per week bij [werkgever].\n\nIk las dat inburgeraars die minimaal 28 uur per week werken vanaf 2027 langer de tijd kunnen krijgen. Geldt dat ook voor mij, en waar vraag ik dat aan? En kan ik mijn taallessen buiten mijn werktijden volgen?' + end };
    return { to: 'gemeente', text: 'Beste heer/mevrouw,\n\nIk wil graag zo snel mogelijk betaald werken.' + (s.ib ? ' Ik ben ook bezig met mijn inburgering.' : '')
      + '\n\nMijn werkervaring: [beroep en aantal jaren]\nMijn opleiding: [opleiding]\nMijn Nederlands: [niveau]\n\nMijn vragen:\n1. ' + (s.ib ? 'Is er in onze gemeente een startbaan voor statushouders, en kan ik meedoen?' : 'Welke hulp bij het vinden van werk kan ik van de gemeente krijgen?')
      + '\n2. Kan ik een leerwerkplek of vakcursus volgen?\n3. Wat verandert er in mijn uitkering als ik ga werken?\n\nKunnen we hierover een afspraak maken?' + end };
  }

  if (typeof module !== 'undefined' && module.exports) { module.exports = { plan: plan, keep: keep, message: message }; return; }

  var app = document.getElementById('tc-app');
  if (!app) return;
  var lang = (document.documentElement.lang || 'ar').slice(0, 2), ix = lang === 'nl' ? 1 : lang === 'en' ? 2 : 0, pre = ['', '/nl', '/en'][ix];
  var t = function () { return arguments[ix]; };
  var A = function (s) { return pre + '/articles/' + s + '.html'; }, V = 'https://www.rijksoverheid.nl/documenten/vraag-en-antwoord/', N = 'https://www.rijksoverheid.nl/actueel/nieuws/2026/';
  var eur = function (x) { return '<bdi dir="ltr">' + new Intl.NumberFormat(ix === 1 ? 'nl-NL' : 'en-GB', { style: 'currency', currency: 'EUR' }).format(x) + '</bdi>'; };
  var S = { who: 'status', wait: 'ge6', inc: 'bijstand', ib: 'y', study: 'y', b1: 'n', kids: 'n' };

  /* key: [icon, title, what it gives you, who/when, button text, link] */
  var C = {
    startbaan: ['briefcase', t('اطلب «ستارت بان» من بلديتك', 'Vraag je gemeente om een startbaan', 'Ask your municipality for a starter job'),
      t('<bdi>startbaan</bdi> = شغل حقيقي مع دروس الاندماج، ومعك مرافق بيساعدك. أكتر من 80 بلدية مشاركة، وبسنة 2027 رح تزيد. بالتجربة، 44% من المشاركين اشتغلوا.', 'Een startbaan is echt werk naast je inburgering, met extra begeleiding. Ruim 80 gemeenten doen mee en in 2027 worden het er meer. In de proef ging 44% van de deelnemers aan het werk.', 'A <bdi>startbaan</bdi> is a real job next to your integration lessons, with extra guidance. More than 80 municipalities take part, and more will join in 2027. In the trial, 44% of participants found work.'),
      t('إلك إذا معك إقامة لجوء ولسا بالاندماج. مو كل بلدية عندها، فاسأل.', 'Voor statushouders die inburgeren. Niet elke gemeente doet mee, dus vraag het na.', 'For people with an asylum permit who are still integrating. Not every municipality has it, so ask.'), t('الخبر الرسمي', 'Lees het officiële bericht', 'Read the official announcement'), N + '04/30/minister-aartsen-zet-eerste-stap-om-meer-nieuwkomers-aan-het-werk-te-helpen'],
    gemeente: ['building', t('احجز موعد شغل مع بلديتك', 'Maak een afspraak over werk met je gemeente', 'Book a work appointment with your municipality'),
      t('البلدية بتقدر تساعدك تلاقي شغل، أو تتعلّم مهارة، أو تجرّب شغل وإنت لسا على الإعانة. قلهم مباشرة: بدي أشتغل.', 'De gemeente kan helpen met werk zoeken, nieuwe vaardigheden leren of werken met behoud van je uitkering. Zeg meteen dat je wilt werken.', 'The municipality can help you find work, learn new skills, or try a job while you keep your benefit. Say straight away that you want to work.'),
      t('إلك إذا بتاخد bijstand أو ما عندك دخل. تحت الـ 27: لازم أول شي 4 أسابيع بحث عن شغل أو دراسة.', 'Voor wie bijstand krijgt of geen inkomen heeft. Jonger dan 27? Dan zoek je eerst 4 weken naar werk of een opleiding.', 'For people on social assistance or without income. Under 27? You first search for work or study for 4 weeks.'), t('شو حقوقك مع البلدية', 'Je rechten en plichten', 'Your rights and duties'), V + 'bijstand/wat-zijn-mijn-rechten-en-plichten-in-de-bijstand'],
    time: ['calendar', t('الشغل بيعطيك وقت أطول للاندماج', 'Wie werkt, krijgt meer tijd om in te burgeren', 'If you work, you get more time to integrate'),
      t('من 2027: إذا بتشتغل 28 ساعة بالأسبوع أو أكتر وما عم تعتمد على bijstand، ممكن تاخد لحد 3 سنين زيادة. يعني ما تخاف إن الشغل يضيّع عليك الامتحان.', 'Vanaf 2027 kun je tot 3 jaar extra krijgen als je minimaal 28 uur per week werkt en niet afhankelijk bent van bijstand. Werk hoeft je examen dus niet in de weg te staan.', 'From 2027 you can get up to 3 extra years if you work at least 28 hours a week and do not depend on social assistance. A job need not get in the way of your exam.'),
      t('إلك إذا لسا ما خلّصت الاندماج. المدة بتختلف حسب وضعك.', 'Voor wie nog inburgert. Hoeveel extra tijd je krijgt, hangt af van je situatie.', 'For people still integrating. How much extra time you get depends on your situation.'), t('القاعدة الجديدة', 'Lees de nieuwe regel', 'Read the new rule'), N + '11/05/kabinet-zet-werk-centraal-in-de-inburgering-wie-werkt-krijgt-meer-tijd-om-in-te-burgeren'],
    proef: ['check', t('جرّب الشغل شهرين وإعانتك ماشية', 'Werk 2 maanden op proef met je uitkering', 'Try a job for 2 months and keep your benefit'),
      t('<bdi>proefplaatsing</bdi>: بتشتغل عند صاحب العمل شهرين، هو ما بيدفع راتب وإنت بتضل تاخد إعانتك. بعدها لازم يكون ناوي يوظفك 6 شهور عالأقل. هاد بيقوّي فرصتك كتير.', 'Met een proefplaatsing werk je 2 maanden bij een werkgever. Die betaalt geen loon en jij houdt je uitkering. De werkgever moet wel van plan zijn je daarna minimaal 6 maanden in dienst te nemen.', 'With a <bdi>proefplaatsing</bdi> you work for an employer for 2 months. They pay no wage and you keep your benefit. The employer must intend to hire you for at least 6 months afterwards.'),
      t('إلك إذا إعانتك من UWV، متل WW. إنت بتقدّم الطلب، ولازم UWV يوافق قبل ما تبدا؛ غالباً خلال أسبوعين.', 'Voor wie een uitkering van UWV heeft, zoals WW. Jij vraagt het aan en UWV moet vooraf toestemming geven, meestal binnen 2 weken.', 'For people with a UWV benefit such as WW. You apply, and UWV must agree before you start, usually within 2 weeks.'), t('الشروط والطلب عند UWV', 'Voorwaarden en aanvraag bij UWV', 'Conditions and application at UWV'), 'https://www.uwv.nl/nl/voordelen-regelingen-werkgevers/proefplaatsing'],
    werkcentrum: ['compass', t('مركز العمل بمنطقتك (Werkcentrum)', 'Werkcentrum in je regio', 'Work centre in your region (Werkcentrum)'),
      t('مكان واحد لأسئلة الشغل: شو بيناسبك، وشو التدريب المتوفر، ومين ممكن يساعدك تلاقي شغل.', 'Eén plek voor al je vragen over werk, scholing en je loopbaan.', 'One place for all your questions about work, training and your career.'),
      t('إذا مركز منطقتك لسا ما فتح، بتلاقي بالموقع المكان البديل.', 'Is er in jouw regio nog geen Werkcentrum? Dan staat op de site waar je wel terechtkunt.', 'No centre in your region yet? The site shows where you can go instead.'), t('شوف مركز منطقتك', 'Zoek je Werkcentrum', 'Find your work centre'), 'https://werkcentrum.nl/'],
    idw: ['doc', t('عادل شهادتك ببلاش', 'Laat je diploma gratis waarderen', 'Have your diploma assessed for free'),
      t('ورقة رسمية بتقول لصاحب العمل شهادتك شو بتساوي بهولندا. للاجئين مرة واحدة مجانية.', 'Een officieel document dat de werkgever laat zien wat je diploma in Nederland waard is. Voor vluchtelingen één keer gratis.', 'An official document that shows employers what your diploma is worth in the Netherlands. Free once for refugees.'),
      t('ابدأ بكير: ممكن تاخد لحد 4 شهور.', 'Begin op tijd: het kan tot 4 maanden duren.', 'Start early: it can take up to 4 months.'), t('كيف تقدّم خطوة بخطوة', 'Zo vraag je het aan', 'How to apply'), A('diploma-evaluation-sbb')],
    uaf: ['grad', t('UAF: مرافقة لترجع لمهنتك', 'UAF: begeleiding naar werk op je niveau', 'UAF: support to work at your level'),
      t('بيساعدوك بالدراسة أو الكورس اللي بيلزم لمهنتك، وبيدرّبوك تلاقي مكان تدريب أو شغل جنب الدراسة.', 'Hulp bij de studie of cursus die je voor je beroep nodig hebt, en training om een leerwerkplek, stage of bijbaan te vinden.', 'Help with the study or course your profession needs, and training to find a work placement or a job alongside it.'),
      t('الشروط: إقامة لجوء، 10 سنين مدرسة عالأقل، وبلّشت هولندي B1، وبدك mbo 3 أو أعلى. حالياً ما عم يعطوا نصيحة شغل لحالها.', 'Voorwaarden: verblijfsvergunning asiel, minimaal 10 jaar onderwijs, begonnen met Nederlands op B1 en een studie op mbo 3 of hoger. Los advies over werk geeft het UAF nu niet.', 'Conditions: asylum permit, at least 10 years of schooling, started Dutch at B1, and a study at mbo 3 or higher. UAF does not currently give work advice on its own.'), t('شو بيقدّموا وكيف تسجّل', 'Bekijk de hulp en meld je aan', 'See the support and sign up'), 'https://www.uaf.nl/ondersteuning/ik-wil-werken/'],
    academy: ['laptop', t('UAF Academy: دورات أونلاين مجانية', 'UAF Academy: gratis online cursussen', 'UAF Academy: free online courses'),
      t('معلومات عن الدراسة والشغل وتحضير لمقابلة البلدية. وكورس الهولندي بيرجع من يناير 2027.', 'Informatie over studie en werk en voorbereiding op de brede intake. De cursus Nederlands is weer beschikbaar vanaf januari 2027.', 'Information on study and work, and preparation for the municipal intake. The Dutch course returns in January 2027.'),
      t('إلك وإنت ناطر الإقامة، أو معك إقامة ودروس الاندماج لسا ما بلّشت. الشرط: 10 سنين مدرسة وإنكليزي أو هولندي A2.', 'Voor wie wacht op een vergunning, of op de start van de inburgeringslessen. Nodig: 10 jaar onderwijs en Engels of Nederlands op A2.', 'For people waiting for a permit, or for their integration lessons to start. You need 10 years of schooling and English or Dutch at A2.'), t('سجّل بالـ Academy', 'Meld je aan', 'Sign up'), 'https://www.uaf.nl/ondersteuning/ik-wil-studeren/uafacademy/'],
    vwn: ['users', t('VluchtelingenWerk: حدا يمشي معك', 'VluchtelingenWerk: begeleiding naar werk', 'VluchtelingenWerk: guidance towards work'),
      t('بيرافقوك للشغل أو الدراسة وبيوصلوك بأصحاب عمل، ومنهم مدربين شغل وتدريب جماعي.', 'Begeleiding op weg naar werk of opleiding, coaching en contact met werkgevers.', 'Guidance towards work or study, coaching and contact with employers.'),
      t('العروض بتختلف من مدينة لمدينة، فاسأل مكتب مدينتك.', 'Het aanbod verschilt per plaats. Vraag het bij de locatie in jouw buurt.', 'What they offer differs per town. Ask the office near you.'), t('شو بيعملوا', 'Bekijk wat ze doen', 'See what they do'), 'https://www.vluchtelingenwerk.nl/wat-wij-doen'],
    kids: ['child', t('عندك ولاد زغار؟ إلك حقوق', 'Jonge kinderen? Dit geldt voor jou', 'Young children? This applies to you'),
      t('أهل لحالهم مع ولد تحت 5 سنين بيقدروا يطلبوا من البلدية إعفاء من واجب الشغل. وإذا ما في حضانة متوفرة، ممكن تاخدوا لحد سنة زيادة للاندماج.', 'Ben je alleenstaande ouder met een kind jonger dan 5? Dan kun je de gemeente vragen om vrijstelling van de arbeidsplicht. Is er geen kinderopvang beschikbaar, dan kun je tot 1 jaar extra krijgen voor je inburgering.', 'Single parents with a child under 5 can ask the municipality for an exemption from the duty to work. If no childcare is available, you can get up to 1 extra year to integrate.'),
      t('الشغل بيفتحلك كمان باب المرتجعات الضريبية للحضانة.', 'Ga je werken? Dan kun je kinderopvangtoeslag krijgen.', 'Once you work, you can get childcare allowance.'), t('المرتجعات الضريبية للحضانة', 'Kinderopvangtoeslag', 'Childcare allowance'), A('childcare-allowance-kinderopvangtoeslag')],
    toeslagen: ['euro', t('خبّرهم بدخلك الجديد فوراً', 'Geef je nieuwe inkomen meteen door', 'Report your new income straight away'),
      t('لما يزيد راتبك بتتغير المرتجعات الضريبية. إذا ما بلّغت، بترجّع الفرق بعدين.', 'Je toeslagen veranderen mee met je loon. Geef je het niet door, dan betaal je later terug.', 'Your allowances change with your wage. If you do not report it, you pay back later.'),
      t('بتاخد دقيقتين بالـ DigiD.', 'Dat doe je met DigiD.', 'You do this with DigiD.'), t('كيف تبلّغ', 'Zo geef je het door', 'How to report it'), A('toeslagen-income-update')],
    twv: ['id', t('لاقي صاحب عمل يطلبلك TWV', 'Zoek een werkgever die een TWV aanvraagt', 'Find an employer who applies for a TWV'),
      t('بتقدر تشتغل كل السنة، ما في حد لعدد الأسابيع، وبنفس الأجر متل الهولندي. صاحب العمل هو اللي بيطلب تصريح <bdi>TWV</bdi> من UWV، مو إنت.', 'Je mag het hele jaar werken, zonder maximumaantal weken, en je hebt recht op hetzelfde loon als Nederlanders. De werkgever vraagt de tewerkstellingsvergunning (TWV) aan bij UWV, niet jij.', 'You may work all year, with no limit on the number of weeks, for the same pay as Dutch workers. The employer applies to UWV for the work permit (<bdi>TWV</bdi>), not you.'),
      t('انتبه: لا تبدا قبل التصريح. وممكن ينرفض، مثلاً إذا إنت من بلد مصنّف آمن أو عليك قرار نقل لدولة تانية (طلبات من 12 يونيو 2026).', 'Begin niet voordat de TWV er is. UWV kan weigeren, bijvoorbeeld als je uit een veilig land komt of een overdrachtsbesluit hebt (aanvragen vanaf 12 juni 2026).', 'Do not start before the permit is granted. It can be refused, for example if you come from a safe country or have a transfer decision (asylum applications from 12 June 2026).'), t('شروط UWV', 'Voorwaarden bij UWV', 'Conditions at UWV'), 'https://www.uwv.nl/nl/werkvergunning/asielzoeker'],
    bsn: ['key', t('ما عندك رقم BSN؟ اطلب أولوية', 'Nog geen BSN? Vraag voorrang', 'No BSN yet? Ask for priority'),
      t('بدون BSN ما فيك تفتح حساب بنكي للراتب. إذا معك تأكيد من UWV إن طلب الـ TWV مقدّم، بتقدر تطلب من COA يعجّلولك.', 'Zonder BSN kun je geen bankrekening openen voor je loon. Heb je een bevestiging van UWV dat de TWV is aangevraagd? Dan kun je bij het COA voorrang vragen.', 'Without a BSN you cannot open a bank account for your wage. If UWV has confirmed that the TWV was requested, you can ask COA for priority.'),
      t('خلي صاحب العمل يبعتلك التأكيد.', 'Vraag je werkgever om die bevestiging.', 'Ask your employer for that confirmation.'), t('المعلومة من VluchtelingenWerk', 'Uitleg van VluchtelingenWerk', 'Explained by VluchtelingenWerk (Dutch)'), 'https://www.vluchtelingenwerk.nl/feiten-en-cijfers/onze-themas/werken/vluchtelingen-en-werk'],
    wait: ['calendar', t('استعد من هلق: الشغل بعد 6 شهور', 'Bereid je voor: betaald werk mag na 6 maanden', 'Prepare now: paid work is allowed after 6 months'),
      t('الشغل بأجر بيبدا لما يصير طلب لجوئك عمره 6 شهور. الحكومة ناوية تقصّرها لـ 3 شهور، بس لسا خطة مو قانون. لهلق: اكتب سيرتك وتعلّم هولندي.', 'Betaald werk mag als je asielaanvraag minstens 6 maanden in behandeling is. Het kabinet wil daar 3 maanden van maken, maar dat is nog een plan. Maak nu alvast je cv en leer Nederlands.', 'Paid work is allowed once your asylum application has been in process for at least 6 months. The government wants to make that 3 months, but it is still a plan. Use this time to write your CV and learn Dutch.'),
      t('جهّز سيرتك بالهولندي ببلاش من موقعنا.', 'Je maakt je Nederlandse cv gratis op deze site.', 'You can make your Dutch CV for free on this site.'), t('اعمل سيرتك', 'Maak je cv', 'Make your CV'), pre + '/cv.html'],
    azc: ['tool', t('شغل خفيف جوّا المخيم (azc)', 'Werkzaamheden op het azc', 'Tasks at the reception centre (azc)'),
      t('تنضيف أو صيانة أو حديقة، لحد 25 ساعة بالأسبوع وبدون تصريح. التعويض رمزي: من €0.56 لـ €1.10 بالساعة، ولحد €14 بالأسبوع.', 'Bijvoorbeeld schoonmaken of helpen bij onderhoud, maximaal 25 uur per week en zonder TWV. De vergoeding is klein: € 0,56 tot € 1,10 per uur, met een maximum van € 14 per week.', 'For example cleaning or maintenance, up to 25 hours a week and without a permit. The payment is small: €0.56 to €1.10 an hour, at most €14 a week.'),
      t('اسأل موظف COA بالمخيم.', 'Vraag het aan een COA-medewerker op je locatie.', 'Ask a COA employee at your centre.'), t('القواعد الرسمية', 'Officiële regels', 'Official rules'), V + 'asielbeleid/mogen-asielzoekers-werken'],
    volunteer: ['users', t('التطوع مسموح من أول يوم', 'Vrijwilligerswerk mag vanaf dag 1', 'Volunteering is allowed from day 1'),
      t('أسرع طريقة تحكي هولندي وتعمل معارف. ما بدك تصريح شغل، بس الجهة بتطلب من UWV «تصريح تطوع».', 'De snelste manier om Nederlands te spreken en mensen te leren kennen. Een TWV is niet nodig; de organisatie regelt een verklaring vrijwilligerswerk bij UWV.', 'The quickest way to speak Dutch and meet people. No work permit needed; the organisation requests a volunteer statement from UWV.'),
      t('بأي مرحلة من طلب اللجوء.', 'In elke fase van je asielaanvraag.', 'At any stage of your asylum application.'), t('شروط UWV', 'Uitleg bij UWV', 'Explained by UWV'), 'https://www.uwv.nl/nl/werkvergunning/asielzoeker']
  };

  function seg(name, opts, legend, col) {
    return '<fieldset class="tc-q" id="wr-' + name + '"><legend>' + legend + '</legend><div class="tc-seg' + (col ? ' wr-two' : '') + '">' + opts.map(function (o) {
      return '<label><input type="radio" name="' + name + '" value="' + o[0] + '"' + (S[name] === o[0] ? ' checked' : '') + '><span>' + o[1] + '</span></label>';
    }).join('') + '</div></fieldset>';
  }
  var yn = [['y', t('إي', 'Ja', 'Yes')], ['n', t('لأ', 'Nee', 'No')]];
  app.innerHTML = '<form class="tc-form"><a class="wr-bar" href="#wr-next"></a>'
    + seg('who', [['status', t('معي إقامة لجوء', 'Ik heb een vergunning', 'I have a permit')], ['asiel', t('ناطر قرار اللجوء', 'Ik wacht op een besluit', 'I am waiting for a decision')]], t('شو وضعك بهولندا؟', 'Wat is je situatie?', 'What is your situation?'))
    + seg('wait', [['lt6', t('أقل من 6 شهور', 'Korter dan 6 maanden', 'Less than 6 months')], ['ge6', t('6 شهور أو أكتر', '6 maanden of langer', '6 months or more')]], t('من قديش قدّمت طلب اللجوء؟', 'Hoelang loopt je asielaanvraag?', 'How long ago did you apply for asylum?'))
    + seg('inc', [['bijstand', t('إعانة البلدية <bdi>bijstand</bdi>', 'Bijstand', 'Social assistance')], ['uwv', t('إعانة من <bdi>UWV</bdi>', 'Uitkering van UWV', 'UWV benefit')], ['werk', t('عم اشتغل', 'Ik werk', 'I work')], ['geen', t('ما عندي دخل', 'Geen inkomen', 'No income')]], t('من وين دخلك هلق؟', 'Waar leef je nu van?', 'What do you live on now?'), 1)
    + seg('ib', yn, t('لسا بالاندماج (inburgering)؟', 'Ben je nog aan het inburgeren?', 'Are you still integrating (inburgering)?'))
    + seg('study', yn, t('درست 10 سنين أو أكتر ببلدك؟', 'Heb je 10 jaar of langer onderwijs gehad?', 'Did you have 10 or more years of schooling?'))
    + seg('b1', yn, t('وصلت لمستوى B1 بالهولندي أو بلّشت فيه؟', 'Leer of spreek je Nederlands op B1?', 'Are you learning or speaking Dutch at B1?'))
    + seg('kids', yn, t('عندك ولاد زغار؟', 'Heb je jonge kinderen?', 'Do you have young children?'))
    + '</form><div class="tc-cards" aria-live="polite"></div>';
  var form = app.querySelector('form'), out = app.querySelector('.tc-cards'), bar = app.querySelector('.wr-bar'), net = 1300;

  function link(c, cls) { return '<a class="' + cls + '" href="' + c[5] + '"' + (c[5].charAt(0) === '/' ? '' : ' target="_blank" rel="noopener"') + '>' + c[4] + '</a>'; }
  function keepText() { var k = keep(net); return t('بتدفع لـ COA ' + eur(k.pay) + '، وبيضلّك ', 'Je betaalt ' + eur(k.pay) + ' aan het COA en houdt over: ', 'You pay COA ' + eur(k.pay) + ' and keep ') + '<strong>' + eur(k.keep) + '</strong>'; }

  function draw() {
    Object.keys(S).forEach(function (k) { var e = form.elements[k]; if (e) S[k] = e.value; });
    var as = S.who === 'asiel', hide = { wait: !as, inc: as, ib: as, b1: as, kids: as };
    Object.keys(hide).forEach(function (k) { document.getElementById('wr-' + k).hidden = hide[k]; });
    var s = { who: S.who, wait: S.wait, inc: S.inc, ib: S.ib === 'y', study: S.study === 'y', b1: S.b1 === 'y', kids: S.kids === 'y' };
    var p = plan(s), first = C[p[0]], m = message(s);
    var h = '<section class="wr-next" id="wr-next"><p>' + t('خطوتك الجاية', 'Je volgende stap', 'Your next step') + '</p><h3>' + first[1] + '</h3><p>' + first[2] + '</p><p class="wr-who">' + first[3] + '</p>' + link(first, m ? 'wr-src' : 'tc-go') + '</section>';
    if (m) {
      h += '<section class="wr-msg"><h3>' + {
        gemeente: t('رسالة جاهزة لبلديتك', 'Bericht voor je gemeente', 'Ready message for your municipality'),
        employer: t('رسالة جاهزة لصاحب العمل', 'Bericht voor de werkgever', 'Ready message for the employer'),
        werkcentrum: t('رسالة جاهزة لمركز العمل', 'Bericht voor het Werkcentrum', 'Ready message for the work centre')
      }[m.to] + '</h3><p>' + t('مكتوبة بالهولندي. انسخها، وغيّر اللي بين القوسين [ ] بمعلوماتك.', 'Kopieer de tekst en vul in wat tussen haken [ ] staat.', 'Written in Dutch. Copy it and replace the parts in brackets [ ] with your details.') + '</p><pre lang="nl" dir="ltr" tabindex="0">' + m.text + '</pre><button type="button" class="wr-copy">' + t('انسخ الرسالة', 'Kopieer bericht', 'Copy message') + '</button></section>';
    }
    if (as && s.wait === 'ge6') h += '<section class="wr-keep"><h3>' + t('كم بيضلّك من الراتب؟', 'Hoeveel houd je over van je loon?', 'How much of your wage do you keep?') + '</h3><label for="wr-net">' + t('راتبك الصافي بالشهر', 'Je nettoloon per maand', 'Your net wage per month') + '</label><div class="tc-money"><span>€</span><input id="wr-net" type="number" inputmode="numeric" min="0" max="9999" step="50" value="' + net + '"></div><p id="wr-keep">' + keepText() + '</p><small>' + t('حسب مثال الحكومة: 25% من الراتب ما بينحسب (لحد €285)، وأعلى مساهمة بالمثال €563.49. مبلغك الحقيقي بيحدده COA.', 'Volgens het rekenvoorbeeld van de Rijksoverheid: 25% van je loon telt niet mee (maximaal € 285) en de hoogste bijdrage is daar € 563,49. Het COA bepaalt je echte bedrag.', 'Based on the government’s example: 25% of your wage is not counted (at most €285), and the highest contribution there is €563.49. COA sets your actual amount.') + '</small></section>';
    h += '<h3 class="wr-h">' + t('وكمان هدول إلك', 'Dit is er ook voor jou', 'Also available to you') + '</h3><ul>' + p.slice(1).map(function (k) {
      var c = C[k]; return '<li class="tc-card yes"><i class="gi-' + c[0] + '" aria-hidden="true"></i><div><h3>' + c[1] + '</h3><p>' + c[2] + '</p><p class="tc-no">' + c[3] + '</p>' + link(c, 'wr-a') + '</div></li>';
    }).join('') + '</ul>';
    out.innerHTML = h;
    bar.innerHTML = '<small>' + t('خطوتك الجاية', 'Je volgende stap', 'Your next step') + '</small><strong>' + first[1] + '</strong>';
  }
  form.addEventListener('submit', function (e) { e.preventDefault(); });
  form.addEventListener('change', draw);
  out.addEventListener('input', function (e) { if (e.target.id === 'wr-net') { net = Math.max(0, Math.min(9999, +e.target.value || 0)); document.getElementById('wr-keep').innerHTML = keepText(); } });
  out.addEventListener('click', function (e) {
    var b = e.target.closest('.wr-copy'); if (!b) return;
    var pre_ = out.querySelector('pre'), ok = function () { b.textContent = t('انتسخت ✓', 'Gekopieerd ✓', 'Copied ✓'); };
    var select = function () { var r = document.createRange(); r.selectNodeContents(pre_); var g = getSelection(); g.removeAllRanges(); g.addRange(r); };
    if (navigator.clipboard) navigator.clipboard.writeText(pre_.textContent).then(ok, select); else select();
  });
  draw();
})(typeof window !== 'undefined' ? window : globalThis);
