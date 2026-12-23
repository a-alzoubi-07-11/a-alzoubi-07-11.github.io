/* Route to work: the government's COA example and the first step and programmes per situation. */
const assert = require('assert');
const { plan, keep, message } = require('../assets/werk-route.js');
assert.deepStrictEqual(keep(1300), { pay: 563.49, keep: 736.51 });   // example on rijksoverheid.nl
assert.deepStrictEqual(keep(600), { pay: 450, keep: 150 });
assert.deepStrictEqual(keep(0), { pay: 0, keep: 0 });
const st = { who: 'status', inc: 'bijstand', ib: true, study: true, b1: false, kids: false };
assert.strictEqual(plan(st)[0], 'startbaan');
assert.strictEqual(plan({ ...st, ib: false })[0], 'gemeente');
assert.strictEqual(plan({ ...st, inc: 'uwv' })[0], 'proef');
assert(!plan(st).includes('proef'), 'the UWV trial placement needs a UWV benefit');
assert(!plan(st).includes('uaf') && plan({ ...st, b1: true }).includes('uaf'), 'UAF needs B1');
assert(!plan({ ...st, study: false, b1: true }).includes('uaf'));
assert.strictEqual(plan({ who: 'asiel', wait: 'lt6' })[0], 'wait');
assert.strictEqual(message({ who: 'asiel', wait: 'lt6' }), null);
assert.strictEqual(plan({ who: 'asiel', wait: 'ge6' })[0], 'twv');
for (const inc of ['bijstand', 'geen', 'uwv', 'werk']) for (const ib of [true, false]) for (const study of [true, false]) for (const b1 of [true, false]) for (const kids of [true, false]) {
  const s = { who: 'status', inc, ib, study, b1, kids }, p = plan(s);
  assert.strictEqual(new Set(p).size, p.length);
  assert(message(s).text.includes('[je naam]'));
}
console.log('werk-route: official example, first steps and conditions match');
