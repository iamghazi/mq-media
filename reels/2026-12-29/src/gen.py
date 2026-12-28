src=open('/home/claude/mq-media/reels/2026-12-22/src/anim.html').read()
js=src[src.index('<script>'):]
js=js.replace("color:${i===ci?'#FFD66B':'#fff'}","color:${i===ci?'#FFB347':'#fff'}")
U=22.857  # px per dirham (35 -> 800)
def bar(name,val,col,top,at,fx='grow'):
    w=round(val*U)
    return f'''<div class="el lbl" data-at="{at}" data-fx="up" style="left:110px;top:{top-62}px">{name}</div><div class="el bar" data-at="{at}" data-fx="{fx}" style="left:110px;top:{top}px;width:{w}px;background:{col}"><span>AED {val}</span></div>'''
ORG='linear-gradient(90deg,#FF7A3D,#EA4B0D)'; PUR='linear-gradient(90deg,#9E77ED,#6941C6)'
css='''<!doctype html><html><head><meta charset="utf-8"><style>
html,body{margin:0;background:#F6E3C2}*{box-sizing:border-box}
#stage{position:relative;width:1080px;height:1920px;overflow:hidden;color:#112F3B;font-family:Poppins,sans-serif;
 background:radial-gradient(ellipse 90% 55% at 50% 28%,#FFF8EA 0%,#FBE9CB 55%,#EFCF9B 100%)}
.dune{position:absolute;left:-200px;right:-200px;height:900px;border-radius:50%}
#badge{position:absolute;left:52px;top:84px;width:104px;height:104px;border-radius:26px;background:#112F3B;z-index:5;display:flex;align-items:center;justify-content:center}
#badge img{height:72px}
#tag{position:absolute;right:52px;top:110px;z-index:5;padding:10px 24px;border-radius:999px;background:#112F3B;color:#FFB347;font-weight:700;font-size:26px;letter-spacing:.12em}
.sc{position:absolute;inset:0;opacity:0}.el{position:absolute;opacity:0}.c{text-align:center}
.o{color:#EA4B0D}.p{color:#6941C6}.g{color:#0E9F6E}.r{color:#D92D20}
.h{font-weight:700;line-height:1.1}
.card{background:#fff;border-radius:28px;box-shadow:0 24px 60px rgba(120,70,10,.22);border:3px solid #F1D9AE}
.card .in{position:absolute;left:56px;right:56px}
.lab{font-weight:700;font-size:28px;letter-spacing:.12em;color:#A0835A}
.q{font-weight:600;font-size:58px;line-height:78px;white-space:nowrap}
.pen{font-family:'Comic Neue','Comic Sans MS',Kalam,Caveat,Poppins;color:#2448C8;font-weight:700;font-style:italic}
.bar{height:120px;border-radius:20px;display:flex;align-items:center;justify-content:flex-end;padding-right:28px;color:#fff;font-weight:700;font-size:50px;box-shadow:0 12px 28px rgba(0,0,0,.18);transform-origin:left center;overflow:hidden;white-space:nowrap}
.lbl{font-weight:700;font-size:44px}
.gap{height:120px;border:7px dashed #0E9F6E;border-radius:20px;background:rgba(14,159,110,.12);display:flex;align-items:center;justify-content:center;color:#0E9F6E;font-weight:700;font-size:64px}
.chip{padding:12px 30px;border-radius:999px;font-weight:700;font-size:40px;white-space:nowrap;color:#fff}
.stamp{border:9px solid #D92D20;color:#D92D20;border-radius:20px;padding:14px 30px;font-weight:700;font-size:72px;line-height:1.05;background:rgba(217,45,32,.08)}
.type{display:flex;align-items:center;gap:18px;padding:16px 24px;border-radius:18px;background:rgba(17,47,59,.07);font-weight:600;font-size:36px;color:#5B6B70}
.type b{flex:none;width:50px;height:50px;border-radius:50%;background:rgba(17,47,59,.12);display:flex;align-items:center;justify-content:center;font-size:28px}
.type.on{background:#112F3B;color:#FFB347}.type.on b{background:#FFB347;color:#112F3B}
.st{left:90px;width:900px;height:220px;border-radius:30px;background:#fff;display:flex;align-items:center;gap:36px;padding:0 44px;box-shadow:0 18px 44px rgba(120,70,10,.2)}
.st i{font-style:normal;flex:none;width:108px;height:108px;border-radius:50%;background:#EA4B0D;color:#fff;font-weight:700;font-size:60px;display:flex;align-items:center;justify-content:center}
.st div{font-weight:700;font-size:54px;line-height:1.1}.st small{display:block;font-weight:500;font-size:34px;color:#6B6257;margin-top:8px}
#caps{position:absolute;left:60px;top:1340px;width:960px;text-align:center;font-weight:700;font-size:52px;line-height:1.25;z-index:6;color:#fff}
#caps:not(:empty){background:rgba(17,47,59,.92);border-radius:28px;padding:18px 20px}
</style></head><body><div id="stage"><div class="dune" style="top:1560px;background:#E9B872"></div><div class="dune" style="top:1660px;left:-500px;background:#DDA25A"></div>
<div id="badge"><img src="mark_white.png"></div><div id="tag">BMI CASE 6</div>
'''
S=[]
S.append('''<div class="sc" id="s0"><div class="el h c" data-at="0" data-fx="up" style="left:0;top:240px;width:1080px;font-size:96px">Grade 3 wrote <span class="r">53</span>.</div><div class="el h c" data-at="0" data-fx="up" style="left:0;top:362px;width:1080px;font-size:76px">The answer is <span class="g">17</span>. Why?</div>
<div class="el card" data-at="0" data-fx="fade" style="left:90px;top:510px;width:900px;height:740px"><div class="in lab" style="top:34px;display:flex;justify-content:space-between"><span>GRADE 3 · EXAMPLE</span><span>Q5 · 1 mark</span></div>
<div class="in" style="top:100px"><div class="q">Lina has AED 35.</div><div class="q">Adam has AED 18.</div><div class="q">How many <u>more</u> dirhams</div><div class="q">does Lina have?</div></div>
<div class="in pen" style="top:450px;font-size:92px;line-height:110px">35 + 18 = 53</div>
<svg style="position:absolute;right:46px;top:560px" width="160" height="160" viewBox="0 0 250 250"><circle cx="125" cy="125" r="108" fill="none" stroke="#D92D20" stroke-width="14"/><path d="M78 78 L172 172 M172 78 L78 172" stroke="#D92D20" stroke-width="22" stroke-linecap="round"/></svg>
<div style="position:absolute;left:56px;top:640px;font-weight:700;font-size:50px;color:#D92D20">0 / 1</div></div></div>''')
S.append(f'''<div class="sc" id="s1"><div class="el h c" data-at="0" data-fx="up" style="left:0;top:250px;width:1080px;font-size:72px">Read the <span class="o">question</span></div>
<div class="el card" data-at="0.05" data-fx="up" style="left:90px;top:380px;width:900px;height:250px"><div class="in" style="top:44px"><div class="q" style="font-size:52px;line-height:74px">How many <span class="o">more</span> dirhams</div><div class="q" style="font-size:52px;line-height:74px">does Lina have?</div></div></div>
{bar('Lina',35,ORG,800,'w:lina')}
{bar('Adam',18,PUR,1050,'w:adam')}</div>''')
S.append('''<div class="sc" id="s2"><div class="el h c" data-at="0" data-fx="up" style="left:0;top:250px;width:1080px;font-size:72px">The child saw “<span class="o">more</span>”</div>
<div class="el chip" data-at="w:added" data-fx="pop" style="left:540px;top:370px;background:#EA4B0D;font-size:48px">more → add +</div>
<div class="el h c pen" data-at="w:35" data-fx="up" style="left:0;top:520px;width:1080px;font-size:140px">35 + 18</div>
<div class="el h c pen" data-at="w:53" data-fx="pop" style="left:0;top:690px;width:1080px;font-size:160px">= 53</div>
<div class="el stamp c" data-at="w:total" data-fx="stamp" style="left:190px;top:960px;width:700px">NOT A TOTAL</div></div>''')
S.append(f'''<div class="sc" id="s3"><div class="el h c" data-at="0" data-fx="up" style="left:0;top:250px;width:1080px;font-size:72px">It asks for the <span class="g">difference</span></div>
{bar('Lina',35,ORG,460,'0','fade')}
{bar('Adam',18,PUR,690,'0','fade')}
<div class="el gap" data-at="w:difference" data-fx="pop" style="left:{110+round(18*U)}px;top:690px;width:{round(17*U)}px">17</div>
<div class="el h c" data-at="w:35" data-fx="up" style="left:0;top:880px;width:1080px;font-size:110px">35 − 18 = <span class="g">17</span></div>
<div class="el h c" data-at="w:check" data-fx="up" style="left:0;top:1050px;width:1080px;font-size:66px">Check: 18 + 17 = 35 <span class="g">✓</span></div></div>''')
S.append('''<div class="sc" id="s4"><div class="el stamp c" data-at="w:did" data-fx="stamp" style="left:130px;top:250px;width:820px">DID NOT READ<br>CAREFULLY</div>
<div class="el h c" data-at="0" data-fx="up" style="left:0;top:500px;width:1080px;font-size:62px"><span class="o">BMI</span> mistake types</div>
<div class="el c" data-at="w:bureau" data-fx="up" style="left:0;top:582px;width:1080px;font-weight:600;font-size:38px;color:#6B6257">Bureau of Math Investigation</div>
<div class="el" data-at="w:type" data-fx="up" style="left:180px;top:670px;width:720px;display:grid;gap:14px"><div class="type"><b>1</b>Concept not clear</div><div class="type on"><b>2</b>Did not read carefully</div><div class="type"><b>3</b>Copied a wrong value</div><div class="type"><b>4</b>Calculation mistake</div><div class="type"><b>5</b>Bad presentation</div><div class="type"><b>6</b>Ran out of time</div></div></div>''')
S.append('''<div class="sc" id="s5"><div class="el h c" data-at="0" data-fx="up" style="left:0;top:250px;width:1080px;font-size:84px">“More” <span class="r">≠</span> always add</div>
<div class="el st" data-at="w:ask" data-fx="left" style="top:450px"><i>1</i><div>Say it in your own words<small>“How much extra does Lina have?”</small></div></div>
<div class="el st" data-at="w:then" data-fx="left" style="top:720px"><i>2</i><div>Then solve<small>35 − 18 = 17</small></div></div></div>''')
S.append('''<div class="sc" id="s6"><div class="el h c" data-at="0" data-fx="up" style="left:0;top:240px;width:1080px;font-size:70px">Try it <span class="o">tonight</span></div>
<div class="el card" data-at="0.05" data-fx="pop" style="left:90px;top:370px;width:900px;height:520px"><div class="in lab" style="top:34px">GRADE 3</div></div>
<div class="el q" data-at="w:maya" data-fx="up" style="left:146px;top:460px">Maya has 42 marbles.</div>
<div class="el q" data-at="w:zaid" data-fx="up" style="left:146px;top:540px">Zaid has 27.</div>
<div class="el q" data-at="w:how" data-fx="up" style="left:146px;top:620px">How many more</div>
<div class="el q" data-at="w:how" data-fx="up" style="left:146px;top:700px">does Maya have?</div>
<div class="el h" data-at="w:have" data-fx="pop" style="left:700px;top:770px;font-size:90px;color:#6941C6">= ?</div>
<div class="el h c" data-at="w:comment" data-fx="up" style="left:0;top:950px;width:1080px;font-size:56px">Comment the answer 👇</div>
<div class="el c" data-at="w:follow" data-fx="pop" style="left:210px;top:1070px;width:660px;padding:26px;border-radius:999px;background:linear-gradient(180deg,#FF7A3D,#EA4B0D);color:#fff;font-weight:700;font-size:44px;box-shadow:0 16px 40px rgba(0,0,0,.25)">+ Follow for the next case</div></div>''')
html=css+'\n'.join(S)+'\n<div id="caps"></div></div>\n'+js
html=html.replace("else if(fx==='ring')","else if(fx==='grow'){tr=`scaleX(${0.02+0.98*eOut(cl((t-t0)/0.5))})`;}\n   else if(fx==='ring')")
html=html.replace("e.style.opacity=fx==='stamp'","e.style.opacity=fx==='grow'?cl((t-t0)/0.1):fx==='stamp'")
open('anim.html','w').write(html)
print('ok')
