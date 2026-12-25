// Run: node tests/guide-phones.test.js  (phone numbers in guides become tap-to-call links, amounts and codes do not)
const assert = require('assert'), src = require('fs').readFileSync(__dirname + '/../assets/guide.js', 'utf8');
const PHONE = eval(/const PHONE=(\/.*\/g);/.exec(src)[1]), find = t => (t.match(PHONE) || []);
for (const n of ['0800-2000', '0800 1508', '0900-8844', '0900 821 21 66', '0900 00 24', '0800-33 55 555', '14 053', '088 786 73 72', '088-8009000', '053-481 79 00', '088-787 1234', '+31 20 22 888 00', '+31 (0)70 356 93 35', '+31 247 247 247']) assert.deepEqual(find('bel ' + n + ' of mail'), [n], n);
for (const n of ['€ 14 053', '€ 1.347', '2.694 €', 'NL04 RABO 0200 1122 44', '2026-2027', '14 000', '35.747', '0,5', '14 dagen', '28.406 euro']) assert.deepEqual(find(n), [], n);
console.log('guide-phones: ok');
