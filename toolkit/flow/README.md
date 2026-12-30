# Google Flow clips for the family series (free plan)

Plan and rules: MathQuotient project doc `claude/plans/2026-12-30-family-maths-series.md`.
Account: ghaziindubai@gmail.com only (https://flow.google.com/u/4/). Never Ghazi's main Google account.
Project: "Create character" https://flow.google.com/u/4/project/c145844b-976d-41c5-97fc-e0af2b161373 . Character: "Dubai Family" (made 30 Dec from `footage/family/family-lineup-1024.jpg`).
Free plan: 50 credits a day; one 8 s 9:16 clip = 24 credits (model Omni 1.2 Flash), so 2 clips a day. Images cost 0 credits (up to 20 a day).

## Make a clip (Claude in Chrome)
1. Open the project URL above (check the account chip says ghaziindubai@gmail.com).
2. In the agent box ("What's next?") ask for the shot: "Make 1 (or 2) separate videos with the Dubai Family, each vertical 9:16 and 8 seconds, same animated film style as the characters, no on-screen text, no logos, no readable numbers anywhere. Video 1: <place, action, dialogue>." Always name the real Dubai place. Dialogue: at most one short line per person.
3. Flow asks "Generate N videos, costing X credits?": click Approve (free daily credits only; never buy credits or a plan).
4. Wait about 60–90 s. Open the clip (its edit URL is /u/4/project/<project>/edit/<clip-id>). Check frames by setting `document.querySelector('video').currentTime` and taking zoomed screenshots: same faces and clothes as the character sheet, no extra people who look like the family, no text, Dubai looks right.

## Copy a clip to this repo (no Flow download into the workspace)
Chrome URLs hold at most about 2 MB, so the clip travels in base64 parts of 1.4 MB through the GitHub upload page, is joined in the github.com IndexedDB, and is committed once as the real mp4.
A) On the Flow clip edit page (part k):
```js
const name='epNN-sX-short.mp4',k=0;for(let i=0;i<40&&!(document.querySelector('video')&&document.querySelector('video').currentSrc);i++)await new Promise(r=>setTimeout(r,500));const v=document.querySelector('video');const buf=new Uint8Array(await fetch(v.currentSrc).then(r=>r.arrayBuffer()));let s='';for(let i=0;i<buf.length;i+=32768)s+=String.fromCharCode.apply(null,buf.subarray(i,i+32768));const b64=btoa(s);const N=1400000;const tot=Math.ceil(b64.length/N);setTimeout(()=>{location.href='https://github.com/iamghazi/mq-media/upload/main/footage/family/epNN#clip:'+name+':'+k+':'+tot+':'+b64.slice(k*N,(k+1)*N)},50);'tot '+tot
```
B) Then call tabs_context_mcp (the tab moved to github.com) and run on the GitHub upload page (set BACK to the Flow clip edit URL):
```js
const BACK='https://flow.google.com/u/4/project/<project>/edit/<clip-id>';for(let i=0;i<20&&!document.querySelector('input[type=file]');i++)await new Promise(r=>setTimeout(r,300));const db=await new Promise((res,rej)=>{const r=indexedDB.open('flowxfer',1);r.onupgradeneeded=()=>r.result.createObjectStore('p');r.onsuccess=()=>res(r.result);r.onerror=()=>rej(r.error)});const put=(k,v)=>new Promise(res=>{const t=db.transaction('p','readwrite');t.objectStore('p').put(v,k);t.oncomplete=res});const get=k=>new Promise(res=>{const q=db.transaction('p').objectStore('p').get(k);q.onsuccess=()=>res(q.result)});const h=decodeURIComponent(location.hash.slice(1));const m=h.match(/^clip:([^:]+):(\d+):(\d+):(.*)$/s);const [_,name,k,tot]=m;await put(name+'#'+k,m[4]);history.replaceState(null,'',location.pathname);let parts=[];for(let i=0;i<+tot;i++)parts.push(await get(name+'#'+i));const miss=parts.map((p,i)=>p?null:i).filter(x=>x!==null);let out;if(miss.length){setTimeout(()=>{location.href=BACK},50);out='stored '+k+', missing '+miss}else{const bin=atob(parts.join(''));const u=new Uint8Array(bin.length);for(let i=0;i<bin.length;i++)u[i]=bin.charCodeAt(i);const dt=new DataTransfer();dt.items.add(new File([u],name,{type:'video/mp4'}));const inp=document.querySelector('input[type=file]');inp.files=dt.files;inp.dispatchEvent(new Event('change',{bubbles:true}));out='file set '+u.length}out
```
C) Call tabs_context_mcp again (the tab went back to Flow), run A with the next k. Repeat until B prints "file set <bytes>".
D) Wait until the upload bar is gone (screenshot), click "Commit changes", then `git pull` and check the file with ffprobe (720 x 1280, about 8.04 s, h264 + aac) and its byte size.
Each tab move needs a tabs_context_mcp call before the next call on that tab. A clip of 4–5 MB takes 4–5 rounds.

## Put a reference image into Flow (repo -> Flow)
The Flow page can fetch from raw.githubusercontent.com. Before clicking "Add a reference" / upload, run on the Flow page:
```js
const blob=await fetch('https://raw.githubusercontent.com/iamghazi/mq-media/main/<path>.jpg').then(r=>r.blob());window.__refFile=new File([blob],'ref.jpg',{type:'image/jpeg'});const oc=HTMLInputElement.prototype.click;HTMLInputElement.prototype.click=function(){if(this.type==='file'){const dt=new DataTransfer();dt.items.add(window.__refFile);this.files=dt.files;this.dispatchEvent(new Event('change',{bubbles:true}));return}return oc.call(this)};'ready'
```
Flow then shows "Rights to use this image": that is Ghazi's to accept, never click "I agree" yourself.
