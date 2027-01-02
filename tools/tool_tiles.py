"""The one list of tools: home page, tools page, header panel, /links/ and the beroep pages, in AR, NL and EN.

Run:  python3 tools/tool_tiles.py   (rewrites the tool list everywhere)
Add a tool to TILES and EN, and put its Dutch address in one of the GROUPS; colours: blue, green, orange, red.
"""
import re
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# (icon, colour, ar_href, ar_title, ar_sub, nl_href, nl_title, nl_sub, is_new)
TILES = [
    ("<i class=gi-calendar aria-hidden=true></i>", "green", "/calculators/mijn-agenda.html", "مواعيدي 2027", "إيمتى بتنزل الفلوس وآخر المواعيد، بتقويم تليفونك",
     "/nl/calculators/mijn-agenda.html", "Mijn agenda 2027", "Betaaldagen en deadlines in je telefoon", True),
    ("<i class=gi-euro aria-hidden=true></i>", "green", "/calculators/toeslagen-check.html", "شو بيطلعلك من مرتجعات ضريبية؟", "كل المرتجعات الضريبية بمكان واحد: المبلغ بالشهر ومن وين تقدّم",
     "/nl/calculators/toeslagen-check.html", "Welke toeslagen krijg je?", "Alles in één check: bedrag per maand en waar je het aanvraagt", True),
    ("<i class=gi-check aria-hidden=true></i>", "blue", "/niveautest.html", "حدد مستواك بالهولندية", "امتحان لكل المهارات من A1 إلى C1 مع تقرير",
     "/nl/niveautest.html", "Niveautest Nederlands", "Alle vaardigheden, A1 tot C1, met uitslag per onderdeel", False),
    ("<i class=gi-grad aria-hidden=true></i>", "green", "/vaktaal.html", "هولندي المهن", "مصطلحات IT والطب والهندسة مع امتحان",
     "/nl/vaktaal.html", "Vaktaal per beroep", "IT, zorg en bouw: vakwoorden met test", False),
    ("<i class=gi-pen aria-hidden=true></i>", "green", "/taal-oefenen.html", "تدريب الهولندية A1–C1", "كل المهارات، مع شرح سبب كل خطأ",
     "/nl/taal-oefenen.html", "Nederlands oefenen A1–C1", "Alle vaardigheden, met uitleg bij elke fout", False),
    ("<i class=gi-grad aria-hidden=true></i>", "blue", "/careers.html", "خريطة طريق لمهنتك", "طبيب، ممرض، معلم، مدرب قيادة: الخطوات والتكلفة وPDF",
     "/nl/careers.html", "Stappenplan per beroep", "Arts, verpleegkundige, leraar, rijinstructeur: stappen, kosten, pdf", False),
    ("<i class=gi-pen aria-hidden=true></i>", "orange", "/exam-samples.html", "نماذج امتحانات رسمية", "A2 وNT2 وKNM ومدرب القيادة وامتحانات الرعاية",
     "/nl/exam-samples.html", "Officiële oefenexamens", "A2, Nt2, KNM, rijinstructeur en zorg", False),
    ("<i class=gi-check aria-hidden=true></i>", "orange", "/calculators/rijbewijs-omwisselen.html", "رخصتي: تبديل أم امتحان؟", "آخر يوم تقود فيه برخصتك، والتكلفة والخطوات",
     "/nl/calculators/rijbewijs-omwisselen.html", "Rijbewijs: omwisselen of examen?", "Tot welke dag je mag rijden, kosten en stappen", False),
    ("<i class=gi-car aria-hidden=true></i>", "blue", "/calculators/rijschool-vinden.html", "دوّر على مدرّب قيادة", "دورات نظري بالعربي ومدرّبين عملي بمدينتك",
     "/nl/calculators/rijschool-vinden.html", "Rijschool vinden", "Theorie in het Arabisch en instructeurs in je plaats", True),
    ("<i class=gi-home aria-hidden=true></i>", "green", "/organisations.html", "منظمات تساعدك", "UAF وVluchtelingenWerk وغيرها: الدراسة والعمل واللجوء",
     "/nl/organisations.html", "Organisaties die helpen", "UAF, VluchtelingenWerk en meer: studie, werk, asiel", False),
    ("<i class=gi-briefcase aria-hidden=true></i>", "orange", "/calculators/werk-route.html", "طريقك للشغل", "خطوتك الجاية والبرامج والدعم، ورسالة جاهزة بالهولندي",
     "/nl/calculators/werk-route.html", "Route naar werk", "Je volgende stap, programma's en een kant-en-klaar bericht", True),
    ("<i class=gi-briefcase aria-hidden=true></i>", "green", "/vacature-plaatsen.html", "انشر فرصة عمل", "لأصحاب العمل: مجاناً وبدون حساب، للشركات المسجّلة بـ KVK",
     "/nl/vacature-plaatsen.html", "Vacature plaatsen", "Voor werkgevers met een KVK-nummer: gratis, zonder account", True),
    ("<i class=gi-target aria-hidden=true></i>", "blue", "/calculators/programmas-werk.html", "برامج بتوصلك للشغل", "شو بيناسبك وآخر موعد للتسجيل",
     "/nl/calculators/programmas-werk.html", "Werkprogramma's", "Welke passen bij jou en tot wanneer aanmelden", True),
    ("<i class=gi-search aria-hidden=true></i>", "orange", "/calculators/stage-vinden.html", "لاقي ستاج أو Leerbedrijf", "شركات ومشافي معترف فيها قريبة منك ورسالة جاهزة",
     "/nl/calculators/stage-vinden.html", "Stage of leerbedrijf vinden", "Erkende bedrijven en ziekenhuizen in de buurt, met bericht", True),
    ("<i class=gi-list aria-hidden=true></i>", "green", "/mbo-beroepen.html", "كل مهن MBO", "424 مهنة: المستوى والراتب وفرصة الستاج",
     "/nl/mbo-beroepen.html", "Alle mbo-beroepen", "424 opleidingen: niveau, loon en kans op stage", True),
    ("<i class=gi-euro aria-hidden=true></i>", "green", "/calculators/netto-salaris.html", "حاسبة الراتب الصافي", "من bruto إلى netto لـ 2026 و2027",
     "/nl/calculators/netto-salaris.html", "Netto salaris berekenen", "Van bruto naar netto, 2026 en 2027", False),
    ("<i class=gi-calendar aria-hidden=true></i>", "red", "/calculators/bezwaartermijn.html", "مهلة الاعتراض", "تاريخ الرسالة ← آخر يوم للاعتراض",
     "/nl/calculators/bezwaartermijn.html", "Bezwaartermijn berekenen", "Datum brief → laatste dag voor bezwaar", False),
    ("<i class=gi-bolt aria-hidden=true></i>", "orange", "/calculators/energiecontract-vergelijken.html", "أنسب عقد كهربا وغاز", "قارن 20 شركة: الأرخص لاستهلاكك وليش",
     "/nl/calculators/energiecontract-vergelijken.html", "Energiecontract vergelijken", "20 leveranciers: goedkoopste voor jouw verbruik", False),
    ("<i class=gi-health aria-hidden=true></i>", "green", "/calculators/zorgverzekering-2027.html", "أنسب تأمين صحي 2027", "10 أسئلة: أرخص بوليصة بتناسبك وقديش بتوفّر",
     "/nl/calculators/zorgverzekering-2027.html", "Zorgverzekering 2027 kiezen", "10 vragen: goedkoopste passende polis", False),
    ("<i class=gi-euro aria-hidden=true></i>", "blue", "/calculators/maandbudget.html", "مخطط الميزانية الشهرية", "الفائض أو العجز ونصايح للتوفير",
     "/nl/calculators/maandbudget.html", "Maandbudget planner", "Overschot of tekort en bespaartips", False),
    ("<i class=gi-grad aria-hidden=true></i>", "green", "/calculators/studentensoftware.html", "عدّة الطالب", "البرامج اللي بتلزمك لاختصاصك ومن وين تاخدها ببلاش",
     "/nl/calculators/studentensoftware.html", "Studentensoftware per studie", "Welke programma's je nodig hebt en waar gratis", False),
    ("<i class=gi-calendar aria-hidden=true></i>", "blue", "/calculators/schoolvakanties.html", "العطل المدرسية", "العطلة الجاية بمنطقتك وكل المواعيد حتى 2030",
     "/nl/calculators/schoolvakanties.html", "Schoolvakanties", "Volgende vakantie in jouw regio, tot 2030", False),
    ("<i class=gi-euro aria-hidden=true></i>", "orange", "/calculators/stroomprijs-vandaag.html", "أرخص ساعات الكهرباء", "سعر الكهرباء كل ساعة اليوم وبكرا",
     "/nl/calculators/stroomprijs-vandaag.html", "Stroomprijs vandaag", "Goedkoopste uren vandaag en morgen", False),
    ("<i class=gi-home aria-hidden=true></i>", "green", "/calculators/mijn-gemeente.html", "بلديتي", "من رمزك البريدي: البلدية وأقرب محطة وخطة أول 30 يوم",
     "/nl/calculators/mijn-gemeente.html", "Mijn gemeente", "Gemeente, station en eerste 30 dagen", False),
    ("<i class=gi-check aria-hidden=true></i>", "blue", "/calculators/kenteken-check.html", "فحص السيارة", "من رقم اللوحة: الفحص الدوري والعداد قبل الشراء",
     "/nl/calculators/kenteken-check.html", "Kentekencheck", "APK, tellerstand en terugroepacties", False),
    ("<i class=gi-shield aria-hidden=true></i>", "orange", "/calculators/autoverzekering.html", "أرخص تأمين سيارة", "شو بتختار ووين السعر، وقارن عروضك",
     "/nl/calculators/autoverzekering.html", "Goedkoopste autoverzekering", "Welke dekking past en welke offerte wint", False),
    ("<i class=gi-calc aria-hidden=true></i>", "orange", "/calculators/ov-reiskosten.html", "حاسبة المواصلات", "قطار أو باص؟ كم السعر وأي اشتراك يوفّر عليك",
     "/nl/calculators/ov-reiskosten.html", "OV-reiskosten", "Trein of bus? Prijs en voordeligste abonnement", False),
    ("<i class=gi-mail aria-hidden=true></i>", "red", "/beroep/", "رسالة الطعن", "على رفض الإقامة الدائمة — جاهزة للنسخ والإرسال",
     "/nl/beroep/", "Beroepschrift", "Tegen afwijzing asiel onbepaalde tijd", False),
    ("<i class=gi-check aria-hidden=true></i>", "green", "/calculators/contract-check.html", "فاحص عقد العمل", "هل الأجر وفترة المواءمة والبنود سليمة قبل التوقيع؟",
     "/nl/calculators/contract-check.html", "Check arbeidscontract", "Loon, proeftijd en risico's voor je tekent", False),
    ("<i class=gi-mail aria-hidden=true></i>", "orange", "/calculators/brief-ontvangen.html", "وصلتني رسالة", "شو معناها، آخر يوم للرد، ورد جاهز بالهولندي",
     "/nl/calculators/brief-ontvangen.html", "Brief ontvangen", "Betekenis, laatste dag en een antwoordbrief", True),
    ("<i class=gi-mail aria-hidden=true></i>", "green", "/calculators/aanvraag-versturen.html", "ابعت طلبك لـ IND", "رسالة جاهزة لإرسال طلب الإقامة بالبريد الآمن",
     "/nl/calculators/aanvraag-versturen.html", "Aanvraag naar de IND sturen", "Kant-en-klaar bericht voor veilig mailen", True),
    ("<i class=gi-home aria-hidden=true></i>", "orange", "/calculators/permanent-residence-check.html", "فاحص الإقامة والجنسية", "متى تستحق الإقامة الدائمة أو الجنسية؟",
     "/nl/calculators/permanent-residence-check.html", "Check verblijf en naturalisatie", "Wanneer kun je permanent verblijf krijgen?", False),
    ("<i class=gi-health aria-hidden=true></i>", "green", "/calculators/zorgtoeslag.html", "حاسبة zorgtoeslag", "كم المرتجعات الضريبية للتأمين الصحي التي قد تحصل عليها؟",
     "/nl/calculators/zorgtoeslag.html", "Zorgtoeslag berekenen", "Hoeveel zorgtoeslag kun je krijgen?", False),
    ("<i class=gi-child aria-hidden=true></i>", "blue", "/calculators/kindgebonden-budget.html", "حاسبة kindgebonden budget", "تقدير بدل الأطفال الشهري",
     "/nl/calculators/kindgebonden-budget.html", "Kindgebonden budget", "Schat je maandelijkse bedrag", False),
    ("<i class=gi-doc aria-hidden=true></i>", "blue", "/cv.html", "أنشئ سيرتك الذاتية", "CV بالهولندي في 6 خطوات مع ترجمة",
     "/nl/cv.html", "Maak je cv", "Nederlands cv in 6 stappen", False),
    ("<i class=gi-check aria-hidden=true></i>", "blue", "/knm-oefenen.html", "تدريب KNM", "أسئلة عن المجتمع الهولندي مع الشرح",
     "/nl/knm-oefenen.html", "KNM oefenen", "Vragen over de Nederlandse maatschappij", False),
    ("<i class=gi-pen aria-hidden=true></i>", "green", "/templates.html", "نماذج رسائل", "طلب موعد، وثائق، إلغاء اشتراك… بالهولندية",
     "/nl/templates.html", "Voorbeeldbrieven", "Afspraak, documenten, opzeggen en meer", False),
]


