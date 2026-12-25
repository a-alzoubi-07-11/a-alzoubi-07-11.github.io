"""Build vaktaal.html (Dutch terms per profession) in Arabic, Dutch and English, and assets/vaktaal/*.json from tools/vaktaal/*.txt.
Line format: "# ar|nl|en" starts a topic, then "nl|en|ar". Run: python3 tools/pages/make_vaktaal.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_page import page, tool_head, SITE, REPO  # noqa: E402

PROF = [('it', 'IT والحاسوب', 'IT en computers', 'IT and computing'), ('med', 'الطب والتمريض', 'Geneeskunde en zorg', 'Medicine and nursing'),
        ('civ', 'الهندسة المدنية والبناء', 'Civiele techniek en bouw', 'Civil engineering and construction')]


def bank(pid):
    groups = []
    for line in open(os.path.join(REPO, 'tools/vaktaal', pid + '.txt'), encoding='utf-8').read().splitlines():
        if line.startswith('# '):
            groups.append([line[2:].split('|'), []])
        elif line:
            row = line.split('|')
            assert len(row) == 3, (pid, line)
            groups[-1][1].append(row)
    return groups


banks = {p[0]: bank(p[0]) for p in PROF}
os.makedirs(os.path.join(REPO, 'assets/vaktaal'), exist_ok=True)
for pid, g in banks.items():
    with open(os.path.join(REPO, f'assets/vaktaal/{pid}.json'), 'w', encoding='utf-8') as f:
        json.dump(g, f, ensure_ascii=False, separators=(',', ':'))
total = sum(len(w) for g in banks.values() for _, w in g)
each = min(sum(len(w) for _, w in g) for g in banks.values())

X = {
    'title': ('مصطلحات المهن بالهولندية: امتحان IT والطب والهندسة', 'Vaktaal Nederlands: test voor IT, zorg en bouw', 'Dutch for your profession: IT, medical and civil tests'),
    'h1': ('هولندي المهن: حدد مستواك بمصطلحات اختصاصك', 'Vaktaal: test je Nederlandse vakwoorden', 'Professional Dutch: test your vocabulary'),
    'desc': (f'{total} مصطلح هولندي مهني مع معناه بالعربي: IT والطب والهندسة المدنية. امتحان تحديد مستوى وتدريب مجاني بلا تسجيل.',
             f'{total} Nederlandse vakwoorden voor IT, zorg en bouw, met Engelse betekenis. Gratis niveautest en oefenen zonder account.',
             f'{total} Dutch professional terms for IT, medicine and civil engineering with English meanings. Free level test and practice, no sign-up.'),
    'sum': (f'اختر مهنتك وعدد الأسئلة من 25 إلى {each}، وخذ نتيجتك ومصطلحاتك الضعيفة.', f'Kies je beroep en 25 tot {each} vragen. Je krijgt je score en je zwakke woorden.',
            f'Pick your profession and 25 to {each} questions. Get your score and your weak terms.'),
    'own': ('المصطلحات والترجمات من إعداد الموقع للتدريب. في العمل، اتبع مصطلحات جهة عملك. مراجعة الناشر أحمد الزعبي.',
            'De woorden en vertalingen zijn door deze site gemaakt om te oefenen. Volg op je werk de termen van je werkgever. Gecontroleerd door uitgever Ahmad Alzoubi.',
            'The terms and translations were written by this site for practice. At work, follow your employer’s terminology. Reviewed by publisher Ahmad Alzoubi.'),
}
HEAD = ('<link rel="stylesheet" href="/assets/tools.css?v=1"><link rel="stylesheet" href="/assets/tool-app.css?v=2">'
        '<link rel="stylesheet" href="/assets/taal.css?v=8"><script src="/assets/vaktaal.js?v=1" defer></script>')
for i, (lang, pre) in enumerate((('ar', ''), ('nl', '/nl'), ('en', '/en'))):
    t = lambda *a: a[i]
    main = (f'<main id="content" class="wrap"><nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="{pre}/"><span>{t("الرئيسية", "Home", "Home")}</span></a></li>'
            f'<li><a href="{pre}/tools.html"><span>{t("الأدوات", "Hulpmiddelen", "Tools")}</span></a></li><li aria-current="page"><span>{t("هولندي المهن", "Vaktaal", "Professional Dutch")}</span></li></ol></nav>'
            '<article class="reader">' + tool_head(t('هولندي المهن', 'Vaktaal', 'Professional Dutch'), 'gi-grad', '#0f766e', X['h1'][i], X['sum'][i],
                                                   [(f'#{p[0]}', p[i + 1]) for p in PROF] + [(f'{pre}/niveautest.html', t('المستوى العام', 'Algemene niveautest', 'General level test'))])
            + f'<div id="taal"><noscript><p>{t("هذه الأداة تحتاج JavaScript.", "Dit hulpmiddel heeft JavaScript nodig.", "This tool needs JavaScript.")}</p></noscript></div>'
            f'<p class="muted">{X["own"][i]}</p></article></main>')
    rel = 'vaktaal.html'
    ld = {'@context': 'https://schema.org', '@type': 'LearningResource', 'name': X['h1'][i], 'description': X['desc'][i], 'inLanguage': [lang, 'nl'],
          'isAccessibleForFree': True, 'learningResourceType': 'Practice problem', 'url': f'{SITE}{pre}/{rel}'}
    page(lang=lang, path=pre[1:] + '/' + rel if pre else rel, twin=rel if lang == 'en' else ('nl/' + rel if lang == 'ar' else rel),
         title=X['title'][i], desc=X['desc'][i], main=main, head_extra=HEAD, jsonld=ld, en=None if lang == 'en' else 'en/' + rel)
