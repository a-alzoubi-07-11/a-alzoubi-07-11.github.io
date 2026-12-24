"""Build «I got a letter» (AR, NL, EN): sender + kind of letter -> meaning, last day, what to do, ready Dutch reply.
Run: python3 tools/pages/make_brief_ontvangen.py . Content: tools/pages/brief_data.py. Logic: assets/brief-ontvangen.js, checked by tests/brief-ontvangen.test.js."""
import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_page import page, tool_head, SITE  # noqa: E402
from brief_data import KIND, LETTERS, LINKS, REPLY, RT, SENDERS, SRC  # noqa: E402

P = 'calculators/brief-ontvangen.html'
HEAD = ''.join(f'<link rel="stylesheet" href="/assets/{c}?v=1">' for c in ('tools.css', 'tool-app.css', 'toeslagen-check.css', 'brief-ontvangen.css')) + '<script src="/assets/brief-ontvangen.js?v=1" defer></script>'
I = {'ar': 0, 'nl': 1, 'en': 2}

T = {
 'ar': dict(home='/', home_t='الرئيسية', tools='/tools.html', tools_t='أدوات عملية للحياة في هولندا', pre='',
  name='وصلتني رسالة', title='وصلتني رسالة رسمية بهولندا: شو معناها وشو أعمل؟', h1='وصلتني رسالة رسمية. شو أعمل؟',
  desc='الصق كلمات من الرسالة أو اختار مين بعتها: بلدية، ضرائب، CJIB، IND، UWV أو شركة ديون. بتعرف معناها وآخر يوم للرد، ومعها رد جاهز بالهولندي.',
  sum='الصق كلام الرسالة أو اختار مين بعتها. بيطلعلك فوراً شو معناها، وآخر يوم للرد، وشو تعمل، مع رد جاهز بالهولندي.',
  nav=[('#all', 'كل الرسائل'), ('#help', 'مساعدة ببلاش'), ('#sources', 'المصادر')], form='اعرف رسالتك',
  paste='الصق الرسالة، أو اكتب كلمة منها', ph='مثلاً: aanmaning', priv='الكلام بيضل بجهازك. ما منبعته ولا منحفظه.', who='أو اختار: مين بعتلك؟', what='شو بتقول الرسالة؟',
  d_letter='تاريخ الرسالة', d_known='اليوم اللي عرفت فيه بالعقوبة', d_s='بدايةً حاطين تاريخ اليوم. غيّره للتاريخ المكتوب على الرسالة.', reply='رد جاهز بالهولندي', n='اسمك', r='رقم الرسالة (kenmerk)', reply_s='كمّل اللي بين الأقواس [ ]، وبعدها وقّع وابعت.',
  copy='انسخ الرد', done='انتسخ ✓', src='المصدر:', more='كمان:', all_h='كل الرسائل ومعناها', help_h='بدك حدا يقرأها معك؟',
  help=['<b><bdi lang="nl">Informatiepunt Digitale Overheid</bdi></b> بمكتبة مدينتك: بيساعدوك بالرسائل الحكومية ببلاش.', '<b><bdi lang="nl">Juridisch Loket</bdi></b>: نصيحة قانونية ببلاش على 0800 8020.', 'الجهة اللي بعتت الرسالة: اتصل واسأل. اطلب يشرحولك بكلام بسيط.'],
  rels=[('/calculators/bezwaartermijn.html', 'احسب مهلة اعتراض تانية'), ('/templates.html#letters', 'رسائل جاهزة تانية'), ('/articles/dutch-government-terms-glossary.html', 'قاموس كلمات الرسائل')],
  j=dict(inletter='التاريخ مكتوب برسالتك', inletter_s='دوّر على كلمة vóór أو uiterlijk أو binnen.', nodate='اكتب تاريخ الرسالة', late='خلصت المهلة. تواصل معهم اليوم واشرح السبب.', today='اليوم آخر يوم!', one='باقي يوم واحد', left='باقي # يوم', ics='ذكّرني قبل 3 أيام', unknown='ما عرفناها. اختار مين بعتلك من تحت.', choose='أي وحدة منهم؟', found='شوف الجواب:'),
  basis={'6w': '6 أسابيع من تاريخ الرسالة. إذا وقعت بعطلة، بتنتقل ليوم العمل الجاي.', '8w': '8 أسابيع من تاريخ الرسالة.', '2w': 'أسبوعين من تاريخ الرسالة.', '10d': '10 أيام من تاريخ الرسالة.', '14d': '14 يوم.', '2d': 'يومين من تاريخ الرسالة.', '10x': '10 أيام عمل من تاريخ الإنذار.', '3m': '3 شهور من تاريخ الرسالة.'},
  src_h='المصادر', rev='مراجعة الناشر أحمد الزعبي، والأرقام مأخوذة من المصادر الرسمية المذكورة في الصفحة. قرأناها بـ24 ديسمبر 2026.', disc='الرسالة نفسها هي المرجع: إذا مكتوب فيها تاريخ تاني، التزم فيه.'),
 'nl': dict(home='/nl/', home_t='Home', tools='/nl/tools.html', tools_t='Praktische tools', pre='/nl',
  name='Brief ontvangen', title='Officiële brief ontvangen: wat betekent hij en wat moet je doen?', h1='Je kreeg een officiële brief. Wat nu?',
  desc='Plak woorden uit je brief of kies de afzender: gemeente, Belastingdienst, CJIB, IND, UWV of incassobureau. Je ziet de betekenis, de laatste dag en een antwoordbrief.',
  sum='Plak de tekst van je brief of kies wie hem stuurde. Je ziet meteen wat hij betekent, tot wanneer je kunt reageren en wat je moet doen, met een antwoordbrief erbij.',
  nav=[('#all', 'Alle brieven'), ('#help', 'Gratis hulp'), ('#sources', 'Bronnen')], form='Welke brief heb je?',
  paste='Plak je brief of typ een woord eruit', ph='Bijvoorbeeld: aanmaning', priv='De tekst blijft op je apparaat. We versturen en bewaren niets.', who='Of kies: van wie is de brief?', what='Wat staat erin?',
  d_letter='Datum op de brief', d_known='Dag waarop je van de straf hoorde', d_s='Nu staat hier vandaag. Vul de datum in die op je brief staat.', reply='Antwoordbrief', n='Je naam', r='Kenmerk van de brief', reply_s='Vul aan wat tussen [ ] staat, zet je handtekening en verstuur.',
  copy='Kopieer de brief', done='Gekopieerd ✓', src='Bron:', more='Meer:', all_h='Alle brieven en wat ze betekenen', help_h='Wil je dat iemand meeleest?',
  help=['<b>Informatiepunt Digitale Overheid</b> in de bibliotheek: gratis hulp bij brieven van de overheid.', '<b>Juridisch Loket</b>: gratis juridisch advies via 0800 8020.', 'De afzender zelf: bel en vraag om uitleg in eenvoudige woorden.'],
  rels=[('/nl/calculators/bezwaartermijn.html', 'Andere bezwaartermijn berekenen'), ('/nl/templates.html#letters', 'Meer voorbeeldbrieven'), ('/nl/articles/dutch-government-terms-glossary.html', 'Woordenlijst')],
  j=dict(inletter='De datum staat in je brief', inletter_s='Zoek naar ‘vóór’, ‘uiterlijk’ of ‘binnen’.', nodate='Vul de datum van de brief in', late='De termijn is voorbij. Neem vandaag contact op en leg uit waarom.', today='Vandaag is de laatste dag!', one='Nog 1 dag', left='Nog # dagen', ics='Herinner me 3 dagen eerder', unknown='Niet herkend. Kies hieronder de afzender.', choose='Welke is het?', found='Bekijk het antwoord:'),
  basis={'6w': '6 weken na de datum van de brief. Valt dat op een vrije dag, dan geldt de volgende werkdag.', '8w': '8 weken na de datum van de brief.', '2w': '2 weken na de datum van de brief.', '10d': '10 dagen na de datum van de brief.', '14d': '14 dagen.', '2d': '2 dagen na de datum van de brief.', '10x': '10 werkdagen na de datum van de aanmaning.', '3m': '3 maanden na de datum van de brief.'},
  src_h='Bronnen', rev='Gecontroleerd door de uitgever Ahmad Alzoubi; de cijfers komen uit de officiële bronnen op deze pagina, gelezen op 24 december 2026.', disc='Je eigen brief gaat altijd voor: staat daar een andere datum, houd dan die aan.'),
 'en': dict(home='/en/', home_t='Home', tools='/en/tools.html', tools_t='Practical tools', pre='/en',
  name='I got a letter', title='Got an official Dutch letter? What it means and what to do', h1='You got an official Dutch letter. What now?',
  desc='Paste words from your letter or pick the sender: municipality, tax office, CJIB, IND, UWV or debt collector. See what it means, the last day and a ready Dutch reply.',
  sum='Paste the text of your letter or pick who sent it. You see at once what it means, the last day to respond and what to do, with a ready reply in Dutch.',
  nav=[('#all', 'All letters'), ('#help', 'Free help'), ('#sources', 'Sources')], form='Which letter do you have?',
  paste='Paste your letter or type a word from it', ph='For example: aanmaning', priv='The text stays on your device. We send and store nothing.', who='Or choose: who sent it?', what='What does it say?',
  d_letter='Date on the letter', d_known='Day you learned about the order', d_s='This starts at today. Change it to the date printed on your letter.', reply='Ready reply in Dutch', n='Your name', r='Reference (kenmerk)', reply_s='Complete what is between [ ], sign it and send it.',
  copy='Copy the reply', done='Copied ✓', src='Source:', more='More:', all_h='All letters and what they mean', help_h='Want someone to read it with you?',
  help=['<b>Informatiepunt Digitale Overheid</b> in your library: free help with government letters.', '<b>Juridisch Loket</b>: free legal advice on 0800 8020.', 'The sender: call and ask them to explain it in simple words.'],
  rels=[('/en/calculators/bezwaartermijn.html', 'Work out another objection deadline'), ('/en/templates.html#letters', 'More letter templates'), ('/en/articles/dutch-government-terms-glossary.html', 'Glossary')],
  j=dict(inletter='The date is in your letter', inletter_s='Look for “vóór”, “uiterlijk” or “binnen”.', nodate='Enter the date of the letter', late='The term has passed. Contact them today and explain why.', today='Today is the last day!', one='1 day left', left='# days left', ics='Remind me 3 days before', unknown='Not recognised. Pick the sender below.', choose='Which one is it?', found='See the answer:'),
  basis={'6w': '6 weeks after the date of the letter. If that is a day off, the next working day counts.', '8w': '8 weeks after the date of the letter.', '2w': '2 weeks after the date of the letter.', '10d': '10 days after the date of the letter.', '14d': '14 days.', '2d': '2 days after the date of the letter.', '10x': '10 working days after the date of the notice.', '3m': '3 months after the date of the letter.'},
  src_h='Sources', rev='Reviewed by the publisher Ahmad Alzoubi. The figures come from the official sources on this page, read on 24 December 2026.', disc='Your own letter always comes first: if it gives another date, keep to that one.'),
}
SITES = {x: f'https://www.{x}' for x in ('uwbeslagvrijevoet.nl',)} | {'cjib.nl': 'https://www.cjib.nl', 'ind.nl': 'https://ind.nl'}


