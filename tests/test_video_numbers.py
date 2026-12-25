"""The sums check finds a wrong sum, and every guide gives a complete video script (CLAUDE.md 3b)."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import check_numbers as c  # noqa: E402
import video_script as v  # noqa: E402


def wrong(t, lang):
    return list(c.wrong_sums(f"<main><p>{t}</p></main>", lang))


assert wrong("120 × 70% = 85 يورو", "ar") and not wrong("120 × 70% = 84 يورو", "ar")
assert wrong("€1,500 × 12 = €18,500", "en") and not wrong("€ 1.500 × 12 = € 18.000", "nl")
assert not wrong("11.23 × 0.859 × 80 = 771.73", "ar")

n = 0
for f in sorted((ROOT / "articles").glob("*.html")):
    long, short = v.script(f.stem), v.script(f.stem, True)
    for s in (long, short):
        assert v.SPOKEN in s and f"/articles/{f.stem}.html" in s and not re.search(r"<\/?\w", s), f.stem
        assert "## الجواب أولاً\n- " in s and "## المصادر (للوصف)\n- https" in s, f.stem
    if (ROOT / f"tools/articles/cases/{f.stem}.txt").exists():
        assert "## حالات خاصة\n- " in long and "[المصدر: https://" in long, f.stem
    n += 1
print(f"video script and sums: {n} guides ok")
