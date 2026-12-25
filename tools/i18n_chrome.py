"""Fixed page chrome: Dutch -> English text nodes. Used to derive an English page skeleton from its Dutch twin.
Spec-driven parts (title, body, FAQ, sources ...) are filled in afterwards by the page generators."""
import re

from legal_line import NOTICE

NODES = {
    'Ga naar inhoud': 'Skip to content', 'Home': 'Home', 'Hulpmiddelen': 'Tools', 'Artikelen': 'Guides', 'Over ons': 'About',
    'Maak je cv': 'Make your CV', 'Privacy': 'Privacy', 'Contact': 'Contact', 'Rekentools': 'Tools',
    'Redactioneel beleid en correcties': 'Editorial policy and corrections', 'Redactiebeleid': 'Editorial policy',
    'Redactie- en correctiebeleid': 'Editorial and correction policy', 'Affiliate-verklaring': 'Affiliate disclosure',
    'Cookie-instellingen': 'Cookie settings', 'Over de uitgever': 'About the publisher', 'Lees ook': 'Related guides',
    'Uitgever: Ahmad Alzoubi': 'Publisher: Ahmad Alzoubi', 'Werkwijze en correcties': 'Method and corrections',
    'Uitgever: Ahmad Alzoubi · Onafhankelijke informatieve website.': 'Publisher: Ahmad Alzoubi · Independent information website.',
    'Gecontroleerd door de uitgever Ahmad Alzoubi; de cijfers komen uit de vermelde officiële bronnen.':
        'Reviewed by the publisher Ahmad Alzoubi; the figures come from the official sources listed on the page.',
    'Gecontroleerd door de uitgever Ahmad Alzoubi; de cijfers komen uit de vermelde officiële bronnen. Controleer je eigen situatie bij de officiële bron.':
        'Reviewed by the publisher Ahmad Alzoubi; the figures come from the official sources listed on the page. Check your own situation with the official source.',
    NOTICE['nl']: NOTICE['en'],
    'Deze gids is algemene informatie, geen persoonlijk juridisch of financieel advies. De bevoegde instantie beoordeelt je situatie; controleer daar vóór een aanvraag of beslissing.':
        'This guide is general information, not personal legal or financial advice. The competent authority assesses your situation; check with them before an application or decision.',
    'Meld een fout met artikel, passage en bron; stuur geen gevoelige identiteitsgegevens.':
        'Report a mistake with the article, passage and source; do not send sensitive identity details.',
    'Meld een fout met de betreffende passage en bron': 'Report a mistake with the passage and source',
    'De aanvraag en beslissingen verlopen bij de betreffende organisatie. Deel geen wachtwoorden, codes of identiteitsgegevens met ons.':
        'Applications and decisions are handled by the organisation concerned. Do not share passwords, codes or identity details with us.',
    'Ahmad Alzoubi publiceert deze onafhankelijke gids voor Arabischtaligen in Nederland. De informatie legt officiële bronnen in eenvoudige taal uit; het is geen officiële dienstverlening of persoonlijk juridisch advies.':
        'Ahmad Alzoubi publishes this independent guide for Arabic speakers in the Netherlands. It explains official sources in plain language; it is not an official service or personal legal advice.',
}
ARIA = {'التنقل / Navigatie': 'Navigation', 'مسار التنقل / Kruimelpad': 'Breadcrumb', 'Kruimelpad': 'Breadcrumb', 'روابط الموقع / Website': 'Website'}
CATS = {'Geld en belastingen': 'Money and taxes', 'Wonen en dagelijks leven': 'Housing and daily life',
        'Toeslagen en uitkeringen': 'Benefits and allowances', 'Werk en salaris': 'Work and pay',
        'Studie en onderwijs': 'Study and education', 'Verblijf en gezinshereniging': 'Residence and family reunification'}


def nl_to_en(s):
    """Convert a Dutch page (html text) into an English-chrome skeleton. Paths are fixed up by tools/i18n.py."""
    def node(m):
        t = m.group(1)
        k = t.strip()
        if k in NODES:
            return '>' + t.replace(k, NODES[k]) + '<'
        m2 = re.match(r'Alle gidsen: (.+)$', k)
        if m2 and m2.group(1) in CATS:
            return '>' + t.replace(k, 'All guides: ' + CATS[m2.group(1)]) + '<'
        return m.group(0)
    s = re.sub(r'>([^<>]+)<', node, s)
    for a, b in ARIA.items():
        s = s.replace(f'aria-label="{a}"', f'aria-label="{b}"')
    s = s.replace('<html lang="nl" dir="ltr" data-fixed-language="nl"', '<html lang="en" dir="ltr" data-fixed-language="en"', 1)
    s = s.replace('content="nl_NL"', 'content="en_GB"').replace('"inLanguage": "nl"', '"inLanguage": "en"')
    return s
