"""Build the employment contract checker pages (AR + NL).

Run: python3 tools/pages/make_contract_check.py
Logic and result texts live in assets/contract-check.js. The rule values there (probation limits, minimum wage)
must match the sources listed below. Checked on 22 December 2026.
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import make_kindgebondenbudget as k  # noqa: E402

SLUG = 'contract-check'
AR_PATH = f'calculators/{SLUG}.html'
NL_PATH = f'nl/calculators/{SLUG}.html'
k.HEAD = ('<link rel="stylesheet" href="/assets/tools.css?v=1"><link rel="stylesheet" href="/assets/contract-check.css?v=1">'
          '<script src="/assets/contract-check.js?v=2" defer></script>')
k.SOURCES = [
    ('Rijksoverheid · Hoelang duurt mijn proeftijd?', 'https://www.rijksoverheid.nl/documenten/vraag-en-antwoord/arbeidsovereenkomst-en-cao/hoelang-duurt-een-proeftijd'),
    ('Rijksoverheid · Bedragen minimumloon 2026', 'https://www.rijksoverheid.nl/themas/werk/minimumloon/bedragen-minimumloon/bedragen-minimumloon-2026'),
]
# build() puts a default calculator form before the body; this tool has its own, so disable it.
k.form = lambda L: ''
# The publisher line required by the site rules (no mention of AI on public pages).
k.AI = {
    'ar': 'مراجعة الناشر أحمد الزعبي، والأرقام مأخوذة من المصادر الرسمية المذكورة في الصفحة.',
    'nl': 'Redactionele controle door uitgever Ahmad Alzoubi. De cijfers komen uit de officiële bronnen die op deze pagina staan.',
}

FORM_AR = '''
<form id="cc-form" class="cc-form" novalidate>
  <p class="cc-privacy">لا نرسل العقد لأي مكان ولا نحفظه. كل شيء يحدث في متصفحك.</p>
  <div class="cc-field">
    <label for="cc-file">ملف العقد (PDF أو صورة أو ملف نصي)</label>
    <input id="cc-file" type="file" accept="application/pdf,image/png,image/jpeg,image/webp,.txt,text/plain">
  </div>
  <div class="cc-field">
    <label for="cc-ocr">لغة العقد (للصور فقط)</label>
    <select id="cc-ocr"><option value="nld" selected>هولندي</option><option value="eng">English</option><option value="ara">العربية</option></select>
  </div>
  <div class="cc-field">
    <label for="cc-text">أو الصق نص العقد هنا</label>
    <textarea id="cc-text" rows="6" placeholder="الصق النص كما هو في العقد"></textarea>
  </div>
  <button class="cc-btn" type="submit">افحص العقد</button>
  <p id="cc-status" class="cc-status" role="status" hidden></p>
</form>
<div id="cc-result" class="cc-result" hidden></div>
'''

FORM_NL = '''
<form id="cc-form" class="cc-form" novalidate>
  <p class="cc-privacy">We sturen het contract nergens naartoe en slaan het niet op. Alles gebeurt in je browser.</p>
  <div class="cc-field">
    <label for="cc-file">Contract (PDF, foto of tekstbestand)</label>
    <input id="cc-file" type="file" accept="application/pdf,image/png,image/jpeg,image/webp,.txt,text/plain">
  </div>
  <div class="cc-field">
    <label for="cc-ocr">Taal van het contract (alleen voor foto's)</label>
    <select id="cc-ocr"><option value="nld" selected>Nederlands</option><option value="eng">English</option><option value="ara">العربية</option></select>
  </div>
  <div class="cc-field">
    <label for="cc-text">Of plak de tekst van het contract hier</label>
    <textarea id="cc-text" rows="6" placeholder="Plak de tekst zoals die in het contract staat"></textarea>
  </div>
  <button class="cc-btn" type="submit">Controleer contract</button>
  <p id="cc-status" class="cc-status" role="status" hidden></p>
</form>
<div id="cc-result" class="cc-result" hidden></div>
'''

AR_BODY = f'''
<section class="cc-top">{FORM_AR}</section>
<section><h2>ماذا يفحص؟</h2>
<ul class="cc-checks">
<li><b>الأجر</b>: هل الأجر الإجمالي فوق الحد الأدنى؟ للبالغين 21 سنة وأكثر، الحد <b>15.29 يورو بالساعة</b> من 1 يناير 2027 (كان 14.99).</li>
<li><b>فترة المواءمة (proeftijd)</b>: <b>شهر</b> للعقد المحدد من 6 أشهر إلى أقل من سنتين أو المحدد بلا تاريخ نهاية، و<b>شهران</b> للعقد غير المحدد أو المحدد سنتين فأكثر. العقد المحدد 6 أشهر أو أقل لا يجوز فيه أي فترة مواءمة.</li>
<li><b>البيانات الأساسية</b>: اسم صاحب العمل، والمسمى، وتاريخ البداية، ونوع العقد، والساعات، والإشعار، والإجازة، والتوقيع.</li>
<li><b>ساعات غير مضمونة</b> وشرط <b>منع المنافسة</b>: إشارات تحتاج سؤالاً قبل التوقيع.</li>
</ul>
</section>
<section><h2>هذه الأداة لا تقرر</h2>
<p>الفاحص يبحث عن إشارات في النص فقط. لا يقرر قانونياً ولا يقرر IND أو البلدية. للرأي القانوني تواصل مع <a href="https://www.juridischloket.nl/" rel="noopener">Juridisch Loket</a>.</p>
</section>
'''

NL_BODY = f'''
<section class="cc-top">{FORM_NL}</section>
<section><h2>Wat controleert de check?</h2>
<ul class="cc-checks">
<li><b>Loon</b>: ligt het bruto loon boven het minimumloon? Voor 21 jaar en ouder is dat <b>€ 15,29 per uur</b> vanaf 1 januari 2027 (was € 14,99).</li>
<li><b>Proeftijd</b>: <b>1 maand</b> bij een tijdelijk contract van meer dan 6 maanden en korter dan 2 jaar, of zonder einddatum. <b>2 maanden</b> bij een vast dienstverband of een tijdelijk contract van 2 jaar of langer. Bij een tijdelijk contract van 6 maanden of korter mag geen proeftijd worden afgesproken.</li>
<li><b>Basisgegevens</b>: werkgever, functie, begindatum, soort contract, uren, opzegtermijn, vakantie en handtekening.</li>
<li><b>Niet-gegarandeerde uren</b> en een <b>concurrentiebeding</b>: signalen om te bespreken voordat je tekent.</li>
</ul>
</section>
<section><h2>Wat deze check niet doet</h2>
<p>De check zoekt naar signalen in de tekst. Het is geen juridisch oordeel en geen besluit van de IND of de gemeente. Voor advies: <a href="https://www.juridischloket.nl/" rel="noopener">Juridisch Loket</a>.</p>
</section>
'''

AR_FAQ = [
    ('هل يرى أحد عقدي؟', 'لا. كل شيء يُحسب في متصفحك، ولا يُرسل ولا يُحفظ.'),
    ('لماذا قد لا تُقرأ الصورة جيداً؟', 'القراءة تعتمد على وضوح الصورة. صوّر الصفحة بضوء جيد ومستقيمة، أو ارفع ملف PDF، أو الصق النص.'),
    ('هل الفحص يعني أن IND سيقبل الإقامة؟', 'لا. الإقامة تعتمد على دخلك الكامل وشروط أخرى، والقرار لـ IND وحده.'),
]
NL_FAQ = [
    ('Ziet iemand mijn contract?', 'Nee. Alles wordt in je browser berekend. Er wordt niets verstuurd of opgeslagen.'),
    ('Waarom wordt een foto soms niet goed gelezen?', 'Het lezen hangt af van de helderheid van de foto. Fotografeer de pagina recht en met goed licht, upload een pdf, of plak de tekst.'),
    ('Betekent een goede uitslag dat de IND mijn verblijf accepteert?', 'Nee. Verblijf hangt af van je totale inkomen en andere voorwaarden. Alleen de IND beslist.'),
]

AR = dict(lang='ar', home='/', home_t='الرئيسية', tools='/tools.html', tools_t='أدوات عملية للحياة في هولندا',
    title='فاحص عقد العمل',
    page_title='فاحص عقد العمل: هل فيه إشارات تحتاج انتباهك قبل التوقيع؟',
    desc='أداة مجانية بالعربية: ارفع عقد العمل أو الصق نصه، وتتحقق من الأجر مقابل الحد الأدنى، وفترة المواءمة، والبيانات الناقصة. كل شيء يحدث في متصفحك.',
    summary='ارفع عقدك أو الصق نصه. <b>النتيجة تظهر فوراً</b>: الإشارات الحمراء أولاً، ثم النقاط التي تحتاج سؤالاً. لا يُرسل العقد ولا يُحفظ.',
    how_h='كيف يعمل الفحص؟',
    how='يقرأ النص على جهازك، ثم يبحث عن الأجر وفترة المواءمة والبيانات الأساسية وبنود الخطر. كل قاعدة مذكورة مع مصدرها أدناه.',
    form_h='افحص عقدك',
    noscript='الفاحص يحتاج JavaScript. اقرأ القواعد في الأقسام أدناه.',
    f_abroad='', f_kb='', f_partner='', f_a='', f_assets='', f_b='', f_c='', f_income='', btn='افحص العقد', after='',
    F={})
NL = dict(lang='nl', home='/nl/', home_t='Home', tools='/nl/tools.html', tools_t='Praktische hulpmiddelen voor Nederland',
    title='Check arbeidscontract',
    page_title='Check arbeidscontract: zijn er signalen die je moet zien voordat je tekent?',
    desc='Gratis check: upload je arbeidscontract of plak de tekst. De check vergelijkt het loon met het minimumloon, de proeftijd en de basisgegevens. Alles gebeurt in je browser.',
    summary='Upload je contract of plak de tekst. <b>De uitslag verschijnt meteen</b>: eerst de rode signalen, daarna de punten om na te vragen. Het contract wordt niet verstuurd of opgeslagen.',
    how_h='Hoe werkt de check?',
    how='De tekst wordt op jouw apparaat gelezen. Daarna zoekt de check naar loon, proeftijd en de basisgegevens, en naar risicoclausules. Elke regel staat met de bron eronder.',
    form_h='Controleer je contract',
    noscript='De check heeft JavaScript nodig. Lees de regels in de secties hieronder.',
    f_abroad='', f_kb='', f_partner='', f_a='', f_assets='', f_b='', f_c='', f_income='', btn='Controleer contract', after='',
    F={})

if __name__ == '__main__':
    print(k.build(AR, AR_BODY, AR_FAQ, AR_PATH, NL_PATH))
    print(k.build(NL, NL_BODY, NL_FAQ, NL_PATH, AR_PATH))
