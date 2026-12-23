/* Every row of the official Dienst Toeslagen monthly tables 2026 and 2027 (steps of € 500, read 23 December 2026):
 * https://www.belastingdienst.nl/wps/wcm/connect/nl/zorgtoeslag/content/hoeveel-zorgtoeslag */
const assert = require('assert');
const { calcZorgtoeslag } = require('../assets/calc-zorgtoeslag.js');
const T = {"2026": {"single": {"from": 29500, "months": [129, 126, 120, 114, 109, 103, 97, 91, 86, 80, 74, 69, 63, 57, 51, 46, 40, 34, 28, 23, 17, 11, 6]}, "partner": {"from": 29500, "months": [246, 243, 238, 232, 226, 221, 215, 209, 203, 198, 192, 186, 180, 175, 169, 163, 158, 152, 146, 140, 135, 129, 123, 118, 112, 106, 100, 95, 89, 83, 78, 72, 66, 60, 55, 49, 43, 37, 32, 26, 20, 15, 9, 3]}}, "2027": {"single": {"from": 30500, "months": [140, 139, 134, 128, 122, 116, 111, 105, 99, 93, 88, 82, 76, 70, 65, 59, 53, 48, 42, 36, 30, 25, 19, 13, 7, 2]}, "partner": {"from": 30500, "months": [270, 269, 263, 257, 251, 246, 240, 234, 228, 223, 217, 211, 206, 200, 194, 188, 183, 177, 171, 165, 160, 154, 148, 142, 137, 131, 125, 120, 114, 108, 102, 97, 91, 85, 79, 74, 68, 62, 56, 51, 45, 39, 34, 28, 22, 16, 11, 5]}}};
let n = 0;
for (const y in T) for (const k in T[y]) T[y][k].months.forEach((m, i) => {
  const income = T[y][k].from + 500 * i; n++;
  assert.strictEqual(calcZorgtoeslag({ year: +y, partner: k === 'partner', income }).amountMonth, m, [y, k, income].join(' '));
});
assert.deepStrictEqual(calcZorgtoeslag({ year: 2027, income: 43100 }).reasons, ['income']);
assert.deepStrictEqual(calcZorgtoeslag({ year: 2027, income: 30000, assets: 119123 }).reasons, ['assets']);
assert.strictEqual(calcZorgtoeslag({ year: 2027, partner: true, partnerInsured: false, income: 30000 }).amountMonth, 135);
console.log('zorgtoeslag: ' + n + ' official table rows match');
