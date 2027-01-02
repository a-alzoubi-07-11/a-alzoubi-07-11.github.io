const assert = require('node:assert');
const fs = require('node:fs');
(async () => {
  const m = await import('data:text/javascript,' + encodeURIComponent(fs.readFileSync('cloudflare/admin-worker.js', 'utf8')));
  let put;
  global.fetch = async (url, init = {}) => {
    if (init.method === 'PUT') { put = { url, body: JSON.parse(init.body) }; return new Response(JSON.stringify({ content: { sha: 's2' } })); }
    return new Response(JSON.stringify({ sha: 's1', content: Buffer.from('{"items":[{"t":"عربي"}]}').toString('base64') }));
  };
  const env = { ADMIN_KEY: 'x'.repeat(24), GITHUB_TOKEN: 'dummy', MESSAGES: { list: async () => ({ keys: [] }) } };
  const auth = { Authorization: 'Bearer ' + env.ADMIN_KEY };
  const call = (path, init = {}) => m.default.fetch(new Request('https://a.test' + path, init), env);
  assert.equal((await call('/messages')).status, 401);
  assert.equal((await call('/file?path=assets/partners.json', { headers: { Authorization: 'Bearer wrong' } })).status, 401);
  assert.equal((await call('/file?path=CNAME', { headers: auth })).status, 404);
  assert.equal((await (await call('/file?path=assets/partners.json', { headers: auth })).json()).doc.items[0].t, 'عربي');
  const bad = await call('/file?path=assets/partners.json', { method: 'PUT', headers: auth, body: '{"sha":"s1","doc":{}}' });
  assert.equal(bad.status, 400);
  assert.equal((await call('/file?path=data/vacancies.json', { method: 'PUT', headers: auth, body: '{}' })).status, 404);
  const other = await m.default.fetch(new Request('https://a.test/messages', { headers: auth }), { Admin_key: env.ADMIN_KEY, MESSAGES: env.MESSAGES });
  assert.equal(other.status, 200);
  await call('/file?path=assets/partners.json', { method: 'PUT', headers: auth, body: JSON.stringify({ sha: 's1', doc: { items: [{ t: 'عربي' }] } }) });
  assert.equal(JSON.parse(Buffer.from(put.body.content, 'base64').toString()).items[0].t, 'عربي');
  assert.equal(put.body.branch, 'main');
  // statistics: a real RSA key signs, Google is faked
  const pem = require('node:crypto').generateKeyPairSync('rsa', { modulusLength: 2048 }).privateKey.export({ type: 'pkcs8', format: 'pem' });
  global.fetch = async (url) => new Response(JSON.stringify(url.includes('oauth2') ? { access_token: 't' } : url.includes('searchConsole') || url.includes('searchconsole') ? { rows: [{ keys: ['2027-01-01'], clicks: 3, impressions: 9 }] } : { rows: [{ dimensionValues: [], metricValues: [{ value: '5' }, { value: '7' }] }] }));
  const full = { ...env, COUNTERS: { get: async () => '42' }, Google_key: JSON.stringify({ client_email: 'a@b.c', private_key: pem }), GA4_PROPERTY: '1' };
  const st = await (await m.default.fetch(new Request('https://a.test/stats', { headers: auth }), full)).json();
  assert.equal(st.visits, 42);
  assert.deepEqual(st.search.days, [['2027-01-01', 3, 9]]);
  assert.deepEqual(st.analytics.total, ['5', '7']);
  const off = await (await m.default.fetch(new Request('https://a.test/stats', { headers: auth }), { ...env, COUNTERS: full.COUNTERS })).json();
  assert.equal(off.search.error, 'off');
  const page = await (await call('/')).text();
  new Function(page.split('<script>')[1].split('</script>')[0]); // the dashboard script parses
  console.log('admin worker: auth, allowed files, save and page script ok');
})().catch((e) => { console.error(e); process.exit(1); });
