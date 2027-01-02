// One owner dashboard for gidsnederland.nl (not deployed by this repo). The site's data lives in git, so the dashboard
// edits those files through the GitHub API: every change is a commit, with history and undo.
// Bindings: MESSAGES (contact form KV), rate limit LIMIT. Secrets set in the Cloudflare dashboard, never in the repo:
// ADMIN_KEY (16+ characters) and GITHUB_TOKEN (fine-grained: this repository only, Contents read and write).
const REPO = "a-alzoubi-07-11/a-alzoubi-07-11.github.io";
const FILES = { "assets/rijscholen.json": ["theory", "instructors"], "assets/partners.json": ["items"], "assets/news-ticker.json": ["items"], "data/vacancies.json": null, "data/job-sources.json": ["sources", "categories"], "assets/search-index.json": null };
const json = (body, status = 200) => new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store", "X-Robots-Tag": "noindex" } });
const digest = async (s) => new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s)));
async function allowed(request, env) {
  const key = (request.headers.get("Authorization") || "").replace(/^Bearer /, "");
  if (!env.ADMIN_KEY || env.ADMIN_KEY.length < 16 || !key) return false;
  const [a, b] = await Promise.all([digest(key), digest(env.ADMIN_KEY)]);
  return a.reduce((diff, x, i) => diff | (x ^ b[i]), 0) === 0;
}
const github = (env, path, init = {}) => fetch(`https://api.github.com/repos/${REPO}/contents/${path}`, { ...init,
  headers: { Authorization: "Bearer " + env.GITHUB_TOKEN, Accept: init.accept || "application/vnd.github+json", "User-Agent": "gidsnederland-admin", "X-GitHub-Api-Version": "2022-11-28" } });
