/* Bezwaar-/beroepstermijn: Awb 6:7-6:8 + Algemene termijnenwet. Alles in de browser. */
(()=>{'use strict';
const root=document.querySelector('#termijn .ns-app');if(!root)return;
const LG=(document.documentElement.lang||'ar').slice(0,2),NL=LG!=='ar',EN=LG==='en',t=(a,n,e)=>EN&&e!==undefined?e:NL?n:a;
const iso=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
const fmt=d=>d.toLocaleDateString(EN?'en-GB':NL?'nl-NL':'ar-SY-u-nu-latn',{weekday:'long',day:'numeric',month:'long',year:'numeric'});
const st={weeks:6};
root.innerHTML=`
<div class="ns-res" aria-live="polite"><small>${t('آخر يوم لتقديم الاعتراض','Uiterlijk indienen op','Last day to file')}</small><b class="ns-net">…</b><span class="ns-sub"></span></div>
<label class="ns-inc"><span>${t('تاريخ الرسالة (المكتوب فوق، بجانب «Datum»)','Datum van de brief (de dagtekening)','Date of the letter (the date printed on it)')}</span>
 <span class="ns-in"><input type="date" value="${iso(new Date())}" aria-label="datum"></span></label>
<div class="ns-inc bt-term"><span>${t('المهلة المكتوبة بالرسالة','Termijn in de brief','Deadline stated in the letter')}</span>
 <div class="ns-seg"><button type="button" data-v="6">${t('6 أسابيع (العادي)','6 weken (standaard)','6 weeks (standard)')}</button><button type="button" data-v="4">${t('4 أسابيع','4 weken','4 weeks')}</button><button type="button" data-v="1">${t('أسبوع واحد','1 week','1 week')}</button></div></div>
<div class="bt-cal" aria-hidden="true"></div>
<p class="ns-tip"></p>`;
const $=s=>root.querySelector(s),input=$('input');
function easter(y){const a=y%19,b=Math.floor(y/100),c=y%100,d=Math.floor(b/4),e=b%4,f=Math.floor((b+8)/25),g=Math.floor((b-f+1)/3),h=(19*a+b-d-g+15)%30,i=Math.floor(c/4),k=c%4,l=(32+2*e+2*i-h-k)%7,m=Math.floor((a+11*h+22*l)/451),mo=Math.floor((h+l-7*m+114)/31),da=((h+l-7*m+114)%31)+1;return new Date(y,mo-1,da);}
const add=(d,n)=>new Date(d.getFullYear(),d.getMonth(),d.getDate()+n);
function holiday(d){const y=d.getFullYear(),e=easter(y),k=new Date(y,3,27);if(k.getDay()===0)k.setDate(26);
 const list=[new Date(y,0,1),add(e,1),add(e,39),add(e,50),new Date(y,11,25),new Date(y,11,26),k,new Date(y,4,5)];
 return list.some(x=>iso(x)===iso(d));}
const closed=d=>d.getDay()===0||d.getDay()===6||holiday(d);
function calc(){
 const v=input.value;if(!v){$('.ns-net').textContent='—';return;}
 const [y,m,dd]=v.split('-').map(Number),letter=new Date(y,m-1,dd);
 let end=add(letter,st.weeks*7),moved=false;while(closed(end)){end=add(end,1);moved=true;}
 const today=new Date();today.setHours(0,0,0,0);const left=Math.round((end-today)/864e5);
 $('.ns-net').textContent=fmt(end);
 $('.ns-net').style.color=left<0?'#b91c1c':'';
 $('.ns-sub').textContent=left<0?t(`المهلة خلصت من ${-left} يوم`,`De termijn is ${-left} dagen geleden verlopen`,`The deadline passed ${-left} days ago`):left===0?t('اليوم آخر يوم!','Vandaag is de laatste dag','Today is the last day'):t(`باقي ${left} يوم`,`Nog ${left} dagen`,`${left} days left`)+(moved?t(' · انتقل ليوم العمل الجاي (عطلة أو نهاية أسبوع)',' · verschoven naar de volgende werkdag',' · moved to the next working day (weekend or public holiday)'):'');
 const cal=$('.bt-cal'),start=add(end,-((end.getDay()+6)%7)-7),hd=EN?['Mo','Tu','We','Th','Fr','Sa','Su']:NL?['ma','di','wo','do','vr','za','zo']:['ن','ث','ر','خ','ج','س','ح'];
 let h=hd.map(x=>`<span class="h">${x}</span>`).join('');
 for(let i=0;i<14;i++){const d=add(start,i);h+=`<span class="${iso(d)===iso(end)?'end':closed(d)?'x':''}">${d.getDate()}</span>`;}
 cal.innerHTML=h;
 $('.ns-tip').innerHTML=left<0?t('فاتت المهلة؟ قدّم الاعتراض بأسرع وقت واكتب سبب التأخير. الجهة بتقرر إذا التأخير «معذور». <a href="/articles/legal-aid-lawyer-toevoeging.html">مساعدة قانونية</a>','Te laat? Dien zo snel mogelijk in en leg uit waarom. De instantie beoordeelt of de termijnoverschrijding verschoonbaar is. <a href="/nl/articles/legal-aid-lawyer-toevoeging.html">Juridische hulp</a>','Too late? File as soon as possible and explain why. The authority decides whether the delay is excusable. <a href="/nl/articles/legal-aid-lawyer-toevoeging.html">Legal aid (Dutch)</a>')
 :t('ابعت قبل هالتاريخ. بالبريد: إذا انبعتت قبل نهاية المهلة ووصلت خلال أسبوع بعدها، بتنحسب بوقتها. الأضمن: قدّم أونلاين أو بالبريد المسجّل (aangetekend) واحتفظ بالإيصال.','Verstuur vóór deze datum. Per post telt hij als op tijd als hij vóór het einde is verstuurd en binnen een week daarna binnenkomt. Het zekerst: online of aangetekend, en bewaar het bewijs.','Send it before this date. By post it counts as on time if sent before the end and received within a week after. Safest: file online or by registered mail (aangetekend) and keep the receipt.');
}
root.addEventListener('click',e=>{const b=e.target.closest('.ns-seg button');if(!b)return;st.weeks=Number(b.dataset.v);root.querySelectorAll('.ns-seg button').forEach(x=>{const on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on);});calc();});
root.querySelector('.ns-seg button').classList.add('on');
input.addEventListener('input',calc);calc();
})();
