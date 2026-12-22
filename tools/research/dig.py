#!/usr/bin/env python3
"""Dig through an official site and compare what it says with one of our guides.

  python3 tools/research/dig.py URL [URL...] [--pages 25] [--match rijbewijs] [--guide SLUG] [--out DIR]
  python3 tools/research/dig.py --file saved.md [...] --guide SLUG        (sites that refuse robots: save the text first)

Starts at the URLs, follows links on the same site whose address contains --match,
and lists every amount, term, age and percentage with its sentence and source page.
With --guide it prints only the figures the Dutch guide does not have yet.
Standard library only. Obeys robots.txt, one request per second, sends nothing but the page request.
"""
import argparse, re, sys, time, urllib.request, urllib.robotparser
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urldefrag, urljoin, urlsplit

ROOT = Path(__file__).resolve().parent.parent.parent
UA = "Mozilla/5.0 (compatible; guide-research/1.0)"
UNIT = r"(?:werkdag(?:en)?|dag(?:en)?|weken|week|maand(?:en)?|jaar|uur|minuten|kilogram|kilo|days?|weeks?|months?|years?|hours?|minutes?)"
FACT = re.compile(rf"€\s?\|?\s*\d(?:[\d.,]*\d)?|\b\d(?:[\d.,]*\d)?\s?(?:euro|%|procent|promille)|\b\d+(?:[.,]\d+)?\s?{UNIT}\b", re.I)
BLOCK = {"p", "li", "h1", "h2", "h3", "h4", "tr", "div", "section", "br", "dt", "dd"}


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.out, self.links, self.skip = [], [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "nav", "footer", "header", "noscript"):
            self.skip += 1
        if tag in BLOCK:
            self.out.append("\n")
        elif tag in ("td", "th"):
            self.out.append(" ")
        if tag == "a":
            self.links.append(dict(attrs).get("href") or "")

    def handle_endtag(self, tag):
        if tag in ("script", "style", "nav", "footer", "header", "noscript") and self.skip:
            self.skip -= 1
        if tag in BLOCK:
            self.out.append("\n")

    def handle_data(self, d):
        if not self.skip:
            self.out.append(d)


def text_of(html):
    p = Page()
    p.feed(html)
    return "\n".join(x for x in (re.sub(r"\s+", " ", l).strip() for l in "".join(p.out).split("\n")) if x), p.links


def key(fact):
    """'€ 50,50' and '50,50 euro' and '€ 50.50' are the same figure."""
    n = re.search(r"\d[\d.,]*", fact).group(0).rstrip(".,")
    n = re.sub(r"[.,](?=\d{3}\b)", "", n).replace(",", ".")
    n = re.sub(r"\.0+$", "", n)
    f = fact.lower()
    kind = "eur" if "€" in f or "euro" in f else "%" if "%" in f or "procent" in f else re.sub(r"[\d.,\s]", "", f)[:3]
    return {"day": "dag", "wee": "wek", "mon": "maa", "yea": "jaa", "hou": "uur"}.get(kind, kind), n


def facts(text, src):
    for line in text.split("\n"):
        for s in re.split(r"(?<=[.!?])\s+(?=[A-ZÀ-Þ])", line):
            for m in FACT.finditer(s):
                yield key(m.group(0)), m.group(0), s.strip()[:260], src


def crawl(seeds, pages, match):
    host, queue, seen, robots = {urlsplit(u).netloc for u in seeds}, list(seeds), set(), {}
    while queue and pages:
        u = urldefrag(queue.pop(0))[0]
        if u in seen:
            continue
        seen.add(u)
        base = "{0.scheme}://{0.netloc}".format(urlsplit(u))
        try:
            if base not in robots:
                robots[base] = urllib.robotparser.RobotFileParser()
                req = urllib.request.Request(base + "/robots.txt", headers={"User-Agent": UA})
                robots[base].parse(urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "ignore").splitlines())
            if not robots[base].can_fetch(UA, u):
                print("robots.txt says no:", u, file=sys.stderr)
                continue
            r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=20)
            if "html" not in r.headers.get("Content-Type", ""):
                continue
            text, links = text_of(r.read().decode("utf-8", "ignore"))
        except Exception as e:
            print("not read:", u, e, file=sys.stderr)
            continue
        pages -= 1
        yield u, text
        for l in links:
            l = urldefrag(urljoin(u, l))[0]
            if urlsplit(l).netloc in host and match in l.lower() and l not in seen:
                queue.append(l)
        time.sleep(1)


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("urls", nargs="*")
    a.add_argument("--file", action="append", default=[])
    a.add_argument("--pages", type=int, default=25)
    a.add_argument("--match", default="")
    a.add_argument("--guide")
    a.add_argument("--out")
    a = a.parse_args()
    have = set()
    if a.guide:
        h = (ROOT / f"nl/articles/{a.guide}.html").read_text(encoding="utf-8")
        have = {k for k, *_ in facts(text_of(h[h.index("<main"):h.index("</main>")])[0], "")}
    docs = [(f, Path(f).read_text(encoding="utf-8")) for f in a.file]
    found, n = {}, 0
    for src, text in (*docs, *crawl(a.urls, a.pages, a.match.lower())):
        n += 1
        if a.out:
            Path(a.out).mkdir(parents=True, exist_ok=True)
            (Path(a.out) / (re.sub(r"\W+", "-", src)[-90:] + ".txt")).write_text(src + "\n\n" + text, encoding="utf-8")
        for k, raw, sentence, s in facts(text, src):
            if k not in have:
                found.setdefault((k, sentence), (raw, s))
    print(f"# {n} pages read, {len(found)} figures" + (f" missing from {a.guide}" if a.guide else ""))
    last = None
    for (k, sentence), (raw, s) in sorted(found.items(), key=lambda x: x[1][1]):
        if s != last:
            print(f"\n## {s}")
            last = s
        print(f"- **{raw.strip()}** — {sentence}")


def demo():
    assert key("€ 50,50") == key("50.50 euro") == ("eur", "50.50")
    assert key("€ 1.182,00") == ("eur", "1182") and key("5 werkdagen") != key("5 dagen") and key("185 days") == key("185 dagen")
    t, l = text_of("<main><p>Kosten: € 48,50.</p><script>€ 9</script><a href='/x'>x</a></main>")
    assert [f[1] for f in facts(t, "")] == ["€ 48,50"] and l == ["/x"]
    print("dig.py: ok")


if __name__ == "__main__":
    demo() if sys.argv[1:] == ["--test"] else main()