const toB64 = (s) => { let bin = ""; for (const b of new TextEncoder().encode(s)) bin += String.fromCharCode(b); return btoa(bin); };
const fromB64 = (s) => new TextDecoder().decode(Uint8Array.from(atob(s.replace(/\n/g, "")), (c) => c.charCodeAt(0)));
async function read(env, path) {
  const r = await github(env, path + "?ref=main");
  if (!r.ok) throw new Error("GitHub " + r.status);
  const meta = await r.json();
  // files over 1 MB come without content
  const text = meta.content ? fromB64(meta.content) : await (await github(env, path + "?ref=main", { accept: "application/vnd.github.raw+json" })).text();
  return { sha: meta.sha, doc: JSON.parse(text) };
}
// Google numbers: a service account signs its own short-lived token (read-only scopes).
const b64url = (bytes) => btoa(String.fromCharCode(...new Uint8Array(bytes))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
const enc = (v) => b64url(new TextEncoder().encode(JSON.stringify(v)));
async function googleToken(env) {
  const key = JSON.parse(env.GOOGLE_KEY), now = Math.floor(Date.now() / 1000);
  const body = enc({ alg: "RS256", typ: "JWT" }) + "." + enc({ iss: key.client_email, aud: "https://oauth2.googleapis.com/token", iat: now, exp: now + 600,
    scope: "https://www.googleapis.com/auth/webmasters.readonly https://www.googleapis.com/auth/analytics.readonly" });
  const der = Uint8Array.from(atob(key.private_key.replace(/-----[^-]+-----|\s/g, "")), (c) => c.charCodeAt(0));
  const pk = await crypto.subtle.importKey("pkcs8", der, { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }, false, ["sign"]);
  const jwt = body + "." + b64url(await crypto.subtle.sign("RSASSA-PKCS1-v1_5", pk, new TextEncoder().encode(body)));
  const r = await fetch("https://oauth2.googleapis.com/token", { method: "POST", body: new URLSearchParams({ grant_type: "urn:ietf:params:oauth:grant-type:jwt-bearer", assertion: jwt }) });
  if (!r.ok) throw new Error("Google key refused " + r.status);
  return (await r.json()).access_token;
}
async function google(token, url, body) {
  const r = await fetch(url, { method: "POST", headers: { Authorization: "Bearer " + token, "Content-Type": "application/json" }, body: JSON.stringify(body) });
  if (!r.ok) throw new Error("Google " + r.status);
  return r.json();
}
const day = (ago) => new Date(Date.now() - ago * 864e5).toISOString().slice(0, 10);
async function search(token) {
  const q = (dimensions, rowLimit) => google(token, "https://searchconsole.googleapis.com/webmasters/v3/sites/" + encodeURIComponent("https://gidsnederland.nl/") + "/searchAnalytics/query",
    { startDate: day(30), endDate: day(1), dimensions, rowLimit });
  const [days, pages, queries] = await Promise.all([q(["date"], 40), q(["page"], 10), q(["query"], 10)]);
  const rows = (d) => (d.rows || []).map((r) => [r.keys[0], r.clicks, r.impressions]);
  return { days: rows(days), pages: rows(pages), queries: rows(queries) };
}
async function analytics(token, property) {
  const q = (dimensions, metrics, extra = {}) => google(token, `https://analyticsdata.googleapis.com/v1beta/properties/${property}:runReport`,
    { dateRanges: [{ startDate: "28daysAgo", endDate: "today" }], dimensions: dimensions.map((name) => ({ name })), metrics: metrics.map((name) => ({ name })), limit: 10, ...extra });
  const [total, countries, events] = await Promise.all([q([], ["activeUsers", "screenPageViews"]), q(["country"], ["activeUsers"]),
    q(["eventName"], ["eventCount"], { dimensionFilter: { filter: { fieldName: "eventName", stringFilter: { value: "partner_click" } } } })]);
  const rows = (d) => (d.rows || []).map((r) => [...(r.dimensionValues || []), ...r.metricValues].map((v) => v.value));
  return { total: rows(total)[0] || ["0", "0"], countries: rows(countries), clicks: rows(events)[0]?.[1] || "0" };
}
async function stats(env) {
  const out = { visits: Number(await env.COUNTERS.get("total-visits")) || 0 };
  const names = (await env.MESSAGES.list()).keys;
  out.messages = names.length;
  if (!env.GOOGLE_KEY) return { ...out, search: { error: "off" }, analytics: { error: "off" } };
  const fail = (e) => ({ error: String(e.message || e) });
  try {
    const token = await googleToken(env);
    out.search = await search(token).catch(fail);
    out.analytics = env.GA4_PROPERTY ? await analytics(token, env.GA4_PROPERTY).catch(fail) : { error: "off" };
  } catch (e) { out.search = out.analytics = fail(e); }
  return out;
}
export default {
  async fetch(request, env) {
    // secret names are case sensitive and were saved as Admin_key / Github_token: look them up in any case
    const secret = (name) => Object.entries(env).find(([k]) => k.toUpperCase() === name)?.[1];
    env = { ...env, ADMIN_KEY: secret("ADMIN_KEY"), GITHUB_TOKEN: secret("GITHUB_TOKEN"), GOOGLE_KEY: secret("GOOGLE_KEY"), GA4_PROPERTY: secret("GA4_PROPERTY") };
    const u = new URL(request.url), route = request.method + " " + u.pathname, path = u.searchParams.get("path") || "";
    if (route === "GET /") return new Response(PAGE, { headers: { "Content-Type": "text/html; charset=utf-8", "X-Robots-Tag": "noindex", "Referrer-Policy": "no-referrer",
      "Content-Security-Policy": "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; font-src https://gidsnederland.nl; connect-src 'self'; frame-ancestors 'none'" } });
    if (env.LIMIT && !(await env.LIMIT.limit({ key: request.headers.get("CF-Connecting-IP") || "unknown" })).success) return json({ error: "Too many requests" }, 429);
    if (!(await allowed(request, env))) return json({ error: "Unauthorized" }, 401);
    try {
      if (route === "GET /stats") return json(await stats(env));
      if (route === "GET /messages") {
        const keys = (await env.MESSAGES.list()).keys.map((k) => k.name).sort().reverse().slice(0, 100);
        return json(await Promise.all(keys.map(async (key) => ({ key, ...(await env.MESSAGES.get(key, "json")) }))));
      }
      if (route === "DELETE /messages") { await env.MESSAGES.delete(u.searchParams.get("key") || ""); return json({ ok: true }); }
      if (!Object.hasOwn(FILES, path)) return json({ error: "Not found" }, 404);
      if (route === "GET /file") return json(await read(env, path));
      if (route === "PUT /file" && FILES[path]) {
        const { sha, doc } = await request.json();
        if (typeof sha !== "string" || !FILES[path].every((k) => Array.isArray(doc?.[k]))) return json({ error: "Invalid" }, 400);
        const r = await github(env, path, { method: "PUT", body: JSON.stringify({ message: `Dashboard: update ${path}`, branch: "main", sha, content: toB64(JSON.stringify(doc, null, 2) + "\n") }) });
        if (!r.ok) return json({ error: r.status === 409 ? "Changed elsewhere, reload" : "GitHub " + r.status }, r.status === 409 ? 409 : 502);
        return json({ sha: (await r.json()).content.sha });
      }
      return json({ error: "Not found" }, 404);
    } catch (e) { return json({ error: String(e.message || e) }, 502); }
  },
};
// The page holds no data. Everything from files and visitors is written with textContent or as input values only.
const PAGE = `<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>لوحة تحكم دليل هولندا</title>
<style>@font-face{font-family:Cairo;font-weight:200 1000;font-display:swap;src:url(https://gidsnederland.nl/assets/fonts/cairo-arabic-wght-normal.woff2) format("woff2");unicode-range:U+0600-06FF,U+0750-077F,U+200C-200E,U+FB50-FDFF,U+FE70-FEFC}
@font-face{font-family:Cairo;font-weight:200 1000;font-display:swap;src:url(https://gidsnederland.nl/assets/fonts/cairo-latin-wght-normal.woff2) format("woff2");unicode-range:U+0000-00FF,U+2000-206F,U+20AC}
body{font:16px Cairo,system-ui,sans-serif;max-width:780px;margin:auto;padding:16px;background:#f5f5f7}.c{background:#fff;border-radius:14px;padding:14px;margin:10px 0}
button,input,textarea{font:inherit;padding:9px 14px;border-radius:10px;border:1px solid #ccc;margin:3px}button{background:#15803d;color:#fff;border:0}button.x{background:#9b1c31}nav button{background:#333}nav button[aria-current=true]{background:#15803d}
input,textarea{width:100%;box-sizing:border-box}label{display:block;font-size:13px;color:#555}pre{white-space:pre-wrap;word-break:break-word;font:inherit}h1,h2{font-family:inherit}a{color:#0b5cad}table{width:100%;border-collapse:collapse}td{border-bottom:1px solid #eee;padding:6px;word-break:break-word}</style>
<h1>لوحة تحكم دليل هولندا</h1>
<form id="login"><input id="key" type="password" placeholder="كلمة السر" autocomplete="current-password" required><button>دخول</button></form>
<nav id="nav" hidden></nav><p id="st" role="status"></p><main id="app"></main>
<script>
const $=(i)=>document.getElementById(i),el=(t,x,c)=>{const e=document.createElement(t);if(x)e.textContent=x;if(c)e.className=c;return e};
const btn=(text,fn,c)=>{const b=el("button",text,c);b.type="button";b.onclick=()=>Promise.resolve(fn()).catch(fail);return b};
const say=(t)=>$("st").textContent=t,fail=(e)=>say("ما مشي الحال: "+(e.message||e));
let key=sessionStorage.k||"";
const api=async(path,opt={})=>{const r=await fetch(path,{...opt,headers:{Authorization:"Bearer "+key}}),d=await r.json();if(!r.ok)throw new Error(r.status===401?"كلمة السر غلط":d.error);return d};
const RS="assets/rijscholen.json",PA="assets/partners.json",NW="assets/news-ticker.json";
// tab: [title, file, list inside the file, empty item for "add"]
const TABS={stats:["الإحصائيات"],msgs:["الرسائل والطلبات"],
 ins:["مدرّبين العملي",RS,"instructors",{name:"",school:"",cities:[],car:"both",languages:"",phone:"",website:""}],
 th:["دورات النظري",RS,"theory",{name:"",url:"",discount:"",code:""}],
 pa:["عروض الشركاء",PA,"items",{id:"",active:false,partner:"",url:"",start:"",end:"",code:"",title:{ar:"",nl:"",en:""},topics:[]}],
 nw:["شريط الأخبار",NW,"items",null],vac:["الوظائف"],src:["مصادر الوظايف","data/job-sources.json","sources",{id:"",type:"json",active:false,name:"",site:"",feed:"",approved:""}],pages:["صفحات الموقع"]};
const get=(file)=>api("/file?path="+encodeURIComponent(file));
const short=(x)=>{const t=x.partner||x.name||x.title;return [typeof t==="object"?t.ar:t,x.school,(x.cities||[]).join("، "),x.code,x.end&&"لحد "+x.end,x.active===false&&"(موقّف)"].filter(Boolean).join(" · ")};
function fields(obj,box,prefix=""){for(const [k,v] of Object.entries(obj)){const name=prefix+k;
  if(v&&typeof v==="object"&&!Array.isArray(v)){fields(v,box,name+".");continue}
  const l=el("label",name),i=el("input");i.name=name;i.dataset.type=Array.isArray(v)?"list":typeof v;i.value=Array.isArray(v)?v.join(", "):v;l.append(i);box.append(l)}}
function collect(form,base){const o=structuredClone(base);for(const i of form.querySelectorAll("input")){const p=i.name.split("."),last=p.pop();let t=o;for(const k of p)t=t[k]||(t[k]={});
  const v=i.value.trim();t[last]=i.dataset.type==="list"?v.split(/[,،]/).map((s)=>s.trim()).filter(Boolean):i.dataset.type==="boolean"?v==="true":v}
  for(const k of ["end","start","code","discount"])if(o[k]==="")delete o[k];return o}
async function change(file,fn){const f=await get(file);fn(f.doc);await api("/file?path="+encodeURIComponent(file),{method:"PUT",body:JSON.stringify(f)});say("انحفظ ✓ بيظهر على الموقع خلال دقايق")}
function editor(file,list,item,index,after){const form=el("form","","c");fields(item,form);const ok=el("button","احفظ");form.append(ok);
  form.onsubmit=(e)=>{e.preventDefault();const o=collect(form,item);change(file,(d)=>{if(index<0)d[list].push(o);else d[list][index]=o}).then(after).catch(fail)};return form}
async function show(id){
  const [title,file,list,empty]=TABS[id],app=$("app");say("…");app.textContent="";app.append(el("h2",title));
  for(const b of $("nav").children)b.setAttribute("aria-current",b.dataset.id===id);
  if(id==="stats"){const s=await api("/stats");
    const tile=(n,t)=>{const d=el("div","","c");d.append(el("h2",String(n)),el("p",t));app.append(d)};
    const table=(t,head,rows)=>{const d=el("div","","c"),tb=el("table");d.append(el("b",t),tb);for(const r of [head,...rows]){const tr=el("tr");for(const v of r){const td=el("td",String(v));td.dir="auto";tr.append(td)}tb.append(tr)}app.append(d)};
    const why=(e)=>e==="off"?"لسه مش مربوط":"ما مشي: "+e;
    tile(s.visits,"مجموع الزيارات (عدّاد الموقع، من أول ما تركّب)");tile(s.messages,"رسائل وطلبات محفوظة");
    const g=s.search;if(g.error)tile("—","بحث Google: "+why(g.error));else{const sum=(i)=>g.days.reduce((a,r)=>a+r[i],0);tile(sum(1),"ضغطات من بحث Google (30 يوم)");tile(sum(2),"ظهور بالبحث (30 يوم)");
      table("آخر الأيام",["اليوم","ضغطات","ظهور"],g.days.slice(-14).reverse());table("أكثر الصفحات",["الصفحة","ضغطات","ظهور"],g.pages.map((r)=>[r[0].replace("https://gidsnederland.nl",""),r[1],r[2]]));table("شو بيدوّروا الناس",["الكلمة","ضغطات","ظهور"],g.queries)}
    const a=s.analytics;if(a.error)tile("—","Google Analytics: "+why(a.error));else{tile(a.total[0],"زوار وافقوا على الكوكيز (28 يوم)");tile(a.total[1],"مشاهدات صفحات");tile(a.clicks,"ضغطات على عروض الشركاء");table("الدول",["الدولة","زوار"],a.countries)}}
  else if(id==="msgs"){for(const m of await api("/messages")){const d=el("div","","c");d.append(el("b",(m.name||"")+" · "+(m.email||"")),el("pre",(m.at||"").slice(0,10)+"\\n"+(m.message||"")));
      if((m.message||"").startsWith("RIJSCHOOL\\n"))d.append(btn("انشره كمدرّب",async()=>{const i=JSON.parse(m.message.split("\\n")[1]);if(confirm("فحصت بطاقة WRM عند IBKI؟")){await change(RS,(doc)=>doc.instructors.push({...TABS.ins[3],...i}))}}));
      if((m.message||"").startsWith("OFFER\\n"))d.append(btn("انشر العرض",async()=>{const o=JSON.parse(m.message.split("\\n")[1]);if(!/^https:\\/\\//.test(o.url))throw new Error("الرابط لازم https");
        if(!confirm("تأكدت من الشركة؟"))return;const t="خصم "+o.discount+"%: "+o.title;
        await change(PA,(doc)=>doc.items.push({id:"offer-"+Date.now(),active:true,partner:o.partner,url:o.url,start:new Date().toISOString().slice(0,10),end:o.end,code:o.code||undefined,title:{ar:t,nl:o.discount+"% korting: "+o.title,en:o.discount+"% off: "+o.title},topics:["home","links","partners"]}))}));
      d.append(btn("احذف",async()=>{if(confirm("تأكيد الحذف؟")){await api("/messages?key="+encodeURIComponent(m.key),{method:"DELETE"});await show(id)}},"x"));app.append(d)}}
  else if(id==="vac"){const {doc}=await get("data/vacancies.json");const rows=Array.isArray(doc)?doc:doc.items||doc.vacancies||Object.values(doc);
      app.append(el("p","طلبات أصحاب العمل بتوصلك على info@. بعد فحص KVK بتنتشر، وبتختفي لحالها بعد 30 يوم."));
      for(const v of rows)app.append(el("div",[v.title,v.employer,v.place,v.expires].filter(Boolean).join(" · "),"c"));if(!rows.length)app.append(el("p","ما في وظيفة منشورة هلأ."))}
  else if(id==="pages"){const {doc}=await get("assets/search-index.json"),rows=doc.items.filter((p)=>p.l==="ar"),q=el("input");q.placeholder="دوّر على صفحة";const out=el("div");app.append(q,out);
      q.oninput=()=>{out.textContent="";rows.filter((p)=>JSON.stringify([p.t,p.u]).includes(q.value)).slice(0,60).forEach((p)=>{const url=p.u.split("#")[0],d=el("div",p.t,"c");
        const see=el("a","افتح"),ed=el("a","عدّل");see.href="https://gidsnederland.nl"+url;ed.href="https://github.com/${REPO}/edit/main"+(url.endsWith("/")?url+"index.html":url);
        for(const a of [see,ed]){a.target="_blank";a.rel="noopener";d.append(el("span"," — "),a)}out.append(d)})};q.oninput()}
  else{const {doc}=await get(file);if(empty)app.append(btn("+ أضف",()=>app.insertBefore(editor(file,list,structuredClone(empty),-1,()=>show(id)),app.children[2])));
      doc[list].forEach((x,n)=>{const d=el("div","","c");d.append(el("p",short(x)),btn("عدّل",()=>d.append(editor(file,list,x,n,()=>show(id)))),
        btn("احذف",async()=>{if(confirm("تأكيد الحذف؟")){await change(file,(d2)=>d2[list].splice(n,1));await show(id)}},"x"));app.append(d)})}
  if($("st").textContent==="…")say("");
}
async function open_(){await api("/messages");sessionStorage.k=key;$("login").hidden=true;$("nav").hidden=false;$("nav").textContent="";
  for(const [id,t] of Object.entries(TABS)){const b=btn(t[0],()=>show(id));b.dataset.id=id;$("nav").append(b)}await show("stats")}
$("login").onsubmit=(e)=>{e.preventDefault();key=$("key").value;open_().catch(fail)};if(key)open_().catch(fail);
</script></html>`;
