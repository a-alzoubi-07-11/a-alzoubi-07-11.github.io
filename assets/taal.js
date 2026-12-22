/* Dutch practice tool A1–C1. Bank: assets/taal/a.js, b.js and a2b1.js. Answers, mistakes and recordings stay on this device. */
(function(){'use strict';
var root=document.getElementById('taal'),B=window.GN_TAAL;if(!root||!B)return;
var N=(document.documentElement.lang||'').slice(0,2)==='nl'?1:0;
function t(ar,nl){return N?nl:ar}
var LV=[['a1','A1'],['a2','A2'],['b1','B1'],['b2','B2'],['b2p','B2+'],['c1','C1']];
var SK=[['mix',t('كل المهارات','Alle vaardigheden')],['g',t('القواعد','Grammatica')],['r',t('القراءة','Lezen')],['l',t('الاستماع','Luisteren')],['w',t('الكتابة','Schrijven')],['s',t('المحادثة','Spreken')],['ex',t('امتحان بمؤقت','Proefexamen')],['fout',t('أخطائي','Mijn fouten')]];
var KEY='gn-taal-fout',lv='a2',sk='mix',set=[],idx=0,good=0,count=0,opts=[],test=null,rec=null,chunks=[],recUrl='',run=0,exam=null,clock=0;
var esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})};
function nl(s){return '<span lang="nl" dir="ltr">'+esc(s)+'</span>'}
function name(l){return '<bdi dir="ltr">'+LV.filter(function(x){return x[0]===l})[0][1]+'</bdi>'}
function shuffle(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),x=a[i];a[i]=a[j];a[j]=x}return a}
function wrongs(){try{var w=JSON.parse(localStorage.getItem(KEY)||'[]');return Array.isArray(w)?w:[]}catch(e){return[]}}
function mark(id,ok){try{var w=wrongs().filter(function(x){return x!==id});if(!ok)w.push(id);localStorage.setItem(KEY,JSON.stringify(w))}catch(e){}}
/* r and l hold one text or a list of texts; flat() numbers all their questions in one row */
function flat(l,k){var p=B[l][k];return k==='r'||k==='l'?[].concat(p).reduce(function(a,P,n){return a.concat(P.q.map(function(q){return{P:P,q:q,n:n}}))},[]):p.map(function(q){return{q:q,n:0}})}
function items(l,k){return flat(l,k).map(function(f,i){return{l:l,k:k,i:i,n:f.n}})}
function oneText(l,k){var a=items(l,k),n=Math.floor(Math.random()*(a[a.length-1].n+1));return a.filter(function(x){return x.n===n})}
function idOf(x){return x.l+'.'+x.k+'.'+x.i}
function build(){
 test=exam=null;clearInterval(clock);
 if(sk==='ex'){startExam();return}
 if(sk==='mix')set=shuffle(items(lv,'g')).slice(0,6).concat(oneText(lv,'r'),oneText(lv,'l'),shuffle(items(lv,'w')).slice(0,1),shuffle(items(lv,'s')).slice(0,1));
 else if(sk==='fout')set=wrongs().map(function(s){var a=s.split('.');return{l:a[0],k:a[1],i:+a[2]}}).filter(function(x){return x.l===lv&&/^[grl]$/.test(x.k)&&items(x.l,x.k)[x.i]});
 else set=sk==='g'?shuffle(items(lv,'g')):items(lv,sk);
 idx=good=count=0;
}
/* timed exam: reading, listening, one writing and one speaking task; explanations only at the end */
function startExam(){
 var a=items(lv,'r'),b=items(lv,'l'),min=Math.ceil(a.length*1.25+b.length)+(/^a/.test(lv)?10:15)+2;
 set=a.concat(b,shuffle(items(lv,'w')).slice(0,1),shuffle(items(lv,'s')).slice(0,1));
 idx=good=count=0;exam={end:Date.now()+min*6e4,min:min,a:{},text:'',late:false};
 clock=setInterval(function(){if(!exam||exam.done)return;var c=root.querySelector('[data-clock]');if(c)c.textContent=left();if(Date.now()>=exam.end){keep();exam.late=true;result()}},1000);
}
function left(){var s=Math.max(0,Math.ceil((exam.end-Date.now())/1000));return Math.floor(s/60)+':'+('0'+s%60).slice(-2)}
function keep(){var i=root.querySelector('.ta-in');if(i)exam.text=i.value}
function startTest(){exam=null;clearInterval(clock);set=[];LV.forEach(function(l){set=set.concat(items(l[0],'g').slice(0,3))});test={passed:'',ok:0};idx=good=count=0;ask()}
/* speech: the device's own Dutch voice, no audio is sent or downloaded by this page */
var synth=window.speechSynthesis;
function voices(){return synth?synth.getVoices().filter(function(v){return /^nl/i.test(v.lang)}):[]}
function hush(){run++;if(synth)synth.cancel()}
function say(text,rate){
 hush();if(!synth)return;var mine=run,vs=voices().sort(function(a,b){return /NL/i.test(b.lang.slice(3))-/NL/i.test(a.lang.slice(3))}),who=[];
 var parts=[];text.split('\n').forEach(function(line){var m=/^([A-Z][\wë]+): (.*)$/.exec(line),w=0;if(m){w=who.indexOf(m[1]);if(w<0)w=who.push(m[1])-1;line=m[2]}
  (line.match(/[^.?!]+[.?!]*/g)||[]).forEach(function(p){if(p.trim())parts.push([p.trim(),w])})});
 (function next(){if(mine!==run||!parts.length)return;var p=parts.shift(),u=new SpeechSynthesisUtterance(p[0]);u.lang='nl-NL';if(vs.length)u.voice=vs[p[1]%vs.length];u.pitch=p[1]%2?.8:1.1;u.rate=rate;u.onend=next;synth.speak(u)})();
}
function player(){return '<div class="ta-play"><button type="button" class="ta-btn" data-say="1">▶ '+t('استمع','Luister')+'</button><button type="button" class="ta-btn ta-ghost" data-say=".7">'+t('ببطء','Langzaam')+'</button></div>'
 +(voices().length?'':'<p class="ta-note" data-novoice>'+t('إن لم تسمع صوتاً هولندياً، فجهازك بلا صوت هولندي. أضفه من إعدادات اللغة أو افتح النص.','Hoor je geen Nederlandse stem? Voeg die toe in de taalinstellingen van je apparaat of open de tekst.')+'</p>')}