def rich(x):
    """Phone numbers become links (kept left to right), site names too."""
    x = re.sub(r'\b0\d{2,3}(?: \d{2,4}){1,3}\b', lambda m: f'<a href="tel:{m[0].replace(" ", "")}" dir="ltr"><bdi>{m[0]}</bdi></a>', x)
    return re.sub(r'(?<![\w/.])(' + '|'.join(map(re.escape, SITES)) + r')\b', lambda m: f'<a href="{SITES[m[1]]}" rel="noopener" target="_blank">{m[1]}</a>', x)


def letter(x, lang, L):
    h, mean, steps = x[lang]
    links = ' · '.join(f'<a href="{L["pre"]}{LINKS[k][0]}">{LINKS[k][I[lang] + 1]}</a>' for k in x['links'])
    src = ' · '.join(f'<a href="{SRC[k][1]}" rel="noopener" target="_blank" lang="nl"><bdi>{SRC[k][0]}</bdi></a>' for k in x['src'])
    j = lambda v: html.escape(json.dumps(v), quote=True)
    return (f'<div class="bo-l" id="{x["id"]}" data-dl="{j(x["dl"])}" data-rep="{j(x["rep"])}"><h3>{h}</h3><p class="bo-t" lang="nl"><bdi>{x["term"]}</bdi></p>'
            f'<div class="bo-b"><p>{rich(mean)}</p><ol>{"".join(f"<li>{rich(s)}</li>" for s in steps)}</ol><p><b>{L["more"]}</b> {links}</p><p class="bo-src">{L["src"]} {src}</p></div></div>')


