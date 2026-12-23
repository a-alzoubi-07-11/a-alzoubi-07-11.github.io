// A closed overlay with display:flex ignores [hidden] and silently swallows every click until reload. Run: node tests/overlay.test.js
const fs=require('fs');let fail=0;
for(const [f,c] of [['assets/tools-menu.js','tm-ov'],['assets/site-chrome.js','sc-ov']])
 if(!fs.readFileSync(f,'utf8').includes('.'+c+'[hidden]{display:none}')){console.log('FAIL '+f+': .'+c+' needs a [hidden] rule');fail++}
console.log(fail?fail+' failed':'overlays ok');process.exit(fail?1:0);
