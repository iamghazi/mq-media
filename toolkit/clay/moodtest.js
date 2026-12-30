const {chromium}=require('playwright');const fs=require('fs');const B=__dirname+'/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('PAGEERR',e.message));
await p.route(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/,r=>{const m=r.request().url().match(/three@0\.160\.0\/(.*)$/);r.fulfill({path:'/tmp/three-src/'+m[1],contentType:'text/javascript'})});
await p.goto('file://'+B+'film.html');await p.waitForFunction(()=>window.__ready===true);
const tl=JSON.parse(fs.readFileSync(B+'work/tl.json'));await p.evaluate(tl=>window.setTL(tl),tl);
await p.evaluate(()=>{document.querySelectorAll('.sc,#caps,#tag,.lbl').forEach(e=>e.style.visibility='hidden')});
fs.mkdirSync(B+'mood',{recursive:true});
const moods=['neutral','happy','proud','worried','sad','surprised','embarrassed','determined'];
for(const [who,cam] of [['pip',[[-1.8,1.45,4.2],[-1.8,1.2,-1.2],0]],['ollie',[[0,1.5,4.0],[0,1.25,-1.55],0]]]){
 for(const m of moods){await p.evaluate(([who,m,cam])=>{window.MOOD_OVERRIDE={[who]:m};window.CAM_OVERRIDE=cam;window.draw(4.6)},[who,m,cam]);
  await p.screenshot({path:B+`mood/${who}_${m}.jpg`,type:'jpeg',quality:85,clip:{x:190,y:560,width:700,height:700}});}}
await b.close()})();