# English title / subtitle per tool, keyed by the Dutch href (English pages are used when they exist, else the Dutch page).
EN = {
    "/nl/calculators/mijn-agenda.html": ("My Dutch dates 2027", "Payment days and deadlines in your phone"),
    "/nl/calculators/werk-route.html": ("Route to work", "Your next step, programmes and a ready Dutch message"),
    "/nl/vacature-plaatsen.html": ("Place a vacancy", "For employers with a KVK number: free, no account"),
    "/nl/calculators/programmas-werk.html": ("Work programmes", "Which ones fit you and until when to sign up"),
    "/nl/calculators/toeslagen-check.html": ("Which allowances can you get?", "All in one check: amount per month and where to apply"),
    "/nl/niveautest.html": ("Dutch placement test", "All skills, A1 to C1, result per skill (in Dutch)"),
    "/nl/vaktaal.html": ("Professional Dutch", "IT, medical and civil engineering terms with a test"),
    "/nl/taal-oefenen.html": ("Dutch practice A1–C1", "All skills, every mistake explained (in Dutch)"),
    "/nl/careers.html": ("Career roadmaps", "Doctor, nurse, teacher, driving instructor: steps, costs, PDF"),
    "/nl/exam-samples.html": ("Official practice exams", "A2, NT2, KNM, driving instructor and health care"),
    "/nl/calculators/rijschool-vinden.html": ("Find a driving school", "Theory courses in Arabic and instructors in your town"),
    "/nl/calculators/rijbewijs-omwisselen.html": ("Licence: exchange or exam?", "Your last driving day, the cost and the steps"),
    "/nl/organisations.html": ("Organisations that help", "UAF, VluchtelingenWerk and more: study, work, asylum"),
    "/nl/calculators/netto-salaris.html": ("Net salary calculator", "From gross to net, 2026 and 2027"),
    "/nl/calculators/bezwaartermijn.html": ("Objection deadline", "Letter date → last day to object"),
    "/nl/calculators/stage-vinden.html": ("Find a placement", "Recognised companies and hospitals nearby, with a message"),
    "/nl/mbo-beroepen.html": ("All MBO professions", "424 programmes: level, pay and placement chance"),
    "/nl/calculators/energiecontract-vergelijken.html": ("Compare energy contracts", "20 suppliers: cheapest for your usage, and why"),
    "/nl/calculators/zorgverzekering-2027.html": ("Choose health insurance 2027", "10 questions: the cheapest policy that fits you"),
    "/nl/calculators/maandbudget.html": ("Monthly budget planner", "Surplus or shortfall, with saving tips"),
    "/nl/calculators/studentensoftware.html": ("Student software by study", "Which programs you need and where to get them free"),
    "/nl/calculators/schoolvakanties.html": ("School holidays", "Next holiday in your region, dates up to 2030"),
    "/nl/calculators/stroomprijs-vandaag.html": ("Electricity price today", "Cheapest hours today and tomorrow"),
    "/nl/calculators/mijn-gemeente.html": ("My municipality", "Municipality, station and your first 30 days"),
    "/nl/calculators/autoverzekering.html": ("Cheapest car insurance", "Which cover fits and which quote wins"),
    "/nl/calculators/kenteken-check.html": ("Licence plate check", "MOT (APK), odometer and recalls"),
    "/nl/calculators/ov-reiskosten.html": ("Public transport costs", "Train or bus? Price and cheapest subscription"),
    "/nl/beroep/": ("Appeal letter", "Against refusal of a permanent asylum permit"),
    "/nl/calculators/brief-ontvangen.html": ("I got a letter", "Meaning, last day and a ready Dutch reply"),
    "/nl/calculators/aanvraag-versturen.html": ("Send your IND application", "Ready Dutch message for secure email"),
    "/nl/calculators/permanent-residence-check.html": ("Residence and naturalisation check", "When can you get permanent residence?"),
    "/nl/calculators/contract-check.html": ("Employment contract check", "Wage, probation and risks before you sign"),
    "/nl/calculators/zorgtoeslag.html": ("Healthcare allowance calculator", "How much zorgtoeslag can you get?"),
    "/nl/calculators/kindgebonden-budget.html": ("Child-related budget", "Estimate your monthly amount"),
    "/nl/cv.html": ("Make your CV", "Dutch CV in 6 steps"),
    "/nl/knm-oefenen.html": ("KNM practice", "Questions about Dutch society"),
    "/nl/templates.html": ("Letter templates", "Appointment, documents, cancellations and more"),
}


