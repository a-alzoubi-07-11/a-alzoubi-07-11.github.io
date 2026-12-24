// Professions data and the Stagemarkt links of the placement finder.
const assert = require('assert'), fs = require('fs');
const { norm, match, link, near } = require('../assets/mbo.js');
assert.strictEqual(norm('مُمَرِّضة أولى'), 'ممرضه اولي');
assert(match(norm('كهربائي Elektricien'), 'الكهربائي') && match(norm('Café-monteur'), 'cafe') && !match(norm('kapper'), 'bakker'));
assert.strictEqual(link('stages', { c: '27097', l: 2 }, ' Den Haag ', 25), 'https://stagemarkt.nl/stages?opleidingsniveau=2&crebocode=27097&plaatsPostcode=Den%20Haag&straal=25');
assert.strictEqual(near('', 25), '');
const facts = JSON.parse(fs.readFileSync(__dirname + '/../tools/pages/mbo/facts.json')), jobs = JSON.parse(fs.readFileSync(__dirname + '/../assets/mbo-jobs.json'));
assert.strictEqual(facts.length, jobs.length); assert.strictEqual(new Set(jobs.map(j => j[0])).size, jobs.length);
for (const j of jobs) { assert(/^\d{5}$/.test(j[0]) && j[1] && j[2] && j[3] && j[4] >= 1 && j[4] <= 4 && j[6] <= 5 && j[7] <= 5, j[1]); }
for (const f of facts) { assert(f.w >= 0 && f.w < 60 && f.jo <= 10 && f.jb <= 10, f.t); }
for (const p of ['', 'nl/', 'en/']) { const h = fs.readFileSync(`${__dirname}/../${p}mbo-beroepen.html`, 'utf8'); assert(jobs.every(j => h.includes(`id="b${j[0]}"`)), p); }
console.log(`mbo: ${jobs.length} professions, links and pages match`);
