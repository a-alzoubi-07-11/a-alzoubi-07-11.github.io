// Professional vocabulary: 300 terms per profession, no duplicates, 4+ per topic. Run: node tests/vaktaal.test.js
let fail=0;const bad=m=>{console.log('FAIL '+m);fail=1};
for(const p of ['it','med','civ']){const g=require('../assets/vaktaal/'+p+'.json'),all=g.flatMap(x=>x[1]);
 if(all.length<300)bad(p+': only '+all.length);
 for(const i of [0,1,2])if(new Set(all.map(w=>w[i])).size!==all.length)bad(p+': duplicate in column '+i);
 for(const [t,w] of g){if(t.length!==3||w.length<4)bad(p+': topic '+t[1])}
 for(const w of all)if(!/[\u0600-\u06ff]/.test(w[2])||/[\u0600-\u06ff]/.test(w[0]+w[1]))bad(p+': languages '+w[0])}
if(!fail)console.log('ok   professional vocabulary');process.exit(fail);
