/* Professional Dutch: profession -> topic and size -> test or practice -> result. Terms: assets/vaktaal/<id>.json = [[topic ar, nl, en], [[nl, en, ar], ...]] */
(function(){
var root=document.getElementById('taal');if(!root)return;
var lang=document.documentElement.lang.slice(0,2),L=lang==='nl'?1:lang==='en'?2:0,M=L?1:2; // meaning column: Arabic on Arabic pages, else English
function t(ar,nl,en){return [ar,nl,en][L]}
var PROF=[['it','IT والحاسوب','IT en computers','IT and computing'],['med','الطب والتمريض','Geneeskunde en zorg','Medicine and nursing'],['civ','الهندسة المدنية والبناء','Civiele techniek en bouw','Civil engineering and construction']];
var SIZES=[25,50,100,200,300],S={p:'it',topic:'all',n:25,rev:false,test:true},D=null,Q=[],i=0,ans=[],done=false,cache={},KEY='gn-vaktaal-wrong';
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function shuffle(a){for(var k=a.length-1;k>0;k--){var j=Math.random()*(k+1)|0,x=a[k];a[k]=a[j];a[j]=x}return a}
function wrong(){try{return JSON.parse(localStorage.getItem(KEY))||{}}catch(e){return {}}}
function keep(w,ok){var all=wrong(),l=all[S.p]||[],k=l.indexOf(w);if(ok&&k>-1)l.splice(k,1);if(!ok&&k<0)l.push(w);all[S.p]=l;try{localStorage.setItem(KEY,JSON.stringify(all))}catch(e){}}
function load(p){return cache[p]?Promise.resolve(cache[p]):fetch('/assets/vaktaal/'+p+'.json?v=1').then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){return cache[p]=j.map(function(g){return {t:g[0],w:g[1]}})})}
function words(){var out=[];D.forEach(function(g,k){if(S.topic==='all'||S.topic==String(k))g.w.forEach(function(w){out.push({w:w,g:k})})});return out}
function pick(label,attr,items,cur){return '<p class="vt-label">'+label+'</p><div class="ta-row" role="group" aria-label="'+esc(label)+'">'+items.map(function(x){return '<button type="button" data-'+attr+'="'+x[0]+'" aria-pressed="'+(String(x[0])===String(cur))+'">'+x[1]+'</button>'}).join('')+'</div>'}
function setup(){
 full(false);done=false;Q=[];var all=words().length,bad=(wrong()[S.p]||[]).length;
 root.innerHTML='<div class="ta-card">'+pick(t('1. المهنة','1. Beroep','1. Profession'),'p',PROF.map(function(p){return [p[0],p[L+1]]}),S.p)+
 '<p class="vt-label">'+t('2. الموضوع','2. Onderwerp','2. Topic')+'</p><select data-topic aria-label="'+t('الموضوع','Onderwerp','Topic')+'"><option value="all">'+t('كل المواضيع','Alle onderwerpen','All topics')+'</option>'+D.map(function(g,k){return '<option value="'+k+'"'+(S.topic==String(k)?' selected':'')+'>'+esc(g.t[L])+' ('+g.w.length+')</option>'}).join('')+'</select>'+
 pick(t('3. عدد الأسئلة','3. Aantal vragen','3. Number of questions'),'n',SIZES.filter(function(n){return n<all}).concat(all).map(function(n){return [n,n]}),Math.min(S.n,all))+
 pick(t('4. الاتجاه','4. Richting','4. Direction'),'rev',[[0,t('هولندي ← عربي','Nederlands → Engels','Dutch → English')],[1,t('عربي ← هولندي','Engels → Nederlands','English → Dutch')]],+S.rev)+
 '<p><button type="button" class="ta-btn vt-go" data-start="1">'+t('ابدأ تحديد المستوى','Start de niveautest','Start the level test')+'</button> <button type="button" class="ta-back" data-start="0">'+t('تدريب مع تصحيح فوري','Oefenen met directe feedback','Practise with instant feedback')+'</button></p>'+
 (bad?'<p><button type="button" class="ta-back" data-start="w">'+t('راجع أخطائك','Oefen je fouten','Review your mistakes')+' ('+bad+')</button></p>':'')+
 '<details class="ta-tr" data-list><summary>'+t('اقرأ قائمة المصطلحات','Bekijk de woordenlijst','Read the word list')+' ('+all+')</summary><input type="search" data-find placeholder="'+t('ابحث','Zoeken','Search')+'" aria-label="'+t('ابحث','Zoeken','Search')+'"><div data-rows></div></details></div>';
}
function rows(q){q=q.toLowerCase();var box=root.querySelector('[data-rows]');box.innerHTML='<table class="ta-tab"><tbody>'+words().filter(function(x){return !q||x.w.join(' ').toLowerCase().indexOf(q)>-1}).map(function(x){return '<tr><td dir="ltr" lang="nl">'+esc(x.w[0])+'</td><td>'+esc(x.w[M])+'</td></tr>'}).join('')+'</tbody></table>'}
function start(kind){
 var pool=words(),bad=wrong()[S.p]||[];
 if(kind==='w'){pool=[];D.forEach(function(g,k){g.w.forEach(function(w){if(bad.indexOf(w[0])>-1)pool.push({w:w,g:k})})})}
 S.test=kind==='1';Q=shuffle(pool.slice()).slice(0,kind==='w'?pool.length:S.n);if(!Q.length)return setup();
 Q.forEach(function(q){var others=shuffle(D[q.g].w.filter(function(w){return w!==q.w})).slice(0,3);q.o=shuffle(others.concat([q.w]))});
 i=0;ans=[];done=false;show(true);
}
function side(w,asked){var nl=asked!==S.rev; // question shows Dutch unless reversed
 return nl?'<bdi dir="ltr" lang="nl">'+esc(w[0])+'</bdi>':'<bdi>'+esc(w[M])+'</bdi>'}
