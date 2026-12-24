// Privacy choice in the browser (needs the local server on :8765 and Playwright).
const {chromium}=require("playwright"),assert=require("assert");
(async()=>{const b=await chromium.launch();
 for(const [path,lang] of [["/","ar"],["/nl/","nl"],["/en/","en"]]){
  const c=await b.newContext(),p=await c.newPage(),google=[];
  await p.route(/^https:/,r=>{if(/google|doubleclick/.test(r.request().url()))google.push(r.request().url());return r.abort();});
  await p.goto("http://localhost:8765"+path);await p.waitForSelector("#mbo-consent");
  const [no,yes]=await p.$$eval("#mbo-consent button",x=>x.map(e=>{const s=getComputedStyle(e),r=e.getBoundingClientRect();return [s.color,s.backgroundColor,s.fontWeight,Math.round(r.height)].join();}));
  assert.equal(no,yes,"equal buttons");assert.equal(google.length,0,"no Google before a choice");
  await p.click("[data-no]");await p.reload();await p.waitForTimeout(300);
  assert.equal(await p.$("#mbo-consent"),null,"choice remembered");assert.equal(google.length,0,"no Google after decline");
  await p.click("[data-cookie-settings]");await p.click("[data-yes]");await p.waitForTimeout(300);
  assert.equal(google.length,1,"Analytics after accept");
  await p.evaluate(()=>{document.cookie="_ga=x;path=/";document.cookie="_ga_AB=x;path=/";});
  await p.click("[data-cookie-settings]");await p.click("[data-no]");
  assert.equal(await p.evaluate(()=>document.cookie),"","cookies removed");
  await p.evaluate(()=>localStorage.setItem("gn-consent",JSON.stringify({v:1,stats:true,t:Date.now()-181*864e5})));await p.reload();
  await p.waitForSelector("#mbo-consent");console.log("ok   consent "+lang);await c.close();}
 await b.close();})().catch(e=>{console.error("FAIL",e.message);process.exit(1);});
