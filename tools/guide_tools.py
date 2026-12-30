"""Rule 1b in CLAUDE.md: every guide gives the visitor something a chatbot does not, one click from the answer.

Puts the tools of USE under the summary of each guide, in AR, NL and EN (titles come from tool_tiles.py).
Run:  python3 tools/guide_tools.py   (safe to run again; site_guard fails for a guide without this block)
New guide: add one line to USE.
"""
import re
from pathlib import Path

from tool_tiles import BY, LANG, tile_texts

ROOT = Path(__file__).resolve().parent.parent
LABEL = {"ar": "لحالتك أنت", "nl": "Voor jouw situatie", "en": "For your situation"}
C = "calculators/"
K = {"agenda": C + "mijn-agenda.html", "toe": C + "toeslagen-check.html", "zt": C + "zorgtoeslag.html", "kgb": C + "kindgebonden-budget.html", "budget": C + "maandbudget.html",
     "route": C + "werk-route.html", "stage": C + "stage-vinden.html", "mbo": "mbo-beroepen.html", "prog": C + "programmas-werk.html", "netto": C + "netto-salaris.html", "contract": C + "contract-check.html",
     "cv": "cv.html", "careers": "careers.html", "level": "niveautest.html", "dutch": "taal-oefenen.html", "vak": "vaktaal.html", "knm": "knm-oefenen.html", "exams": "exam-samples.html", "soft": C + "studentensoftware.html",
     "brief": C + "brief-ontvangen.html", "perm": C + "permanent-residence-check.html", "send": C + "aanvraag-versturen.html", "bezwaar": C + "bezwaartermijn.html", "beroep": "beroep/", "letters": "templates.html", "orgs": "organisations.html",
     "gem": C + "mijn-gemeente.html", "energy": C + "energiecontract-vergelijken.html", "stroom": C + "stroomprijs-vandaag.html", "zorg": C + "zorgverzekering-2027.html", "school": C + "schoolvakanties.html",
     "licence": C + "rijbewijs-omwisselen.html", "carins": C + "autoverzekering.html", "car": C + "kenteken-check.html", "ov": C + "ov-reiskosten.html"}
USE = {k: v.split() for k, v in (x.split(": ") for x in """
adult-learning-finance: route mbo
annual-tax-return-2026: agenda netto
aow-aio-pension: agenda toe
asylum-family-reunification: send brief
asylum-residence-hub: perm send brief
asylum-two-status-system-2026: perm brief
bank-account-cash-rules-2027: budget letters
bbz-start-business-from-benefits: route budget gem
benefits-abroad: toe agenda
bezwaar-objection-letter: bezwaar brief letters
bicycle-ebike-fatbike-rules: brief gem
birth-parental-leave: netto kgb agenda
bol-bbl-comparison: stage mbo
bsn-municipality-registration: gem letters
buying-first-home-netherlands: budget netto
car-rdw-apk-buy-register: car carins agenda
cbr-driving-license-netherlands: licence exams
cbr-exam-booking: licence exams
change-address-netherlands: gem energy
changes-1-january-2027: agenda toe netto
childcare-allowance-kinderopvangtoeslag: toe agenda
childcare-gastouder-bso: toe school
consumer-rights-returns-warranty: letters brief
correct-name-birth-date-brp: gem perm
death-funeral-inheritance-anw: gem toe
debt-help-schuldhulp: budget brief gem
dental-care-children-adults: zorg zt
digid-registration-guide: gem agenda
diploma-evaluation-sbb: mbo route
diploma-recognition-by-education-level: route mbo careers
disability-work-wajong-support: route gem
dismissal-rights-transitievergoeding: contract bezwaar netto
divorce-children-alimony-custody: toe kgb budget
domestic-violence-forced-marriage: orgs gem
dutch-government-terms-glossary: brief letters
dutch-naturalisation-guide: perm knm agenda
dutch-payslip-explained: netto contract
dutch-school-system-basisschool: school agenda
dutch-websites-social-media-guide: gem orgs
elderly-care-wlz-pgb: gem orgs
employment-contracts-labor-law-2026: contract netto agenda
energy-contracts-saving-2026: energy stroom
energy-emergency-fund-2027: agenda energy
energy-moving-house-meters: energy gem
enschede-twente-guide: gem stage
essential-apps-netherlands: agenda gem
eu-permanent-residence-netherlands: perm knm
family-reunification-mvv-ind: netto letters
fireworks-ban-new-year: brief carins
flight-travel-rights: letters school
foreign-driving-license-exchange: licence car
gifts-zakat-anbi-tax-savings-box-3: agenda toe
hbo-wo-university-newcomers: agenda level soft
health-insurance-2027: zorg zt agenda
health-insurance-newcomers: zorg zt
help-children-low-income-kindpakket: gem toe
holiday-days-allowance: netto agenda
home-insulation-subsidies: energy gem
home-swap-find-rental-netherlands: gem budget
homeless-briefadres-shelter: gem orgs
housing-rent-allowance-2026: toe agenda
huisarts-registration: gem letters
huisartsenpost-hap-out-of-hours-care: gem zorg
inburgering-integration-law-2026: level knm dutch
ind-income-requirement-bruto-netto: netto perm
ind-recognised-sponsor-work-permit-route: route careers
informal-care-mantelzorg: gem toe
ing-bank-app-card-guide: budget letters
insurance-overview: zorg carins
internet-phone-contract-cancel: letters agenda
job-search-step-by-step-netherlands: cv route prog
kinderbijslag-guide: agenda kgb
kindgebonden-budget-guide: kgb agenda
kvk-zzp-business-netherlands: agenda gem
leerbedrijf-bbl-work-and-learn: stage mbo cv
legal-aid-lawyer-toevoeging: bezwaar brief
liability-home-insurance: carins budget
marriage-partnership-cohabitation: toe gem
mbo-conditions: mbo stage agenda
mbo-dutch-language-options: level dutch mbo
mbo-hbo-wo-comparison: mbo soft
mbo-studentenfonds-studietoeslag: agenda gem mbo
medicines-pharmacy: zorg zt
mental-health-help-netherlands: zorg orgs
military-service-letter-dienstplicht: brief perm
minimum-wage-netherlands: netto contract
municipal-taxes-exemption-kwijtschelding: gem brief
ns-train-ov-chipkaart-ovpay: ov
nt2-b1-exam-guide: exams dutch level
open-restaurant-cafe-permits: gem route
organ-donor-register-choice: brief agenda
parental-authority-foster: gem orgs
passport-id-refugee-travel-document: agenda gem
permanent-residence-asylum-route: perm send beroep
permanent-residence-regular-route: perm agenda
pre-master-schakeljaar-ects-credits: soft agenda
pregnancy-newborn-care: kgb gem agenda
prinsjesdag-2026-changes: netto toe agenda
privacy-rights-avg: letters bezwaar
professional-driver-taxi-truck-bus: route stage licence
renew-manage-driving-licence: agenda licence
safety-police-discrimination-help: orgs brief
scams-phishing-netherlands: brief
schengen-visa-family-visit: netto bezwaar
school-attendance-leave: school
secondary-school-advice-2027: agenda school
sick-pay-ziektewet-wia: netto bezwaar
single-parent-support: toe kgb budget
social-assistance-bijstand: gem toe brief
social-housing-sociale-huurwoning: gem toe
social-life-volunteering-netherlands: gem dutch orgs
solar-panels-after-2027: stroom energy
special-assistance-bijzondere-bijstand: gem letters
special-education-passend-onderwijs: gem letters
student-finance: agenda budget
student-debt-repayment-duo: budget agenda bezwaar
study-in-netherlands-universities-costs-international: agenda soft
syrian-documents-legalisation-translation: letters perm
temporary-agency-work-rights: contract netto
tenant-rights-netherlands: letters toe
toeslagen-income-update: toe agenda
toeslagpartner-guide: toe agenda
traffic-fines-cjib: brief bezwaar
travel-return-syria-home-country: perm orgs
trending-jobs-2026: route mbo cv
turning-18-checklist: agenda zorg toe
uaf-study-work-programmes-refugees: prog level orgs
unemployment-benefit-ww: netto route agenda
vaccinations-children-adults: gem school
vog-certificate-of-conduct: stage route
voting-netherlands-march-2027: agenda gem
waste-recycling-municipality: gem
wmo-home-support: gem letters
work-pension-netherlands: netto agenda
working-hours-breaks-nights: contract netto
woz-value-objection-2027: bezwaar brief gem
year-end-checklist-2026: agenda zorg toe
youth-help-jeugdhulp: gem orgs
youth-jobs-internship-stage: stage netto cv
zero-hours-contract: contract netto
zorgtoeslag-guide: zt agenda
""".strip().split("\n"))}
OLD = re.compile(r'<nav class="guide-tools".*?</nav>', re.S)