# (key, icon, (ar, nl, en), Dutch addresses in the order shown). Every tool is in exactly one group.
_C = "/nl/calculators/"
GROUPS = [
    ("money", "gi-euro", ("المال والمرتجعات الضريبية", "Geld en toeslagen", "Money and allowances"),
     [_C + "toeslagen-check.html", _C + "mijn-agenda.html", _C + "zorgtoeslag.html", _C + "kindgebonden-budget.html", _C + "maandbudget.html"]),
    ("work", "gi-briefcase", ("الشغل", "Werk", "Work"),
     [_C + "werk-route.html", _C + "stage-vinden.html", "/nl/mbo-beroepen.html", _C + "programmas-werk.html", _C + "netto-salaris.html", _C + "contract-check.html", "/nl/cv.html", "/nl/careers.html", "/nl/vacature-plaatsen.html"]),
    ("dutch", "gi-grad", ("الهولندي والدراسة", "Nederlands en studie", "Dutch and study"),
     ["/nl/niveautest.html", "/nl/taal-oefenen.html", "/nl/vaktaal.html", "/nl/knm-oefenen.html", "/nl/exam-samples.html", _C + "studentensoftware.html"]),
    ("stay", "gi-id", ("الإقامة والرسائل", "Verblijf en brieven", "Residence and letters"),
     [_C + "brief-ontvangen.html", _C + "permanent-residence-check.html", _C + "aanvraag-versturen.html", _C + "bezwaartermijn.html", "/nl/beroep/", "/nl/templates.html", "/nl/organisations.html"]),
    ("home", "gi-home", ("البيت والعيلة", "Huis en gezin", "Home and family"),
     [_C + "mijn-gemeente.html", _C + "energiecontract-vergelijken.html", _C + "stroomprijs-vandaag.html", _C + "zorgverzekering-2027.html", _C + "schoolvakanties.html"]),
    ("car", "gi-car", ("السيارة والمواصلات", "Auto en ov", "Car and transport"),
     [_C + "rijbewijs-omwisselen.html", _C + "rijschool-vinden.html", _C + "autoverzekering.html", _C + "kenteken-check.html", _C + "ov-reiskosten.html"]),
]
BY = {t[5]: t for t in TILES}
assert sorted(h for g in GROUPS for h in g[3]) == sorted(BY) == sorted(EN), "every tool needs one group and one English text"
LANG = ("ar", "nl", "en")

