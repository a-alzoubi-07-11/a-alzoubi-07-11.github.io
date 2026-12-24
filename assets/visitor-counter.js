/* Total visits, one quiet line in the footer. A visit = arriving from outside the site.
   Nothing is stored on the device. Server: cloudflare/visitor-counter-worker.js */
(()=>{"use strict";
if(location.hostname!=="gidsnederland.nl")return;
const nav=performance.getEntriesByType("navigation")[0];
let from="";try{from=new URL(document.referrer).hostname}catch{}
const arrived=(!nav||nav.type==="navigate")&&from!==location.hostname;
const L={nl:["Bezoeken","nl-NL"],en:["Visits","en-GB"]}[document.documentElement.lang.slice(0,2)]||["زيارات الموقع","ar-u-nu-latn"];
fetch("https://gidsnederland-counter.a-alzoubi-07-11.workers.dev/count"+(arrived?"?increment=1":""),{cache:"no-store"})
 .then(r=>r.ok?r.json():Promise.reject())
 .then(({total})=>{
  const foot=document.querySelector(".gn-foot .gf-in")||[...document.querySelectorAll("body footer")].pop();
  if(!foot||!Number.isSafeInteger(total)||total<1)return;
  const p=document.createElement("p");p.id="gids-visits";
  p.style.cssText="margin:8px 0 0;font-size:12.5px;color:#6e6e73";
  p.textContent=L[0]+": "+new Intl.NumberFormat(L[1]).format(total);
  foot.append(p);
 }).catch(()=>{});
})();
