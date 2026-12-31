const { chromium } = require('playwright');(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://127.0.0.1:8765/puzzle.html');await p.waitForFunction(()=>window.ready&&window.setTL);await p.evaluate(()=>window.ready);
const V=JSON.parse(process.argv[2]);
for(const [x,d,r,n] of V){await p.evaluate(([x,d,r])=>{window.LX=x;window.LINEUP=d;window.LROT=r;window.draw(1)},[x,d,r]);await p.waitForTimeout(1000);await p.evaluate(()=>window.draw(1));await (await p.$('#stage')).screenshot({path:__dirname+'/chk/v-'+n+'.jpg',type:'jpeg',quality:85})}
await b.close()})();