function text(p){return '<div class="ta-text" lang="nl" dir="ltr">'+esc(p.x).replace(/\n/g,'<br>')+'</div>'}
function nav(){
 return '<div class="ta-row" role="group" aria-label="'+t('المستوى','Niveau')+'">'+LV.map(function(l){return '<button type="button" data-lv="'+l[0]+'" aria-pressed="'+(!test&&l[0]===lv)+'"><bdi dir="ltr">'+l[1]+'</bdi></button>'}).join('')
 +'<button type="button" data-test aria-pressed="'+!!test+'">'+t('حدد مستواي','Bepaal mijn niveau')+'</button></div>'
 +(test?'':'<div class="ta-row ta-sk" role="group" aria-label="'+t('المهارة','Vaardigheid')+'">'+SK.map(function(s){return '<button type="button" data-sk="'+s[0]+'" aria-pressed="'+(s[0]===sk)+'">'+s[1]+'</button>'}).join('')+'</div>');
}
function paint(h,focus){hush();if(rec&&rec.state==='recording')rec.stop();root.innerHTML=nav()+'<div class="ta-card">'+h+'</div>';if(focus){var f=root.querySelector('[tabindex="-1"]');if(f){f.focus({preventScroll:true});var y=root.querySelector('.ta-card').getBoundingClientRect().top;if(y<0||y>innerHeight*.6)root.querySelector('.ta-card').scrollIntoView({block:'start'})}}}
function meta(x){return '<p class="ta-meta">'+(test?t('اختبار تحديد المستوى','Niveautest'):name(x.l)+' · '+SK.filter(function(s){return s[0]===x.k})[0][1])+' · '+(idx+1)+' / '+set.length+(exam?' · <span class="ta-clock" role="timer">⏱ <bdi dir="ltr" data-clock>'+left()+'</bdi></span>':'')+'</p>'}
function ask(focus){
 if(!set.length){paint('<h2 tabindex="-1">'+t('لا أخطاء محفوظة في هذا المستوى','Geen fouten bewaard op dit niveau')+'</h2><p>'+t('كل سؤال تخطئ فيه يُحفظ هنا على جهازك حتى تجيب عنه صحيحاً.','Elke vraag die je fout hebt, blijft hier op je apparaat staan tot je hem goed hebt.')+'</p>',focus);return}
 var x=set[idx],f=flat(x.l,x.k)[x.i],P=f.P,q=f.q;
 if(x.k==='w'||x.k==='s'){open(x,q,focus);return}
 opts=shuffle([0,1,2]);
 paint(meta(x)+(x.k==='r'?'<h3 lang="nl" dir="ltr">'+esc(P.t)+'</h3>'+text(P):x.k==='l'?'<h3 lang="nl" dir="ltr">'+esc(P.t)+'</h3>'+player()+(exam?'':'<details class="ta-tr"><summary>'+t('أظهر النص (بعد أن تستمع)','Toon de tekst (luister eerst)')+'</summary>'+text(P)+'</details>'):'')
  +'<h2 class="ta-q" tabindex="-1" lang="nl" dir="ltr">'+esc(q[0])+'</h2><div class="ta-opts" lang="nl" dir="ltr">'+opts.map(function(o,i){return '<button type="button" class="ta-opt" data-o="'+i+'">'+esc(q[1][o])+'</button>'}).join('')+'</div><div class="ta-fb" role="status" aria-live="polite"></div>',focus);
}
function box(q,c,h,n){return '<div class="ta-why '+c+'"><b>'+h+' '+nl(q[1][n])+'</b><p>'+esc(q[3][n][N])+'</p></div>'}
function answer(i){
 var x=set[idx],q=flat(x.l,x.k)[x.i].q,o=opts[i],ok=o===0,third=[1,2].filter(function(n){return n!==o});
 count++;if(ok)good++;mark(idOf(x),ok);
 if(exam){exam.a[idx]=o;next();return}
 [].forEach.call(root.querySelectorAll('.ta-opt'),function(b,k){b.disabled=true;if(opts[k]===0)b.classList.add('ok');else if(k===i)b.classList.add('bad')});
 var last=idx===set.length-1;
 if(test){if(ok)test.ok++;if(idx%3===2){if(test.ok>=2)test.passed=x.l;else last=test.stop=true;test.ok=0}}
 root.querySelector('.ta-fb').innerHTML=(ok?'':box(q,'bad',t('اختيارك خطأ:','Jouw antwoord is fout:'),o))+box(q,'ok',ok?t('صحيح:','Goed:'):t('الصحيح:','Goed is:'),0)
  +'<div class="ta-why rule"><b>'+(x.k==='g'?t('القاعدة','De regel'):t('استراتيجية الامتحان','Zo pak je het aan'))+'</b><p>'+esc(q[2][N])+'</p></div>'
  +'<details class="ta-tr"><summary>'+(third.length>1?t('لماذا الخياران الآخران خطأ؟','Waarom zijn de andere twee fout?'):t('ولماذا الخيار الثالث خطأ؟','En waarom is de derde fout?'))+'</summary>'+third.map(function(n){return box(q,'',t('الخيار:','Antwoord:'),n)}).join('')+'</details>'
  +'<button type="button" class="ta-btn ta-next">'+(last?t('النتيجة','Resultaat'):t('التالي','Volgende'))+'</button>';
 root.querySelector('.ta-next').focus({preventScroll:true});
}
function open(x,q,focus){
 var w=x.k==='w',last=idx===set.length-1;
 paint(meta(x)+'<h2 class="ta-q" tabindex="-1" lang="nl" dir="ltr">'+esc(q.t[1])+'</h2>'+(N?'':'<p>'+esc(q.t[0])+'</p>')
  +'<p class="ta-note">'+(w?t('المطلوب في هذا التدريب: ','Richtlijn voor deze oefening: ')+q.n.join('–')+' '+t('كلمة','woorden'):t('تكلم من ','Spreek ')+q.n.join('–')+' '+t('ثانية','seconden'))+'</p>'
  +(w?'<textarea class="ta-in" lang="nl" dir="ltr" rows="9" spellcheck="false" aria-label="'+t('نصك','Jouw tekst')+'"></textarea><p class="ta-note ta-wc">0 '+t('كلمة','woorden')+'</p>'
     :(window.MediaRecorder&&navigator.mediaDevices?'<div class="ta-play"><button type="button" class="ta-btn" data-rec>● '+t('سجّل صوتك','Neem jezelf op')+'</button></div><p class="ta-note" data-recmsg role="status">'+t('التسجيل يبقى على جهازك ولا يُرسل لأحد.','De opname blijft op je apparaat.')+'</p>':''))
  +'<button type="button" class="ta-btn ta-next"'+(exam?'>'+(last?t('سلّم الامتحان','Lever het examen in'):t('التالي','Volgende')):' data-check>'+(w?t('افحص وقارن بنموذج','Controleer en vergelijk'):t('قارن بنموذج','Vergelijk met een voorbeeld')))+'</button><div class="ta-fb" role="status" aria-live="polite" data-last="'+(last?1:'')+'"></div>',focus);
}
function words(s){return (s.trim().match(/\S+/g)||[]).length}
function check(){
 var x=set[idx],q=flat(x.l,x.k)[x.i].q,w=x.k==='w',auto='';
 if(w){
  var s=root.querySelector('.ta-in').value,n=words(s),L=[];
  if(!n){root.querySelector('.ta-in').focus();return}
  L.push([n>=q.n[0]&&n<=q.n[1],t('عدد الكلمات: ','Aantal woorden: ')+n+' ('+q.n.join('–')+')']);
  L.push([!/(^|[.?!]\s+)[a-z]/.test(s.trim()),t('كل جملة تبدأ بحرف كبير','Elke zin begint met een hoofdletter')]);
  L.push([/[.?!]/.test(s),t('الجمل تنتهي بنقطة أو علامة سؤال','Zinnen eindigen met een leesteken')]);
  L.push([!/\b(omdat|dat|hoewel|zodat)\s+(ik|hij|zij|ze|wij|we|jij|je|het|u)\s+(is|ben|zijn|bent|heb|heeft|hebben|kan|kunnen|moet|moeten|wil|willen|ga|gaat|gaan)\s+(niet|geen|een|de|het|naar|ziek|vandaag|morgen)\b/i.test(s),t('الفعل في نهاية الجملة بعد omdat وdat','Werkwoord achteraan na omdat en dat')]);
  auto='<h3>'+t('فحص آلي للشكل','Automatische controle van de vorm')+'</h3><ul class="ta-list">'+L.map(function(a){return '<li class="'+(a[0]?'y':'n')+'">'+(a[0]?'✓ ':'✗ ')+esc(a[1])+'</li>'}).join('')+'</ul><p class="ta-note">'+t('هذا الفحص لا يكتشف كل الأخطاء. راجع المعنى بنفسك بالقائمة التالية.','Deze controle ziet niet alle fouten. Beoordeel de inhoud zelf met de lijst hieronder.')+'</p>';
 }
 root.querySelector('[data-check]').hidden=true;
 var f=root.querySelector('.ta-fb');
 f.innerHTML=auto+'<h3>'+t('قيّم نفسك','Beoordeel jezelf')+'</h3>'+q.c.map(function(c){return '<label class="ta-ck"><input type="checkbox"> <span>'+esc(c[N])+'</span></label>'}).join('')
  +'<h3>'+t('نموذج جيد','Een goed voorbeeld')+'</h3>'+text({x:q.m})+(w?'':player())
  +'<button type="button" class="ta-btn ta-next" data-go>'+(f.dataset.last?t('النتيجة','Resultaat'):t('التالي','Volgende'))+'</button>';
}
function record(b){
 var msg=root.querySelector('[data-recmsg]');
 if(rec&&rec.state==='recording'){rec.stop();return}
 hush();navigator.mediaDevices.getUserMedia({audio:true}).then(function(st){
  if(!b.isConnected){st.getTracks().forEach(function(k){k.stop()});return}
  chunks=[];rec=new MediaRecorder(st);rec.ondataavailable=function(e){chunks.push(e.data)};
  rec.onstop=function(){st.getTracks().forEach(function(k){k.stop()});if(!b.isConnected)return;if(recUrl)URL.revokeObjectURL(recUrl);recUrl=URL.createObjectURL(new Blob(chunks,{type:rec.mimeType}));b.textContent='● '+t('سجّل من جديد','Opnieuw opnemen');msg.innerHTML='<audio controls src="'+recUrl+'"></audio>'};
  rec.start();b.textContent='■ '+t('أوقف التسجيل','Stop de opname');msg.textContent=t('يسجّل الآن…','Opname loopt…');
 }).catch(function(){msg.textContent=t('لم يُسمح باستعمال الميكروفون. تكلم بصوت عالٍ ثم قارن بالنموذج.','Geen toegang tot de microfoon. Spreek hardop en vergelijk daarna.')});
}
function examResult(){
 exam.done=true;clearInterval(clock);
 var part={r:[0,0],l:[0,0]},H='';
 set.forEach(function(x,n){
  var f=flat(x.l,x.k)[x.i],q=f.q,o=exam.a[n];
  if(part[x.k]){part[x.k][1]++;if(o===0){part[x.k][0]++;return}
   H+='<details class="ta-tr"><summary><span lang="nl" dir="ltr">'+esc(q[0])+'</span></summary>'+text(f.P)+(o==null?'<p>'+t('لم تجب عن هذا السؤال.','Deze vraag heb je niet beantwoord.')+'</p>':box(q,'bad',t('اختيارك خطأ:','Jouw antwoord is fout:'),o))+box(q,'ok',t('الصحيح:','Goed is:'),0)+'<div class="ta-why rule"><b>'+t('استراتيجية الامتحان','Zo pak je het aan')+'</b><p>'+esc(q[2][N])+'</p></div></details>'}
 });
 function open2(k,h){var q=set.filter(function(x){return x.k===k}).map(function(x){return flat(x.l,k)[x.i].q})[0];return '<h3>'+h+'</h3><p lang="nl" dir="ltr">'+esc(q.t[1])+'</p>'+(k==='w'&&exam.text.trim()?'<p><b>'+t('نصك','Jouw tekst')+' ('+words(exam.text)+' '+t('كلمة','woorden')+')</b></p>'+text({x:exam.text}):'')+q.c.map(function(c){return '<label class="ta-ck"><input type="checkbox"> <span>'+esc(c[N])+'</span></label>'}).join('')+'<details class="ta-tr"><summary>'+t('نموذج جيد','Een goed voorbeeld')+'</summary>'+text({x:q.m})+'</details>'}
 function sc(a){return '<bdi dir="ltr">'+a[0]+' / '+a[1]+'</bdi>'}
 paint('<h2 tabindex="-1">'+(exam.late?t('انتهى الوقت. ','De tijd is om. '):'')+t('القراءة ','Lezen ')+sc(part.r)+t('، الاستماع ',', luisteren ')+sc(part.l)+'</h2><p>'+t('هذا تدريب من ','Dit is een oefening van ')+exam.min+t(' دقيقة، والامتحان الرسمي أطول وله معايير نجاح خاصة به.',' minuten. Het officiële examen duurt langer en heeft eigen normen.')+'</p>'
  +(H?'<h3>'+t('أخطاؤك مع الشرح','Je fouten met uitleg')+'</h3>'+H:'')+open2('w',t('قيّم كتابتك','Beoordeel je schrijven'))+open2('s',t('قيّم كلامك','Beoordeel je spreken'))
  +'<div class="ta-play">'+(H?'<button type="button" class="ta-btn ta-next" data-sk="fout">'+t('أعد أخطائي','Mijn fouten opnieuw')+'</button>':'')+'<button type="button" class="ta-btn ta-ghost" data-again>'+t('امتحان جديد','Nieuw examen')+'</button></div>',true);
}
function result(){
 if(exam){examResult();return}
 if(test){
  var i=LV.map(function(l){return l[0]}).indexOf(test.passed),nx=LV[Math.min(i+1,LV.length-1)][0];
  paint('<h2 tabindex="-1">'+(i<0?t('ابدأ من A1','Begin bij A1'):t('قواعدك تقريباً بمستوى ','Je grammatica is ongeveer ')+name(test.passed))+'</h2><p>'+t('هذا تقدير سريع من القواعد فقط، وليس نتيجة رسمية. الخطوة التالية:','Dit is een snelle schatting op grammatica, geen officiële uitslag. Volgende stap:')+'</p><button type="button" class="ta-btn ta-next" data-lv="'+nx+'">'+'<span>'+t('تدرّب على ','Oefen ')+name(nx)+'</span></button>',true);return}
 paint('<h2 tabindex="-1">'+(count?t('نتيجتك: ','Je score: ')+'<bdi dir="ltr">'+good+' / '+count+'</bdi>':t('أنهيت التدريب','Klaar met oefenen'))+'</h2><p>'+(count&&good<count?t('أخطاؤك محفوظة. أعدها الآن وأنت تتذكر الشرح.','Je fouten zijn bewaard. Doe ze nu opnieuw, nu je de uitleg nog weet.'):t('جرّب مهارة أخرى أو المستوى التالي.','Probeer een andere vaardigheid of het volgende niveau.'))+'</p><div class="ta-play">'+(count&&good<count?'<button type="button" class="ta-btn ta-next" data-sk="fout">'+t('أعد أخطائي','Mijn fouten opnieuw')+'</button>':'')+'<button type="button" class="ta-btn ta-ghost" data-again>'+t('تدريب جديد','Nieuwe oefening')+'</button></div>',true);
}
function next(){if(exam)keep();if(test&&test.stop||idx>=set.length-1)result();else{idx++;ask(true)}}
function hash(){history.replaceState(null,'','#'+lv+(sk==='mix'?'':'-'+sk))}
function fromHash(){var m=/^#(a1|a2|b1|b2p|b2|c1)(?:-(g|r|l|w|s|ex|fout))?$/.exec(location.hash);if(m){lv=m[1];sk=m[2]||'mix'}return !!m}
root.addEventListener('click',function(e){
 var b=e.target.closest('button');if(!b)return;var d=b.dataset;
 if(d.lv){lv=d.lv;if(test)sk='mix';build();hash();ask(b.classList.contains('ta-next'))}
 else if(d.sk){sk=d.sk;build();hash();ask(b.classList.contains('ta-next'))}
 else if('test' in d)startTest();
 else if('again' in d){build();ask(true)}
 else if(d.say){var x=set[idx];say(x.k==='l'?flat(x.l,'l')[x.i].P.x:flat(x.l,x.k)[x.i].q.m,+d.say*(/^a/.test(x.l)?.85:1))}
 else if('rec' in d)record(b);
 else if('check' in d)check();
 else if(d.o)answer(+d.o);
 else if(b.classList.contains('ta-next'))next();
});
root.addEventListener('input',function(e){if(e.target.classList.contains('ta-in'))root.querySelector('.ta-wc').textContent=words(e.target.value)+' '+t('كلمة','woorden')});
if(synth&&synth.addEventListener)synth.addEventListener('voiceschanged',function(){var n=root.querySelector('[data-novoice]');if(n&&voices().length)n.remove()});
addEventListener('hashchange',function(){if(fromHash()){build();ask(true)}});addEventListener('pagehide',hush);
var linked=fromHash();build();ask(linked);
})();
