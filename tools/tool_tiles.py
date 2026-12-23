"""Tool tiles shown on /tools.html, /nl/tools.html and the beroep pages.

Run:  python3 tools/tool_tiles.py   (rewrites the tile block in both tools pages)
Edit TILES to add or reorder a tool; colours: blue, green, orange, red.
"""
import re
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# (icon, colour, ar_href, ar_title, ar_sub, nl_href, nl_title, nl_sub, is_new)
TILES = [
    ("<i class=gi-check aria-hidden=true></i>", "blue", "/niveautest.html", "حدد مستواك بالهولندية", "امتحان لكل المهارات من A1 إلى C1 مع تقرير",
     "/nl/niveautest.html", "Niveautest Nederlands", "Alle vaardigheden, A1 tot C1, met uitslag per onderdeel", True),
    ("<i class=gi-grad aria-hidden=true></i>", "green", "/vaktaal.html", "هولندي المهن", "مصطلحات IT والطب والهندسة مع امتحان",
     "/nl/vaktaal.html", "Vaktaal per beroep", "IT, zorg en bouw: vakwoorden met test", True),
    ("<i class=gi-pen aria-hidden=true></i>", "green", "/taal-oefenen.html", "تدريب الهولندية A1–C1", "كل المهارات، مع شرح سبب كل خطأ",
     "/nl/taal-oefenen.html", "Nederlands oefenen A1–C1", "Alle vaardigheden, met uitleg bij elke fout", False),
    ("<i class=gi-grad aria-hidden=true></i>", "blue", "/careers.html", "خريطة طريق لمهنتك", "طبيب، ممرض، معلم، مدرب قيادة: الخطوات والتكلفة وPDF",
     "/nl/careers.html", "Stappenplan per beroep", "Arts, verpleegkundige, leraar, rijinstructeur: stappen, kosten, pdf", True),
    ("<i class=gi-pen aria-hidden=true></i>", "orange", "/exam-samples.html", "نماذج امتحانات رسمية", "A2 وNT2 وKNM ومدرب القيادة وامتحانات الرعاية",
     "/nl/exam-samples.html", "Officiële oefenexamens", "A2, Nt2, KNM, rijinstructeur en zorg", False),
    ("<i class=gi-check aria-hidden=true></i>", "orange", "/calculators/rijbewijs-omwisselen.html", "رخصتي: تبديل أم امتحان؟", "آخر يوم تقود فيه برخصتك، والتكلفة والخطوات",
     "/nl/calculators/rijbewijs-omwisselen.html", "Rijbewijs: omwisselen of examen?", "Tot welke dag je mag rijden, kosten en stappen", False),
    ("<i class=gi-home aria-hidden=true></i>", "green", "/organisations.html", "منظمات تساعدك", "UAF وVluchtelingenWerk وغيرها: الدراسة والعمل واللجوء",
     "/nl/organisations.html", "Organisaties die helpen", "UAF, VluchtelingenWerk en meer: studie, werk, asiel", False),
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
    ("<i class=gi-calc aria-hidden=true></i>", "orange", "/calculators/ov-reiskosten.html", "حاسبة المواصلات", "قطار أو باص؟ كم السعر وأي اشتراك يوفّر عليك",
     "/nl/calculators/ov-reiskosten.html", "OV-reiskosten", "Trein of bus? Prijs en voordeligste abonnement", False),
    ("<i class=gi-mail aria-hidden=true></i>", "red", "/beroep/", "رسالة الطعن", "على رفض الإقامة الدائمة — جاهزة للنسخ والإرسال",
     "/nl/beroep/", "Beroepschrift", "Tegen afwijzing asiel onbepaalde tijd", False),
    ("<i class=gi-check aria-hidden=true></i>", "green", "/calculators/contract-check.html", "فاحص عقد العمل", "هل الأجر وفترة المواءمة والبنود سليمة قبل التوقيع؟",
     "/nl/calculators/contract-check.html", "Check arbeidscontract", "Loon, proeftijd en risico's voor je tekent", False),
    ("<i class=gi-home aria-hidden=true></i>", "orange", "/calculators/permanent-residence-check.html", "فاحص الإقامة والجنسية", "متى تستحق الإقامة الدائمة أو الجنسية؟",
     "/nl/calculators/permanent-residence-check.html", "Check verblijf en naturalisatie", "Wanneer kun je permanent verblijf krijgen?", False),
    ("<i class=gi-health aria-hidden=true></i>", "green", "/calculators/zorgtoeslag.html", "حاسبة zorgtoeslag", "كم بدل التأمين الصحي الذي قد تحصل عليه؟",
     "/nl/calculators/zorgtoeslag.html", "Zorgtoeslag berekenen", "Hoeveel zorgtoeslag kun je krijgen?", False),
    ("<i class=gi-child aria-hidden=true></i>", "blue", "/calculators/kindgebonden-budget.html", "حاسبة kindgebonden budget", "تقدير بدل الأطفال الشهري",
     "/nl/calculators/kindgebonden-budget.html", "Kindgebonden budget", "Schat je maandelijkse bedrag", False),
    ("<i class=gi-doc aria-hidden=true></i>", "blue", "/cv.html", "أنشئ سيرتك الذاتية", "CV بالهولندي في 6 خطوات مع ترجمة",
     "/nl/cv.html", "Maak je cv", "Nederlands cv in 6 stappen", False),
    ("<i class=gi-check aria-hidden=true></i>", "blue", "/knm-oefenen.html", "تدريب KNM", "أسئلة عن المجتمع الهولندي مع الشرح",
     "/nl/knm-oefenen.html", "KNM oefenen", "Vragen over de Nederlandse maatschappij", False),
    ("<i class=gi-pen aria-hidden=true></i>", "green", "/templates.html", "نماذج رسائل", "طلب موعد، وثائق، إلغاء اشتراك… بالهولندية",
     "/nl/templates.html", "Voorbeeldbrieven", "Afspraak, documenten, opzeggen en meer", False),
    ("<i class=gi-euro aria-hidden=true></i>", "green", "#salary", "تقدير الراتب", "من bruto إلى netto",
     "#salary", "Salarisindicatie", "Van bruto naar netto", False),
    ("<i class=gi-check aria-hidden=true></i>", "orange", "#checklist", "خطوات البداية", "قائمة أول الإجراءات في هولندا",
     "#checklist", "Eerste stappen", "Checklist voor nieuwkomers", False),
    ("<i class=gi-calc aria-hidden=true></i>", "red", "#budget", "ميزانيتي", "نظّم دخلك ومصاريفك الشهرية",
     "#budget", "Mijn budget", "Inkomsten en uitgaven per maand", False),
    ("<i class=gi-grad aria-hidden=true></i>", "blue", "#routes", "مسارات التعليم", "قارن بين MBO وHBO وWO",
     "#routes", "Onderwijsroutes", "MBO, HBO en WO vergelijken", False),
]


