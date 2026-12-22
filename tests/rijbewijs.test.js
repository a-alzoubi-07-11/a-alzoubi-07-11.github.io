// Exchange check: RDW rules and RDW's own example. Run: node tests/rijbewijs.test.js
const{decide}=require('../assets/rijbewijs-omwisselen.js');let fail=0;
const D=s=>{const[y,m,d]=s.split('-').map(Number);return new Date(y,m-1,d)},iso=d=>d?d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'):null;
const T=(n,q,v,until)=>{const r=decide(Object.assign({now:D('2026-12-22'),moved:D('2026-03-01'),issued:D('2019-01-01'),valid:true,ruling:false,permit:true,lived:true,heavy:false},q));if(r.v!==v||iso(r.until)!==until){fail++;console.log('FAIL',n,r.v,iso(r.until))}};
T('Syria: exam, 185 days',{k:'other'},'exam','2026-09-02');
T('any country with expat scheme',{k:'other',ruling:true},'swap','2026-09-02');
T('expat scheme, expired licence',{k:'other',ruling:true,valid:false},'exam',null);
T('Japan',{k:'list'},'swap','2026-09-02');
T('Korea, lived there too short',{k:'list',lived:false},'exam','2026-09-02');
T('list country, waiting for permit',{k:'list',permit:false},'wait','2026-09-02');
T('RDW example, category B',{k:'eu',moved:D('2024-06-15')},'swap','2034-01-01');
T('RDW example, category C',{k:'eu',moved:D('2024-06-15'),heavy:true},'swap','2026-06-15');
T('EU licence older than 15 years',{k:'eu',issued:D('2008-05-01'),moved:D('2026-02-01')},'swap','2028-02-01');
T('EU expired: exchange, no driving',{k:'eu',valid:false},'swap',null);
T('EU issued after moving',{k:'eu',issued:D('2026-05-01')},'swap',null);
T('Ukraine, temporary protection',{k:'ua',valid:false},'exam',null);
if(!fail)console.log('ok   12 driving licence exchange cases');process.exit(fail?1:0);
