import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from guide_tools import more_links  # noqa: E402

pages = {f"/articles/{c}.html": f'<h1>{c}</h1><section class="related-guides"><ul></ul><a href="/categories/x.html">all</a></section>' for c in "abcde"}
out = more_links(pages)
assert all(s.count("data-more") == 3 for s in out.values())
assert all(sum(f'href="{u}"' in s for s in out.values()) == 3 for u in pages)
assert more_links(out) == out
print("more links: ok")
