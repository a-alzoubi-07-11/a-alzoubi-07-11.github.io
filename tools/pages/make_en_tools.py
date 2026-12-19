"""Build en/tools.html: hub for the English tool pages. Run after the make_* scripts."""
import os, sys

sys.path.insert(0, os.path.dirname(__file__))
from build_page import page  # noqa: E402
from en_text import EN_PAGES  # noqa: E402

items = ''.join(f'<li><a href="/en/calculators/{slug}.html"><b>{e["L"]["title"]}</b></a><br><span class="muted">{e["L"]["desc"]}</span></li>'
                for slug, e in EN_PAGES.items())
main = ('<main id="content" class="wrap"><article class="reader"><h1><span>Tools for life in the Netherlands</span></h1>'
        '<p class="summary"><span>Free calculators for newcomers in the Netherlands, based on official Dutch sources. '
        'Most of the site is in <a href="/tools.html" hreflang="ar">Arabic</a> and <a href="/nl/tools.html" hreflang="nl">Dutch</a>; these tools are also in English.</span></p>'
        f'<ul class="en-tools">{items}</ul>'
        '<p class="muted"><span>Publisher: Ahmad Alzoubi. Each tool lists its official sources.</span></p></article></main>')
print(page(lang='en', path='en/tools.html', twin='tools.html', title='Tools for life in the Netherlands',
           desc='Free English calculators for newcomers in the Netherlands: net salary from gross, objection deadlines and more, based on official Dutch sources.',
           main=main, en='en/tools.html'))
