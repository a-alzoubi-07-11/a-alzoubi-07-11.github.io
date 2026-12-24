// Run: node tests/brief-ontvangen.test.js
const assert = require('assert'), fs = require('fs'), BO = require('../assets/brief-ontvangen.js');
const d = s => BO.parse(s), end = (s, n, u, k = 0) => BO.iso(BO.last(d(s), n, u, k)), id = t => BO.find(t).ids[0];
// objection: 6 weeks, moved past weekends and holidays (4 Feb 2027 = Thursday; 13 Nov 2026 + 42 days = 25 Dec -> Monday 28 Dec)
assert.equal(end('2026-12-24', 6, 'w', 1), '2027-02-04');
assert.equal(end('2026-11-13', 6, 'w', 1), '2026-12-28');
// dwangbevel: 2 days, dated on a Friday until Monday
assert.equal(end('2026-12-16', 2, 'd', 2), '2026-12-18');
assert.equal(end('2026-12-18', 2, 'd', 2), '2026-12-21');
assert.equal(end('2026-12-04', 10, 'x'), '2026-12-18');
assert.equal(end('2026-11-30', 3, 'm'), '2027-02-28');
// recognising
const T = { 'Belastingdienst Aanmaning betaal binnen 2 weken': 'bel-aanmaning', 'Belastingdienst Dwangbevel na aanmaning': 'bel-dwangbevel', 'Belastingdienst: aanmaning tot het doen van aangifte': 'bel-aangifte-aanmaning', 'U bent uitgenodigd aangifte inkomstenbelasting te doen': 'bel-aangifte',
  'Dienst Toeslagen definitieve berekening zorgtoeslag 2025': 'toe-terug', 'CJIB beschikking verkeersboete snelheid': 'cjib-boete', 'CJIB strafbeschikking': 'cjib-straf', 'IND uw aanvraag is afgewezen': 'ind-afwijzing', 'IND: er ontbreken documenten': 'ind-stukken', 'IND aanvraag ingewilligd': 'ind-goed',
  'Gemeente Utrecht: aanslag gemeentelijke belastingen WOZ': 'gem-aanslag', 'UWV u moet terugbetalen': 'uwv-terug', 'SVB kinderbijslag beslissing': 'svb-besluit', 'DUO boete inburgering': 'duo-boete', 'CAK u bent niet verzekerd': 'zorg-onverzekerd', 'dagvaarding': 'inc-dagvaarding', 'Incassobureau vordering': 'inc-brief',
  'Voorstel huurverhoging': 'huur-verhoging', 'dwangbevel': 'bel-dwangbevel', 'مخالفة سير': 'cjib-boete' };
for (const [t, x] of Object.entries(T)) assert.equal(id(t), x, t);
assert.ok(BO.find('aanmaning').ids.length >= 3, 'one word that fits several senders gives a choice');
assert.deepEqual(BO.find('lorem ipsum'), { sender: '', ids: [] });
assert.equal(BO.find('UWV').sender, 'uwv');
// date on the letter, not the deadline or a birth date
const now = d('2026-12-24');
assert.equal(BO.iso(BO.date('Geboren 01-02-1990. Datum: 3 december 2026. Betaal vóór 14 januari 2027', now)), '2026-12-03');
assert.equal(BO.iso(BO.date('Datum 12-11-2026', now)), '2026-11-12');
assert.equal(BO.date('Betaal vóór 14 januari 2027', now), null);
assert.match(BO.fill('van [datum brief], [kenmerk] [naam]', { from: d('2026-12-03'), name: 'Test', today: now }), /3 december 2026, \[kenmerk\] Test/);
// pages: same letters in every language, and every recognised letter exists
const ids = f => [...fs.readFileSync(__dirname + '/../' + f + 'calculators/brief-ontvangen.html', 'utf8').matchAll(/class="bo-l" id="([\w-]+)"/g)].map(m => m[1]);
const ar = ids(''); assert.equal(ar.length, 34); assert.equal(new Set(ar).size, ar.length);
assert.deepEqual(ids('nl/'), ar); assert.deepEqual(ids('en/'), ar);
assert.deepEqual(BO.WORDS.map(w => w[0]).sort(), [...ar].sort());
console.log('brief-ontvangen: ok');