# English title / subtitle per tool, keyed by the Dutch href (English pages are used when they exist, else the Dutch page).
EN = {
    "/nl/niveautest.html": ("Dutch placement test", "All skills, A1 to C1, result per skill (in Dutch)"),
    "/nl/vaktaal.html": ("Professional Dutch", "IT, medical and civil engineering terms with a test"),
    "/nl/taal-oefenen.html": ("Dutch practice A1–C1", "All skills, every mistake explained (in Dutch)"),
    "/nl/careers.html": ("Career roadmaps", "Doctor, nurse, teacher, driving instructor: steps, costs, PDF"),
    "/nl/exam-samples.html": ("Official practice exams", "A2, NT2, KNM, driving instructor and health care"),
    "/nl/calculators/rijbewijs-omwisselen.html": ("Licence: exchange or exam?", "Your last driving day, the cost and the steps"),
    "/nl/organisations.html": ("Organisations that help", "UAF, VluchtelingenWerk and more: study, work, asylum"),
    "/nl/calculators/netto-salaris.html": ("Net salary calculator", "From gross to net, 2026 and 2027"),
    "/nl/calculators/bezwaartermijn.html": ("Objection deadline", "Letter date → last day to object"),
    "/nl/calculators/energiecontract-vergelijken.html": ("Compare energy contracts", "20 suppliers: cheapest for your usage, and why"),
    "/nl/calculators/zorgverzekering-2027.html": ("Choose health insurance 2027", "10 questions: the cheapest policy that fits you"),
    "/nl/calculators/maandbudget.html": ("Monthly budget planner", "Surplus or shortfall, with saving tips"),
    "/nl/calculators/studentensoftware.html": ("Student software by study", "Which programs you need and where to get them free"),
    "/nl/calculators/schoolvakanties.html": ("School holidays", "Next holiday in your region, dates up to 2030"),
    "/nl/calculators/stroomprijs-vandaag.html": ("Electricity price today", "Cheapest hours today and tomorrow"),
    "/nl/calculators/mijn-gemeente.html": ("My municipality", "Municipality, station and your first 30 days"),
    "/nl/calculators/kenteken-check.html": ("Licence plate check", "MOT (APK), odometer and recalls"),
    "/nl/calculators/ov-reiskosten.html": ("Public transport costs", "Train or bus? Price and cheapest subscription"),
    "/nl/beroep/": ("Appeal letter", "Against refusal of a permanent asylum permit"),
    "/nl/calculators/permanent-residence-check.html": ("Residence and naturalisation check", "When can you get permanent residence?"),
    "/nl/calculators/contract-check.html": ("Employment contract check", "Wage, probation and risks before you sign"),
    "/nl/calculators/zorgtoeslag.html": ("Healthcare allowance calculator", "How much zorgtoeslag can you get?"),
    "/nl/calculators/kindgebonden-budget.html": ("Child-related budget", "Estimate your monthly amount"),
    "/nl/cv.html": ("Make your CV", "Dutch CV in 6 steps"),
    "/nl/knm-oefenen.html": ("KNM practice", "Questions about Dutch society"),
    "/nl/templates.html": ("Letter templates", "Appointment, documents, cancellations and more"),
    "#salary": ("Salary estimate", "From gross to net"),
    "#checklist": ("First steps", "Checklist for newcomers"),
    "#budget": ("My budget", "Income and expenses per month"),
    "#routes": ("Education routes", "Compare MBO, HBO and WO"),
}


