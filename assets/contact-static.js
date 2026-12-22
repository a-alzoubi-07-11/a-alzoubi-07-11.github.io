/* يجهّز البريد فقط؛ يراجع الزائر الرسالة ويرسلها من تطبيق البريد بنفسه. */
(()=>{'use strict';const form=document.getElementById('contactForm');if(!form)return;
form.addEventListener('submit',event=>{event.preventDefault();if(!form.reportValidity())return;const lg=(document.documentElement.lang||'ar').slice(0,2),T=(a,n,e)=>lg==='nl'?n:lg==='en'?e:a,get=id=>document.getElementById(id),topic=get('topic'),subject=topic.options[topic.selectedIndex].textContent;
const body=(T('الاسم: ','Naam: ','Name: '))+get('name').value+'\n'+(T('البريد: ','E-mail: ','Email: '))+get('email').value+'\n\n'+get('message').value;
window.location.href='mailto:info@gidsnederland.nl?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(body);
get('status').textContent=T('يُفتح تطبيق البريد. راجع الرسالة وأرسلها بنفسك.','Je e-mailapp wordt geopend. Controleer het bericht en verstuur het zelf.','Your email app is opening. Check the message and send it yourself.');
});})();

(()=>{'use strict';const form=document.getElementById('contactForm');if(!form||document.getElementById('copyEmail'))return;
const lg=(document.documentElement.lang||'ar').slice(0,2),T=(a,n,e)=>lg==='nl'?n:lg==='en'?e:a,addr='info@gidsnederland.nl',b=document.createElement('button');
b.type='button';b.id='copyEmail';b.className='btn secondary';b.textContent=T('نسخ عنوان البريد','E-mailadres kopiëren','Copy email address');
b.addEventListener('click',async()=>{const st=document.getElementById('status');let ok=false;try{await navigator.clipboard.writeText(addr);ok=true;}catch{}
 if(st)st.textContent=ok?(T('نُسخ: '+addr+'. الصقه في برنامج بريدك.','Gekopieerd: '+addr+'. Plak het in je eigen e-mailprogramma.','Copied: '+addr+'. Paste it into your email program.')):(T('تعذّر النسخ. العنوان هو: '+addr,'Kopiëren lukte niet. Het adres is: '+addr,'Copying failed. The address is: '+addr));});
const reset=form.querySelector('button[type=reset]');(reset?.parentElement||form).insertBefore(b,reset?reset.nextSibling:null);})();