function hud(){return '<div class="ta-hud"><div class="ta-hud-row"><button type="button" class="ta-back" data-full>'+(root.classList.contains('ta-full')?t('✕ إغلاق ملء الشاشة','✕ Volledig scherm sluiten','✕ Exit full screen'):t('⛶ ملء الشاشة','⛶ Volledig scherm','⛶ Full screen'))+'</button><button type="button" class="ta-back" data-setup>'+t('اختيار جديد','Nieuwe keuze','New choice')+'</button></div>'+(done?'':'<div class="ta-prog"><i style="width:'+Math.round(i/Q.length*100)+'%"></i></div>')+'</div>'}
function show(focus){
 var q=Q[i],a=ans[i],answered=a!==undefined;
 root.innerHTML=hud()+'<div class="ta-card"><p class="ta-meta">'+t('سؤال ','Vraag ','Question ')+(i+1)+' / '+Q.length+' · '+esc(D[q.g].t[L])+'</p><p class="ta-q" tabindex="-1">'+side(q.w,true)+(S.rev?'':' <button type="button" class="vt-say" data-say aria-label="'+t('استمع','Luister','Listen')+'">🔊</button>')+'</p><div class="ta-opts">'+
 q.o.map(function(w,k){var c=answered?(w===q.w?' ok':w===a?' bad':''):'';return '<button type="button" class="ta-opt vt-opt'+c+'" data-o="'+k+'"'+(answered?' disabled':'')+'>'+side(w,false)+'</button>'}).join('')+'</div>'+
 (answered?'<p><button type="button" class="ta-btn vt-go" data-next>'+t('التالي','Volgende','Next')+'</button></p>':'<p><button type="button" class="ta-back" data-o="-1">'+t('لا أعرف','Weet ik niet','I don’t know')+'</button></p>')+'</div>';
 if(focus){var f=root.querySelector(answered?'[data-next]':'.ta-q');f.focus({preventScroll:true});if(!root.classList.contains('ta-full'))root.scrollIntoView({block:'start'})}
}
function choose(k){if(done||ans[i]!==undefined)return;var q=Q[i];ans[i]=k<0?null:q.o[k];keep(q.w[0],ans[i]===q.w);if(S.test)next();else show(true)}
function next(){if(++i<Q.length)show(true);else report()}
function report(){
 done=true;var right=0,by={},miss='';
 Q.forEach(function(q,k){var ok=ans[k]===q.w,g=by[q.g]=by[q.g]||[0,0];g[1]++;if(ok){g[0]++;right++}else miss+='<tr><td dir="ltr" lang="nl">'+esc(q.w[0])+'</td><td>'+esc(q.w[M])+'</td></tr>'});
 var pct=Math.round(right/Q.length*100),lv=pct>=85?t('متقدم','Gevorderd','Advanced'):pct>=60?t('متوسط','Gemiddeld','Intermediate'):pct>=35?t('أساسي','Basis','Basic'):t('مبتدئ','Beginner','Beginner');
 var weak=Object.keys(by).sort(function(a,b){return by[a][0]/by[a][1]-by[b][0]/by[b][1]})[0];
 root.innerHTML=hud()+'<div class="ta-card ta-report"><h2 tabindex="-1">'+t('نتيجتك','Jouw uitslag','Your result')+'</h2><div class="ta-badge">'+pct+'%</div><p class="vt-level"><b>'+lv+'</b> · '+right+' / '+Q.length+'</p>'+
 (right<Q.length?'<p>'+t('ابدأ بموضوع: ','Begin met: ','Start with: ')+'<button type="button" class="ta-back" data-weak="'+weak+'">'+esc(D[weak].t[L])+'</button></p>':'')+
 '<table class="ta-tab"><tbody>'+Object.keys(by).map(function(g){return '<tr><td>'+esc(D[g].t[L])+'<span class="ta-meter"><i style="width:'+Math.round(by[g][0]/by[g][1]*100)+'%"></i></span></td><td>'+by[g][0]+' / '+by[g][1]+'</td></tr>'}).join('')+'</tbody></table>'+
 '<p><button type="button" class="ta-btn vt-go" data-setup>'+t('امتحان جديد','Nieuwe test','New test')+'</button> <button type="button" class="ta-back" data-print>'+t('اطبع النتيجة','Print de uitslag','Print the result')+'</button></p>'+
 (miss?'<h3>'+t('مصطلحات تحتاج مراجعة','Woorden om te herhalen','Terms to review')+'</h3><table class="ta-tab"><tbody>'+miss+'</tbody></table>':'')+
 '<p class="ta-note">'+t('المستوى هنا مقياس من الموقع لمعرفتك بمصطلحات المهنة، وليس شهادة ولا مستوى CEFR.','Dit niveau is een maat van deze site voor je vakwoorden. Het is geen certificaat en geen ERK-niveau.','This level is this site’s own measure of your professional vocabulary. It is not a certificate or a CEFR level.')+'</p></div>';
 root.querySelector('h2').focus({preventScroll:true});if(!root.classList.contains('ta-full'))root.scrollIntoView({block:'start'});else root.scrollTop=0;
}
function full(on){
 root.classList.toggle('ta-full',on);document.documentElement.classList.toggle('ta-lock',on);
 try{if(on&&root.requestFullscreen&&!document.fullscreenElement)root.requestFullscreen().catch(function(){});else if(!on&&document.fullscreenElement)document.exitFullscreen()}catch(e){}
}
function open(p,then){load(p).then(function(d){S.p=p;D=d;(then||setup)()}).catch(function(){root.innerHTML='<p>'+t('تعذّر تحميل المصطلحات. حدّث الصفحة.','De woorden konden niet laden. Ververs de pagina.','Could not load the terms. Refresh the page.')+'</p>'})}
root.addEventListener('click',function(e){
 var b=e.target.closest('button');if(!b)return;var d=b.dataset;
 if(d.p){S.topic='all';history.replaceState(null,'','#'+d.p);open(d.p)}
 else if(d.n){S.n=+d.n;setup()}else if(d.rev){S.rev=d.rev==='1';setup()}
 else if(d.start!==undefined)start(d.start)
 else if(d.o!==undefined)choose(+d.o)
 else if(d.next!==undefined)next()
 else if(d.setup!==undefined)setup()
 else if(d.weak!==undefined){S.topic=d.weak;S.n=25;start('0')}
 else if(d.full!==undefined){full(!root.classList.contains('ta-full'));done?report():show()}
 else if(d.print!==undefined)print()
 else if(d.say!==undefined&&window.speechSynthesis){var u=new SpeechSynthesisUtterance(Q[i].w[0]);u.lang='nl-NL';u.rate=.9;speechSynthesis.cancel();speechSynthesis.speak(u)}
});
root.addEventListener('change',function(e){if(e.target.matches('[data-topic]')){S.topic=e.target.value;setup()}});
root.addEventListener('toggle',function(e){if(e.target.matches('[data-list]')&&e.target.open)rows(root.querySelector('[data-find]').value)},true);
root.addEventListener('input',function(e){if(e.target.matches('[data-find]'))rows(e.target.value)});
document.addEventListener('keydown',function(e){
 if(!Q.length||done||/INPUT|SELECT|TEXTAREA/.test(e.target.tagName)||e.ctrlKey||e.metaKey||e.altKey)return;
 if(/^[1-4]$/.test(e.key))choose(+e.key-1);else if(e.key==='Escape'&&root.classList.contains('ta-full')){full(false);show()}
});
document.addEventListener('fullscreenchange',function(){if(!document.fullscreenElement&&root.classList.contains('ta-full')){full(false);done?report():show()}});
var h=location.hash.slice(1);open(PROF.some(function(p){return p[0]===h})?h:'it');
addEventListener('hashchange',function(){var p=location.hash.slice(1);if(p!==S.p&&PROF.some(function(x){return x[0]===p})){S.topic='all';open(p)}});
})();
