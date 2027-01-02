/* Driving school finder: lists theory providers and registered instructors from rijscholen.json; sends the instructor sign-up to the contact worker. */
(()=>{'use strict';
const L=document.documentElement.lang.slice(0,2),box=document.getElementById('rs');if(!box)return;
const T=JSON.parse(box.dataset.t);
const el=(tag,text,attrs={})=>{const e=document.createElement(tag);if(text)e.textContent=text;for(const k in attrs)e.setAttribute(k,attrs[k]);return e};
const https=u=>/^https:\/\//.test(u||'');
const link=(u,text,rel)=>el('a',text,{href:u,target:'_blank',rel,class:'kp-btn'});
let data={theory:[],instructors:[]};
function theory(){
  const ul=document.getElementById('rs-theory');ul.textContent='';
  [...data.theory].sort((a,b)=>a.name.localeCompare(b.name)).forEach(s=>{const u=(s.urls&&s.urls[L])||s.url;if(!https(u))return;
    const li=el('li','',{class:'rs-card'});li.append(el('h3',s.name,{dir:'ltr'}));
    if(s.discount){li.append(el('p',T.off.replace('{d}',s.discount).replace('{c}',s.code||''),{class:'rs-off'}))}else li.append(el('p',T.nooff,{class:'rs-muted'}));
    li.append(link(u,T.visit,s.discount?'sponsored noopener':'noopener'));ul.append(li)});
}
const norm=s=>String(s||'').toLowerCase().replace(/[^\p{L}\p{N}]/gu,'');
function instructors(){
  const q=norm(document.getElementById('rs-city').value),car=document.getElementById('rs-car').value,ul=document.getElementById('rs-list');ul.textContent='';
  const hits=data.instructors.filter(i=>(!q||(i.cities||[]).some(c=>norm(c).includes(q)))&&(!car||i.car===car||i.car==='both'));
  hits.forEach(i=>{const li=el('li','',{class:'rs-card'});li.append(el('h3',i.school?i.name+' · '+i.school:i.name,{dir:'auto'}),
    el('p',(i.cities||[]).join('، '),{dir:'auto'}),el('p',[T.car[i.car],i.languages].filter(Boolean).join(' · '),{class:'rs-muted'}));
    if(i.phone)li.append(el('a',i.phone,{href:'tel:'+i.phone.replace(/[^+\d]/g,''),class:'kp-btn',dir:'ltr'}));
    if(https(i.website))li.append(link(i.website,T.visit,'noopener'));ul.append(li)});
  document.getElementById('rs-none').hidden=hits.length>0;
}
document.getElementById('rs-city').addEventListener('input',instructors);
document.getElementById('rs-car').addEventListener('change',instructors);
fetch('/assets/rijscholen.json',{cache:'no-cache'}).then(r=>r.json()).then(d=>{data=d;theory();instructors()}).catch(()=>{document.getElementById('rs-none').hidden=false});

const form=document.getElementById('rs-form'),st=document.getElementById('rs-st');
form.addEventListener('submit',async e=>{e.preventDefault();
  if(!form.reportValidity())return;
  const v=n=>form.elements[n].value.trim(),btn=form.querySelector('button');
  const rec={name:v('name'),school:v('school'),cities:v('cities').split(/[,،]/).map(s=>s.trim()).filter(Boolean),car:v('car'),languages:v('languages'),phone:v('phone'),website:v('website')};
  const msg='RIJSCHOOL\n'+JSON.stringify(rec)+'\nAddress (not published): '+v('address')+'\nWRM pass (not published): '+v('wrm')+'\nConsent to publish name, school, cities, car, languages, phone, website: yes';
  btn.disabled=true;st.textContent='…';
  try{const r=await fetch('https://gidsnederland-jobs.a-alzoubi-07-11.workers.dev/message',{method:'POST',body:JSON.stringify({name:rec.name,email:v('email'),topic:'collaboration',message:msg,website:v('url2'),lang:L}),signal:AbortSignal.timeout(15000)});
    if(!r.ok)throw r.status;form.reset();st.textContent=T.sent}
  catch{st.textContent=T.fail}
  btn.disabled=false;
});
})();
