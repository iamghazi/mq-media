def T(x,y,txt,size,at='0',fx='up',w=1080,extra=''):
    return f'<div class="el h c" data-at="{at}" data-fx="{fx}" style="left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;{extra}">{txt}</div>'
def chip(x,y,txt,at,bg='#EA4B0D',col='#fff'):
    return f'<div class="el chip" data-at="{at}" data-fx="pop" style="left:{x}px;top:{y}px;background:{bg};color:{col}">{txt}</div>'
def slip(x,y,txt,at='0',rot=0,fx='drop',w=240,extra=''):
    return f'<div class="el slip" data-at="{at}" data-fx="{fx}" style="left:{x}px;top:{y}px;width:{w}px;rotate:{rot}deg;{extra}">{txt}</div>'
def gift(x,y,s,at='0'):
    return f'<div class="el gift" data-at="{at}" data-fx="pop" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px"></div>'
def bar(x,y,w,at,bg,h=90):
    return f'<div class="el bar" data-at="{at}" data-fx="hl" data-w="{w}" style="left:{x}px;top:{y}px;width:0;height:{h}px;background:{bg}"></div>'
S=[]
names=['Mum','Dad','Ali','Sara','Omar','Nana']
# s0 hook
s=T(0,226,'Secret Santa, <span class="y">6 people</span>.',84)+T(0,336,'Chance someone draws',70)+T(0,426,'their <span class="b2">own name</span>?',70)
for i,n in enumerate(names):
    s+=slip(110+(i%3)*300,620+(i//3)*170,n,'0',rot=[-6,3,-2,5,-4,2][i])
s+=gift(430,980,220)
S.append(s)
# s1 1 in 6 each
s=T(0,250,'Each person:',72)+T(0,360,'<span class="y">1 in 6</span> chance',110,'w:1',fx='pop')
s+=slip(420,620,'Ali','0.1',rot=-3)+T(0,780,'Ali draws <span class="b2">Ali</span>?',64,'w:chance')
s+=T(0,930,'Sounds small…',72,'w:sounds')
s+=chip(540,1090,'It is not','w:not','#E5484D')
S.append(s)
# s2 720 ways
s=T(0,250,'Every way to draw',76)
s+='<div class="el box" data-at="w:6#2" data-fx="pop" style="left:70px;top:420px;width:940px;height:200px"></div>'
s+=T(70,470,'6 × 5 × 4 × 3 × 2 × 1',84,'w:6#2',w=940)
s+=T(0,720,'= <span class="y">720</span> ways',140,'w:720',fx='pop')
s+=gift(470,990,140,'w:720')
S.append(s)
# s3 265 nobody
s=T(0,250,'Nobody gets their own',76)
s+=bar(90,460,900,'0.05','rgba(255,255,255,.15)')+bar(90,460,331,'w:265','#7EE2A8')
s+=T(90,580,'<span class="g2">265</span> of 720',96,'w:265',fx='pop',w=900,extra='text-align:left')
s+=T(0,800,'only <span class="g2">265</span> good draws',64,'w:nobody')
S.append(s)
# s4 455 = 63%
s=T(0,250,'Someone gets their own',76)
s+=bar(90,460,331,'0','#7EE2A8')+f'<div class="el bar" data-at="w:455" data-fx="hl" data-w="569" style="left:421px;top:460px;width:0;height:90px;background:#E5484D"></div>'
s+=T(90,580,'<span class="b2">455</span> of 720',96,'w:455',fx='pop',w=900,extra='text-align:left')
s+=T(0,800,'≈ <span class="y">63%</span>',200,'w:63',fx='pop')
S.append(s)
# s5 stays 63%
s=T(0,250,'10 people? 100 people?',76)
s+=T(0,420,'Still ≈ <span class="y">63%</span>',120,'w:stays',fx='pop')
for i in range(3):
    col='#E5484D' if i<2 else '#7EE2A8'
    s+=f'<div class="el" data-at="w:2+{0.15*i:.2f}" data-fx="pop" style="left:{170+i*260}px;top:700px;width:220px;height:220px;border-radius:50%;background:{col};display:flex;align-items:center;justify-content:center;font-weight:700;font-size:56px">{"Redo" if i<2 else "OK"}</div>'
s+=T(0,990,'Nearly <span class="b2">2 draws in 3</span> need a redraw',54,'w:redraw')
S.append(s)
# s6 end card
s=T(0,236,'Try it <span class="y">tonight</span>',72)
s+='<div class="el paper" data-at="0.05" data-fx="pop" style="left:90px;top:360px;width:900px;height:560px"><div class="lab" style="position:absolute;left:50px;top:30px">GRADE 6</div></div>'
s+=T(90,450,'3 people: Ali, Sara, Omar',58,'0.1',w=900,extra='color:#1B3D2B')+T(90,550,'List the 6 ways.',58,'w:list',w=900,extra='color:#1B3D2B')
s+=T(90,650,'Nobody gets their own?',58,'w:nobody',w=900,extra='color:#1B3D2B')+T(90,750,'= ?',90,'w:name+0.3',fx='pop',w=900,extra='color:#C8102E')
s+=T(0,970,'Comment the answer 👇',56,'w:comment')
s+='<div class="el c" data-at="w:follow" data-fx="pop" style="left:210px;top:1090px;width:660px;padding:26px;border-radius:999px;background:linear-gradient(180deg,#FF7A3D,#EA4B0D);font-weight:700;font-size:44px;box-shadow:0 16px 40px rgba(0,0,0,.4)">+ Follow for more</div>'
S.append(s)
head=open('head.html').read();tail=open('tail.html').read()
open('anim.html','w').write(head+''.join(f'<div class="sc" id="s{i}">{x}</div>\n' for i,x in enumerate(S))+tail)
