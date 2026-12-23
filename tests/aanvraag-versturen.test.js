// Secure-mail tool: message text, file rules (PDF/JPG, 10 MB) and splitting over messages of 20 MB.
const assert = require('assert');
const { subject, letter, problem, pack } = require('../assets/aanvraag-versturen.js');
assert.strictEqual(subject('eu'), 'Aanvraag EU-langdurig ingezetene');
const l = letter('ver', ' Sara ', '', '1990-02-01', ['a.pdf']);
assert(l.includes('Mijn naam is Sara.') && l.includes('[V-nummer]') && l.includes('01-02-1990') && l.includes('- a.pdf') && l.endsWith('Sara'));
assert(!letter('eu', '', '', '').includes('Bijlagen'));
assert(!/\d/.test(subject('gez')), 'no numbers in the subject');
assert.deepStrictEqual(['a.PDF', 'b.jpeg', 'c.docx'].map(name => problem({ name, size: 1 })), ['', '', 'type']);
assert.strictEqual(problem({ name: 'a.pdf', size: 10e6 }), '');
assert.strictEqual(problem({ name: 'a.pdf', size: 10e6 + 1 }), 'size');
const f = (name, mb) => ({ name, size: mb * 1e6 });
assert.deepStrictEqual(pack([f('a.pdf', 4), f('b.pdf', 9), f('c.pdf', 9), f('d.pdf', 2), f('x.zip', 1)]).map(m => m.size / 1e6), [20, 4]);
console.log('aanvraag-versturen: message, file rules and splitting match');
