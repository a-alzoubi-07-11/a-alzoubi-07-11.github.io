// Dutch practice bank: structure, both languages, model answers within their own word range. Run: node tests/taal.test.js
global.window={};require("../assets/taal/a.js");require("../assets/taal/b.js");require("../assets/taal/a2b1.js");require("../assets/taal/b2c1.js");require("../assets/taal/thema.js");const B=window.GN_TAAL;let fail=0,mc=0,op=0;const bad=m=>{console.log("FAIL "+m);fail++};
const pair=(p,id)=>{if(!Array.isArray(p)||p.length!==2||!p[0]||!p[1]||!/[؀-ۿ]/.test(p[0])||/[؀-ۿ]/.test(p[1]))bad(id+": needs [Arabic, Dutch]")};
for(const l of ["a1","a2","b1","b2","b2p","c1"]){const D=B[l];if(!D){bad("missing "+l);continue}const seen=new Set();
 for(const k of ["g","v","r","l"])(k==="g"||k==="v"?D[k]:[].concat(D[k]).flatMap(P=>P.q)).forEach((q,i)=>{const id=l+"."+k+"."+i;mc++;
  if(q.length!==4||q[1].length!==3||new Set(q[1]).size!==3)bad(id+": options");
  pair(q[2],id+" rule");if(q[3].length!==3)bad(id+": every option needs its own reason");q[3].forEach(w=>pair(w,id+" why"));
  if(seen.has(k+q[0]+q[1][0]))bad(id+": duplicate");seen.add(k+q[0]+q[1][0])});
 D.sets.forEach(s=>{pair(s.t,l+" set");if(s.from+s.n>D[s.k].length)bad(l+" set "+s.t[1]+": range")});if(D.v.length!==D.sets.filter(s=>s.k==="v").reduce((a,s)=>a+s.n,0)||!D.v.length)bad(l+": every word question needs a set");
 for(const k of ["w","s"])D[k].forEach((q,i)=>{const id=l+"."+k+"."+i,n=q.m.split(/\s+/).length;op++;pair(q.t,id);q.c.forEach(c=>pair(c,id));
  if(k==="w"&&(n<q.n[0]||n>q.n[1]))bad(id+": model has "+n+" words, range "+q.n)});}
require("../assets/taal/en.js");(function walk(x){if(Array.isArray(x)&&x.length===2&&typeof x[1]==="string"&&/[\u0600-\u06ff]/.test(x[0])){if(!window.GN_TAAL_EN[x[1]])bad("no English in assets/taal/en.js for: "+x[1])}else if(x&&typeof x==="object")Object.values(x).forEach(walk)})(B);
if(!fail)console.log("ok   "+mc+" explained questions, "+op+" writing and speaking tasks, 6 levels");process.exit(fail?1:0);
