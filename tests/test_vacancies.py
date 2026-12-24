"""Vacancies from employers: the form's e-mail is read back exactly, rules agree in both languages, nothing private in public data."""
import datetime as dt, json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'tools'), str(ROOT / 'tools' / 'pages')]
import vacancies as V  # noqa: E402

GOOD = dict(employer='Voorbeeld BV', kvk='12345678', kind='werkgever', title='Kok <b>', place='Den Haag', hours='24-32', contract='tijdelijk', pay='15,29 - 17.50', dutch='A2', name='J. Voorbeeld', url='https://www.voorbeeld.nl/a?b=1&c=2',
            email='werk@voorbeeld.nl', phone='070-1234567', whatsapp='+31 612345678', text='Je kookt in ons restaurant.\nTelefoon: niet hier.\n\n' + 'Je werkt in een klein team. ' * 4)
BAD = dict(kvk='1234', pay='14.99', hours='60', text='kort', url='http://a.nl', email='x@y', phone='123', whatsapp='+44 7700900000', title='')
js = subprocess.run(['node', '-e', 'const m=require("./assets/vacature.js"),[g,b,w]=JSON.parse(process.argv[1]);const c=x=>m.check({...g,...x},w);'
                     'console.log(JSON.stringify({mail:m.mail({...g,text:g.text.trim()}),good:c({}),bad:Object.keys(b).map(k=>c({[k]:b[k]})),none:c({url:"",email:"",phone:"",whatsapp:""}),labels:m.LABELS}))',
                     json.dumps([GOOD, BAD, V.MIN_WAGE])], cwd=ROOT, capture_output=True, text=True, check=True)
r = json.loads(js.stdout)
assert {b: a for a, b in r['labels']} == V.LABELS
got = V.parse(r['mail'])
assert got == {**GOOD, 'text': GOOD['text'].strip()}, got
assert r['good'] == [] == V.problems(got), (r['good'], V.problems(got))
assert r['bad'] == [[k] for k in BAD], r['bad']
for k, x in BAD.items():
    assert V.problems({**got, k: x}), k
assert r['none'] == ['email'] and V.problems({k: x for k, x in got.items() if k not in V.CONTACT}) == ['no way to apply']

row = V.make(got, '2027-01-04', dt.date(2027, 1, 5))
public = json.dumps(row)
assert not any(GOOD[k] in public for k in V.CONTACT), 'contact details must not reach the repository'
assert row['until'] == '2027-02-04' and row['id'].startswith('kok-b-den-haag-')
ld = V.jsonld(row)
assert ld['employmentType'] == ['PART_TIME', 'TEMPORARY'] and ld['baseSalary']['value']['maxValue'] == 17.5 and '&lt;' not in ld['title']
for lang in V.L:
    b = V.body(row, lang)
    assert '<b>"' not in b and 'Kok <b>' not in b and '12345678' in b and 'voorbeeld.nl' not in b.replace('gidsnederland.nl', '')
for v in V.load():   # published data stays valid and free of contact details
    assert not set(v) & set(V.CONTACT) and not [p for p in V.problems(v) if p != 'no way to apply'], v['id']
print('vacancies: form, e-mail, rules, privacy and page data match')
