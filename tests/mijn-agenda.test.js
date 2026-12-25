// Run: node tests/mijn-agenda.test.js
const assert = require('assert'), fs = require('fs'), MA = require('../assets/mijn-agenda.js');
const data = l => JSON.parse(/id="ma-data">(.*?)<\/script>/s.exec(fs.readFileSync(`${__dirname}/../${l}calculators/mijn-agenda.html`, 'utf8'))[1]);
const D = data(''), day = '2026-12-25';
// same dates in every language, all real dates, every linked page exists
for (const l of ['nl/', 'en/']) assert.deepEqual(data(l).rows.map(r => r.slice(0, 3)), D.rows.map(r => r.slice(0, 3)));
for (const l of ['', 'nl/', 'en/']) for (const u of [...data(l).rows.map(r => r[4]), ...Object.values(data(l).own).flat().map(r => r[3])]) assert.ok(fs.existsSync(__dirname + '/..' + u), u);
for (const r of D.rows) assert.equal(MA.iso(MA.parse(r[0])), r[0]);
// official payment days are never at the weekend
for (const r of D.rows.filter(r => r[2] === 'p')) assert.ok(MA.parse(r[0]).getDay() % 6, r[0]);
assert.equal(D.rows.filter(r => r[1] === 'toe' && r[2] === 'p').length, 12);
// only the visitor's own situation, from today on, in order
const a = MA.list(D, ['toe'], {}, '2027-01-05'); assert.ok(a.every(x => x.d >= '2027-01-05')); assert.deepEqual(a.map(x => x.d), a.map(x => x.d).sort());
assert.ok(!a.some(x => /kinderbijslag/.test(x.t))); assert.ok(MA.list(D, ['kid'], {}, day).some(x => /kinderbijslag/.test(x.t)));
// own dates: 3 months before, end of a short month, and "today" when the reminder day has passed
const p = v => MA.list({ rows: [], own: D.own }, [], { permit: v }, day).map(x => x.d);
assert.deepEqual(p('2027-05-31'), ['2027-02-28', '2027-05-31']); assert.deepEqual(p('2027-01-10'), [day, '2027-01-10']); assert.deepEqual(p('2026-12-01'), []);
assert.equal(MA.list({ rows: [], own: D.own }, [], { job: '2027-06-30' }, day)[0].d, '2027-05-30');
assert.equal(MA.left('2027-03-29', '2027-03-27'), 2);
// calendar file: every line at most 75 bytes, one event per date with its own id, reminders only for deadlines
const all = MA.list(D, ['toe', 'kid', 'g8', 'prg', 'work', 'zzp', 'stu', 'duo', 'rent', 'aow'], { apk: '2027-08-01' }, day), f = MA.ics(all, 'مواعيدي', 'https://gidsnederland.nl');
assert.ok(f.split('\r\n').every(x => Buffer.byteLength(x) <= 75)); assert.equal(f.match(/BEGIN:VEVENT/g).length, all.length); assert.equal(new Set(all.map(x => x.id)).size, all.length);
assert.ok(!MA.ics(all.filter(x => x.k === 'p'), 'x', '').includes('VALARM')); assert.match(f, /TRIGGER:-P6DT15H/);
console.log('mijn-agenda: ok', all.length, 'dates');
