/* المحتوى موجود في HTML؛ هذا الملف يبدّل اللغة ويصفّي الفهرس فقط. */
(()=>{'use strict';const language=document.documentElement.dataset.fixedLanguage||(document.documentElement.lang==='nl'?'nl':'ar');
const button=document.getElementById('guide-language');
function render(){document.documentElement.lang=language;document.documentElement.dir=language==='ar'?'rtl':'ltr';document.querySelectorAll('[data-language]').forEach(el=>{el.hidden=el.dataset.language!==language});document.querySelectorAll('[data-ar][data-nl]').forEach(el=>{el.textContent=el.dataset[language]});document.querySelectorAll('[data-placeholder-ar]').forEach(el=>{el.placeholder=el.dataset[language==='ar'?'placeholderAr':'placeholderNl']});if(button){button.textContent=language==='ar'?'Nederlands':'العربية';button.setAttribute('aria-label',language==='ar'?'عرض الصفحة باللغة الهولندية':'Pagina in het Arabisch tonen');}const title=document.querySelector('meta[name="page-title-nl"]');const desc=document.querySelector('meta[name="page-description-nl"]');const arTitle=document.querySelector('meta[name="page-title-ar"]');const arDesc=document.querySelector('meta[name="page-description-ar"]');const pageTitle=language==='nl'?title:arTitle;const pageDesc=language==='nl'?desc:arDesc;if(pageTitle){document.title=pageTitle.content;document.querySelector('meta[property="og:title"]')?.setAttribute('content',pageTitle.content)}if(pageDesc){document.querySelector('meta[name="description"]')?.setAttribute('content',pageDesc.content);document.querySelector('meta[property="og:description"]')?.setAttribute('content',pageDesc.content)}document.querySelector('meta[property="og:locale"]')?.setAttribute('content',language==='ar'?'ar_AR':'nl_NL');filter()}
function filter(){const input=document.getElementById('guide-search');if(!input)return;const q=input.value.trim().toLocaleLowerCase();const topic=document.getElementById('guide-topic')?.value||'all';let count=0;document.querySelectorAll('[data-guide-card]').forEach(card=>{const text=(card.dataset.search||card.textContent).toLocaleLowerCase();const show=(!q||text.includes(q))&&(topic==='all'||card.dataset.topic===topic);card.hidden=!show;if(show)count++});const status=document.getElementById('guide-search-status');if(status)status.textContent=language==='ar'?`${count} دليل مطابق`:`${count} passende gidsen`;document.querySelectorAll('[data-cluster]').forEach(section=>{section.hidden=!section.querySelector('[data-guide-card]:not([hidden])')})}
document.getElementById('guide-search')?.addEventListener('input',filter);document.getElementById('guide-topic')?.addEventListener('change',filter);render();})();

/* 🔊 Dutch pronunciation buttons: glossary tables (header «النطق» or «Begrip») and any [data-say] element.
   Uses the browser's own speech engine (speechSynthesis, nl-NL); nothing is sent to us. */