# Arabic home page only: the study explorer that app.js opens on the same page.
STUDY = [("compass", "pathway", "مخطط المسار الدراسي"), ("list", "levels", "مستويات التعليم"), ("scale", "compare", "قارن مسارين"), ("refresh", "transitions", "الانتقال بين المستويات"),
         ("pen", "exams", "امتحانات القبول"), ("euro", "salaries", "الرواتب حسب المهنة")]


def en_href(nl_href: str) -> str:
    """English page when it exists, else the Dutch one."""
    en = "/en/" + nl_href[len("/nl/"):]
    p = ROOT / (en.lstrip("/") + ("index.html" if en.endswith("/") else ""))
    return en if p.exists() else nl_href


def tile_texts(lang, tile):
    _, _, ah, at, asub, nh, nt, nsub, _ = tile
    if lang == "ar":
        return ah, at, asub
    if lang == "nl":
        return nh, nt, nsub
    return (en_href(nh), *EN[nh])


def tiles_html(lang: str, current: str = "") -> str:
    """Tools page: every group. With `current` (the page we are on): only the other tools of its group."""
    new_label = {"ar": "جديد", "nl": "Nieuw", "en": "New"}[lang]
    label = {"ar": "الأدوات", "nl": "Hulpmiddelen", "en": "Tools"}[lang]
    out = []
    for key, gico, names, hrefs in GROUPS:
        rows = [(BY[h], *tile_texts(lang, BY[h])) for h in hrefs]
        if current and current not in [r[1] for r in rows]:
            continue
        cards = "".join(
            f'<a class="tt-card tt-{t[1]}" href="{href}">{f"""<span class="tt-new">{new_label}</span>""" if t[8] else ""}<span class="tt-ico" aria-hidden="true">{t[0]}</span>'
            f'<strong>{title}</strong><span class="tt-sub">{sub}</span></a>' for t, href, title, sub in rows if href != current)
        head = "" if current else f'<h2 id="g-{key}"><i class="{gico}" aria-hidden="true"></i> {names[LANG.index(lang)]}</h2>'
        out.append(f'{head}<div class="tt-grid">{cards}</div>')
    return f'<nav class="tool-tiles" aria-label="{label}">{"".join(out)}</nav>'


