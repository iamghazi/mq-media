const { chromium } = require('playwright'); const fs=require('fs'); const {spawn}=require('child_process'); const B=__dirname+'/';
(async()=>{const tl=JSON.parse(fs.readFileSync(B+'work/tl.json'));const mode=process.argv[2];const FPS=30;
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('PAGEERR',e.message));p.on('console',m=>{if(m.type()==='error')console.log('CONSOLE',m.text())});
 await p.goto('http://127.0.0.1:8765/'+(process.env.PAGE||'puzzle.html')+'');await p.waitForFunction(()=>window.ready&&window.setTL);await p.evaluate(()=>window.ready);
 await p.evaluate(tl=>window.setTL(tl),tl);await p.evaluate(()=>document.fonts.ready);const st=await p.$('#stage');
 if(mode==='part'){const K=+process.argv[3],P=+process.argv[4],N=Math.round(tl.total*FPS),a=Math.floor(N*K/P),z=Math.floor(N*(K+1)/P),out=B+`work/part${K}.tmp.mp4`;
  const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',String(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r',String(FPS),out],{stdio:['pipe','inherit','inherit']});
  for(let f=a;f<z;f++){await p.evaluate(t=>window.draw(t),f/FPS);const buf=await st.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(f%60==0)console.log(K,f)}
  ff.stdin.end();await new Promise(r=>ff.on('close',r));fs.renameSync(out,B+`work/part${K}.mp4`);console.log('PART_DONE',K)}
 else{fs.mkdirSync(B+'chk',{recursive:true});for(const t of mode.split(',').map(Number)){const t0=Date.now();await p.evaluate(t=>window.draw(t),t);await st.screenshot({path:B+`chk/t${t.toFixed(2)}.jpg`,type:'jpeg',quality:85});console.log('t',t,Date.now()-t0,'ms')}}
 await b.close()})();
