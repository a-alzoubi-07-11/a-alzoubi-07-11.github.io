"""Build /collaborate.html (+nl, +en): how organisations, employers and schools can work with the site.
Run: python3 tools/pages/make_collaborate.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_page import page  # noqa: E402

T = {
 'ar': dict(title='التعاون مع دليل هولندا: بلديات ومنظمات وجهات عمل ومدارس', h1='تعاون معنا',
  desc='كيف تتعاون منظمة أو جهة عمل أو معهد مع دليل هولندا: تصحيح معلومات، إضافة خدمة، توجيه طلاب، أو عرض عمل، وفق قواعد واضحة ودون التأثير على المصادر الرسمية.',
  sum='موقع مستقل يخدم القادمين الجدد والمهتمين بالدراسة والعمل في هولندا. نرحّب بالتعاون الذي يفيد القارئ، بقواعد ثابتة مكتوبة هنا.',
  who=[('بلدية أو جهة حكومية', 'نشرح معلوماتكم المنشورة للقادمين الجدد بعربية بسيطة ومجاناً، ونضع رابط صفحتكم الأصلية. نحتاج شخصاً واحداً للتواصل يؤكد لنا صحة المعلومات. لا نطلب عقداً ولا مبلغاً، ولا ننشر شيئاً باسمكم دون موافقتكم المكتوبة. <a href="/about.html">من يقف وراء الموقع؟</a>'),
       ('منظمة غير ربحية أو جهة خدمات', 'نعرّف بخدماتك في <a href="/organisations.html">دليل المنظمات</a> بمعلومات من موقعك الرسمي ونذكر تاريخ قراءتها. ترسل لنا تصحيحاً أو تحديثاً فنراجعه. ويمكنك <a href="/koppelen.html">عرض شروحاتنا في موقعك مجاناً</a>.'),
       ('جهة عمل أو برنامج تدريب', 'أرسل اسم الجهة والرابط الرسمي ووصف الوظيفة أو التدريب بوضوح. لا ننشر عرضاً بلا اسم جهة حقيقية ورابط يمكن التحقق منه. وإذا عندك ملف وظائف (JSON أو XML أو RSS)، <a href="/koppelen.html#vacatures">اربطه مباشرة</a>.'),
       ('جامعة أو معهد أو مدرسة مهنية', 'ندرج برامجك ومدتها وشروطها من صفحاتك الرسمية، ونوجّه الطلاب المناسبين لهم إلى الرابط المباشر.'),
       ('مكتب خدمات (ترجمة، محاسبة، دورات)', 'عبر <a href="/partners.html">صفحة الشركاء</a>، وهي إعلانات موضّحة بوضوح.')],
  rules_h='قواعدنا', rules=['كل عرض يُنشر بموافقة مكتوبة من الجهة.', 'العروض المدفوعة موسومة كإعلان، ولا يتغير ترتيب أي توصية بسبب عمولة أو مقابل.', 'لا ننشر رقماً أو تجربة أو تقييماً دون مصدر رسمي أو موافقة صاحبها المكتوبة.', 'لا نطلب بياناتك الحساسة ولا نبيع بياناتك.'],
  exp_h='شارك تجربتك الحقيقية', exp='إن مررت بإجراء (UAF أو IND أو DUO أو تقييم شهادة) وتريد أن تساعد غيرك، أرسل لنا تجربتك. ننشرها فقط <strong>بموافقتك المكتوبة</strong> وبالاسم الأول أو دون اسم إن أردت، ونراجعها مع المصدر الرسمي. لا ننشر تجارب مخترعة.',
  cta_h='ابدأ الآن', cta='أرسل رسالتك عبر <a class="btn" href="/contact.html">صفحة التواصل</a> واختر «تعاون». تفتح رسالة جاهزة في بريدك، وتراجعها وترسلها بنفسك.', home='الرئيسية', cur='التعاون'),
 'nl': dict(title='Samenwerken met Gids Nederland: gemeenten, organisaties, werkgevers en scholen', h1='Werk met ons samen',
  desc='Hoe een organisatie, werkgever of opleiding kan samenwerken met Gids Nederland: informatie corrigeren, een dienst toevoegen, studenten wijzen op een programma of een vacature delen, met duidelijke regels.',
  sum='Een onafhankelijke site voor nieuwkomers die willen studeren en werken in Nederland. We staan open voor samenwerking die de lezer helpt, met vaste regels die hier staan.',
  who=[('Gemeente of overheidsorganisatie', 'We leggen uw bestaande informatie voor nieuwkomers kosteloos uit in eenvoudig Arabisch, met een link naar uw eigen pagina. We zoeken alleen een contactpersoon die kan bevestigen of de uitleg klopt. We vragen geen contract en geen geld, en plaatsen niets namens u zonder uw schriftelijke akkoord. <a href="/nl/about.html">Wie maakt deze site?</a>'),
       ('Non-profit of dienstverlener', 'We beschrijven je diensten in het <a href="/nl/organisations.html">organisatieoverzicht</a> met informatie van je eigen site en de leesdatum. Stuur een correctie of update, dan controleren we die. Je kunt <a href="/nl/koppelen.html">onze uitleg gratis op je eigen site tonen</a>.'),
       ('Werkgever of trainingsprogramma', 'Stuur de naam van de organisatie, de officiële link en een duidelijke beschrijving van de vacature of training. We plaatsen niets zonder echte organisatie en controleerbare link. Heb je een vacaturefeed (JSON, XML of RSS)? <a href="/nl/koppelen.html#vacatures">Koppel die direct</a>.'),
       ('Universiteit, hogeschool of vakschool', 'We nemen je programma’s, duur en voorwaarden op van je officiële pagina’s en verwijzen passende studenten direct door.'),
       ('Dienstverlener (vertaling, boekhouding, cursussen)', 'Via de <a href="/nl/partners.html">partnerspagina</a>, als duidelijk gemarkeerde advertentie.')],
  rules_h='Onze regels', rules=['Elke aanbieding verschijnt alleen met schriftelijke toestemming van de organisatie.', 'Betaalde aanbiedingen zijn als advertentie gemarkeerd en de volgorde van een aanbeveling verandert nooit door een vergoeding.', 'We publiceren geen cijfer, ervaring of beoordeling zonder officiële bron of schriftelijke toestemming van de persoon.', 'We vragen geen gevoelige gegevens en verkopen geen gegevens.'],
  exp_h='Deel je echte ervaring', exp='Heb je een procedure doorlopen (UAF, IND, DUO of diplomawaardering) en wil je anderen helpen? Stuur je ervaring. We publiceren die alleen <strong>met je schriftelijke toestemming</strong>, met voornaam of anoniem, en controleren haar met de officiële bron. We verzinnen geen ervaringen.',
  cta_h='Begin nu', cta='Stuur je bericht via de <a class="btn" href="/nl/contact.html">contactpagina</a> en kies “samenwerking”. Er opent een kant-en-klaar bericht in je mail, dat je zelf controleert en verstuurt.', home='Home', cur='Samenwerken'),
 'en': dict(title='Work with Gids Nederland: municipalities, organisations, employers and schools', h1='Work with us',
  desc='How an organisation, employer or school can work with Gids Nederland: correct information, add a service, point students to a programme or share a vacancy, under clear rules.',
  sum='An independent site for newcomers who want to study and work in the Netherlands. We welcome cooperation that helps the reader, under the fixed rules written here.',
  who=[('Municipality or public body', 'We explain your existing information for newcomers in plain Arabic, free of charge, with a link to your own page. We only need one contact person who can confirm that the explanation is correct. We ask for no contract and no money, and publish nothing on your behalf without your written approval. <a href="/en/about.html">Who makes this site?</a>'),
       ('Non-profit or service provider', 'We describe your services in the <a href="/en/organisations.html">organisations directory</a> using information from your own site and the date we read it. Send a correction or update and we will check it. You can also <a href="/en/koppelen.html">show our guides on your own site for free</a>.'),
       ('Employer or training programme', 'Send the organisation’s name, the official link and a clear description of the vacancy or training. We do not publish anything without a real organisation and a verifiable link. Do you have a vacancy feed (JSON, XML or RSS)? <a href="/en/koppelen.html#vacatures">Connect it directly</a>.'),
       ('University, college or vocational school', 'We list your programmes, length and conditions from your official pages and point suitable students straight to them.'),
       ('Service business (translation, accounting, courses)', 'Through the <a href="/en/partners.html">partners page</a>, as a clearly marked advertisement.')],
  rules_h='Our rules', rules=['Every offer is published only with the organisation’s written approval.', 'Paid offers are marked as advertising, and the order of a recommendation never changes because of a commission or payment.', 'We publish no number, experience or review without an official source or the person’s written consent.', 'We do not ask for sensitive data and never sell data.'],
  exp_h='Share your real experience', exp='If you went through a procedure (UAF, IND, DUO or diploma evaluation) and want to help others, send us your experience. We publish it only <strong>with your written consent</strong>, with a first name or anonymously, and check it against the official source. We never invent experiences.',
  cta_h='Start now', cta='Send your message through the <a class="btn" href="/en/contact.html">contact page</a> and choose “cooperation”. A ready-made message opens in your email, which you check and send yourself.', home='Home', cur='Cooperation'),
}

def build(lang):
    L = T[lang]; home = {'ar': '/', 'nl': '/nl/', 'en': '/en/'}[lang]
    who = ''.join(f'<section class="tool-section"><h2>{h}</h2><p>{p}</p></section>' for h, p in L['who'])
    rules = ''.join(f'<li>{r}</li>' for r in L['rules'])
    return (f'<main id="content" class="wrap"><nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="{home}"><span>{L["home"]}</span></a></li>'
            f'<li aria-current="page"><span>{L["cur"]}</span></li></ol></nav><article class="reader"><h1><span>{L["h1"]}</span></h1>'
            f'<p class="summary"><span>{L["sum"]}</span></p>{who}<section class="tool-section"><h2>{L["rules_h"]}</h2><ul>{rules}</ul></section>'
            f'<section class="tool-section"><h2>{L["exp_h"]}</h2><p>{L["exp"]}</p></section><section class="tool-section"><h2>{L["cta_h"]}</h2><p>{L["cta"]}</p></section></article></main>')

if __name__ == '__main__':
    for lang, path, twin in (('ar', 'collaborate.html', 'nl/collaborate.html'), ('nl', 'nl/collaborate.html', 'collaborate.html'), ('en', 'en/collaborate.html', 'collaborate.html')):
        L = T[lang]
        print(page(lang=lang, path=path, twin=twin, title=L['title'], desc=L['desc'], main=build(lang), head_extra='<link rel="stylesheet" href="/assets/tools.css?v=1">'))