def home_html(lang: str) -> str:
    """Home page: the same groups, icon and title only."""
    out = []
    for key, gico, names, hrefs in GROUPS:
        items = "".join(f'<li><a class="hm-t hm-t-{BY[h][1]}" href="{tile_texts(lang, BY[h])[0]}">{BY[h][0]}<strong>{tile_texts(lang, BY[h])[1]}</strong></a></li>' for h in hrefs)
        out.append(f'<h3>{names[LANG.index(lang)]}</h3><ul class="hm-ts" role="list">{items}</ul>')
    if lang == "ar":
        items = "".join(f'<li><a class="hm-t hm-t-blue" href="#{p}" data-page="{p}"><i class=gi-{i} aria-hidden=true></i><strong>{t}</strong></a></li>' for i, p, t in STUDY)
        out.append(f'<h3>نظام التعليم الهولندي</h3><ul class="hm-ts" role="list">{items}</ul>')
    return "".join(out)


def update_home(path: Path, lang: str) -> None:
    s = path.read_text(encoding="utf-8")
    s, n = re.subn(r"<!--tools-->.*?<!--/tools-->", lambda m: "<!--tools-->" + home_html(lang) + "<!--/tools-->", s, flags=re.S)
    assert n == 1, f"tools markers missing in {path}"
    path.write_text(s, encoding="utf-8")
    print("updated", path.relative_to(ROOT))


