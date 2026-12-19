"""Build en/tools.html: hub for the English tool pages. Run after the make_* scripts."""
import os, sys

sys.path.insert(0, os.path.dirname(__file__))
from build_page import page  # noqa: E402
from en_text import EN_PAGES  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from tool_tiles import tiles_html  # noqa: E402

main = ('<main id="content" class="wrap"><article class="reader"><h1><span>Tools for life in the Netherlands</span></h1>'
        '<p class="summary"><span>Free calculators for newcomers in the Netherlands, based on official Dutch sources. '
        'The site is also available in <a href="/tools.html" hreflang="ar">Arabic</a> and <a href="/nl/tools.html" hreflang="nl">Dutch</a>. A tool that is not yet translated opens in Dutch.</span></p>'
        + tiles_html('en') +
        '<p class="muted"><span>Publisher: Ahmad Alzoubi. Each tool lists its official sources.</span></p></article></main>')
print(page(lang='en', path='en/tools.html', twin='tools.html', title='Tools for life in the Netherlands',
           desc='Free tools for newcomers in the Netherlands: net salary from gross, health insurance, allowances, energy contracts, objection deadlines and more, based on official Dutch sources.',
           main=main, en='en/tools.html'))
