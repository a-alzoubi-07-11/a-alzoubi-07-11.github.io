/* Privacy choice for every visitor, in the page's own language. One optional purpose: Google Analytics.
   Nothing from Google loads before "accept". Accept and reject look the same; reading the site never depends on it.
   Google ads are off (site-config.js). Before switching them on in the EEA, Google's certified message (TCF) is required:
   see docs/CONSENT-MESSAGE.md. */
(()=>{'use strict';
const KEY='gn-consent',VERSION=1,MONTHS6=180*864e5,cfg=window.GuideConfig||{},id=cfg.measurementId||'';
const lg=(document.documentElement.lang||'ar').slice(0,2),L=lg==='nl'||lg==='en'?lg:'ar';
const T={
 ar:{h:'خصوصيتك قرارك',p:'بموافقتك نستخدم كوكيز Google Analytics لنعرف أي الصفحات تفيد الزوار. إذا رفضت، يعمل الموقع بالكامل من دونها.',yes:'أوافق',no:'أرفض',more:'سياسة الخصوصية',set:'إعدادات الكوكيز',on:'اختيارك الحالي: موافق.',off:'اختيارك الحالي: رافض.',url:'/privacy.html'},
 nl:{h:'Jouw privacy, jouw keuze',p:'Met jouw toestemming gebruiken we cookies van Google Analytics om te zien welke pagina’s bezoekers helpen. Weiger je, dan werkt de site volledig zonder.',yes:'Accepteren',no:'Weigeren',more:'Privacyverklaring',set:'Cookie-instellingen',on:'Je huidige keuze: geaccepteerd.',off:'Je huidige keuze: geweigerd.',url:'/nl/privacy.html'},
 en:{h:'Your privacy, your choice',p:'With your consent we use Google Analytics cookies to see which pages help visitors. If you decline, the whole site works without them.',yes:'Accept',no:'Decline',more:'Privacy statement',set:'Cookie settings',on:'Your current choice: accepted.',off:'Your current choice: declined.',url:'/en/privacy.html'}
}[L];
window.dataLayer=window.dataLayer||[];window.gtag=window.gtag||function(){window.dataLayer.push(arguments)};
let choice=null,loaded=false;
try{const c=JSON.parse(localStorage.getItem(KEY));if(c&&c.v===VERSION&&typeof c.stats==='boolean'&&Date.now()-c.t<MONTHS6&&c.t<=Date.now())choice=c.stats;}catch{}
function clearCookies(){
 const host=location.hostname,domains=['',';domain='+host,';domain=.'+host];
 document.cookie.split(';').map(c=>c.split('=')[0].trim()).filter(n=>/^_ga(_|$)/.test(n)).forEach(n=>domains.forEach(d=>{document.cookie=n+'=;path=/;max-age=0'+d;}));
}
function apply(){
 const on=choice===true;document.documentElement.dataset.analyticsConsent=on?'granted':'denied';
 if(id)window['ga-disable-'+id]=!on;
 window.gtag('consent','update',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:on?'granted':'denied'});
 if(!on)clearCookies();
 else if(!loaded&&/^G-[A-Z0-9]{6,20}$/.test(id)){
  loaded=true;window.gtag('js',new Date());
  window.gtag('config',id,{allow_google_signals:false,allow_ad_personalization_signals:false,cookie_expires:MONTHS6/1000});
  const s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+id;document.head.append(s);
 }
 window.dispatchEvent(new CustomEvent('mbo:consentchange',{detail:{analytics:on,ads:false}}));
}
function close(){document.getElementById('mbo-consent')?.remove();document.documentElement.classList.remove('consent-open');}
function choose(stats){
 choice=stats;try{localStorage.setItem(KEY,JSON.stringify({v:VERSION,stats,t:Date.now()}));}catch{}
 close();apply();
}
function open(focus){
 close();const box=document.createElement('section');box.id='mbo-consent';box.className='mbo-consent';box.tabIndex=-1;box.setAttribute('aria-labelledby','mbo-consent-h');
 const now=choice===null?'':' <b>'+(choice?T.on:T.off)+'</b>';
 box.innerHTML='<h2 id="mbo-consent-h">'+T.h+'</h2><p>'+T.p+now+' <a href="'+T.url+'#cookie-settings">'+T.more+'</a></p><div class="actions"><button type="button" data-no>'+T.no+'</button><button type="button" data-yes>'+T.yes+'</button></div>';
 box.querySelector('[data-yes]').addEventListener('click',()=>choose(true));box.querySelector('[data-no]').addEventListener('click',()=>choose(false));
 document.documentElement.classList.add('consent-open');document.body.prepend(box);if(focus===true)box.focus();
}
Object.defineProperty(window,'MboConsent',{value:Object.freeze({allowed:kind=>kind==='analytics'&&choice===true,open:()=>open(true)}),configurable:false});
function init(){
 if(!document.querySelector('[data-cookie-settings]')){
  const foot=document.querySelector('.lk-foot')||document.querySelector('.site-footer-nav')||[...document.querySelectorAll('body footer')].pop();
  if(foot){const a=document.createElement('a');a.href=T.url+'#cookie-settings';a.dataset.cookieSettings='';a.textContent=T.set;foot.append(' ',a);}
 }
 document.querySelectorAll('[data-cookie-settings]').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();open(true);}));
 apply();if(choice===null)open();
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
})();