def block(slug, lang):
    a = "".join(f'<a href="{h}">{BY[n][0]}<span><strong>{t}</strong><small>{s}</small></span></a>'
                for n in ("/nl/" + K[k] for k in USE[slug]) for h, t, s in [tile_texts(lang, BY[n])])
    return f'<nav class="guide-tools" aria-label="{LABEL[lang]}"><p>{LABEL[lang]}</p>{a}</nav>'


MORE = re.compile(r'<li data-more>.*?</li>', re.S)
REL = re.compile(r'(<section class="related-guides">.*?)(</ul>\s*<a href="([^"]+)">)', re.S)


def more_links(pages):
    """Three more guides of the same category in "read also", as a ring, so each guide gets 3 more internal links.

    pages: {url: html}. Returns {url: new html}."""
    pages = {u: MORE.sub("", s) for u, s in pages.items()}
    groups = {}
    for u, s in pages.items():
        m = REL.search(s)
        if m:
            groups.setdefault(m[3], []).append(u)
    for urls in groups.values():
        urls.sort()
        for i, u in enumerate(urls):
            m = REL.search(pages[u])
            free = [t for t in urls[i + 1:] + urls[:i] if f'href="{t}"' not in m[1]][:3]
            li = "".join(f'<li data-more><a href="{t}">{re.sub("<[^>]+>", "", re.search(r"<h1[^>]*>(.*?)</h1>", pages[t], re.S)[1]).strip()}</a></li>' for t in free)
            pages[u] = pages[u][:m.end(1)] + li + pages[u][m.end(1):]
    return pages


if __name__ == "__main__":
    n = 0
    for lang in LANG:
        for p in sorted((ROOT / ("" if lang == "ar" else lang) / "articles").glob("*.html")):
            s = OLD.sub("", old := p.read_text(encoding="utf-8"))
            s, k = re.subn(r'(<div class="summary">.*?</div>)', lambda m: m[1] + block(p.stem, lang), s, count=1, flags=re.S)
            assert k, f"no summary in {p}"
            if s != old:
                p.write_text(s, encoding="utf-8")
                n += 1
    print("guide tools:", n, "page(s) updated")
    for lang in LANG:
        folder = ("" if lang == "ar" else lang + "/") + "articles/"
        old = {f"/{folder}{p.name}": p.read_text(encoding="utf-8") for p in (ROOT / folder).glob("*.html")}
        for url, s in more_links(old).items():
            if s != old[url]:
                (ROOT / url.lstrip("/")).write_text(s, encoding="utf-8")
        print("more links", lang, sum("data-more" in s for s in more_links(old).values()), "of", len(old), "guides")
