/* Exchange a foreign licence or take the CBR exam? Rules: RDW. Fees: CBR 2027. Everything runs in the browser. */
(()=>{'use strict';
const DAY=864e5,add=(d,n)=>new Date(d.getFullYear(),d.getMonth(),d.getDate()+n),years=(d,n)=>new Date(d.getFullYear()+n,d.getMonth(),d.getDate());
/* k: eu | list | ua | other. Returns {v: verdict, until: last driving day or null, why: rule id} */
function decide(q){
 const now=q.now;
 if(q.k==='eu'){
  if(q.issued>=q.moved)return{v:'swap',until:null,why:'euafter'};
  const n=q.heavy?5:15,a=years(q.issued,n),b=years(q.moved,2),old=a<=b;
  return{v:q.permit?'swap':'wait',until:q.valid?(old?b:a):null,why:!q.valid?'euexpired':old?'eu2':'eu15',n};
 }
 if(q.k==='ua')return{v:q.ruling&&q.valid?'swap':'exam',until:null,why:'ua'};
 const until=q.valid?add(q.moved,185):null,can=q.ruling||(q.k==='list'&&q.lived);
 if(!can)return{v:'exam',until,why:q.k==='list'?'lived':'nolist'};
 if(!q.valid)return{v:'exam',until:null,why:'expired'};
 return{v:q.permit?'swap':'wait',until,why:q.ruling?'ruling':'list'};
}
if(typeof module!=='undefined'){module.exports={decide,add,years};return}
const root=document.querySelector('#check .ns-app');if(!root)return;
const L=(document.documentElement.lang||'ar').slice(0,2),t=(a,n,e)=>L==='ar'?a:L==='nl'?n:e,pre=L==='ar'?'':'/'+L;
const fmt=d=>d.toLocaleDateString(L==='en'?'en-GB':L==='nl'?'nl-NL':'ar-SY-u-nu-latn',{day:'numeric',month:'long',year:'numeric'});
const iso=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
const day=s=>{const[y,m,d]=s.split('-').map(Number);return new Date(y,m-1,d)};
/* [code, kind, ar, nl, en, categories you can exchange] */
const ALL=t('كل الفئات','alle categorieën','all categories');
const C=[
['sy','other','سوريا','Syrië','Syria'],['iq','other','العراق','Irak','Iraq'],['tr','other','تركيا','Turkije','Türkiye'],['ma','other','المغرب','Marokko','Morocco'],['eg','other','مصر','Egypte','Egypt'],['ir','other','إيران','Iran','Iran'],['af','other','أفغانستان','Afghanistan','Afghanistan'],['us','other','الولايات المتحدة','Verenigde Staten','United States'],
['eu','eu','دولة في الاتحاد الأوروبي أو سويسرا أو النرويج أو آيسلندا أو ليختنشتاين','EU, Zwitserland, Noorwegen, IJsland of Liechtenstein','EU, Switzerland, Norway, Iceland or Liechtenstein'],
['ua','ua','أوكرانيا (مع حماية مؤقتة)','Oekraïne (met tijdelijke bescherming)','Ukraine (with temporary protection)'],
['gb','list','بريطانيا وأيرلندا الشمالية','Groot-Brittannië en Noord-Ierland','Great Britain and Northern Ireland',t('كل الفئات، وBE بامتحان منفصل فقط','alle categorieën, BE alleen met apart examen','all categories, BE only with a separate exam')],
['ad','list','أندورا','Andorra','Andorra','B'],['al','list','ألبرتا (كندا)','Alberta (Canada)','Alberta (Canada)','B (class 5)'],['qc','list','كيبك (كندا)','Québec (Canada)','Québec (Canada)','B (class 5)'],
['gi','list','جبل طارق وغيرنزي وجيرزي وجزيرة مان وموناكو','Gibraltar, Guernsey, Jersey, Isle of Man of Monaco','Gibraltar, Guernsey, Jersey, Isle of Man or Monaco',ALL],
['il','list','إسرائيل','Israël','Israel','B'],['jp','list','اليابان','Japan','Japan',t('A وB','A en B','A and B')],['sg','list','سنغافورة','Singapore','Singapore',t('A وB','A en B','A and B')],['tw','list','تايوان','Taiwan','Taiwan','B'],['kr','list','كوريا الجنوبية','Zuid-Korea','South Korea','B'],
['an','list','أروبا وكوراساو وسينت مارتن وجزر الكاريبي الهولندية','Aruba, Curaçao, Sint Maarten of Caribisch Nederland','Aruba, Curaçao, Sint Maarten or the Caribbean Netherlands',ALL],
['xx','other','دولة أخرى','Een ander land','Another country']];
const now=new Date();now.setHours(0,0,0,0);
const st={c:L==='ar'?'sy':'xx',valid:1,ruling:0,permit:1,lived:1,heavy:0};
const seg=(id,q,a,b)=>`<div class="ns-inc rb-q" data-q="${id}"><span id="rb-${id}">${q}</span><div class="ns-seg" role="group" aria-labelledby="rb-${id}"><button type="button" data-v="1">${a||t('نعم','Ja','Yes')}</button><button type="button" data-v="0">${b||t('لا','Nee','No')}</button></div></div>`;
root.innerHTML=`<div class="ns-res" aria-live="polite"><b class="ns-net"></b><span class="ns-sub"></span></div>
<label class="ns-inc"><span>${t('أين صدرت رخصتك؟','Waar is je rijbewijs afgegeven?','Where was your licence issued?')}</span><span class="ns-in rb-sel"><select>${C.map(c=>`<option value="${c[0]}">${t(c[2],c[3],c[4])}</option>`).join('')}</select></span></label>
<label class="ns-inc"><span>${t('متى سكنت في هولندا؟ (تاريخ التسجيل في البلدية)','Sinds wanneer woon je in Nederland? (inschrijving bij de gemeente)','Since when have you lived in the Netherlands? (municipal registration)')}</span><span class="ns-in"><input type="date" data-d="moved" value="${iso(now)}"></span></label>
<label class="ns-inc" data-q="issued"><span>${t('تاريخ إصدار الرخصة','Afgiftedatum van het rijbewijs','Date of issue of the licence')}</span><span class="ns-in"><input type="date" data-d="issued" value="${iso(years(now,-5))}"></span></label>
${seg('heavy',t('أي فئة تقود؟','Welke categorie rijd je?','Which category do you drive?'),t('شاحنة أو باص (C/D)','Vrachtwagen of bus (C/D)','Lorry or bus (C/D)'),t('سيارة أو موتور (A/B)','Auto of motor (A/B)','Car or motorcycle (A/B)'))}
${seg('valid',t('هل الرخصة سارية الآن؟','Is het rijbewijs nu geldig?','Is the licence valid now?'))}
${seg('lived',t('هل سكنت 185 يوماً في ذلك البلد في سنة إصدار الرخصة؟','Woonde je 185 dagen in dat land in het jaar van afgifte?','Did you live in that country for 185 days in the year of issue?'))}
${seg('ruling',t('هل عندك قرار الـ30% للوافدين (expatregeling) من الضرائب؟','Heb je een beschikking expatregeling (30%)?','Do you have an expat scheme (30% ruling) decision?'))}
${seg('permit',t('هل عندك جنسية أوروبية أو إقامة سارية؟ اختر «لا» إن كنت تنتظر الإقامة','Heb je een EU-nationaliteit of geldige verblijfsvergunning? Kies nee als je nog wacht','Do you have an EU nationality or a valid residence permit? Choose no if you are still waiting'))}
<div class="rb-out"></div>`;
const $=s=>root.querySelector(s),sel=$('select');sel.value=st.c;
const A=(h,x)=>`<a href="${pre}${h}">${x}</a>`,GUIDE='/articles/foreign-driving-license-exchange.html',CBR='/articles/cbr-exam-booking.html';
function calc(){
 const c=C.find(x=>x[0]===st.c),k=c[1],mv=$('[data-d=moved]').value,is=$('[data-d=issued]').value;
 const show={issued:k==='eu',heavy:k==='eu',valid:1,lived:k==='list',ruling:k!=='eu',permit:k==='eu'||(k==='list'&&st.lived)||(k!=='ua'&&st.ruling)};
 root.querySelectorAll('[data-q]').forEach(e=>{e.hidden=!show[e.dataset.q]});
 root.querySelectorAll('.rb-q button').forEach(b=>{const on=st[b.closest('[data-q]').dataset.q]===+b.dataset.v;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on)});
 if(!mv||(k==='eu'&&!is)){$('.ns-net').textContent='—';$('.ns-sub').textContent=t('اختر التاريخ','Kies een datum','Choose a date');$('.rb-out').innerHTML='';return}
 const r=decide({now,k,moved:day(mv),issued:is?day(is):null,valid:!!st.valid,ruling:!!st.ruling,permit:!!st.permit,lived:!!st.lived,heavy:!!st.heavy});
 const H={swap:t('بدّل رخصتك بلا امتحان','Omwisselen zonder examen','Exchange, no exam needed'),exam:t('تحتاج امتحان CBR','Je moet examen doen bij het CBR','You need to take the CBR exam'),wait:t('التبديل ممكن بعد حصولك على الإقامة','Omwisselen kan zodra je een vergunning hebt','You can exchange once you have a permit')};
 $('.ns-net').textContent=r.why==='ua'&&r.v==='exam'?t('قد برخصتك الأوكرانية، لا حاجة للتبديل','Je mag op je eigen rijbewijs rijden','You may drive on your own licence'):H[r.v];$('.ns-net').style.color=r.v==='swap'||r.why==='ua'?'':'#b45309';
 const left=r.until?Math.round((r.until-now)/DAY):null,u=r.until&&fmt(r.until);
 $('.ns-sub').textContent=r.why==='ua'?t('تقود برخصتك الأوكرانية ما دامت الحماية المؤقتة، حتى لو انتهت الرخصة','Je mag met je Oekraïense rijbewijs rijden zolang je tijdelijke bescherming hebt, ook als het verlopen is','You may drive on your Ukrainian licence while you have temporary protection, even if it has expired')
  :!r.until?t('لا تقد بهذه الرخصة في هولندا الآن','Rijd nu niet met dit rijbewijs in Nederland','Do not drive on this licence in the Netherlands now')
  :left<0?t(`انتهى حقك في القيادة بها يوم ${u}`,`Je mocht hiermee rijden tot ${u}. Nu niet meer`,`You could drive on it until ${u}. Not any more`)
  :t(`تقود بها حتى ${u} (باقي ${left} يوماً) ما دامت سارية`,`Rijden mag tot ${u} (nog ${left} dagen), zolang het geldig is`,`You may drive until ${u} (${left} days left), as long as it stays valid`);
 const W={
  nolist:t('بلدك ليس في قائمة RDW للتبديل. صفة اللجوء وحدها لا تغيّر ذلك.','Dit land staat niet op de omwissellijst van RDW. Een asielstatus verandert dat niet.','This country is not on the RDW exchange list. Refugee status does not change that.'),
  lived:t('الدولة في القائمة، لكن RDW يشترط أنك سكنت فيها 185 يوماً في سنة الإصدار.','Het land staat op de lijst, maar RDW eist dat je er in het jaar van afgifte 185 dagen woonde.','The country is on the list, but RDW requires that you lived there for 185 days in the year of issue.'),
  expired:t('RDW لا يبدّل رخصة منتهية من خارج أوروبا. إن استطعت، جدّدها أولاً في بلد الإصدار.','RDW wisselt een verlopen rijbewijs van buiten de EU/EVA niet om. Verleng het zo mogelijk eerst in het land van afgifte.','RDW does not exchange an expired non-EU/EFTA licence. If possible, renew it in the issuing country first.'),
  list:t('بلدك في قائمة RDW. الفئات التي تُبدَّل: ','Dit land staat op de RDW-lijst. Om te wisselen: ','This country is on the RDW list. You can exchange: ')+(c[5]||'')+'.',
  ruling:t('مع قرار الـ30% تُبدَّل الرخصة من أي بلد.','Met een beschikking expatregeling kun je een rijbewijs uit elk land omwisselen.','With an expat scheme decision you can exchange a licence from any country.'),
  ua:st.ruling&&st.valid?t('مع قرار الـ30% يمكنك التبديل.','Met een beschikking expatregeling kun je omwisselen.','With an expat scheme decision you can exchange it.'):t('لا تحتاج شيئاً الآن. للحصول على رخصة هولندية تلزمك امتحانات CBR، إلا مع قرار الـ30%.','Je hoeft nu niets te doen. Voor een Nederlands rijbewijs doe je examen, tenzij je een beschikking expatregeling hebt.','You need to do nothing now. For a Dutch licence you take the exams, unless you have an expat scheme decision.'),
  eu15:t(`الرخصة الأوروبية تصلح في هولندا ${r.n} سنة من تاريخ إصدارها. بدّلها قبل ذلك التاريخ.`,`Een EU/EVA-rijbewijs geldt hier tot ${r.n} jaar na afgifte. Wissel het vóór die datum om.`,`An EU/EFTA licence is accepted here until ${r.n} years after issue. Exchange it before that date.`),
  eu2:t(`عمر الرخصة ${r.n} سنة أو يقترب من ذلك، فلك سنتان من يوم سكنك هنا.`,`Je rijbewijs is (bijna) ${r.n} jaar oud. Dan mag je er nog 2 jaar mee rijden vanaf de dag dat je hier woont.`,`Your licence is (almost) ${r.n} years old. You may then use it for 2 years from the day you moved here.`),
  euexpired:t('الرخصة الأوروبية المنتهية تُبدَّل، لكن لا تقد بها.','Een verlopen EU/EVA-rijbewijs kun je wel omwisselen, maar je mag er niet mee rijden.','An expired EU/EFTA licence can be exchanged, but you may not drive on it.'),
  euafter:t('صدرت الرخصة وأنت مسجّل في هولندا، فلا يجوز القيادة بها هنا قبل التبديل.','Het rijbewijs is afgegeven toen je al in Nederland stond ingeschreven. Je moet het eerst omwisselen.','The licence was issued when you were already registered in the Netherlands. You must exchange it first.')}[r.why];
 const non=k!=='eu',li=a=>'<ol>'+a.map(x=>`<li>${x}</li>`).join('')+'</ol>';
 const steps=r.v==='exam'?li([
   A(CBR+'#theory',t('احجز النظري','Reserveer je theorie','Book the theory exam'))+t(' (52.20 يورو في 2027)',' (€ 52,20 in 2027)',' (€52.20 in 2027)'),
   t('املأ إفادة الصحة في Mijn CBR (48.50 يورو)','Vul de Gezondheidsverklaring in bij Mijn CBR (€ 48,50)','Complete the Health Declaration in Mijn CBR (€48.50)'),
   A(CBR+'#authorise',t('فوّض مدرسة القيادة','Machtig je rijschool','Authorise your driving school'))+t(' لحجز العملي (148.45 يورو)',' voor het praktijkexamen (€ 148,45)',' to book the practical exam (€148.45)'),
   t('استلم الرخصة من بلديتك','Haal het rijbewijs bij je gemeente','Collect the licence from your municipality')])
  :li([t('موعد في بلديتك مع الرخصة وصورة شخصية وهوية','Maak een afspraak bij je gemeente en neem je rijbewijs, pasfoto en identiteitsbewijs mee','Make an appointment at your municipality; bring the licence, a passport photo and ID')]
   .concat(non?[t('إفادة الصحة من Mijn CBR (48.50 يورو في 2027)','Gezondheidsverklaring via Mijn CBR (€ 48,50 in 2027)','Health Declaration through Mijn CBR (€48.50 in 2027)')]:[],
    st.ruling&&non?[t('خذ قرار الـ30% معك','Neem de beschikking expatregeling mee','Bring the expat scheme decision')]:[],
    [t('الرد خلال 15 يوم عمل، والاستلام بعد 5 أيام عمل. لا تُعاد إليك الرخصة القديمة','Je krijgt binnen 15 werkdagen een brief en haalt het rijbewijs na 5 werkdagen op. Je oude rijbewijs krijg je niet terug','You get a letter within 15 working days and collect the licence after 5 working days. You do not get the old licence back')]));
 const cost=r.v==='exam'?`<p class="rb-cost"><b>${t('رسوم CBR: 249.15 يورو','CBR-kosten: € 249,15','CBR fees: €249.15')}</b> ${t('(2027) + بطاقة الرخصة في البلدية + دروس القيادة','(2027) + het rijbewijs bij de gemeente + rijlessen','(2027) + the licence card at the municipality + driving lessons')}</p>`
  :`<p class="rb-cost"><b>${non?t('إفادة الصحة 48.50 يورو','Gezondheidsverklaring € 48,50','Health Declaration €48.50'):t('رسوم البلدية فقط','Alleen gemeentekosten','Municipal fee only')}</b> ${non?t('(2027) + رسوم البلدية','(2027) + gemeentekosten','(2027) + municipal fee'):''}${t(' وهي تختلف من بلدية لأخرى',', per gemeente verschillend',', which differs per municipality')}</p>`;
 const warn=r.until&&left>=0&&left<60&&r.v!=='wait'?`<p class="notice">${r.v==='swap'?t('ابدأ الآن: بعد هذا التاريخ لا تقد، حتى لو كان الطلب قيد المعالجة.','Begin nu: na die datum mag je niet rijden, ook niet als je aanvraag nog loopt.','Start now: after that date you may not drive, even if your application is still being processed.'):t('الوقت قصير: احجز النظري الآن.','De tijd is kort: reserveer nu je theorie-examen.','Time is short: book your theory exam now.')}</p>`:'';
 $('.rb-out').innerHTML=r.why==='ua'&&r.v==='exam'?`<p>${W}</p><p>${A(CBR,t('كيف أحجز الامتحان؟','Zo reserveer je je examen','How to book the exam'))}</p>`:`<p>${W}</p>${warn}${cost}<h3>${t('خطواتك','Je stappen','Your steps')}</h3>${steps}<p>${r.v==='exam'?`<a class="rb-go" href="${pre}${CBR}">${t('كيف أحجز الامتحان؟','Zo reserveer je je examen','How to book the exam')}</a>`:`<a class="rb-go" href="${pre}${GUIDE}">${t('دليل التبديل خطوة بخطوة','Omwisselen stap voor stap','Exchange step by step')}</a>`}</p>`;
}
root.addEventListener('click',e=>{const b=e.target.closest('.rb-q button');if(!b)return;st[b.closest('[data-q]').dataset.q]=+b.dataset.v;calc()});
sel.addEventListener('change',()=>{st.c=sel.value;calc()});
root.querySelectorAll('input').forEach(i=>i.addEventListener('input',calc));calc();
})();
