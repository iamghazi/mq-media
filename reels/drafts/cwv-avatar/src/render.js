const {chromium}=require('playwright');const fs=require('fs');const {spawn}=require('child_process');const D=__dirname+'/';
(async()=>{const T=JSON.parse(fs.readFileSync(D+'segs.json'));const N=Math.round(T.total*30);
 const mode=process.argv[2]||'full';const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:960}});
 p.on('pageerror',e=>console.log('PAGEERR',e.message));await p.goto('file://'+D+'top.html');await p.evaluate(T=>window.setT(T),T);await p.evaluate(()=>document.fonts.ready);
 const st=await p.$('#stage');
 if(mode=='check'){for(const t of process.argv.slice(3).map(Number)){await p.evaluate(t=>window.draw(t),t);await st.screenshot({path:D+`chk_${t}.jpg`,type:'jpeg',quality:85});}await b.close();return;}
 const [K,P]=[+process.argv[3],+process.argv[4]];const a=Math.floor(N*K/P),z=Math.floor(N*(K+1)/P);
 const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r','30',D+`part${K}.mp4`],{stdio:['pipe','inherit','inherit']});
 for(let f=a;f<z;f++){await p.evaluate(t=>window.draw(t),f/30);const buf=await st.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('PART_DONE',K);})();
