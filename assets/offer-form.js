/* "Add your offer" form on the partners page. Goes to the contact worker; the owner approves it in the dashboard before anything is shown. */
(()=>{'use strict';const list=document.getElementById('partner-list');if(!list)return;
const lg=document.documentElement.lang.slice(0,2),L=lg==='nl'||lg==='en'?lg:'ar',W=(ar,nl,en)=>({ar,nl,en})[L];
const F=[['partner',W('اسم الشركة','Bedrijfsnaam','Company name'),'required maxlength=80'],['kvk',W('رقم KVK (8 أرقام، ما بينشر)','KVK-nummer (8 cijfers, niet zichtbaar)','KVK number (8 digits, not shown)'),'required pattern=[0-9]{8} inputmode=numeric dir=ltr'],
['title',W('العرض، مثلاً: خصم على أول زيارة','Het aanbod, bijv. korting op het eerste bezoek','The offer, e.g. money off the first visit'),'required maxlength=100'],['discount',W('نسبة الخصم %','Korting in %','Discount %'),'required type=number min=1 max=100 dir=ltr'],
['code',W('كود الخصم (اختياري)','Kortingscode (niet verplicht)','Discount code (optional)'),'maxlength=30 dir=ltr'],['url',W('موقعكم','Website','Website'),'required type=url placeholder=https:// dir=ltr'],
['city',W('المدينة (اختياري)','Plaats (niet verplicht)','Town (optional)'),'maxlength=60'],['end',W('العرض صالح لحد','Geldig tot','Valid until'),'required type=date'],['email',W('إيميل الشركة (ما بينشر)','Zakelijk e-mailadres (niet zichtbaar)','Business email (not shown)'),'required type=email maxlength=120 dir=ltr']];
const s=document.createElement('section');s.className='tool-section';s.id='add-offer';
s.innerHTML='<h2>'+W('عندك شغل؟ أضف عرضك مجاناً','Heb je een bedrijf? Plaats gratis je aanbod','Own a business? Add your offer free')+'</h2><p>'+W('منتأكد من الشركة، وبعدها بيظهر العرض هون وبالشريط.','We controleren je bedrijf; daarna staat je aanbod hier en in de strook.','We check your company, then the offer shows here and in the strip.')+'</p><form class="vf"><fieldset><div class="vf-2">'
+F.map(([n,t,a])=>'<label><span>'+t+'</span><input name="'+n+'" '+a+'></label>').join('')+'</div><input name="trap" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;inset-inline-start:-9999px"><label class="vf-ok"><input type="checkbox" required><span>'
+W('أنا مخوّل من الشركة، وبوافق ينشر الموقع اسمها وعرضها ورابطها.','Ik mag namens dit bedrijf handelen en de site mag naam, aanbod en link publiceren.','I may act for this company and the site may publish its name, offer and link.')+'</span></label></fieldset><button class="tool-button primary" style="background:#15803d">'+W('أرسل العرض','Aanbod versturen','Send offer')+'</button><p role="status"></p></form>';
list.after(s);
const form=s.querySelector('form'),st=form.querySelector('[role=status]');
form.addEventListener('submit',async e=>{e.preventDefault();const v=n=>form.elements[n].value.trim();
  const rec={partner:v('partner'),title:v('title'),discount:v('discount'),code:v('code'),url:v('url'),city:v('city'),end:v('end')};
  const msg='OFFER\n'+JSON.stringify(rec)+'\nKVK (not published): '+v('kvk')+'\nConsent to publish the offer: yes';
  try{const r=await fetch('https://gidsnederland-jobs.a-alzoubi-07-11.workers.dev/message',{method:'POST',body:JSON.stringify({name:rec.partner.slice(0,100),email:v('email'),topic:'collaboration',message:msg,website:v('trap'),lang:L}),signal:AbortSignal.timeout(15000)});
    if(!r.ok)throw 0;form.reset();st.textContent=W('وصل عرضك. منتحقق ومنرد على إيميلك.','Ontvangen. We controleren en mailen je.','Received. We will check it and email you.')}
  catch{st.textContent=W('ما انبعت. ابعته على info@gidsnederland.nl','Niet verzonden. Mail het naar info@gidsnederland.nl','Not sent. Email it to info@gidsnederland.nl')}
});
})();
