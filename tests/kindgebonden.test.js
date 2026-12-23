/* Child-related budget: the official 2026 example of Dienst Toeslagen, and the 2027 amounts of Staatscourant 2026, 43045. */
const assert = require('assert');
const { calcKindgebondenbudget: c } = require('../assets/calc-kindgebondenbudget.js');
assert.strictEqual(c({ partner: true, income: 45000, kids0to11: 2 }).amountMonth, 392);           // official example 2026
assert.strictEqual(c({ year: 2027, partner: true, income: 40000, kids0to11: 1 }).amountYear, 2716);
assert.strictEqual(c({ year: 2027, income: 30000, kids0to11: 2 }).amountYear, 2 * 2716 + 3505);
assert.strictEqual(c({ year: 2027, income: 30000, kids12to15: 1, kids16to17: 1 }).amountYear, 2 * 2716 + 3505 + 743 + 990);
assert.strictEqual(c({ year: 2027, partner: true, income: 41560, kids0to11: 1 }).amountYear, 2716 - 80.5);  // 8,05% above € 40.560
assert.deepStrictEqual(c({ year: 2027, income: 30000, assets: 119123, kids0to11: 1 }).reasons, ['assets']);
console.log('kindgebonden budget: official example 2026 and amounts 2027 match');
