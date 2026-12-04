const { chromium } = require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:900}});
await p.goto('file://'+__dirname+'/card.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await (await p.$('#c')).screenshot({path:__dirname+'/out/21-cards-52.jpg',type:'jpeg',quality:90});await b.close();})();