def en_href(nl_href: str) -> str:
    """English page when it exists, else the Dutch one."""
    if nl_href.startswith("#"):
        return "/en/tools.html" + nl_href
    en = "/en/" + nl_href[len("/nl/"):]
    p = ROOT / (en.lstrip("/") + ("index.html" if en.endswith("/") else ""))
    return en if p.exists() else nl_href


def tile_texts(lang, ah, at, asub, nh, nt, nsub):
    if lang == "ar":
        return ah, at, asub
    if lang == "nl":
        return nh, nt, nsub
    t, sub = EN[nh]
    return (nh if nh.startswith("#") else en_href(nh)), t, sub


def tiles_html(lang: str, current: str = "", page_local: bool = True, base: str = "") -> str:
    """page_local: '#anchor' tiles link to the tools page itself; otherwise they point at base + '#anchor'."""
    new_label = {"ar": "جديد", "nl": "Nieuw", "en": "New"}[lang]
    label = {"ar": "الأدوات", "nl": "Hulpmiddelen", "en": "Tools"}[lang]
    out = []
    for ico, col, ah, at, asub, nh, nt, nsub, is_new in TILES:
        href, title, sub = tile_texts(lang, ah, at, asub, nh, nt, nsub)
        if href.startswith("#") and not page_local:
            href = base + href
        cur = ' aria-current="page"' if href == current else ""
        badge = f'<span class="tt-new">{new_label}</span>' if is_new and href != current else ""
        wide = " tt-wide" if is_new else ""
        out.append(f'<a class="tt-card tt-{col}{wide}" href="{href}"{cur}>{badge}<span class="tt-ico" aria-hidden="true">{ico}</span>'
                   f'<strong>{title}</strong><span class="tt-sub">{sub}</span></a>')
    return f'<nav class="tool-tiles" aria-label="{label}">{"".join(out)}</nav>'


CSS_LINK = '<link rel="stylesheet" href="/assets/tool-tiles.css?v=3">'


def update_tools_page(path: Path, lang: str) -> None:
    s = path.read_text(encoding="utf-8")
    block = tiles_html(lang)
    s, n = re.subn(r'<nav class="(?:tool-nav|tool-tiles)"[^>]*>.*?</nav>', lambda m: block, s, count=1, flags=re.S)
    assert n == 1, f"no tool nav found in {path}"
    if "tool-tiles.css" not in s:
        s = s.replace('<link rel="stylesheet" href="/assets/tools.css?v=1">', '<link rel="stylesheet" href="/assets/tools.css?v=1">' + CSS_LINK, 1)
        assert "tool-tiles.css" in s, f"tools.css link not found in {path}"
    path.write_text(s, encoding="utf-8")
    print("updated", path.relative_to(ROOT))


def write_menu_json() -> None:
    """assets/tools-menu.json feeds the header 'Tools' panel (assets/tools-menu.js)."""
    import json
    rows = []
    for ico, col, ah, at, asub, nh, nt, nsub, is_new in TILES:
        icon = re.search(r"gi-[a-z]+", ico).group(0)
        rows.append({"i": icon, "c": col, "new": is_new,
                     "ar": [("/tools.html" + ah) if ah.startswith("#") else ah, at, asub],
                     "nl": [("/nl/tools.html" + nh) if nh.startswith("#") else nh, nt, nsub],
                     "en": [("/en/tools.html" + nh) if nh.startswith("#") else en_href(nh), *EN[nh]]})
    (ROOT / "assets/tools-menu.json").write_text(json.dumps(rows, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print("updated assets/tools-menu.json", len(rows))


if __name__ == "__main__":
    write_menu_json()
    runpy.run_path(str(ROOT / ".github/scripts/build_links_page.py"))
    update_tools_page(ROOT / "tools.html", "ar")
    update_tools_page(ROOT / "nl/tools.html", "nl")
    if (ROOT / "en/tools.html").exists():
        update_tools_page(ROOT / "en/tools.html", "en")
