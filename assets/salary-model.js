/* مصدر الأرقام الوحيد data/rates.json؛ فشل التحميل يوقف الحساب ولا يعيد أرقاماً قديمة.
   salary = 2026, salary2027 = 2027. كل سنة لها validUntil خاص بها. */
(()=>{'use strict';let data=null;
const ok=s=>s&&s.status==='verified'&&Array.isArray(s.taxRates)&&s.taxRates.length===3&&Array.isArray(s.thresholds)&&s.thresholds.length===2;
const ready=fetch('/data/rates.json',{cache:'no-cache'}).then(r=>{if(!r.ok)throw Error('Rates unavailable');return r.json();}).then(d=>{
 if(d.schemaVersion!==1||!ok(d.salary))throw Error('Unverified rates');data=d;return d;
});
const table=year=>year===2027?data.salary2027:data.salary;
function years(){
 if(!data)return[];const today=new Date().toISOString().slice(0,10);
 return [[2026,data.salary,data.salary.validUntil||data.validUntil],[2027,data.salary2027,data.salary2027&&data.salary2027.validUntil]]
  .filter(([,s,until])=>ok(s)&&(!until||today<=until)).map(([y])=>y);
}
function annual(gross,credits=true,year=2026){
 if(!data)throw Error('Rates not ready');if(!Number.isFinite(gross)||gross<0||gross>2000000)throw RangeError('Invalid gross');
 const s=table(year);if(!ok(s))throw Error('No rates for '+year);
 const [a,b]=s.thresholds,[r1,r2,r3]=s.taxRates;
 const before=Math.min(gross,a)*r1+Math.max(0,Math.min(gross,b)-a)*r2+Math.max(0,gross-b)*r3;
 const g=s.generalCredit,general=gross<=g.threshold?g.maximum:gross<=g.end?Math.max(0,g.maximum-g.reductionRate*(gross-g.threshold)):0;
 const e=s.employmentCredit;let employment=0;
 for(let i=0;i<4;i++)if(gross<=e.thresholds[i]){employment=Math.max(0,e.bases[i]+e.rates[i]*(gross-(i?e.thresholds[i-1]:0)));break;}
 const applied=credits?Math.min(before,general+employment):0,tax=Math.max(0,before-applied);
 return {year,gross,taxBefore:before,general:credits?general:0,employment:credits?employment:0,credits:applied,tax,net:gross-tax};
}
window.GuideSalary={annual,ready,years};
window.GuideSalary2026={annual:(g,c)=>annual(g,c,2026),ready};
})();
