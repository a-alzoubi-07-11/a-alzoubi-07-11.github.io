// Contact worker: only our site, only GET /contact, limited per visitor, nothing about other ids.
const fs = require('fs'), path = require('path'), assert = require('assert');
(async () => {
  const src = fs.readFileSync(path.join(__dirname, '../cloudflare/jobs-contact-worker.js'), 'utf8');
  const w = (await import('data:text/javascript,' + encodeURIComponent(src))).default;
  const env = ok => ({ LIMIT: { limit: async () => ({ success: ok }) }, CONTACTS: { get: async id => id === 'kok-ab12' ? { email: 'a@b.nl' } : null } });
  const go = async (url, o = {}) => { const r = await w.fetch(new Request('https://x.dev' + url, { headers: { Origin: o.origin || 'https://gidsnederland.nl' }, method: o.method || 'GET' }), env(o.ok !== false)); return [r.status, await r.json()]; };
  assert.deepStrictEqual(await go('/contact?id=kok-ab12'), [200, { email: 'a@b.nl' }]);
  assert.strictEqual((await go('/contact?id=kok-ab13'))[0], 404);
  assert.strictEqual((await go('/contact?id=../x'))[0], 404);
  assert.strictEqual((await go('/list'))[0], 404);
  assert.strictEqual((await go('/contact?id=kok-ab12', { method: 'DELETE' }))[0], 404);
  assert.strictEqual((await go('/contact?id=kok-ab12', { origin: 'https://evil.nl' }))[0], 403);
  assert.strictEqual((await go('/contact?id=kok-ab12', { ok: false }))[0], 429);
  const saved = [], post = async (body, ok = true) => (await w.fetch(new Request('https://x.dev/message', { method: 'POST', headers: { Origin: 'https://gidsnederland.nl' }, body }), { FORM_LIMIT: { limit: async () => ({ success: ok }) }, MESSAGES: { put: async (k, v) => saved.push(JSON.parse(v)) } })).status;
  const good = { name: 'A', email: 'a@b.nl', message: 'hi', topic: 'x' };
  assert.strictEqual(await post(JSON.stringify(good)), 200);
  assert.deepStrictEqual([saved.length, saved[0].topic], [1, 'other']);
  assert.strictEqual(await post(JSON.stringify({ ...good, email: 'no' })), 400);
  assert.strictEqual(await post('{'), 400);
  assert.strictEqual(await post(JSON.stringify({ ...good, message: 'x'.repeat(4001) })), 400);
  assert.strictEqual(await post(JSON.stringify({ ...good, website: 'bot' })), 200);
  assert.strictEqual(await post(JSON.stringify(good), false), 429);
  assert.strictEqual(saved.length, 1);
  console.log('contact worker: origin, path, id and rate limit match');
})().catch(e => { console.error(e); process.exit(1); });
