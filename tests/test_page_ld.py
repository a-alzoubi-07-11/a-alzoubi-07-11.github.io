import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from legal_line import page_ld  # noqa: E402

page = '<head><title>A &amp; B</title><link rel="canonical" href="https://x/en/a.html"></head>'
out = page_ld(page, "en/a.html")
d = json.loads(re.search(r'id="ld-page">(.*?)</script>', out, re.S)[1])
assert d["name"] == "A & B" and d["inLanguage"] == "en" and "description" not in d
assert page_ld(out, "en/a.html") == out
assert page_ld(page.replace("<head>", '<head><meta name="robots" content="noindex">'), "a.html").count("ld+json") == 0
print("page data: ok")
