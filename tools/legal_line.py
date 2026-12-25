"""One line in every footer and one notice in every guide: who is responsible, and what the site is not (CLAUDE.md 3b).

Run:  python3 tools/legal_line.py   (safe to run again; site_guard fails for a page without the line)
The full text is the section #disclaimer in privacy.html (AR, NL, EN).
"""
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINE = {
    "ar": 'الناشر والمسؤول عن المحتوى: أحمد الزعبي. موقع مستقل لا يمثّل أي جهة حكومية أو رسمية، ومعلوماته للتوعية و<a href="/privacy.html#disclaimer">ليست استشارة قانونية</a>.',
    "nl": 'Uitgever en verantwoordelijk voor de inhoud: Ahmad Alzoubi. Onafhankelijke website, geen overheid of officiële instantie. De informatie is algemeen en <a href="/nl/privacy.html#disclaimer">geen juridisch advies</a>.',
    "en": 'Publisher, responsible for the content: Ahmad Alzoubi. Independent website, not a government or official body. The information is general and <a href="/en/privacy.html#disclaimer">not legal advice</a>.',
}
NOTICE = {
    "ar": 'هذا الدليل معلومات عامة للتوعية وليس استشارة قانونية أو مالية شخصية. الناشر أحمد الزعبي مسؤول عن المحتوى، ولا يمثّل أي جهة حكومية. الجهة المختصة هي التي تقرر في حالتك؛ تحقق منها قبل تقديم طلب أو اتخاذ قرار.',
    "nl": 'Deze gids is algemene informatie, geen persoonlijk juridisch of financieel advies. Uitgever Ahmad Alzoubi is verantwoordelijk voor de inhoud en vertegenwoordigt geen overheidsinstantie. De bevoegde instantie beoordeelt je situatie; controleer daar vóór een aanvraag of beslissing.',
    "en": 'This guide is general information, not personal legal or financial advice. The publisher Ahmad Alzoubi is responsible for the content and does not represent any government body. The competent authority assesses your situation; check with them before an application or decision.',
}
OLD_PUB = re.compile(r'<p[^>]*>(?:<span>)?[^<]*(?:موقع مستقل للمعلومات التوعوية|Onafhankelijke informatieve website|Independent information website)\.(?:</span>)?</p>')
OLD_LINE = re.compile(r'<p class="legal-line">.*?</p>', re.S)
OLD_NOTICE = re.compile(r'(<aside class="notice">)<span>(?:هذا الدليل (?:للتوعية|معلومات عامة)|Deze gids is algemene informatie|This guide is general information)[^<]*</span>(</aside>)')


def lang_of(rel):
    return "nl" if rel.startswith("nl/") or rel == "nl.html" else "en" if rel.startswith("en/") else "ar"


def apply(s, rel):
    lang = lang_of(rel)
    line = f'<p class="legal-line">{LINE[lang]}</p>'
    s = OLD_LINE.sub("", OLD_PUB.sub("", s))
    i = s.rfind("</footer>")
    i = i if i > 0 else s.find('<p class="lk-foot">')     # /links/ has no footer
    if i < 0:
        return s
    j = s.rfind('<p class="gf-src">', 0, i)          # home page: inside the footer grid
    i = j if j > 0 else i
    s = s[:i] + line + s[i:]
    if not OLD_NOTICE.search(s):
        s = s.replace('<aside class="author-box">', '<aside class="notice"><span>هذا الدليل معلومات عامة</span></aside><aside class="author-box">', 1)
    return OLD_NOTICE.sub(lambda m: f"{m[1]}<span>{NOTICE[lang]}</span>{m[2]}", s)


if __name__ == "__main__":
    n = 0
    for rel in subprocess.run(["git", "ls-files", "-co", "--exclude-standard", "*.html"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split():
        if rel.startswith("."):
            continue
        p = ROOT / rel
        old = p.read_text(encoding="utf-8")
        new = apply(old, rel)
        if new != old:
            p.write_text(new, encoding="utf-8")
            n += 1
    print("legal line:", n, "page(s) updated")
