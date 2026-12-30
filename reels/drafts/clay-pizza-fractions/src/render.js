// node render.js 0,3.5,...  -> chk/t_<t>.jpg   |  node render.js part K P -> work/partK.mp4
const {chromium}=require('playwright');const fs=require('fs');const {spawn}=require('child_process');const B=__dirname+'/';
const ARGS=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'];
async function open(){const b=await chromium.launch({args:ARGS});const p=await b.newPage({viewport:{width:1080,height:1920}});
 p.on('pageerror',e=>console.log('PAGEERR',e.message));p.on('console',m=>m.type()=='error'&&console.log('CONSOLE',m.text()));
 await p.route(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/,r=>{const m=r.request().url().match(/three@0\.160\.0\/(.*)$/);r.fulfill({path:'/tmp/three-src/'+m[1],contentType:'text/javascript'})});
 await p.goto('file://'+B+'film.html');await p.waitForFunction(()=>window.__ready===true,null,{timeout:60000});
 const tl=JSON.parse(fs.readFileSync(B+'work/tl.json'));await p.evaluate(tl=>window.setTL(tl),tl);await p.evaluate(()=>document.fonts.ready);return {b,p,tl}}
(async()=>{
 if(process.argv[2]==='part'){const K=+process.argv[3],P=+process.argv[4];const {b,p,tl}=await open();const N=Math.round(tl.total*30),a=Math.floor(N*K/P),z=Math.floor(N*(K+1)/P);
  const out=B+`work/part${K}.tmp.mp4`;const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-profile:v','high','-level','4.0','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-r','30',out],{stdio:['pipe','inherit','inherit']});
  const st=await p.$('#stage');const t0=Date.now();
  for(let f=a;f<z;f++){await p.evaluate(t=>window.draw(t),f/30);const buf=await st.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));
   if((f-a)%60===0)console.log('frame',f,'of',z,((Date.now()-t0)/1000/(f-a+1)).toFixed(2),'s/frame');}
  ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();fs.renameSync(out,B+`work/part${K}.mp4`);console.log('PART_DONE',K,a,z);return}
 const ts=process.argv[2].split(',').map(Number);const {b,p}=await open();fs.mkdirSync(B+'chk',{recursive:true});const st=await p.$('#stage');
 for(const t of ts){const s=Date.now();await p.evaluate(t=>window.draw(t),t);await st.screenshot({path:B+`chk/t_${t}.jpg`,type:'jpeg',quality:85});console.log('t',t,(Date.now()-s)+'ms')}
 await b.close()})();
