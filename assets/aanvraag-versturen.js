/* Message and file check for sending a new application to the IND by secure mail. Nothing leaves the browser. */
const AV = (() => {
  const FILE = 10e6, MAIL = 20e6;
  const KINDS = {
    eu: ['EU-langdurig ingezetene', 'een EU-verblijfsvergunning voor langdurig ingezetenen'],
    reg: ['verblijfsvergunning regulier voor onbepaalde tijd', 'een verblijfsvergunning regulier voor onbepaalde tijd'],
    ver: ['verlenging verblijfsvergunning', 'de verlenging van mijn verblijfsvergunning'],
    gez: ['gezinshereniging', 'gezinshereniging'],
  };
  const subject = k => 'Aanvraag ' + KINDS[k][0];
  const letter = (k, name, vnr, born, files = []) => {
    const n = name.trim() || '[naam]', ids = [];
    ids.push('V-nummer: ' + (vnr.trim() || '[V-nummer]'), 'Geboortedatum: ' + (born ? born.split('-').reverse().join('-') : '[geboortedatum]'));
    return ['Geachte heer/mevrouw,', '', `Mijn naam is ${n}.`, `Hierbij dien ik een aanvraag in voor ${KINDS[k][1]}.`,
      'Via dit beveiligde berichtenkanaal stuur ik u mijn aanvraag en de bijbehorende documenten.', '', ...ids, '',
      ...(files.length ? ['Bijlagen:', ...files.map(f => '- ' + f), ''] : []),
      'Alvast hartelijk dank voor uw tijd en medewerking.', '', 'Met vriendelijke groet,', n].join('\n');
  };
  const problem = f => !/\.(pdf|jpe?g)$/i.test(f.name) ? 'type' : f.size > FILE ? 'size' : '';
  const pack = files => {  // biggest first, into messages of at most 20 MB
    const mails = [];
    for (const f of files.filter(x => !problem(x)).sort((a, b) => b.size - a.size)) {
      let m = mails.find(x => x.size + f.size <= MAIL);
      if (!m) mails.push(m = { size: 0, files: [] });
      m.size += f.size; m.files.push(f);
    }
    return mails;
  };
  return { subject, letter, problem, pack };
})();
if (typeof module !== 'undefined') module.exports = AV;
else (() => {
  const app = document.getElementById('tc-app'), form = app.querySelector('form'), $ = s => app.querySelector(s), T = app.dataset;
  let files = [];
  app.querySelectorAll('.zv-js').forEach(e => { e.hidden = false; });
  const mb = n => '\u2066' + (n / 1e6).toLocaleString('nl-NL', { maximumFractionDigits: 1 }) + ' MB\u2069';  // isolate: keeps «18,5 MB» in order in Arabic
  const draw = () => {
    const d = new FormData(form), ok = files.filter(f => !AV.problem(f));
    $('#zv-sub').textContent = AV.subject(d.get('kind'));
    $('#zv-msg').textContent = AV.letter(d.get('kind'), d.get('name'), d.get('vnr'), d.get('born'), ok.map(f => f.name));
    const out = $('#zv-files'), mails = AV.pack(files); out.replaceChildren(); out.hidden = !files.length;
    const line = (txt, cls) => { const p = document.createElement('p'); p.textContent = txt; p.className = cls; out.append(p); };
    files.forEach(f => { const p = AV.problem(f); if (p) line(`${f.name}: ${p === 'type' ? T.type : T.size}`, 'bad'); });
    if (mails.length === 1) line(`${T.one} (${mb(mails[0].size)})`, 'good');
    else mails.forEach((m, i) => line(`${T.mail} ${i + 1} (${mb(m.size)}): ${m.files.map(f => f.name).join(', ')}`, 'good'));
  };
  form.addEventListener('input', draw);
  form.addEventListener('submit', e => e.preventDefault());
  $('#zv-in').addEventListener('change', e => { files = [...e.target.files]; draw(); });
  app.querySelectorAll('[data-copy]').forEach(b => {
    const label = b.textContent;
    b.addEventListener('click', async () => {
      const el = $(b.dataset.copy);
      try { await navigator.clipboard.writeText(el.textContent); b.textContent = T.done; setTimeout(() => { b.textContent = label; }, 2000); }
      catch { getSelection().selectAllChildren(el); }
    });
  });
  draw();
})();