(function(){if(!('speechSynthesis' in window)||typeof SpeechSynthesisUtterance!=='function')return;
var lg=(document.documentElement.lang||'ar').slice(0,2),label=lg==='nl'?'Luister naar de uitspraak':lg==='en'?'Listen to the pronunciation':'استمع للفظ بالهولندي',voice=null;
function pick(){var v=speechSynthesis.getVoices().filter(function(x){return /^nl(-|_|$)/i.test(x.lang)});voice=v.filter(function(x){return /nl.NL/i.test(x.lang)})[0]||v[0]||null}
pick();if(speechSynthesis.addEventListener)speechSynthesis.addEventListener('voiceschanged',pick);
function say(t,btn){try{speechSynthesis.cancel();var u=new SpeechSynthesisUtterance(t.replace(/[…«»"]/g,' ').trim());u.lang='nl-NL';u.rate=.85;if(voice)u.voice=voice;
if(btn){btn.classList.add('say-on');u.onend=u.onerror=function(){btn.classList.remove('say-on')}}speechSynthesis.speak(u)}catch(e){}}
function add(el,text){if(!text||el.querySelector('.say-btn'))return;var b=document.createElement('button');b.type='button';b.className='say-btn';b.setAttribute('aria-label',label+': '+text);b.title=label;b.textContent='🔊';
b.addEventListener('click',function(e){e.preventDefault();say(text,b)});el.appendChild(document.createTextNode(' '));el.appendChild(b)}
document.querySelectorAll('table').forEach(function(t){var h=[].map.call(t.querySelectorAll('thead th'),function(x){return x.textContent.trim()});
if(h.indexOf('النطق')<0&&h[0]!=='Begrip')return;t.querySelectorAll('tbody tr').forEach(function(r){var c=r.cells[0];if(!c)return;var s=c.querySelector('strong')||c;add(c,s.textContent.trim())})});
document.querySelectorAll('[data-say]').forEach(function(el){add(el,el.getAttribute('data-say')||el.textContent.trim())});})();
/* checklist: ticks are kept in this browser only */
(function(){var lists=document.querySelectorAll('.gn-check[data-key]');if(!lists.length)return;
var lg=(document.documentElement.lang||'ar').slice(0,2),T=function(a,n,e){return lg==='nl'?n:lg==='en'?e:a};
lists.forEach(function(ul){var key='gn_chk_'+ul.getAttribute('data-key'),st={};try{st=JSON.parse(localStorage.getItem(key)||'{}')}catch(e){}
var boxes=ul.querySelectorAll('input[type=checkbox]');var bar=document.createElement('p');bar.className='gn-check-bar';var cnt=document.createElement('span');
var rs=document.createElement('button');rs.type='button';rs.className='tool-button secondary';rs.textContent=T('امسح العلامات','Vinkjes wissen','Clear ticks');
var pr=document.createElement('button');pr.type='button';pr.className='tool-button secondary';pr.textContent=T('اطبع القائمة','Lijst printen','Print list');
function upd(){var n=0;boxes.forEach(function(b){if(b.checked)n++});cnt.textContent=(T('جاهز: ','Klaar: ','Done: '))+n+' / '+boxes.length;try{localStorage.setItem(key,JSON.stringify(st))}catch(e){}}
boxes.forEach(function(b,i){b.checked=!!st[i];b.addEventListener('change',function(){st[i]=b.checked;upd()})});
rs.addEventListener('click',function(){st={};boxes.forEach(function(b){b.checked=false});upd()});pr.addEventListener('click',function(){window.print()});
bar.appendChild(cnt);bar.appendChild(rs);bar.appendChild(pr);ul.parentNode.insertBefore(bar,ul);upd()})})();
/* reading aid: a slim "you are here" bar that opens the contents (one tap to any section),
   and a copy-link button on every section title */
(function(){var toc=document.querySelector('nav.toc');if(!toc)return;
var lg=(document.documentElement.lang||'ar').slice(0,2),T=function(a,n,e){return lg==='nl'?n:lg==='en'?e:a};
var links=[].slice.call(toc.querySelectorAll('a[href^="#"]')),items=[];
links.forEach(function(a){var h=document.getElementById(decodeURIComponent(a.getAttribute('href').slice(1)));if(h)items.push({a:a,h:h,t:a.textContent.trim()})});
if(items.length<3)return;
var LINK='<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/></svg>';
var OK='<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>';
items.forEach(function(it){var b=document.createElement('button');b.type='button';b.className='gn-anchor';
var lbl=T('انسخ رابط هالفقرة','Kopieer de link naar dit deel','Copy the link to this section');b.setAttribute('aria-label',lbl);b.title=lbl;b.innerHTML=LINK;
b.addEventListener('click',function(){var u=location.href.split('#')[0]+'#'+it.h.id;history.replaceState(null,'','#'+it.h.id);
var done=function(){b.innerHTML=OK;b.classList.add('ok');setTimeout(function(){b.innerHTML=LINK;b.classList.remove('ok')},1600)};
if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(u).then(done,done);else done()});
it.h.appendChild(b)});
var bar=document.createElement('div');bar.className='gn-now';bar.setAttribute('aria-hidden','true');
bar.innerHTML='<button type="button" class="gn-now-btn" aria-expanded="false"><span class="gn-now-n"></span><span class="gn-now-t"></span><svg class="gn-now-c" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></button><ol class="gn-now-list" hidden></ol>';
var btn=bar.querySelector('.gn-now-btn'),list=bar.querySelector('.gn-now-list'),nEl=bar.querySelector('.gn-now-n'),tEl=bar.querySelector('.gn-now-t');
items.forEach(function(it,i){var li=document.createElement('li'),a=document.createElement('a');a.href='#'+it.h.id;a.textContent=it.t;it.li=li;
a.addEventListener('click',function(){close()});li.appendChild(a);list.appendChild(li)});
document.body.appendChild(bar);
function close(){list.hidden=true;btn.setAttribute('aria-expanded','false');bar.classList.remove('open')}
btn.addEventListener('click',function(){var o=list.hidden;list.hidden=!o;btn.setAttribute('aria-expanded',String(o));bar.classList.toggle('open',o);
if(o){var cur=list.querySelector('.on');if(cur)cur.scrollIntoView({block:'nearest'})}});
document.addEventListener('keydown',function(e){if(e.key==='Escape')close()});
document.addEventListener('click',function(e){if(!bar.contains(e.target))close()});
var header=document.querySelector('header.site-header,header.topbar'),art=document.querySelector('article')||document.body,cur=-1,tick=false;
function upd(){tick=false;var top=header?Math.max(0,header.getBoundingClientRect().bottom):0;bar.style.top=top+'px';
var off=Math.max(top+bar.offsetHeight+24,innerHeight*.3),i=-1;items.forEach(function(it,k){if(it.h.getBoundingClientRect().top<off)i=k});
var r=art.getBoundingClientRect(),show=toc.getBoundingClientRect().bottom<top&&r.bottom>innerHeight*.5;
bar.classList.toggle('show',show);bar.setAttribute('aria-hidden',show?'false':'true');btn.tabIndex=show?0:-1;if(!show)close();

if(i!==cur){cur=i;var it=items[Math.max(0,i)];nEl.textContent=Math.max(1,i+1)+'/'+items.length;tEl.textContent=it.t;
items.forEach(function(x,k){var on=k===i;x.li.classList.toggle('on',on);x.a.classList.toggle('gn-on',on)})}}
addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(upd)}},{passive:true});addEventListener('resize',upd);if(header)header.addEventListener('transitionend',upd);upd()})();
/* One tap to call: every phone number in the text of a guide becomes a tel: link (112 and 113 only when it stands alone in bold). */
(()=>{'use strict';const art=document.querySelector('main article');if(!art)return;
const PHONE=/(?<![\d€\/.,+-]|€ )(?:\+31(?: ?\(0\))?(?: ?\d){9}|0[89]00[ -]?\d{2} ?\d{2}(?![ ]?\d)|0[89]00[ -]\d{3} \d{2} \d{2}|0800[ -]\d{2} \d{2} \d{3}|0800[ -]\d{4}|14 0[1-9]\d|0\d{1,3}[ -]\d{3} ?\d{2} ?\d{2}|0\d{2}[ -]\d{3} ?\d{4}|088[ -]\d{7})(?![\d%])/g;
const link=n=>{const a=document.createElement('a');a.className='tel';a.dir='ltr';a.href='tel:'+n.replace('(0)','').replace(/[^\d+]/g,'');a.textContent=n;return a};
const walk=document.createTreeWalker(art,NodeFilter.SHOW_TEXT,{acceptNode:t=>t.parentElement.closest('a,script,style,button,textarea')?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_ACCEPT}),nodes=[];
while(walk.nextNode())nodes.push(walk.currentNode);
for(const t of nodes){const v=t.nodeValue;if(/^\s*11[23]\s*$/.test(v)&&t.parentElement.matches('strong,b')){t.replaceWith(link(v.trim()));continue}
let last=0;const f=document.createDocumentFragment();for(const m of v.matchAll(PHONE)){f.append(v.slice(last,m.index),link(m[0]));last=m.index+m[0].length}if(last){f.append(v.slice(last));t.replaceWith(f)}}})();
