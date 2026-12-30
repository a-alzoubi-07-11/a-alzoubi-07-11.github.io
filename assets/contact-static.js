/* يرسل الرسالة إلى Worker الموقع. إذا فشل الإرسال يعرض فتح تطبيق البريد بنفس النص. */
(()=>{'use strict';const form=document.getElementById('contactForm');if(!form)return;
const lg=(document.documentElement.lang||'ar').slice(0,2),T=(a,n,e)=>lg==='nl'?n:lg==='en'?e:a,get=id=>document.getElementById(id),st=get('status'),btn=form.querySelector('button[type=submit]');
const trap=document.createElement('input');trap.name='website';trap.tabIndex=-1;trap.autocomplete='off';trap.setAttribute('aria-hidden','true');trap.style.cssText='position:absolute;opacity:0;height:0;width:0;pointer-events:none';form.append(trap);
get('message').maxLength=4000;get('name').maxLength=100;
form.addEventListener('submit',async event=>{event.preventDefault();if(!form.reportValidity())return;
const d={name:get('name').value,email:get('email').value,topic:get('topic').value,message:get('message').value,website:trap.value,lang:lg};
btn.disabled=true;st.className='status show';st.textContent=T('جارٍ الإرسال…','Bezig met verzenden…','Sending…');
try{const r=await fetch('https://gidsnederland-jobs.a-alzoubi-07-11.workers.dev/message',{method:'POST',body:JSON.stringify(d),signal:AbortSignal.timeout(15000)});if(!r.ok)throw r.status;
form.reset();st.textContent=T('وصلت رسالتك. سنرد على بريدك.','Je bericht is verzonden. We antwoorden per e-mail.','Your message was sent. We will reply by email.');}
catch(e){const subject=get('topic').options[get('topic').selectedIndex].textContent,body=T('الاسم: ','Naam: ','Name: ')+d.name+'\n'+T('البريد: ','E-mail: ','Email: ')+d.email+'\n\n'+d.message,a=document.createElement('a');
a.href='mailto:info@gidsnederland.nl?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(body);a.textContent=T('أرسلها من بريدك','Verstuur via je e-mail','Send it from your email');
st.textContent=(e===429?T('رسائل كثيرة. انتظر دقيقة. ','Te veel berichten. Wacht een minuut. ','Too many messages. Wait a minute. '):T('لم تُرسل الرسالة. ','Het bericht is niet verzonden. ','The message was not sent. '));st.append(a);}
btn.disabled=false;});})();

(()=>{'use strict';const form=document.getElementById('contactForm');if(!form||document.getElementById('copyEmail'))return;
const lg=(document.documentElement.lang||'ar').slice(0,2),T=(a,n,e)=>lg==='nl'?n:lg==='en'?e:a,addr='info@gidsnederland.nl',b=document.createElement('button');
b.type='button';b.id='copyEmail';b.className='btn secondary';b.textContent=T('نسخ عنوان البريد','E-mailadres kopiëren','Copy email address');
b.addEventListener('click',async()=>{const st=document.getElementById('status');let ok=false;try{await navigator.clipboard.writeText(addr);ok=true;}catch{}
 if(st)st.textContent=ok?(T('نُسخ: '+addr+'. الصقه في برنامج بريدك.','Gekopieerd: '+addr+'. Plak het in je eigen e-mailprogramma.','Copied: '+addr+'. Paste it into your email program.')):(T('تعذّر النسخ. العنوان هو: '+addr,'Kopiëren lukte niet. Het adres is: '+addr,'Copying failed. The address is: '+addr));});
const reset=form.querySelector('button[type=reset]');(reset?.parentElement||form).insertBefore(b,reset?reset.nextSibling:null);})();
