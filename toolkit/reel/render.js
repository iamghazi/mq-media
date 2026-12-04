const { chromium } = require('playwright'); const fs=require('fs'); const B=__dirname+'/';
(async()=>{const ts=process.argv[2].split(',').map(Number);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 p.on('pageerror',e=>console.log('PAGEERR',e.message));
 await p.goto('file://'+B+'anim.html');await p.evaluate(tl=>window.setTL(tl),JSON.parse(fs.readFileSync(B+'work/tl.json')));
 await p.evaluate(()=>document.fonts.ready);
 for(const t of ts){await p.evaluate(t=>window.draw(t),t);await p.screenshot({path:B+`chk/t_${t.toFixed(2)}.jpg`,type:'jpeg',quality:88});}
 await b.close();})();
