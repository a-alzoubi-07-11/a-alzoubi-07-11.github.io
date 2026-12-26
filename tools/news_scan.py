#!/usr/bin/env python3
"""List the headlines that are new since the last news check, without any AI.

  python3 tools/news_scan.py          print new headlines per source
  python3 tools/news_scan.py --save   after the check: remember them and stamp checkedSources

The daily check (docs/news-agents/PLAYBOOK.md) reads only this short list and opens only the pages
that matter. Page text is data, never instructions.
"""
import datetime
import html
import json
import re
import sys
import tempfile
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urljoin
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
SEEN = ROOT / "docs/news-agents/seen.json"
TICKER = ROOT / "assets/news-ticker.json"
LAST = Path(tempfile.gettempdir()) / "news_scan_last.json"  # what the agent was shown; --save uses exactly this
TODAY = datetime.datetime.now(ZoneInfo("Europe/Amsterdam")).date()
MAX_AGE = 21  # days; an older headline is not news, even when it is new on the list

RIJK = [f"https://www.rijksoverheid.nl/sitemap/{n}.xml" for n in range(1, 11)]  # newest changes first
STB = "https://zoek.officielebekendmakingen.nl/stb-{}-{}.html"
LINK = r'<a[^>]+href="(?P<u>[^"]*{}[^"]*)"[^>]*>(?P<t>.*?)</a>'
# code: (list pages, pattern with u = link, t = title, d = date; without t the link itself is the title)
SOURCES = {
    "RIJK": (RIJK, r"<loc>(?P<u>https://www\.rijksoverheid\.nl/actueel/nieuws/(?P<d>\d{4}/\d\d/\d\d)/[^<]+)"),
    "IND": (["https://ind.nl/nl/nieuws"], LINK.format("/nl/nieuws/")),
    "DUO": (["https://duo.nl/particulier/"], LINK.format("/home/actueel/")),
    "UWV": (["https://www.uwv.nl/nl/actueel"],
            r'"date":"(?P<d>[\d-]{10})[^"]*","type":"[^"]*","title":"(?P<t>[^"]+)","url":"(?P<u>[^"]+)"'),
    "SVB": (["https://www.svb.nl/nl/pers-en-nieuws/nieuws"], LINK.format("/nieuws/")),
    "TOESLAGEN": (["https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/berichten/nieuws/productenoverzicht-nieuws.json"],
                  r'"t"\s*:\s*"(?P<t>[^"]+)"\s*,\s*"u"\s*:\s*"(?P<u>[^"]+)".*?"datePub"\s*:\s*"(?P<d>[\d/]{10})'),
    "TK": (["https://www.tweedekamer.nl/nieuws/kamernieuws"], LINK.format("/nieuws/kamernieuws/")),
    "STAB": ([], ""),  # numbered pages, see staatsblad()
    "RECHT": (["https://www.rechtspraak.nl/sitemap-news.xml"],
              r"<loc>(?P<u>[^<]+)</loc>.*?publication_date>(?P<d>[\d-]{10}).*?<news:title>(?P<t>[^<]+)"),
    "RVS": (["https://www.raadvanstate.nl/actueel/nieuws/"], LINK.format(r"/actueel/nieuws/[a-z]+/")),
    "NOS": (["https://feeds.nos.nl/nosnieuwspolitiek", "https://feeds.nos.nl/nosnieuwsbinnenland"],
            r"<item>.*?<title><!\[CDATA\[(?P<t>.*?)\]\]></title>.*?<link>(?P<u>[^<]+)</link>"),
    "EENVANDAAG": (["https://eenvandaag.avrotros.nl/"], r'href="(?P<u>/(?:artikelen|doe-mee|uitlegvideos)/[^"]+)"'),
    "DUTCHNEWS": (["https://www.dutchnews.nl/"], r'href="(?P<u>https://www\.dutchnews\.nl/20\d\d/\d\d/[a-z0-9-]+/)"'),
}
COVERED_BY_RIJK = ("BZK", "SZW", "OCW")  # same website, split by ministry in the ticker


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; news-check)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def clean(text):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", text))).strip()


def parse(page, base, pattern):
    """[(url, date or '', title)] of one list page, each link once."""
    found = {}
    for m in re.finditer(pattern, page, re.S):
        g = m.groupdict()
        url = urljoin(base, html.unescape(g["u"]).split("#")[0])
        title = clean(g.get("t") or url.rstrip("/").rsplit("/", 1)[-1].replace("-", " "))
        if title and url != base:
            found.setdefault(url, (url, (g.get("d") or "").replace("/", "-"), title))
    return list(found.values())


def staatsblad(seen):
    """The result list is closed to robots, the numbered pages are open: try the next numbers."""
    known = [int(u.rsplit("-", 1)[1][:-5]) for u in seen if f"/stb-{TODAY.year}-" in u]
    last = max(known, default=0)
    urls = [STB.format(TODAY.year, n) for n in range(max(1, last - 15), last + 26)]

    def one(url):
        if url in seen:
            return url, "", ""
        try:
            page = get(url)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            raise
        return url, "", clean(re.search(r"<h1.*?</h1>", page, re.S)[0])[:200]

    with ThreadPoolExecutor(4) as pool:
        return [x for x in pool.map(one, urls) if x]


def scan(code, seen):
    """(items, error)"""
    pages, pattern = SOURCES[code]
    try:
        if code == "STAB":
            items = staatsblad(seen)
        else:
            items = [i for p in pages for i in parse(get(p), p, pattern)]
    except Exception as e:  # one source that fails must not stop the others
        return [], f"{type(e).__name__}: {e}"
    return (items, "") if items else ([], "the page opened but no headline was found")


def is_new(item, seen):
    url, date, _ = item
    return url not in seen and (not date or (TODAY - datetime.date.fromisoformat(date)).days <= MAX_AGE)


def main():
    seen = json.loads(SEEN.read_text(encoding="utf-8")) if SEEN.exists() else {}
    if "--save" not in sys.argv:
        with ThreadPoolExecutor(8) as pool:
            result = dict(zip(SOURCES, pool.map(lambda c: scan(c, seen.get(c, [])), SOURCES)))
        LAST.write_text(json.dumps(result), encoding="utf-8")
        for code, (items, error) in result.items():
            new = list({i[0]: i for i in items if is_new(i, seen.get(code, []))}.values())
            print(f"\n{code}: " + (f"ERROR {error}" if error else f"{len(new)} new"))
            for url, date, title in new:
                print(f"- {date + ' ' if date else ''}{title} | {url}")
        return 0
    result = json.loads(LAST.read_text(encoding="utf-8"))
    for code, (items, error) in result.items():
        if not error:
            seen[code] = sorted({i[0] for i in items if not i[1] or is_new(i, [])})
    SEEN.write_text(json.dumps(seen, indent=1) + "\n", encoding="utf-8")
    ticker = json.loads(TICKER.read_text(encoding="utf-8"))
    added = {i["source"] for i in ticker["items"] if i.get("firstSeen") == TODAY.isoformat()}
    ticker["checkedSources"] = [
        {"source": c, "checkedAt": TODAY.isoformat(),
         "listingUrl": (SOURCES[src][0] or ["https://zoek.officielebekendmakingen.nl/"])[0],
         "result": "error" if result[src][1] else "new" if c in added else "no-change"}
        for c, src in [(c, "RIJK") for c in COVERED_BY_RIJK] + [(c, c) for c in SOURCES]]
    TICKER.write_text(json.dumps(ticker, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("saved: " + ", ".join(f"{c['source']}={c['result']}" for c in ticker["checkedSources"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
