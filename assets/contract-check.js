/* Employment contract checker (Gids Nederland). Runs entirely in the browser.
   Nothing you enter or upload is sent to us or stored. The only network calls are the pinned
   libraries (pdf.js, tesseract.js) and the Dutch/English/Arabic OCR data, loaded when needed.
   Rules: Rijksoverheid, checked 22-12-2026 (probation: max 1 month or 2 months; minimum wage from 1 July 2026,
   21+ rate €14.99 gross per hour; from 1 January 2027 €15.29). This is a signal check, not legal advice and not an IND decision. */
(function () {
  'use strict';
  var LANG = (function (l) { return l === 'nl' || l === 'en' ? l : 'ar'; })(document.documentElement.lang);
  var MIN_HOURLY = new Date() >= new Date(2027, 0, 1) ? 15.29 : 14.99; // 21+, from 1 Jan 2027 / 1 July 2026 (Rijksoverheid)
  var PDFJS = 'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js';
  var PDFJS_WORKER = 'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js';
  var TESS = 'https://cdn.jsdelivr.net/npm/tesseract.js@5.1.1/dist/tesseract.min.js';
  var TESS_WORKER = 'https://cdn.jsdelivr.net/npm/tesseract.js@5.1.1/dist/worker.min.js';
  var TESS_CORE = 'https://cdn.jsdelivr.net/npm/tesseract.js-core@5.1.0';
  var TESS_DATA = 'https://cdn.jsdelivr.net/npm/@tesseract.js-data/';

  var T = {
    ar: {
      dir: 'rtl', pick: 'اختر ملف العقد أو صورته، أو الصق النص', drop: 'PDF أو صورة أو نص', lang: 'لغة العقد للتعرف على الصورة',
      analyse: 'افحص العقد', reading: 'جارٍ قراءة العقد على جهازك…', none: 'ما قدرت أقرأ نص كافٍ. جرّب ملف نصي أو لصق النص مباشرة.',
      ok: 'مقبول', check: 'تحقق', stop: 'مشكلة', missing: 'غير مذكور في النص', verdict: 'النتيجة',
      verdictRed: 'فيه {n} إشارة حمراء. لا تُوقّع قبل ما تتحقق منها.', verdictAmber: 'ما فيه إشارات حمراء، لكن راجع النقاط الصفراء.',
      verdictGreen: 'ما ظهرت مشاكل في النص. هذا لا يعني أن IND سيقبله.',
      disc: 'هذا فحص لإشارات في النص، وليس حكماً قانونياً ولا قراراً من IND أو من البلدية. لا أحد يرى عقدك؛ كل شيء يحدث في متصفحك.',
      privacy: 'لا نرسل العقد لأي مكان ولا نحفظه. أغلق الصفحة وينتهي كل شيء. قبل ما ترفع أي ملف، احذف BSN وأرقام الحساب إن أمكن.',
      salaryOk: 'الأجر فوق الحد الأدنى ({v} € بالساعة).', salaryLow: 'الأجر بالساعة {v} € أقل من الحد الأدنى {m} € للبالغين 21+. إذا كنت أصغر سناً ينطبق حد أدنى أقل.',
      salaryUnknown: 'ما لقيت أجراً إجمالياً واضحاً. اكتب الأجر الإجمالي بالشهر أو بالساعة.',
      salaryHourly: 'حسبت الأجر بالساعة من {h} ساعة في الأسبوع.', salaryNoHours: 'الأجر شهري، لكن ما فيه عدد ساعات. ما قدرت أقارنه بالحد الأدنى.',
      probOk: 'فترة المواءمة {p} شهر، ضمن الحد.', probLong: 'فترة المواءمة {p} شهر أكثر من الحد: {max} شهر حسب نوع العقد.',
      probUnknown: 'فيه فترة مواءمة، لكن ما عرفت مدتها. الحد: شهر (عقد محدد أقل من سنتين) أو شهران (غير محدد أو سنتين وأكثر).',
      zero: 'العقد يذكر ساعات غير مضمونة أو استدعاء حسب الحاجة. اسأل كم ساعة مضمونة بالأسبوع قبل ما توقّع.',
      nonCompete: 'فيه شرط منع المنافسة (concurrentiebeding). لا تفترض أنه صالح؛ اطلب من مستشار أن يراجعه قبل التوقيع.',
      items: {
        employer: 'اسم صاحب العمل', worker: 'اسمك', job: 'المسمى الوظيفي', start: 'تاريخ البداية',
        type: 'نوع العقد (محدد أو غير محدد المدة)', hours: 'عدد ساعات العمل بالأسبوع', notice: 'مدة الإشعار للإنهاء',
        vacation: 'الإجازة السنوية', signed: 'تاريخ أو توقيع'
      },
      resTitle: 'الإقامة والعقد: ماذا يهم IND؟', resIntro: 'IND تنظر إلى العقد ضمن الدخل الكامل، لا إلى العقد وحده. الأرقام والشروط الحالية في الأدلة المرتبطة.'
    },
    nl: {
      dir: 'ltr', pick: 'Kies het contract (PDF, foto of tekst) of plak de tekst', drop: 'PDF, foto of tekst', lang: 'Taal van het contract (voor foto\'s)',
      analyse: 'Controleer contract', reading: 'Contract wordt op jouw apparaat gelezen…', none: 'Ik kon niet genoeg tekst lezen. Probeer een tekstbestand of plak de tekst.',
      ok: 'Oké', check: 'Controleer', stop: 'Let op', missing: 'Niet in de tekst gevonden', verdict: 'Resultaat',
      verdictRed: '{n} rood signaal. Teken niet voordat je dit hebt gecontroleerd.', verdictAmber: 'Geen rode signalen, maar bekijk de gele punten.',
      verdictGreen: 'Geen problemen gevonden in de tekst. Dat betekent niet dat de IND het accepteert.',
      disc: 'Dit is een controle op signalen in de tekst, geen juridisch oordeel en geen besluit van de IND of de gemeente. Niemand ziet je contract; alles gebeurt in je browser.',
      privacy: 'We sturen het contract nergens naartoe en slaan het niet op. Sluit de pagina en alles is weg. Verwijder vóór het uploaden je BSN en rekeningnummer als dat kan.',
      salaryOk: 'Het loon ligt boven het minimumloon ({v} € per uur).', salaryLow: 'Het loon is {v} € per uur, lager dan het minimumloon van {m} € voor 21 jaar en ouder. Jonger dan 21? Dan gelden lagere bedragen.',
      salaryUnknown: 'Ik vond geen duidelijk bruto loon. Vermeld het bruto loon per maand of per uur.',
      salaryHourly: 'Uurloon berekend uit {h} uur per week.', salaryNoHours: 'Het loon staat per maand, maar er staan geen uren in. Ik kon het niet vergelijken met het minimumloon.',
      probOk: 'Proeftijd {p} maand, binnen de grens.', probLong: 'Proeftijd {p} maand, langer dan de grens van {max} maand voor dit contract.',
      probUnknown: 'Er is een proeftijd, maar de duur staat er niet duidelijk. De grens is 1 maand (bepaalde tijd korter dan 2 jaar) of 2 maanden (onbepaalde tijd of 2 jaar en langer).',
      zero: 'Het contract noemt ongegarandeerde of op-roep-uren. Vraag hoeveel uur per week gegarandeerd is voordat je tekent.',
      nonCompete: 'Er staat een concurrentiebeding in. Ga er niet van uit dat het geldig is; laat een adviseur het controleren voordat je tekent.',
      items: {
        employer: 'Naam werkgever', worker: 'Jouw naam', job: 'Functie', start: 'Begindatum',
        type: 'Soort contract (bepaalde of onbepaalde tijd)', hours: 'Aantal uren per week', notice: 'Opzegtermijn',
        vacation: 'Vakantie', signed: 'Datum of handtekening'
      },
      resTitle: 'Verblijf en je contract: wat let de IND op?', resIntro: 'De IND kijkt naar je contract binnen het totale inkomen, niet alleen naar het contract. De actuele eisen staan in de gidsen hieronder.'
    },
    en: {
      dir: 'ltr', pick: 'Choose the contract (PDF, photo or text), or paste the text', drop: 'PDF, photo or text', lang: 'Language of the contract (for photos)',
      analyse: 'Check contract', reading: 'Reading the contract on your device…', none: 'I could not read enough text. Try a text file or paste the text.',
      ok: 'OK', check: 'Check', stop: 'Warning', missing: 'Not found in the text', verdict: 'Result',
      verdictRed: '{n} red signal(s). Do not sign until you have checked these.', verdictAmber: 'No red signals, but review the yellow points.',
      verdictGreen: 'No problems found in the text. That does not mean the IND will accept it.',
      disc: 'This checks for signals in the text. It is not legal advice and not a decision by the IND or the municipality. Nobody sees your contract; everything happens in your browser.',
      privacy: 'We do not send the contract anywhere and we do not store it. Close the page and it is gone. Before uploading, remove your BSN and bank account number if you can.',
      salaryOk: 'Pay is above the minimum wage ({v} € per hour).', salaryLow: 'Pay is {v} € per hour, below the minimum of {m} € for age 21 and over. Under 21, lower rates apply.',
      salaryUnknown: 'I could not find a clear gross pay. State the gross pay per month or per hour.',
      salaryHourly: 'Hourly pay calculated from {h} hours per week.', salaryNoHours: 'Pay is monthly, but no hours are stated. I could not compare it with the minimum wage.',
      probOk: 'Probation {p} month(s), within the limit.', probLong: 'Probation {p} month(s), more than the {max}-month limit for this contract.',
      probUnknown: 'There is a probation period, but its length is not clear. The limit is 1 month (fixed term under 2 years) or 2 months (indefinite or 2 years and longer).',
      zero: 'The contract mentions non-guaranteed or on-call hours. Ask how many hours per week are guaranteed before you sign.',
      nonCompete: 'The contract contains a non-compete clause. Do not assume it is valid; have an adviser check it before signing.',
      items: {
        employer: 'Employer name', worker: 'Your name', job: 'Job title', start: 'Start date',
        type: 'Type of contract (fixed or indefinite)', hours: 'Hours per week', notice: 'Notice period',
        vacation: 'Holiday', signed: 'Date or signature'
      },
      resTitle: 'Residence and your contract: what does the IND check?', resIntro: 'The IND looks at your contract within your total income, not the contract alone. The current requirements are in the guides below.'
    }
  };
  var S = T[LANG] || T.ar;

  function fmt(s, vars) { return String(s).replace(/\{(\w+)\}/g, function (_, k) { return vars[k] !== undefined ? vars[k] : ''; }); }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }

  // ---------- loading libraries on demand ----------
  var loaded = {};
  function script(src, integrity) {
    if (loaded[src]) return loaded[src];
    loaded[src] = new Promise(function (res, rej) {
      var s = document.createElement('script');
      s.src = src; s.async = true; if (integrity) { s.integrity = integrity; s.crossOrigin = 'anonymous'; }
      s.onload = res; s.onerror = function () { rej(new Error('load ' + src)); };
      document.head.appendChild(s);
    });
    return loaded[src];
  }
  function loadPdf() {
    return script(PDFJS, 'sha384-/1qUCSGwTur9vjf/z9lmu/eCUYbpOTgSjmpbMQZ1/CtX2v/WcAIKqRv+U1DUCG6e').then(function () {
      window.pdfjsLib.GlobalWorkerOptions.workerSrc = PDFJS_WORKER;
    });
  }
  function loadOcr() { return script(TESS, 'sha384-GJqSu7vueQ9qN0E9yLPb3Wtpd7OrgK8KmYzC8T1IysG1bcvxvIO4qtYR/D3A991F'); }

  // ---------- reading the text ----------
  function readFile(file, ocrLang) {
    var name = (file.name || '').toLowerCase();
    if (file.type === 'application/pdf' || /\.pdf$/.test(name)) {
      return loadPdf().then(function () { return file.arrayBuffer(); }).then(function (buf) {
        return window.pdfjsLib.getDocument({ data: buf }).promise;
      }).then(function (doc) {
        var pages = [], p = 1;
        function next() {
          if (p > doc.numPages) return Promise.resolve(pages.join('\n'));
          return doc.getPage(p++).then(function (pg) { return pg.getTextContent(); }).then(function (tc) {
            pages.push(tc.items.map(function (i) { return i.str; }).join(' ')); return next();
          });
        }
        return next();
      });
    }
    if (/^image\//.test(file.type) || /\.(png|jpe?g|webp)$/.test(name)) {
      return loadOcr().then(function () {
        return window.Tesseract.recognize(file, ocrLang, {
          workerPath: TESS_WORKER, corePath: TESS_CORE, langPath: TESS_DATA + ocrLang + '/4.0.0_best_int'
        });
      }).then(function (r) { return r.data.text; });
    }
    return file.text();
  }

  // ---------- rules ----------
  function norm(s) { return String(s).replace(/\u00a0/g, ' ').replace(/[ \t]+/g, ' ').replace(/\r/g, ''); }
  function has(text, re) { return re.test(text); }
  function firstLine(text, re) { var m = text.match(re); return m ? m[0] : null; }
  function euros(s) { // "€ 2.500,00" or "2500" -> 2500
    var m = s.replace(/€|eur|euro/gi, '').trim().match(/(\d{1,3}(?:[.\s]\d{3})*|\d+)(?:[,.](\d{1,2}))?/);
    if (!m) return null;
    var int = m[1].replace(/[.\s]/g, ''), dec = m[2] ? '.' + m[2] : '';
    return parseFloat(int + dec);
  }

  function analyse(raw) {
    var text = norm(raw), low = text.toLowerCase(), out = [];
    var item = function (key, status, label, detail) { out.push({ key: key, status: status, label: label, detail: detail || '' }); };
    var I = S.items;

    // presence of the basics
    var basics = [
      ['employer', /(werkgever|employer|bedrijf|company)\s*[:\-]/i],
      ['worker', /(werknemer|employee|naam werknemer|naam)\s*[:\-]/i],
      ['job', /(functie|functieomschrijving|position|job title|function)\s*[:\-]/i],
      ['start', /(ingangsdatum|startdatum|begindatum|aanvang|start date|commencement|ingaand)/i],
      ['type', /(bepaalde tijd|onbepaalde tijd|fixed[- ]term|indefinite|open[- ]ended|tijdelijk|vast contract)/i],
      ['hours', /(uur per week|uren per week|uur per week|hours per week|hours a week|\d+\s*uur)/i],
      ['notice', /(opzegtermijn|opzeggingstermijn|notice period|notice)/i],
      ['vacation', /(vakantie|vakantiedagen|vakantiegeld|holiday|vacation|leave)/i],
      ['signed', /(handtekening|ondertekend|signature|signed|datum[: ]|date[: ])/i]
    ];
    basics.forEach(function (b) {
      if (has(text, b[1])) item(b[0], 'ok', I[b[0]]);
      else item(b[0], 'check', I[b[0]], S.missing);
    });

    // salary
    var salaryRe = /(bruto|gross)[^\n€]{0,40}?(€\s?[\d.,]+|[\d.]+,\d{2})|(€\s?[\d.,]+|[\d.]+,\d{2})[^\n]{0,30}(bruto|gross|per maand|per month|per uur|per hour|per week)/i;
    var sm = text.match(salaryRe);
    var hourlyFound = null, monthlyFound = null;
    if (sm) {
      var amt = euros(sm[2] || sm[3] || '');
      var ctx = (sm[0] + ' ' + (text.slice(sm.index + sm[0].length, sm.index + sm[0].length + 40))).toLowerCase();
      if (amt) {
        if (/per uur|per hour|\/uur|\/ uur|uurloon|hourly/.test(ctx)) hourlyFound = amt;
        else monthlyFound = amt;
      }
    }
    var hoursPerWeek = null;
    var hm = low.match(/(\d{1,2}(?:[.,]\d)?)\s*(uur|uren|hours)\s*(per|a|\/)\s*(week|wk)/);
    if (hm) hoursPerWeek = parseFloat(hm[1].replace(',', '.'));
    if (hourlyFound !== null) {
      if (hourlyFound >= MIN_HOURLY) item('salary', 'ok', S.salaryOk.replace('{v}', hourlyFound.toFixed(2)));
      else item('salary', 'stop', S.salaryLow.replace('{v}', hourlyFound.toFixed(2)).replace('{m}', MIN_HOURLY.toFixed(2)));
    } else if (monthlyFound !== null) {
      if (hoursPerWeek) {
        var perHour = monthlyFound / (hoursPerWeek * 52 / 12);
        var det = S.salaryHourly.replace('{h}', hoursPerWeek);
        if (perHour >= MIN_HOURLY) item('salary', 'ok', S.salaryOk.replace('{v}', perHour.toFixed(2)), det);
        else item('salary', 'stop', S.salaryLow.replace('{v}', perHour.toFixed(2)).replace('{m}', MIN_HOURLY.toFixed(2)), det);
      } else item('salary', 'check', S.salaryNoHours);
    } else item('salary', 'check', S.salaryUnknown);

    // probation
    var probIdx = low.search(/proeftijd|probation|trial period/);
    if (probIdx >= 0) {
      var near = low.slice(probIdx, probIdx + 160);
      var pm = near.match(/(\d{1,2})\s*(maand|maanden|months?)/) || null;
      var isLong = /onbepaalde|indefinite|open[- ]ended|twee jaar|2 jaar|2 years|two years/.test(low);
      var max = isLong ? 2 : 1;
      if (pm) {
        var p = parseInt(pm[1], 10);
        if (p > max) item('probation', 'stop', S.probLong.replace('{p}', p).replace('{max}', max));
        else item('probation', 'ok', S.probOk.replace('{p}', p));
      } else item('probation', 'check', S.probUnknown);
    }

    // zero-hours / on-call and non-compete
    if (/nul[- ]?uren|oproep|0 uur|zero[- ]hours|on[- ]call|min(imum)?\s*uren|niet gegarandeerd|not guaranteed/i.test(low)) item('zero', 'check', S.zero);
    if (/concurrentiebeding|non[- ]compete|niet[- ]concurreren/i.test(low)) item('nonCompete', 'check', S.nonCompete);

    return out;
  }

  function verdict(items) {
    var reds = items.filter(function (i) { return i.status === 'stop'; }).length;
    var ambers = items.filter(function (i) { return i.status === 'check'; }).length;
    if (reds) return { level: 'stop', text: fmt(S.verdictRed, { n: reds }) };
    if (ambers) return { level: 'check', text: S.verdictAmber };
    return { level: 'ok', text: S.verdictGreen };
  }

  // ---------- UI ----------
  function render(items) {
    var v = verdict(items), box = document.getElementById('cc-result');
    var icon = { ok: '✓', check: '!', stop: '✕' }, label = { ok: S.ok, check: S.check, stop: S.stop };
    var html = '<div class="cc-verdict cc-' + v.level + '" role="status"><strong>' + esc(S.verdict) + ':</strong> ' + esc(v.text) + '</div><ul class="cc-list">';
    items.forEach(function (i) {
      var txt = i.label + (i.detail ? ' — ' + i.detail : '');
      html += '<li class="cc-' + i.status + '"><span class="cc-ico" aria-hidden="true">' + icon[i.status] + '</span><span><b>' + esc(label[i.status]) + ':</b> ' + esc(txt) + '</span></li>';
    });
    html += '</ul>';
    box.innerHTML = html; box.hidden = false;
    box.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  function init() {
    var form = document.getElementById('cc-form'); if (!form) return;
    var file = document.getElementById('cc-file'), paste = document.getElementById('cc-text'), ocr = document.getElementById('cc-ocr'), status = document.getElementById('cc-status');
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var f = file.files && file.files[0];
      var lang = ocr ? ocr.value : 'nld';
      status.textContent = S.reading; status.hidden = false;
      var job = f ? readFile(f, lang) : Promise.resolve(paste.value || '');
      job.then(function (txt) {
        status.hidden = true;
        if (!txt || txt.trim().length < 60) { status.textContent = S.none; status.hidden = false; return; }
        render(analyse(txt));
      }).catch(function () { status.textContent = S.none; status.hidden = false; });
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();

  // exposed for tests
  window.ContractCheck = { analyse: analyse, verdict: verdict };
})();