def build(lang):
    L, i = T[lang], I[lang]; path = (L['pre'] + '/' + P).lstrip('/'); url = f'{SITE}/{path}'
    chips = ''.join(f'<label><input type="radio" name="s" value="{s[0]}"><span>{s[i + 1]}</span></label>' for s in SENDERS)
    data = dict(L['j'], basis=L['basis'], copy=L['copy'], done=L['done'], d_letter=L['d_letter'], d_known=L['d_known'], kind={k: v[i] for k, v in KIND.items()}, rt={k: v[i] for k, v in RT.items()}, senders={s[0]: s[i + 1] for s in SENDERS}, replies=REPLY)
    groups = ''.join(f'<details><summary>{s[i + 1]}</summary>{"".join(letter(x, lang, L) for x in LETTERS if x["id"].startswith(s[0] + "-"))}</details>' for s in SENDERS)
    used = [SRC[k] for k in SRC if any(k in x['src'] for x in LETTERS)]
    main = (f'<main id="content" class="wrap"><nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="{L["home"]}"><span>{L["home_t"]}</span></a></li><li><a href="{L["tools"]}"><span>{L["tools_t"]}</span></a></li>'
            f'<li aria-current="page"><span>{L["h1"]}</span></li></ol></nav><article class="reader">' + tool_head(L['name'], 'gi-mail', '#7a3b12', L['h1'], L['sum'], L['nav']) +
            f'<section class="tool-section"><h2 class="tc-sr">{L["form"]}</h2><div id="tc-app" class="bo" hidden><div class="tc-form">'
            f'<div class="tc-q"><label class="tc-lab" for="bo-text">{L["paste"]}</label><textarea class="bo-in" id="bo-text" rows="2" dir="auto" autocomplete="off" spellcheck="false" placeholder="{L["ph"]}"></textarea><small>{L["priv"]}</small><div class="bo-found" role="status"></div></div>'
            f'<fieldset class="tc-q"><legend>{L["who"]}</legend><div class="tc-seg">{chips}</div></fieldset><fieldset class="tc-q"><legend>{L["what"]}</legend><div class="tc-seg bo-types"></div></fieldset></div>'
            f'<div class="bo-res"><h2 class="bo-h"></h2><p class="bo-nl" lang="nl"></p><div class="bo-dl" aria-live="polite"></div>'
            f'<div class="bo-when"><label for="bo-d">{L["d_letter"]}</label><input class="bo-in bo-date" id="bo-d" type="date"><small>{L["d_s"]}</small></div><div class="bo-body"></div>'
            f'<div class="bo-reply"><h3>{L["reply"]}</h3><div class="bo-tabs"></div><div class="bo-two"><div><label for="bo-name">{L["n"]}</label><input class="bo-in" id="bo-name" type="text" maxlength="80" autocomplete="off"></div>'
            f'<div><label for="bo-ref">{L["r"]}</label><input class="bo-in" id="bo-ref" type="text" maxlength="40" dir="ltr" autocomplete="off"></div></div>'
            f'<div class="bo-box"><button type="button" class="bo-copy">{L["copy"]}</button><pre id="bo-msg" lang="nl" dir="ltr"></pre></div><p><small>{L["reply_s"]}</small></p></div></div></div>'
            f'<p class="tc-disc">{L["disc"]}</p></section>'
            f'<section id="all" class="bo-all"><h2>{L["all_h"]}</h2>{groups}</section>'
            f'<section id="help"><h2>{L["help_h"]}</h2><ul>{"".join(f"<li>{rich(x)}</li>" for x in L["help"])}</ul><p><b>{L["more"]}</b> {" · ".join(f"""<a href="{u}">{x}</a>""" for u, x in L["rels"])}</p></section>'
            f'<section id="sources"><h2>{L["src_h"]}</h2><ul>{"".join(f"""<li><a href="{u}" rel="noopener" target="_blank" lang="nl"><bdi>{x}</bdi></a></li>""" for x, u in used)}</ul></section>'
            f'<p class="muted"><span>{L["rev"]}</span></p></article><script type="application/json" id="bo-data">{json.dumps(data, ensure_ascii=False).replace("</", "<" + chr(92) + "/")}</script></main>')
    ld = [{'@context': 'https://schema.org', '@type': 'WebApplication', 'name': L['h1'], 'url': url, 'description': L['desc'], 'inLanguage': lang, 'applicationCategory': 'UtilitiesApplication', 'operatingSystem': 'Any',
           'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'EUR'}},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': n + 1, 'name': a, 'item': b} for n, (a, b) in
           enumerate([(L['home_t'], SITE + L['home']), (L['tools_t'], SITE + L['tools']), (L['h1'], url)])]}]
    return page(lang=lang, path=path, twin='nl/' + P if lang == 'ar' else P, title=L['title'], desc=L['desc'], main=main, head_extra=HEAD, jsonld=ld, en='en/' + P)


if __name__ == '__main__':
    for lang in T:
        print(build(lang))
