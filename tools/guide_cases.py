"""Special cases in every guide: "what if ...?" with the answer and the official page it comes from (CLAUDE.md 3b).

Texts: tools/articles/cases/<slug>.txt. One case = four lines, a blank line between cases:

  ar: السؤال أو الحالة = الجواب
  nl: de situatie = het antwoord
  en: the situation = the answer
  src: https://official-page...            (must be read before writing the case; two pages: a space between)

Markup in the answer: **bold**, *Dutch word*, [text](a:slug) guide, [text](t:tool) tool, [text](p:page) other page.
Run:  python3 tools/guide_cases.py   (safe to run again; run it after run_batch.py or en_build.py, a rebuild drops the block)
"""
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools/articles"))
from text_guide import inline  # noqa: E402

SRC = ROOT / "tools/articles/cases"
HEAD = {"ar": "حالات خاصة: ماذا لو…؟", "nl": "Bijzondere situaties: wat als …?", "en": "Special cases: what if …?"}
LINK = {"ar": "المصدر", "nl": "Bron", "en": "Source"}
OLD = re.compile(r'<section class="guide-cases".*?</section>', re.S)
OLD_TOC = re.compile(r'<li><a href="#cases">.*?</a></li>')
FAQ = re.compile(r'<section id="(?:(?:ar|nl|en)-)?faq">')
TOC_FAQ = re.compile(r'<li><a href="#(?:(?:ar|nl|en)-)?faq">')


def load(p):
    out = []
    for n, b in enumerate(re.split(r"\n\s*\n", p.read_text(encoding="utf-8").strip()), 1):
        c = dict(l.split(": ", 1) for l in b.strip().split("\n") if not l.startswith("#"))
        assert set(c) == {"ar", "nl", "en", "src"}, f"{p.name} case {n}: needs ar, nl, en and src"
        for l in ("ar", "nl", "en"):
            assert " = " in c[l], f"{p.name} case {n} {l}: no ' = ' between case and answer"
        out.append(c)
    return out


def block(cases, lang):
    li = ""
    for c in cases:
        q, a = c[lang].split(" = ", 1)
        urls = c["src"].split()
        links = " ".join(
            f'<a class="case-src" href="{u}" target="_blank" rel="noopener">{LINK[lang]}{f" {n}" if len(urls) > 1 else ""}: '
            f'<bdi>{urlsplit(u).netloc.removeprefix("www.")}</bdi></a>' for n, u in enumerate(urls, 1))
        li += f"<li><strong>{inline(q, lang)}</strong><p>{inline(a, lang)}</p>{links}</li>"
    return f'<section class="guide-cases" id="cases"><h2>{HEAD[lang]}</h2><ul>{li}</ul></section>'


if __name__ == "__main__":
    n = 0
    for p in sorted(SRC.glob("*.txt")):
        cases = load(p)
        for lang, pre in (("ar", ""), ("nl", "nl/"), ("en", "en/")):
            f = ROOT / pre / "articles" / (p.stem + ".html")
            old = f.read_text(encoding="utf-8")
            s = OLD_TOC.sub("", OLD.sub("", old))
            s, k = FAQ.subn(lambda m: block(cases, lang) + m[0], s, count=1)
            assert k == 1, f"no FAQ section in {f}"
            s = TOC_FAQ.sub(lambda m: f'<li><a href="#cases">{HEAD[lang]}</a></li>' + m[0], s, count=1)
            if s != old:
                f.write_text(s, encoding="utf-8")
                n += 1
    print("guide cases:", n, "page(s) updated")
