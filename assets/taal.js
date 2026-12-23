/* Dutch practice tool A1–C1. Bank: assets/taal/*.js. Start screen: level, subject, exercise. Answers, mistakes and recordings stay on this device. */
(function(){'use strict';
var root=document.getElementById('taal'),B=window.GN_TAAL;if(!root||!B)return;
var LANG=(document.documentElement.lang||'').slice(0,2),N=LANG==='nl'?1:LANG==='en'?2:0;
/* English: each [ar,nl] pair in the bank gets a third entry from assets/taal/en.js, so x[N] works for all three */
var EN={"Alle vaardigheden":"All skills","Grammatica":"Grammar","Woorden":"Vocabulary","Lezen":"Reading","Luisteren":"Listening","Schrijven":"Writing","Spreken":"Speaking","Proefexamen":"Practice exam","Mijn fouten":"My mistakes","Gemengd ":"Mixed ","Beginner: woorden en korte zinnen":"Beginner: words and short sentences","Inburgeringsexamen A2":"Civic integration exam A2","Staatsexamen Nt2, B1":"NT2 State Exam, B1","Staatsexamen Nt2, B2":"NT2 State Exam, B2","Taal in de zorg":"Healthcare language","Studie en hogere functies":"Study and senior roles","Kies je niveau":"Choose your level","Niveau":"Level","Weet je je niveau niet? Doe de niveautest":"Don’t know your level? Take the level test","Kies een onderdeel":"Choose a skill","Onderdeel":"Part","Kies een oefening":"Choose an exercise","1 opdracht":"1 task","Mix van alles":"Mix of everything","Luister":"Listen","Langzaam":"Slowly","Hoor je geen Nederlandse stem? Voeg die toe in de taalinstellingen van je apparaat of open de tekst.":"No Dutch voice? Add one in your device’s language settings or open the text.","← Alle oefeningen":"← All exercises","✕ Volledig scherm sluiten":"✕ Exit full screen","⛶ Volledig scherm":"⛶ Full screen","Opnieuw beginnen":"Start over","Voortgang":"Progress","Deel ":"Part "," van 6: ":" of 6: ","vraag ":"question ","Geen fouten bewaard op dit niveau":"No saved mistakes at this level","Elke vraag die je fout hebt, blijft hier op je apparaat staan tot je hem goed hebt.":"Every question you get wrong stays here on your device until you get it right.","Toon de tekst (luister eerst)":"Show the text (listen first)","Weet ik niet":"I don’t know","Ik hoor niets, sla luisteren over":"I hear nothing, skip listening","Jouw antwoord is fout:":"Your answer is wrong:","Goed:":"Correct:","Goed is:":"The correct answer is:","De regel":"The rule","Zo pak je het aan":"How to approach it","Waarom zijn de andere twee fout?":"Why are the other two wrong?","En waarom is de derde fout?":"And why is the third wrong?","Antwoord:":"Answer:","Resultaat":"Result","Volgende":"Next","Richtlijn voor deze oefening: ":"Guideline for this exercise: ","woorden":"words","Spreek ":"Speak ","seconden":"seconds","Jouw tekst":"Your text","Neem jezelf op":"Record yourself","De opname blijft op je apparaat.":"The recording stays on your device.","Lever het examen in":"Hand in the exam","Controleer en vergelijk":"Check and compare","Vergelijk met een voorbeeld":"Compare with an example","Aantal woorden: ":"Number of words: ","Elke zin begint met een hoofdletter":"Every sentence starts with a capital letter","Zinnen eindigen met een leesteken":"Sentences end with punctuation","Werkwoord achteraan na omdat en dat":"Verb at the end after omdat and dat","Automatische controle van de vorm":"Automatic check of the form","Deze controle ziet niet alle fouten. Beoordeel de inhoud zelf met de lijst hieronder.":"This check does not catch every mistake. Assess the content yourself with the list below.","Beoordeel jezelf":"Assess yourself","Een goed voorbeeld":"A good example","Opnieuw opnemen":"Record again","Stop de opname":"Stop recording","Opname loopt…":"Recording…","Geen toegang tot de microfoon. Spreek hardop en vergelijk daarna.":"No access to the microphone. Speak out loud and then compare.","Deze vraag heb je niet beantwoord.":"You did not answer this question.","Niet gemeten":"Not measured","Onder ":"Below ","Oefen":"Practise","Jouw plan":"Your plan","Begin met je zwakste onderdeel: ":"Start with your weakest skill: ","Oefen alle onderdelen van niveau ":"Practise every skill at level ","Maak een proefexamen en doe deze test over een paar weken opnieuw":"Take a practice exam and repeat this test in a few weeks","Uitslag niveautest":"Level test result","De tijd is om. ":"Time is up. ","Je niveau nu: ":"Your level now: ","Je zit op het hoogste niveau van deze test. Houd het bij met ":"You are at the highest level of this test. Keep it up with ","Passende cursus: ":"Suitable course: ","Je zwakste onderdeel: ":"Your weakest skill: ",". Begin daarmee.":". Start there.","Goed":"Correct","Beoordeel hieronder":"Assess below","Een schatting om te oefenen en een cursus te kiezen, geen certificaat of officiële uitslag.":"An estimate for practising and choosing a course, not a certificate or official result.","Begin met oefenen op jouw niveau":"Start practising at your level","Print de uitslag":"Print the result","Test opnieuw":"Test again","Schrijven en spreken kan je apparaat niet nakijken. Vink aan wat je hebt gedaan, dan zie je je niveau in de tabel.":"Your device cannot mark writing and speaking. Tick what you did and your level appears in the table.","Je fouten met uitleg":"Your mistakes explained","(eigen oordeel)":"(self-assessed)","Lezen ":"Reading ",", luisteren ":", listening ","Dit is een oefening van ":"This is a practice of "," minuten. Het officiële examen duurt langer en heeft eigen normen.":" minutes. The official exam is longer and has its own pass marks.","Beoordeel je schrijven":"Assess your writing","Beoordeel je spreken":"Assess your speaking","Mijn fouten opnieuw":"Redo my mistakes","Nieuw examen":"New exam","Je score: ":"Your score: ","Klaar met oefenen":"Practice finished","Je fouten zijn bewaard. Doe ze nu opnieuw, nu je de uitleg nog weet.":"Your mistakes are saved. Redo them now while you remember the explanation.","Probeer een andere vaardigheid of het volgende niveau.":"Try another skill or the next level.","Opnieuw":"Again","Volgende oefening":"Next exercise","Alle oefeningen":"All exercises"},E=window.GN_TAAL_EN||{};
function t(ar,nl){return N===2?EN[nl]||nl:N?nl:ar}
if(N===2)(function add(x){if(Array.isArray(x)&&x.length===2&&typeof x[1]==='string'&&/[\u0600-\u06ff]/.test(x[0]))x.push(E[x[1]]||x[1]);else if(x&&typeof x==='object')Object.keys(x).forEach(function(k){add(x[k])})})(B);
var LV=[['a1','A1'],['a2','A2'],['b1','B1'],['b2','B2'],['b2p','B2+'],['c1','C1']];
var SK=[['mix',t('كل المهارات','Alle vaardigheden')],['g',t('القواعد','Grammatica')],['v',t('المفردات','Woorden')],['r',t('القراءة','Lezen')],['l',t('الاستماع','Luisteren')],['w',t('الكتابة','Schrijven')],['s',t('المحادثة','Spreken')],['ex',t('امتحان بمؤقت','Proefexamen')],['fout',t('أخطائي','Mijn fouten')]];
var KEY='gn-taal-fout',DONE='gn-taal-klaar',SUB=['g','v','r','l','w','s'],IC={g:'gi-tool',v:'gi-book',r:'gi-doc',l:'gi-music',w:'gi-pen',s:'gi-mic'},no=0,tab='g',lv='a2',sk='mix',set=[],idx=0,good=0,count=0,opts=[],rec=null,chunks=[],recUrl='',run=0,exam=null,clock=0,PL='test' in root.dataset,HOME=['/','/nl/','/en/'][N];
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
/* exercises of one subject: [title, items]; grammar has topics first, then mixed sets of six */
function lessons(l,k){
 var a=items(l,k),out=[];
 if(k==='g'||k==='v'){
  var S=(B[l].sets||[]).filter(function(s){return s.k===k}),base=S.length?S[0].from:a.length;
  S.forEach(function(s){out.push([s.t[N],a.slice(s.from,s.from+s.n)])});
  for(var i=0,j=1;i<base;i+=6,j++)out.push([t('قواعد منوعة ','Gemengd ')+j,a.slice(i,i+6)]);
 }else if(k==='r'||k==='l')[].concat(B[l][k]).forEach(function(P,n){out.push(['<span lang="nl" dir="ltr">'+esc(P.t)+'</span>',a.filter(function(x){return x.n===n})])});
 else a.forEach(function(x){out.push([esc(B[l][k][x.i].t[N]),[x]])});
 return out;
}
function done(){try{var d=JSON.parse(localStorage.getItem(DONE)||'{}');return d&&typeof d==='object'?d:{}}catch(e){return{}}}
function finish(){if(!no)return;try{var d=done(),id=lv+'-'+sk+'-'+no,o=d[id];if(!o||good>=o[0])d[id]=[good,count];localStorage.setItem(DONE,JSON.stringify(d))}catch(e){}}
var WHO={a1:t('مبتدئ: كلمات وجمل قصيرة','Beginner: woorden en korte zinnen'),a2:t('امتحان الاندماج A2','Inburgeringsexamen A2'),b1:t('امتحان الدولة NT2 مستوى B1','Staatsexamen Nt2, B1'),b2:t('امتحان الدولة NT2 مستوى B2','Staatsexamen Nt2, B2'),b2p:t('لغة الرعاية الصحية','Taal in de zorg'),c1:t('دراسة ومهن عليا','Studie en hogere functies')};
function menu(focus){
 hush();if(rec&&rec.state==='recording')rec.stop();exam=null;clearInterval(clock);no=0;set=[];
 var D=done(),L=lessons(lv,tab),fout=wrongs().filter(function(x){return x.indexOf(lv+'.')===0}).length;
 function cnt(k){return lessons(lv,k).length}
 root.innerHTML='<h2 class="ta-step" tabindex="-1"><span>1</span> '+t('اختر المستوى','Kies je niveau')+'</h2><div class="ta-levels" role="group" aria-label="'+t('المستوى','Niveau')+'">'+LV.map(function(l){return '<button type="button" class="ta-lv ta-'+l[0]+'" data-lv="'+l[0]+'" aria-pressed="'+(l[0]===lv)+'"><b><bdi dir="ltr">'+l[1]+'</bdi></b><span>'+WHO[l[0]]+'</span></button>'}).join('')+'</div>'
 +'<p class="ta-help"><a href="'+HOME+'niveautest.html">'+t('لا تعرف مستواك؟ حدّده بامتحان','Weet je je niveau niet? Doe de niveautest')+'</a></p>'
 +'<h2 class="ta-step"><span>2</span> '+t('اختر المادة','Kies een onderdeel')+'</h2><div class="ta-subs" role="group" aria-label="'+t('المادة','Onderdeel')+'">'+SUB.map(function(k){var n=cnt(k);return '<button type="button" data-tab="'+k+'" aria-pressed="'+(k===tab)+'"><i class="'+IC[k]+'" aria-hidden="true"></i><b>'+SK.filter(function(s){return s[0]===k})[0][1]+'</b><span>'+(N?n+(N===2?(n===1?' exercise':' exercises'):(n===1?' oefening':' oefeningen')):'التدريبات: '+n)+'</span></button>'}).join('')+'</div>'
 +'<h2 class="ta-step"><span>3</span> '+t('اختر التدريب','Kies een oefening')+'</h2><ol class="ta-less">'+L.map(function(x,i){var r=D[lv+'-'+tab+'-'+(i+1)],q=x[1].length;return '<li><button type="button" data-les="'+(i+1)+'"><i>'+(i+1)+'</i><span class="ta-lt">'+x[0]+'</span><span class="ta-ls">'+(r?'<em>✓'+(r[1]?' <bdi dir="ltr">'+r[0]+'/'+r[1]+'</bdi>':'')+'</em>':/[ws]/.test(tab)?t('مهمة','1 opdracht'):t('الأسئلة: '+q,q+' vragen'))+'</span></button></li>'}).join('')+'</ol>'
 +'<div class="ta-play"><button type="button" class="ta-btn ta-next" data-sk="ex">⏱ '+t('امتحان بمؤقت','Proefexamen')+'&nbsp;'+name(lv)+'</button><button type="button" class="ta-btn ta-ghost" data-sk="mix">'+t('خليط من كل المواد','Mix van alles')+'</button>'+(fout?'<button type="button" class="ta-btn ta-ghost" data-sk="fout">'+t('أخطائي','Mijn fouten')+' ('+fout+')</button>':'')+'</div>';
 if(focus)top();
}
function top(){var y=root.getBoundingClientRect().top;if(y<0||y>innerHeight*.6)root.scrollIntoView({block:'start'})}
function build(){
 exam=null;clearInterval(clock);
 if(sk==='ex'){startExam();return}
 if(sk==='mix')set=shuffle(items(lv,'g')).slice(0,6).concat(oneText(lv,'r'),oneText(lv,'l'),shuffle(items(lv,'w')).slice(0,1),shuffle(items(lv,'s')).slice(0,1));
 else if(sk==='fout')set=wrongs().map(function(s){var a=s.split('.');return{l:a[0],k:a[1],i:+a[2]}}).filter(function(x){return x.l===lv&&/^[gvrl]$/.test(x.k)&&items(x.l,x.k)[x.i]});
 else if(no&&lessons(lv,sk)[no-1])set=lessons(lv,sk)[no-1][1];
 else{no=0;set=sk==='g'?shuffle(items(lv,'g')):items(lv,sk)}
 idx=good=count=0;
}
/* timed exam: reading, listening, one writing and one speaking task; explanations only at the end */
function startExam(){
 var a=items(lv,'r'),b=items(lv,'l'),min=Math.ceil(a.length*1.25+b.length)+(/^a/.test(lv)?10:15)+2;
 set=a.concat(b,shuffle(items(lv,'w')).slice(0,1),shuffle(items(lv,'s')).slice(0,1));
 idx=good=count=0;exam={end:Date.now()+min*6e4,min:min,a:{},text:'',late:false};
 clock=setInterval(tick,1000);
}
function left(){var s=exam.end?Math.max(0,Math.ceil((exam.end-Date.now())/1000)):3600;return Math.floor(s/60)+':'+('0'+s%60).slice(-2)}
function keep(){var i=root.querySelector('.ta-in');if(i)exam.text=i.value}
/* placement test: per skill one block of questions; passed = next level up, failed = one down, until the border is found */
var PK=['g','v','r','l'],PN=[t('القواعد','Grammatica'),t('المفردات','Woorden'),t('القراءة','Lezen'),t('الاستماع','Luisteren'),t('الكتابة','Schrijven'),t('المحادثة','Spreken')];
function startPlace(){clearInterval(clock);if(recUrl)URL.revokeObjectURL(recUrl);recUrl='';set=[];idx=good=count=0;exam={place:true,end:0,a:{},text:'',late:false,part:0,at:1,seen:{},res:{}};block();ask()}
function block(){
 var l=LV[exam.at][0],k=PK[exam.part],a=items(l,k);
 if(k==='g'||k==='v')a=shuffle(a).slice(0,6);
 else if(a[a.length-1].n){var n=1+Math.floor(Math.random()*a[a.length-1].n);a=a.filter(function(x){return !x.n||x.n===n})}
 exam.from=set.length;set=set.concat(a);
}
function median(){var v=PK.map(function(k){return exam.res[k]}).filter(function(x){return x!=null}).sort(function(a,b){return a-b});return v.length?v[Math.floor((v.length-1)/2)]:null}
function placeNext(){
 if(exam.part>3)return false;
 var ok=0,i,k=PK[exam.part],n=set.length-exam.from,to;
 for(i=exam.from;i<set.length;i++)if(exam.a[i]===0)ok++;
 ok=ok/n>=.7;exam.seen[exam.at]=1;if(ok)exam.res[k]=exam.at;else if(!exam.at)exam.res[k]=-1;
 to=exam.at+(ok?1:-1);
 if(to>=0&&to<LV.length&&!exam.seen[to])exam.at=to;else part();
 if(exam.part<4)block();
 return true;
}
function part(){
 exam.part++;exam.seen={};exam.at=Math.max(0,exam.res.g);
 if(exam.part===4){var l=LV[Math.max(0,median())][0];exam.open=l;exam.from=set.length;set=set.concat(shuffle(items(l,'w')).slice(0,1),shuffle(items(l,'s')).slice(0,1))}
}
function skipListen(){set=set.slice(0,exam.from);delete exam.res.l;part();idx=exam.from;ask(true)}
function tick(){if(!exam||exam.done||!exam.end)return;var c=root.querySelector('[data-clock]');if(c)c.textContent=left();if(Date.now()>=exam.end){keep();exam.late=true;result()}}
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
 if(PL)return '';
 return '<div class="ta-bar"><button type="button" class="ta-back" data-menu>'+t('→ كل التدريبات','← Alle oefeningen')+'</button></div>';
}
var SAVE='gn-taal-proef';
function keepPlace(){try{if(exam&&exam.place&&!exam.done)localStorage.setItem(SAVE,JSON.stringify({at:Date.now(),set:set,idx:idx,exam:exam}))}catch(e){}}
function resume(){try{var s=JSON.parse(localStorage.getItem(SAVE)||'null');if(!s||!s.exam.place||!s.idx||(s.exam.end&&Date.now()>=s.exam.end)||Date.now()-s.at>36e5||!s.set.every(function(x){return items(x.l,x.k)[x.i]}))return false;set=s.set;idx=s.idx;exam=s.exam;count=good=0;if(exam.end){clearInterval(clock);clock=setInterval(tick,1000)}ask();return true}catch(e){return false}}
function forget(){try{localStorage.removeItem(SAVE)}catch(e){}}
function full(on){
 root.classList.toggle('ta-full',on);document.documentElement.classList.toggle('ta-lock',on);
 var b=root.querySelector('[data-full]');if(b)b.textContent=fullLabel();
 try{if(on&&root.requestFullscreen&&!document.fullscreenElement)root.requestFullscreen().catch(function(){});else if(!on&&document.fullscreenElement)document.exitFullscreen()}catch(e){}
}
function fullLabel(){return root.classList.contains('ta-full')?t('✕ إغلاق ملء الشاشة','✕ Volledig scherm sluiten'):t('⛶ ملء الشاشة','⛶ Volledig scherm')}
function hud(){
 if(PL&&exam&&exam.done)return root.classList.contains('ta-full')?'<div class="ta-hud"><button type="button" class="ta-back" data-full>'+fullLabel()+'</button></div>':'';
 if(!PL||!exam||exam.done||!set[idx])return '';
 var order=PK.concat('w','s'),now=order.indexOf(set[idx].k),into=(idx-exam.from)/Math.max(1,set.length-exam.from),pct=Math.min(99,Math.round((now+(now<4?Math.max(0,into):0))/order.length*100));
 return '<div class="ta-hud"><div class="ta-hud-row"><button type="button" class="ta-back" data-full>'+fullLabel()+'</button><button type="button" class="ta-back" data-again>'+t('ابدأ من جديد','Opnieuw beginnen')+'</button></div>'
  +'<ol class="ta-parts">'+PN.map(function(n,i){return '<li class="'+(i<now?'done':i===now?'now':'')+'"'+(i===now?' aria-current="step"':'')+'><span>'+(i<now?'✓':i+1)+'</span>'+n+'</li>'}).join('')+'</ol>'
  +'<div class="ta-prog" role="progressbar" aria-label="'+t('تقدّمك','Voortgang')+'" aria-valuemin="0" aria-valuemax="100" aria-valuenow="'+pct+'"><i style="width:'+pct+'%"></i></div></div>';
}
function paint(h,focus){hush();if(rec&&rec.state==='recording')rec.stop();root.innerHTML=nav()+hud()+'<div class="ta-card">'+h+'</div>';if(focus){var f=root.querySelector('[tabindex="-1"]');if(f){f.focus({preventScroll:true});var y=root.querySelector('.ta-card').getBoundingClientRect().top;if(y<0||y>innerHeight*.6)root.querySelector('.ta-card').scrollIntoView({block:'start'})}}}
function meta(x){return '<p class="ta-meta">'+(PL?t('الجزء ','Deel ')+(PK.concat('w','s').indexOf(x.k)+1)+t(' من 6: ',' van 6: ')+PN[PK.concat('w','s').indexOf(x.k)]+' · '+t('السؤال ','vraag ')+(idx+1):name(x.l)+(no?' · '+(lessons(lv,sk)[no-1]||[''])[0]:'')+' · '+SK.filter(function(s){return s[0]===x.k})[0][1]+' · '+(idx+1)+' / '+set.length)+(exam?' · <span class="ta-clock" role="timer">⏱ <bdi dir="ltr" data-clock>'+left()+'</bdi></span>':'')+'</p>'}
function ask(focus){
 keepPlace();
 if(!set.length){paint('<h2 tabindex="-1">'+t('لا أخطاء محفوظة في هذا المستوى','Geen fouten bewaard op dit niveau')+'</h2><p>'+t('كل سؤال تخطئ فيه يُحفظ هنا على جهازك حتى تجيب عنه صحيحاً.','Elke vraag die je fout hebt, blijft hier op je apparaat staan tot je hem goed hebt.')+'</p>',focus);return}
 var x=set[idx],f=flat(x.l,x.k)[x.i],P=f.P,q=f.q;
 if(x.k==='w'||x.k==='s'){open(x,q,focus);return}
 opts=shuffle([0,1,2]);
 paint(meta(x)+(x.k==='r'?'<h3 lang="nl" dir="ltr">'+esc(P.t)+'</h3>'+text(P):x.k==='l'?'<h3 lang="nl" dir="ltr">'+esc(P.t)+'</h3>'+player()+(exam?'':'<details class="ta-tr"><summary>'+t('أظهر النص (بعد أن تستمع)','Toon de tekst (luister eerst)')+'</summary>'+text(P)+'</details>'):'')
  +'<h2 class="ta-q" tabindex="-1" lang="nl" dir="ltr">'+esc(q[0])+'</h2><div class="ta-opts" lang="nl" dir="ltr">'+opts.map(function(o,i){return '<button type="button" class="ta-opt" data-o="'+i+'">'+esc(q[1][o])+'</button>'}).join('')+'</div>'+(PL?'<div class="ta-play"><button type="button" class="ta-btn ta-ghost" data-o="-1">'+t('لا أعرف','Weet ik niet')+'</button>'+(x.k==='l'?'<button type="button" class="ta-btn ta-ghost" data-skip>'+t('لا أسمع الصوت، تخطَّ الاستماع','Ik hoor niets, sla luisteren over')+'</button>':'')+'</div>':'')+'<div class="ta-fb" role="status" aria-live="polite"></div>',focus);
}
function box(q,c,h,n){return '<div class="ta-why '+c+'"><b>'+h+' '+nl(q[1][n])+'</b><p>'+esc(q[3][n][N])+'</p></div>'}
function answer(i){
 var x=set[idx],q=flat(x.l,x.k)[x.i].q,o=opts[i],ok=o===0,third=[1,2].filter(function(n){return n!==o});
 count++;if(ok)good++;mark(idOf(x),ok);
 if(exam){if(!exam.end){exam.end=Date.now()+36e5;clock=setInterval(tick,1000)}exam.a[idx]=o;next();return}
 [].forEach.call(root.querySelectorAll('.ta-opt'),function(b,k){b.disabled=true;if(opts[k]===0)b.classList.add('ok');else if(k===i)b.classList.add('bad')});
 var last=idx===set.length-1;
 root.querySelector('.ta-fb').innerHTML=(ok?'':box(q,'bad',t('اختيارك خطأ:','Jouw antwoord is fout:'),o))+box(q,'ok',ok?t('صحيح:','Goed:'):t('الصحيح:','Goed is:'),0)
  +'<div class="ta-why rule"><b>'+(x.k==='g'||x.k==='v'?t('القاعدة','De regel'):t('استراتيجية الامتحان','Zo pak je het aan'))+'</b><p>'+esc(q[2][N])+'</p></div>'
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
  rec.onstop=function(){st.getTracks().forEach(function(k){k.stop()});if(recUrl)URL.revokeObjectURL(recUrl);recUrl=URL.createObjectURL(new Blob(chunks,{type:rec.mimeType}));if(!b.isConnected){var h=root.querySelector('[data-mine]');if(h)h.innerHTML='<audio controls src="'+recUrl+'"></audio>';return}b.textContent='● '+t('سجّل من جديد','Opnieuw opnemen');msg.innerHTML='<audio controls src="'+recUrl+'"></audio>'};
  rec.start();b.textContent='■ '+t('أوقف التسجيل','Stop de opname');msg.textContent=t('يسجّل الآن…','Opname loopt…');
 }).catch(function(){msg.textContent=t('لم يُسمح باستعمال الميكروفون. تكلم بصوت عالٍ ثم قارن بالنموذج.','Geen toegang tot de microfoon. Spreek hardop en vergelijk daarna.')});
}
function fout(x,n){
 var f=flat(x.l,x.k)[x.i],q=f.q,o=exam.a[n];
 return '<details class="ta-tr"><summary><span lang="nl" dir="ltr">'+esc(q[0])+'</span></summary>'+(f.P?text(f.P):'')+(o==null?'<p>'+t('لم تجب عن هذا السؤال.','Deze vraag heb je niet beantwoord.')+'</p>':box(q,'bad',t('اختيارك خطأ:','Jouw antwoord is fout:'),o))+box(q,'ok',t('الصحيح:','Goed is:'),0)+'<div class="ta-why rule"><b>'+(x.k==='g'||x.k==='v'?t('القاعدة','De regel'):t('استراتيجية الامتحان','Zo pak je het aan'))+'</b><p>'+esc(q[2][N])+'</p></div></details>';
}
function openTask(k,h){
 var q=set.filter(function(x){return x.k===k}).map(function(x){return flat(x.l,k)[x.i].q})[0];if(!q)return '';
 return '<h3>'+h+'</h3><p lang="nl" dir="ltr">'+esc(q.t[1])+'</p>'+(k==='w'&&exam.text.trim()?'<p><b>'+t('نصك','Jouw tekst')+' ('+words(exam.text)+' '+t('كلمة','woorden')+')</b></p>'+text({x:exam.text}):'')+(k==='s'?'<div data-mine>'+(recUrl?'<audio controls src="'+recUrl+'"></audio>':'')+'</div>':'')+'<div data-ck="'+k+'">'+q.c.map(function(c){return '<label class="ta-ck"><input type="checkbox"> <span>'+esc(c[N])+'</span></label>'}).join('')+'</div><details class="ta-tr"><summary>'+t('نموذج جيد','Een goed voorbeeld')+'</summary>'+text({x:q.m})+'</details>';
}
function lab(n){return n==null?t('لم يُقَس','Niet gemeten'):n<0?t('قبل ','Onder ')+name('a1'):name(LV[n][0])}
function placeResult(){
 exam.done=true;clearInterval(clock);
 var m=median(),H='',nx=m==null?0:Math.min(m+1,5),low=null,go;
 PK.forEach(function(k){if(exam.res[k]!=null&&(low==null||exam.res[k]<exam.res[low]))low=k});
 set.forEach(function(x,n){if(/[gvrl]/.test(x.k)&&(n in exam.a)&&exam.a[n]!==0)H+=fout(x,n)});
 go=function(k){var n=exam.res[k];return HOME+'taal-oefenen.html#'+LV[n==null?nx:Math.min(n+1,5)][0]+'-'+k};
 forget();
 function score(k){var ok=0,n=0;set.forEach(function(x,i){if(x.k===k&&(i in exam.a)){n++;if(exam.a[i]===0)ok++}});return n?'<bdi dir="ltr">'+ok+' / '+n+'</bdi>':'—'}
 function bar(n){return '<span class="ta-meter" aria-hidden="true"><i style="width:'+(n==null||n<0?0:(n+1)/LV.length*100)+'%"></i></span>'}
 function row(k,i,v){return '<tr><th scope="row">'+PN[i]+'</th><td><span data-lab="'+k+'">'+v+'</span>'+(i<4?bar(exam.res[k]):'')+'</td><td>'+(i<4?score(k):'')+'</td><td><a href="'+go(k)+'">'+t('تدرّب','Oefen')+'</a></td></tr>'}
 var scale='<ol class="ta-scale" dir="ltr">'+LV.map(function(l,i){return '<li class="'+(m!=null&&i<=m?'on':'')+(i===m?' me':'')+'"'+(i===m?' aria-current="true"':'')+'>'+l[1]+'</li>'}).join('')+'</ol>';
 var plan=m==null?'':'<h3>'+t('خطتك','Jouw plan')+'</h3><ol class="ta-plan">'+[
  low?'<a href="'+go(low)+'">'+t('ابدأ بأضعف مهارة: ','Begin met je zwakste onderdeel: ')+PN[PK.indexOf(low)]+'</a>':'',
  '<a href="'+HOME+'taal-oefenen.html#'+LV[nx][0]+'">'+t('تدرّب على كل مواد المستوى ','Oefen alle onderdelen van niveau ')+name(LV[nx][0])+'</a>',
  '<a href="'+HOME+'taal-oefenen.html#'+LV[nx][0]+'-ex">'+t('جرّب امتحاناً بمؤقت، ثم أعد تحديد المستوى بعد أسابيع','Maak een proefexamen en doe deze test over een paar weken opnieuw')+'</a>'
 ].filter(Boolean).map(function(x){return '<li>'+x+'</li>'}).join('')+'</ol>';
 paint('<div class="ta-report"><p class="ta-meta">'+t('نتيجة تحديد المستوى','Uitslag niveautest')+' · <bdi dir="ltr">'+new Date().toLocaleDateString(N===2?'en-GB':'nl-NL')+'</bdi></p><div class="ta-badge" aria-hidden="true">'+(m==null?'—':m<0?'&lt;A1':LV[m][1])+'</div><h2 tabindex="-1">'+(exam.late?t('انتهى الوقت. ','De tijd is om. '):'')+t('مستواك الآن: ','Je niveau nu: ')+lab(m)+'</h2>'
  +scale+(m==null?'':'<p>'+(m>4?t('أنت في أعلى مستوى يقيسه هذا الامتحان. حافظ عليه بتدريبات ','Je zit op het hoogste niveau van deze test. Houd het bij met ')+name('c1'):t('الصف المناسب لك: ','Passende cursus: ')+name(LV[nx][0]))+(low&&exam.res[low]<m?'. '+t('أضعف مهارة عندك: ','Je zwakste onderdeel: ')+PN[PK.indexOf(low)]+t('، فابدأ بها.','. Begin daarmee.'):'.')+'</p>')
  +'<table class="ta-tab"><thead><tr><th>'+t('المهارة','Onderdeel')+'</th><th>'+t('مستواك','Niveau')+'</th><th>'+t('الصحيح','Goed')+'</th><th></th></tr></thead><tbody>'+PK.map(function(k,i){return row(k,i,lab(exam.res[k]))}).join('')+(exam.open?row('w',4,t('قيّمها تحت','Beoordeel hieronder'))+row('s',5,t('قيّمها تحت','Beoordeel hieronder')):'')+'</tbody></table>'
  +plan+'<p class="ta-note">'+t('تقدير للتدريب واختيار الصف، وليس شهادة ولا نتيجة رسمية.','Een schatting om te oefenen en een cursus te kiezen, geen certificaat of officiële uitslag.')+'</p></div>'
  +'<div class="ta-play"><a class="ta-btn ta-next" href="'+(low?go(low):HOME+'taal-oefenen.html#'+LV[nx][0])+'">'+t('ابدأ التدريب المناسب لك','Begin met oefenen op jouw niveau')+'</a><button type="button" class="ta-btn ta-ghost" data-print>'+t('اطبع النتيجة','Print de uitslag')+'</button><button type="button" class="ta-btn ta-ghost" data-again>'+t('أعد الامتحان','Test opnieuw')+'</button></div>'
  +(exam.open?'<p>'+t('الكتابة والمحادثة لا يصححهما الجهاز. ضع علامة على كل نقطة حققتها، فيظهر مستواك في الجدول.','Schrijven en spreken kan je apparaat niet nakijken. Vink aan wat je hebt gedaan, dan zie je je niveau in de tabel.')+'</p>':'')
  +openTask('w',PN[4])+openTask('s',PN[5])+(H?'<h3>'+t('أخطاؤك مع الشرح','Je fouten met uitleg')+'</h3>'+H:''),true);
}
root.addEventListener('change',function(e){
 var d=exam&&exam.place&&e.target.closest('[data-ck]');if(!d)return;
 var a=d.querySelectorAll('input'),n=d.querySelectorAll('input:checked').length,i=LV.map(function(l){return l[0]}).indexOf(exam.open);
 root.querySelector('[data-lab="'+d.dataset.ck+'"]').innerHTML=n?lab(n===a.length?i:i-1)+' '+t('(تقييمك)','(eigen oordeel)'):t('قيّمها تحت','Beoordeel hieronder');
});
function examResult(){
 exam.done=true;clearInterval(clock);
 var part={r:[0,0],l:[0,0]},H='';
 set.forEach(function(x,n){
  if(part[x.k]){part[x.k][1]++;if(exam.a[n]===0){part[x.k][0]++;return}
   H+=fout(x,n)}
 });
 function sc(a){return '<bdi dir="ltr">'+a[0]+' / '+a[1]+'</bdi>'}
 paint('<h2 tabindex="-1">'+(exam.late?t('انتهى الوقت. ','De tijd is om. '):'')+t('القراءة ','Lezen ')+sc(part.r)+t('، الاستماع ',', luisteren ')+sc(part.l)+'</h2><p>'+t('هذا تدريب من ','Dit is een oefening van ')+exam.min+t(' دقيقة، والامتحان الرسمي أطول وله معايير نجاح خاصة به.',' minuten. Het officiële examen duurt langer en heeft eigen normen.')+'</p>'
  +(H?'<h3>'+t('أخطاؤك مع الشرح','Je fouten met uitleg')+'</h3>'+H:'')+openTask('w',t('قيّم كتابتك','Beoordeel je schrijven'))+openTask('s',t('قيّم كلامك','Beoordeel je spreken'))
  +'<div class="ta-play">'+(H?'<button type="button" class="ta-btn ta-next" data-sk="fout">'+t('أعد أخطائي','Mijn fouten opnieuw')+'</button>':'')+'<button type="button" class="ta-btn ta-ghost" data-again>'+t('امتحان جديد','Nieuw examen')+'</button></div>',true);
}
function result(){
 if(!exam)finish();
 if(exam){if(exam.place)placeResult();else examResult();return}
 paint('<h2 tabindex="-1">'+(count?t('نتيجتك: ','Je score: ')+'<bdi dir="ltr">'+good+' / '+count+'</bdi>':t('أنهيت التدريب','Klaar met oefenen'))+'</h2><p>'+(count&&good<count?t('أخطاؤك محفوظة. أعدها الآن وأنت تتذكر الشرح.','Je fouten zijn bewaard. Doe ze nu opnieuw, nu je de uitleg nog weet.'):t('جرّب مهارة أخرى أو المستوى التالي.','Probeer een andere vaardigheid of het volgende niveau.'))+'</p><div class="ta-play">'+(count&&good<count?'<button type="button" class="ta-btn ta-next" data-sk="fout">'+t('أعد أخطائي','Mijn fouten opnieuw')+'</button>':'')+'<button type="button" class="ta-btn ta-ghost" data-again>'+t('أعد التدريب','Opnieuw')+'</button>'+(no&&lessons(lv,sk)[no]?'<button type="button" class="ta-btn '+(good<count?'ta-ghost':'ta-next')+'" data-les="'+(no+1)+'">'+t('التدريب التالي','Volgende oefening')+'</button>':'<button type="button" class="ta-btn ta-ghost" data-menu>'+t('كل التدريبات','Alle oefeningen')+'</button>')+'</div>',true);
}
function next(){if(exam)keep();if(idx>=set.length-1&&!(exam&&exam.place&&placeNext()))result();else{idx++;ask(true)}}
function hash(m){history.replaceState(null,'','#'+lv+(m?'':'-'+sk+(no?'-'+no:'')))}
function fromHash(){var m=/^#(a1|a2|b1|b2p|b2|c1)(?:-(g|v|r|l|w|s|ex|fout|mix)(?:-(\d+))?)?$/.exec(location.hash);if(!m)return 0;lv=m[1];sk=m[2]||'mix';no=+m[3]||0;if(SUB.indexOf(sk)>=0)tab=sk;return m[2]?2:1}
root.addEventListener('click',function(e){
 var b=e.target.closest('button');if(!b)return;var d=b.dataset;
 if(d.lv||d.tab){if(d.lv)lv=d.lv;else tab=d.tab;menu();hash(1);root.querySelector(d.lv?'[data-lv="'+d.lv+'"]':'[data-tab="'+d.tab+'"]').focus({preventScroll:true})}
 else if('menu' in d){menu(true);hash(1)}
 else if(d.les){if(!/^(g|v|r|l|w|s)$/.test(sk)||!no)sk=tab;no=+d.les;build();hash();ask(true)}
 else if(d.sk){sk=d.sk;no=0;build();hash();ask(true)}
 else if('skip' in d)skipListen();
 else if('print' in d)print();
 else if('full' in d)full(!root.classList.contains('ta-full'));
 else if('again' in d){if(PL){forget();startPlace();return}build();ask(true)}
 else if(d.say){var x=set[idx];say(x.k==='l'?flat(x.l,'l')[x.i].P.x:flat(x.l,x.k)[x.i].q.m,+d.say*(/^a/.test(x.l)?.85:1))}
 else if('rec' in d)record(b);
 else if('check' in d)check();
 else if(d.o)answer(+d.o);
 else if(b.classList.contains('ta-next'))next();
});
root.addEventListener('input',function(e){if(e.target.classList.contains('ta-in'))root.querySelector('.ta-wc').textContent=words(e.target.value)+' '+t('كلمة','woorden')});
if(synth&&synth.addEventListener)synth.addEventListener('voiceschanged',function(){var n=root.querySelector('[data-novoice]');if(n&&voices().length)n.remove()});
addEventListener('pagehide',hush);
if(PL){
 document.addEventListener('fullscreenchange',function(){if(!document.fullscreenElement&&root.classList.contains('ta-full'))full(false)});
 document.addEventListener('keydown',function(e){
  if(e.ctrlKey||e.metaKey||e.altKey||/INPUT|TEXTAREA|SELECT/.test(e.target.tagName))return;
  if(e.key==='Escape'&&root.classList.contains('ta-full')){full(false);return}
  var b=/^[123]$/.test(e.key)&&root.querySelectorAll('.ta-opt')[+e.key-1];if(b&&!b.disabled){e.preventDefault();b.click()}
 });
 if(!resume())startPlace();return}
function route(){var h=fromHash();if(h===2){build();ask(true)}else menu(h===1)}
addEventListener('hashchange',function(){if(/^#(a|b|c)[12]/.test(location.hash))route()});
route();
})();
