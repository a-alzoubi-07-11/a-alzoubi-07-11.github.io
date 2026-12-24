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
  console.log('contact worker: origin, path, id and rate limit match');
})().catch(e => { console.error(e); process.exit(1); });
