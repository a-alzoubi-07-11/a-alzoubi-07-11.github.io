#!/usr/bin/env python3
"""Check the sums and the special cases in every guide (run by .github/scripts/site_guard.py; exits 1 on a problem).

1. Every written sum is right: "120 × 70% = 84" is calculated again, in Arabic, Dutch and English.
2. Every special case (tools/articles/cases/) has three languages, an https source, and the same figures in each language.
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NUM = r"(?:€ ?)?\d(?:[\d.,]*\d)?(?: ?(?:€|يورو|euro))?(?: ?%)?"
SIGN = r" ?[×x*+−÷/–-] ?"
SUM = re.compile(rf"({NUM}(?:{SIGN}{NUM})+)(?: ?\([^)]*\))? ?(=|≈) ?(?:€ ?)?(\d(?:[\d.,]*\d)?)( ?%)?")
OPS = {"×": "*", "x": "*", "*": "*", "+": "+", "−": "-", "–": "-", "-": "-", "÷": "/", "/": "/"}


def text(page):
    s = page[page.index("<main"):page.index("</main>")]
    s = re.sub(r"<(script|style|svg|nav|aside)\b.*?</\1>", " ", s, flags=re.S)
    s = re.sub(r"</(p|h\d|li|div|tr|section|td|th|summary)>|<br\s*/?>", "\n", s)
    return re.sub(r"[ \t\xa0\u202f\u2009\u200e\u200f\u2066-\u2069]+", " ", html.unescape(re.sub(r"<[^>]+>", "", s)))


def value(x, lang):
    x = x.strip(".,")
    if lang == "nl" and ("," in x or re.search(r"\.\d{3}(?!\d)", x)):
        x = x.replace(".", "").replace(",", ".")
    elif lang != "nl":
        x = x.replace(",", "") if re.search(r",\d{3}(?!\d)", x) else x.replace(",", ".")
        if lang == "ar" and re.fullmatch(r"[1-9]\d{0,2}(\.\d{3})+", x):
            x = x.replace(".", "")
    return float(x)


def wrong_sums(page, lang):
    for line in text(page).split("\n"):
        for m in SUM.finditer(line):
            try:
                e = "".join(repr(value(a, lang) * (0.01 if p else 1)) if a else OPS[o]
                            for a, p, o in re.findall(r"(\d(?:[\d.,]*\d)?)( ?%)?|([×x*+−÷/–-])", m[1]))
                got, said = eval(e), value(m[3], lang) * (0.01 if m[4] else 1)  # noqa: S307 (digits and + - * / only)
            except (ValueError, SyntaxError, ZeroDivisionError, TypeError):
                continue
            if abs(got - said) > max(0.011, (0.006 if m[2] == "≈" else 0.0006) * abs(said)):
                yield f"«{m[0]}» gives {got:.2f}"


def figures(s, lang):
    """All numbers, and those that must be in every language: amounts, percentages and 25 or more (small counts may be words)."""
    s = re.sub(r"\[[^\]]*\]\([^)]*\)", "", s)
    every, must = set(), set()
    for m in re.finditer(r"(€ ?)?(\d(?:[\d.,]*\d)?)( ?%| ?يورو)?", s):
        v = value(m[2], lang)
        every.add(v)
        if v >= 25 or m[1] or m[3]:
            must.add(v)
    return every, must


def main():
    bad = []
    for lang, folder in (("ar", "articles"), ("nl", "nl/articles"), ("en", "en/articles")):
        for f in sorted((ROOT / folder).glob("*.html")):
            bad += [f"{folder}/{f.name}: sum is wrong: {x}" for x in wrong_sums(f.read_text(encoding="utf-8"), lang)]
    for f in sorted((ROOT / "tools/articles/cases").glob("*.txt")):
        for block in f.read_text(encoding="utf-8").strip().split("\n\n"):
            row = dict(x.split(": ", 1) for x in block.split("\n") if ": " in x)
            if set(row) != {"ar", "nl", "en", "src"} or not all(u.startswith("https://") for u in row["src"].split()):
                bad.append(f"tools/articles/cases/{f.name}: a case needs ar, nl, en and an https src: {block[:60]}")
                continue
            sets = {k: figures(row[k], k) for k in ("ar", "nl", "en")}
            must = set().union(*(m for _, m in sets.values()))
            bad += [f"tools/articles/cases/{f.name}: {k} misses {sorted(must - every)} in «{row['nl'][:50]}»" for k, (every, _) in sets.items() if must - every]
    print("\n".join(bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
