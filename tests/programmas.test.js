// Which work programme fits whom (conditions read on the official pages, 23 December 2026).
const assert = require('assert');
const { missing, closed } = require('../assets/programmas.js');
const energy = { st: 'a', nl: 1 }, accenture = { st: 'au', nl: 0, en: true, uni: true }, academy = { st: 'auw', nl: 1, or: true };
const permitA2 = { st: 'a', nl: 1, en: false, uni: false };
assert.deepStrictEqual(missing(energy, permitA2), []);
assert.deepStrictEqual(missing(energy, { ...permitA2, nl: 0 }), ['nl1']);
assert.deepStrictEqual(missing(energy, { ...permitA2, st: 'w' }), ['st']);
assert.deepStrictEqual(missing(accenture, permitA2), ['en', 'uni']);
assert.deepStrictEqual(missing(accenture, { st: 'u', nl: 0, en: true, uni: true }), []);
assert.deepStrictEqual(missing(academy, { st: 'w', nl: 0, en: true, uni: false }), []);
assert.deepStrictEqual(missing(academy, { st: 'w', nl: 0, en: false, uni: false }), ['or']);
assert.strictEqual(closed('2027-01-05', new Date(2027, 0, 5, 12)), false);
assert.strictEqual(closed('2027-01-05', new Date(2027, 0, 6, 1)), true);
assert.strictEqual(closed('', new Date()), false);
console.log('programmas: conditions and closing dates match');