CSS_LINK = '<link rel="stylesheet" href="/assets/tool-tiles.css?v=4">'


def update_tools_page(path: Path, lang: str, current: str = "") -> None:
    s = path.read_text(encoding="utf-8")
    block = tiles_html(lang, current)
    s, n = re.subn(r'<nav class="(?:tool-nav|tool-tiles)"[^>]*>.*?</nav>', lambda m: block, s, count=1, flags=re.S)
    assert n == 1, f"no tool nav found in {path}"
    if "tool-tiles.css" not in s:
        s = s.replace('<link rel="stylesheet" href="/assets/tools.css?v=1">', '<link rel="stylesheet" href="/assets/tools.css?v=1">' + CSS_LINK, 1)
        assert "tool-tiles.css" in s, f"tools.css link not found in {path}"
    s = re.sub(r"/assets/tool-tiles\.css\?v=\d+", "/assets/tool-tiles.css?v=4", s)
    path.write_text(s, encoding="utf-8")
    print("updated", path.relative_to(ROOT))


def write_menu_json() -> None:
    """assets/tools-menu.json feeds the header 'Tools' panel (assets/tools-menu.js)."""
    import json
    rows = []
    for key, gico, names, hrefs in GROUPS:
        for h in hrefs:
            t = BY[h]
            rows.append({"i": re.search(r"gi-[a-z]+", t[0]).group(0), "c": t[1], "new": t[8], "g": list(names),
                         **{lang: list(tile_texts(lang, t)) for lang in LANG}})
    (ROOT / "assets/tools-menu.json").write_text(json.dumps(rows, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print("updated assets/tools-menu.json", len(rows))


if __name__ == "__main__":
    import own_head
    own_head.main()
    write_menu_json()
    runpy.run_path(str(ROOT / ".github/scripts/build_links_page.py"))
    for lang, folder in (("ar", ROOT), ("nl", ROOT / "nl"), ("en", ROOT / "en")):
        update_tools_page(folder / "tools.html", lang)
        update_home(folder / "index.html", lang)
        if (folder / "beroep/index.html").exists():
            update_tools_page(folder / "beroep/index.html", lang, ("" if lang == "ar" else "/" + lang) + "/beroep/")
