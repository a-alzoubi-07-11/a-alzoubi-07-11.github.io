"""tools/news_scan.py: the patterns read each kind of list, and every source is known to the ticker validator."""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(path):
    spec = importlib.util.spec_from_file_location(Path(path).stem, ROOT / path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sys.dont_write_bytecode = True
scan, validator = load("tools/news_scan.py"), load(".github/scripts/news_ticker_validate.py")
assert set(scan.SOURCES) | set(scan.COVERED_BY_RIJK) == set(validator.SOURCES), "source lists differ"

SAMPLES = {
    "RIJK": ("<url><loc>https://www.rijksoverheid.nl/actueel/nieuws/2026/12/23/nieuwe-wet</loc></url>",
             ("https://www.rijksoverheid.nl/actueel/nieuws/2026/12/23/nieuwe-wet", "2026-12-23", "nieuwe wet")),
    "IND": ('<a href="/nl/nieuws/leges-2027" class="x"> <span>Leges 2027</span></a>',
            ("https://ind.nl/nl/nieuws/leges-2027", "", "Leges 2027")),
    "TOESLAGEN": ('{"items":[{"t":"Titel","u":"/wps/a","d":"Ondernemer","datePub":"2026/12/22 10:30"}]}',
                  ("https://www.belastingdienst.nl/wps/a", "2026-12-22", "Titel")),
    "NOS": ("<item><title><![CDATA[Kop &amp; meer]]></title><link>https://nos.nl/l/1</link></item>",
            ("https://nos.nl/l/1", "", "Kop & meer")),
}
for code, (page, want) in SAMPLES.items():
    pages, pattern = scan.SOURCES[code]
    assert scan.parse(page, pages[0], pattern) == [want], (code, scan.parse(page, pages[0], pattern))
today = scan.TODAY.isoformat()
assert scan.is_new(("u", today, "t"), []) and not scan.is_new(("u", today, "t"), ["u"])
assert not scan.is_new(("u", "2020-01-01", "t"), [])
print("news scan: ok")
