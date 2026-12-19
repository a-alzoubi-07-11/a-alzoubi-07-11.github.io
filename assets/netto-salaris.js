/* Bruto → netto rekenhulp. Tarieven: data/rates.json via salary-model.js. Alles in de browser. */
(()=>{'use strict';
const root=document.querySelector('#netto .ns-app');if(!root)return;
const LG=(document.documentElement.lang||'ar').slice(0,2),NL=LG!=='ar',EN=LG==='en',t=(a,n,e)=>EN&&e!==undefined?e:NL?n:a;
const eur=v=>new Intl.NumberFormat(EN?'en-IE':'nl-NL',{style:'currency',currency:'EUR',maximumFractionDigits:0}).format(v);
const st={gross:3000,period:'m',year:0,holiday:'may',credit:true};
try{const q=new URLSearchParams(location.search);const g=Number(q.get('bruto'));if(g>0&&g<1e6)st.gross=g;if(q.get('per')==='y')st.period='y';}catch{}
root.innerHTML=`
<div class="ns-res" aria-live="polite"><small>${t('الصافي بالشهر (تقدير)','Netto per maand (schatting)','Net per month (estimate)')}</small><b class="ns-net">…</b><span class="ns-sub"></span></div>
<label class="ns-inc"><span>${t('راتبك الإجمالي (bruto)','Je brutoloon','Your gross salary')}</span>
 <span class="ns-in"><span>€</span><input type="number" inputmode="decimal" min="0" max="500000" step="50" value="${st.gross}" aria-label="bruto"></span></label>
<div class="ns-row">
 <div><span>${t('المبلغ','Bedrag per','Amount per')}</span><div class="ns-seg" data-k="period"><button type="button" data-v="m">${t('بالشهر','maand','month')}</button><button type="button" data-v="y">${t('بالسنة','jaar','year')}</button></div></div>
 <div><span>${t('السنة','Jaar','Year')}</span><div class="ns-seg" data-k="year"></div></div>
</div>
<div class="ns-row">
 <div><span>${t('أموال العطلة 8%','Vakantiegeld 8%','Holiday pay 8%')}</span><div class="ns-seg" data-k="holiday"><button type="button" data-v="may">${t('مرة بالسنة (مايو)','1× per jaar (mei)','once a year (May)')}</button><button type="button" data-v="month">${t('كل شهر','elke maand','every month')}</button><button type="button" data-v="none">${t('ما في','geen','none')}</button></div></div>
 <div><span>${t('هل هذا عملك الأساسي؟','Is dit je hoofdbaan?','Is this your main job?')}</span><div class="ns-seg" data-k="credit"><button type="button" data-v="1">${t('نعم','ja','yes')}</button><button type="button" data-v="0">${t('عمل ثاني','tweede baan','second job')}</button></div></div>
</div>
<table class="ns-tbl"><tbody></tbody></table>
<p class="ns-tip"></p>`;
const $=s=>root.querySelector(s),input=$('input');
function segs(){root.querySelectorAll('.ns-seg').forEach(g=>{const k=g.dataset.k;g.querySelectorAll('button').forEach(b=>{const on=String(st[k]===true?1:st[k]===false?0:st[k])===b.dataset.v;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on);});});}
function row(tb,label,val,cls){const tr=document.createElement('tr');if(cls)tr.className=cls;const th=document.createElement('th');th.textContent=label;const td=document.createElement('td');td.textContent=val;tr.append(th,td);tb.append(tr);}
function calc(){
 const M=GuideSalary,base=Math.max(0,Number(input.value)||0),monthly=st.period==='m'?base:base/12;
 const hol=st.holiday==='none'?0:0.08,yearGross=monthly*12*(1+hol);
 const r=M.annual(yearGross,st.credit,st.year),tb=$('tbody');tb.replaceChildren();
 const holidayGross=monthly*12*hol,netShare=yearGross?r.net/yearGross:0;
 const perMonth=st.holiday==='may'?(r.net-holidayGross*netShare)/12:r.net/12;
 $('.ns-net').textContent=eur(perMonth);
 $('.ns-sub').textContent=st.holiday==='may'?t(`+ أموال العطلة بمايو: حوالي ${eur(holidayGross*netShare)} صافي`,`+ vakantiegeld in mei: ongeveer ${eur(holidayGross*netShare)} netto`,`+ holiday pay in May: about ${eur(holidayGross*netShare)} net`):st.holiday==='month'?t('يشمل أموال العطلة الموزّعة على الأشهر','inclusief maandelijks vakantiegeld','including monthly holiday pay'):'';
 row(tb,t('الإجمالي بالسنة (مع أموال العطلة)','Bruto per jaar (incl. vakantiegeld)','Gross per year (incl. holiday pay)'),eur(r.gross));
 row(tb,t('الضريبة والتأمينات الوطنية قبل الخصومات','Loonheffing vóór kortingen','Tax before credits'),eur(r.taxBefore));
 row(tb,t('الخصم العام (algemene heffingskorting)','Algemene heffingskorting','General tax credit (algemene heffingskorting)'),'− '+eur(r.general));
 row(tb,t('خصم العمل (arbeidskorting)','Arbeidskorting','Employment tax credit (arbeidskorting)'),'− '+eur(r.employment));
 row(tb,t('تدفع بالسنة','Je betaalt per jaar','You pay per year'),eur(r.tax));
 row(tb,t('الصافي بالسنة','Netto per jaar','Net per year'),eur(r.net),'ns-tot');
 const pct=r.gross?Math.round(r.tax/r.gross*100):0;
 $('.ns-tip').innerHTML=t(`بتدفع تقريباً <b>${pct}%</b> من إجماليك ضريبة. <b>IND</b> بتحسب الـbruto مش الـnetto: <a href="/articles/ind-income-requirement-bruto-netto.html#table">شوف شرط الدخل</a>.`,`Je betaalt ongeveer <b>${pct}%</b> van je bruto aan belasting. De <b>IND</b> rekent met bruto, niet netto: <a href="/nl/articles/ind-income-requirement-bruto-netto.html#table">bekijk de inkomenseis</a>.`,`You pay about <b>${pct}%</b> of your gross in tax. The <b>IND</b> uses gross, not net: <a href="/nl/articles/ind-income-requirement-bruto-netto.html#table">see the income requirement (Dutch)</a>.`);
}
GuideSalary.ready.then(()=>{
 const ys=GuideSalary.years();if(!ys.length)throw Error('none');
 st.year=ys.includes(2027)&&new Date()>=new Date('2026-12-01')?2027:ys[0];
 $('.ns-seg[data-k=year]').innerHTML=ys.map(y=>`<button type="button" data-v="${y}">${y}</button>`).join('');
 root.addEventListener('click',e=>{const b=e.target.closest('.ns-seg button');if(!b)return;const k=b.closest('.ns-seg').dataset.k,v=b.dataset.v;
  if(k==='period'){const cur=Number(input.value)||0;if(v!==st.period)input.value=Math.round(v==='y'?cur*12:cur/12);}
  st[k]=k==='year'?Number(v):k==='credit'?v==='1':v;segs();calc();});
 input.addEventListener('input',calc);segs();calc();
}).catch(()=>{$('.ns-net').textContent='—';$('.ns-sub').textContent=t('تعذّر تحميل الأرقام الرسمية. جرّب لاحقاً.','Officiële tarieven niet beschikbaar. Probeer het later.','Official rates unavailable. Please try again later.');});
})();
