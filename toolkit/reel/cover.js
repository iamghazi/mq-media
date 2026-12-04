const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{const dir=process.argv[2],t=+process.argv[3],out=process.argv[4];const tl=JSON.parse(fs.readFileSync(dir+'/work/tl.json'));
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+dir+'/anim.html');await p.evaluate(tl=>window.setTL(tl),tl);await p.evaluate(()=>document.fonts.ready);
await p.evaluate(t=>{window.draw(t);document.getElementById('caps').style.display='none';},t);
await (await p.$('#stage')).screenshot({path:out,type:'jpeg',quality:93});await b.close();})();
