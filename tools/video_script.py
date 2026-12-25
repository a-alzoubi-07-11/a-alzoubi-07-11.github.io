#!/usr/bin/env python3
"""Video script from a published guide: hooks, scenes, what is on screen, special cases, sources and the spoken disclaimer (CLAUDE.md 3b).

Every sentence and figure is copied from the Arabic guide, nothing is added: what is not in the guide is not in the video.
Run:  python3 tools/video_script.py <slug> [--short]     (--short: about one minute, for TikTok, Reels and Shorts)
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPOKEN = ("أنا أحمد الزعبي، والمعلومات بهالفيديو على مسؤوليتي ومأخوذة من المصادر الرسمية المكتوبة بالمقال. "
          "أنا مو جهة حكومية ولا رسمية، وهاد شرح للتوعية مو استشارة قانونية. وضعك خاص؟ اسأل الجهة نفسها أو محامي.")
WPM = 140
SKIP = {"glossary", "video", "related", "cases"}


def plain(s):
    s = re.sub(r"<(script|style|svg|iframe)\b.*?</\1>", " ", s, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()


def rows(m):
    """A table row said aloud: first cell, then every other cell with its column name."""
    names, lines = [], []
    for tr in re.findall(r"<tr.*?</tr>", m[0], re.S):
        cells = [plain(c) for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", tr, re.S)]
        if not names and "<th" in tr and "<td" not in tr:
            names = cells
            continue
        rest = [f"{n}: {c}" if n and len(cells) > 2 else c for n, c in zip(names[1:] or [""] * len(cells), cells[1:]) if c not in ("", "—", "-")]
        lines.append(f"<p>{html.escape(cells[0] + ' ← ' + '، '.join(rest) if rest else cells[0])}</p>")
    return "".join(lines)


def items(s):
    """List items, table rows and paragraphs, in the order of the page."""
    s = re.sub(r"<table.*?</table>", rows, s, flags=re.S)
    return [x for x in (plain(m[2]) for m in re.finditer(r"<(li|p)\b[^>]*>(.*?)</\1>", s, re.S)) if x]


def screen(s):
    """What to show while it is said: amounts, percentages and terms of days, weeks, months or years."""
    unit = r"(?: ?(?:يورو|%)| ?(?:يوم|أيام|أسبوع|أسابيع|شهر|أشهر|سنة|سنوات|ساعة|ساعات)[اًٍ]*)"
    return list(dict.fromkeys(m.strip() for m in re.findall(r"(?:(?<![\d.,])(?!20\d\d )\d[\d.,]* ?(?:و|–|-|إلى|أو) ?)?(?:€ ?)?\d[\d.,]*" + unit, s)))[:4]


def read(slug):
    h = (ROOT / f"articles/{slug}.html").read_text(encoding="utf-8")
    body = h[h.index('<div class="summary">'):h.index('<section id="sources">')]
    faq = re.search(r'<section id="(?:ar-)?faq">', body).start()
    cut = body.find('<section class="guide-cases"')
    main = body[:cut if cut > 0 else faq]
    parts = re.split(r'<h2(?:[^>]*\bid="([^"]+)")?[^>]*>(.*?)</h2>', main, flags=re.S)
    return {
        "title": plain(re.search(r"<h1.*?</h1>", h, re.S)[0]),
        "checked": plain((re.search(r'<p class="article-dates">.*?</time>', h, re.S) or [""])[0]) or "آخر تحقق: التاريخ مكتوب بقسم المصادر بآخر المقال",
        "summary": items(re.search(r'<div class="summary">.*?</div>', body, re.S)[0]),
        "parts": [(i or "", plain(t), items(b)) for i, t, b in zip(parts[1::3], parts[2::3], parts[3::3])],
        "cases": [(plain(q), plain(a), re.findall(r'href="([^"]+)"', s)) for q, a, s in
                  re.findall(r"<li><strong>(.*?)</strong><p>(.*?)</p>(.*?)</li>", body[cut:faq], re.S)] if cut > 0 else [],
        "faq": [(plain(q), plain(a)) for q, a in re.findall(r"<summary>(.*?)</summary>(.*?)</details>", body[faq:], re.S)],
        "sources": re.findall(r'<li[^>]*><a href="(https[^"]+)"', h[h.index('<section id="sources">'):]),
    }


def script(slug, short=False):
    g = read(slug)
    mistakes = [x for i, t, b in g["parts"] if "أخطاء" in t or "خطأ" in t for x in b]
    parts = [p for p in g["parts"] if p[0] not in SKIP and "أخطاء" not in p[1] and "في هذا الدليل" not in p[1] and p[2]]
    said = []

    def say(text):
        said.append(text)
        on = screen(text)
        return f"- {text}" + (f"\n  [على الشاشة: {' | '.join(on)}]" if on else "")

    out = [f"# سكريبت: {g['title']}", f"المقال: https://gidsnederland.nl/articles/{slug}.html", g["checked"],
           "قبل التصوير: افتح المقال ومصادره، وتأكد أن الأرقام ما تغيّرت.", "", "## البداية: اختر واحدة (أول 5 ثوانٍ)"]
    out += [f"- «{q}» شو بتعمل؟" for q, _, _ in g["cases"][:2]]
    if mistakes:
        out.append(f"- خطأ بيوقع فيه ناس كتير: {mistakes[0]}")
    if g["faq"]:
        out.append(f"- {g['faq'][0][0]}")
    out += ["", "## الجواب أولاً"] + [say(x) for x in g["summary"][:3 if short else None]]
    if not short:
        for _, t, b in parts:
            out += ["", f"## {t}"] + [say(x) for x in b]
    if g["cases"]:
        out += ["", "## حالات خاصة"]
        for q, a, src in g["cases"][:1 if short else None]:
            out += [say(f"{q}؟ {a}" if not q.endswith("؟") else f"{q} {a}"), f"  [المصدر: {' '.join(src)}]"]
    if mistakes and not short:
        out += ["", "## أخطاء شائعة"] + [say(x) for x in mistakes]
    if g["faq"] and not short:
        out += ["", "## أسئلة من الناس"] + [say(f"{q} {a}") for q, a in g["faq"]]
    out += ["", "## النهاية (لا تُحذف)", say(SPOKEN), say("كل الأرقام والمصادر بالمقال على gidsnederland.nl، والرابط بالوصف."),
            "", "## المصادر (للوصف)"] + [f"- {u}" for u in g["sources"]]
    minutes = sum(len(x.split()) for x in said) / WPM
    out.insert(3, f"المدة تقريباً: {minutes:.0f} دقيقة" if minutes >= 1.5 else f"المدة تقريباً: {minutes * 60:.0f} ثانية")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    print(script(args[0], "--short" in sys.argv), end="")
