def T(x,y,txt,size,at='0',fx='up',w=1080,extra=''):
    return f'<div class="el h c" data-at="{at}" data-fx="{fx}" style="left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;{extra}">{txt}</div>'
def F(a,b): return f'<span class="fr"><i>{a}</i><i>{b}</i></span>'
def E(cls,x,y,w,h,at,fx='pop',inner='',extra=''):
    return f'<div class="el {cls}" data-at="{at}" data-fx="{fx}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}">{inner}</div>'
def chip(x,y,txt,at,bg='#E5484D',col='#fff'):
    return f'<div class="el chip" data-at="{at}" data-fx="pop" style="left:{x}px;top:{y}px;background:{bg};color:{col}">{txt}</div>'
def grid(n): return '<div class="grid" style="width:100%;height:100%">'+''.join('<b class="on"></b>' if i<n else '<b></b>' for i in range(100))+'</div>'
def bar(x,y,w,at,col):
    return f'<div class="el bar" data-at="{at}" data-fx="hl" data-w="{w}" style="left:{x}px;top:{y}px;width:0;background:{col}"></div>'
S=[]
# s0 hook: full text + clipboard with the 3 signs at frame 0
s=T(0,226,'Does your child think',66,extra='font-weight:600;color:#D6E2FF')
s+=T(0,316,'<span class="y">0.25</span> is bigger',96)+T(0,428,'than <span class="y">0.5</span>?',96)
rows=[('1','0.25 &gt; 0.5'),('2',F(1,2)+' + '+F(1,3)+' = '+F(2,5)),('3','7 × 8 = 🖐 ✋ …')]
inner='<div class="lab" style="position:absolute;left:60px;top:54px">3 SIGNS · A MISSED OLD TOPIC</div>'
for i,(n,txt) in enumerate(rows):
    inner+=f'<div class="row" style="position:absolute;left:60px;right:60px;top:{140+i*180}px;height:150px;font-size:62px"><div class="num">{n}</div><div>{txt}</div><div class="warn">!</div></div>'
s+=E('clip',100,630,880,660,'0',inner=inner)
S.append(s)
# s1 hundred grids
s=T(0,240,'25 &gt; 5, so <span class="y">0.25</span> wins?',76,'w:25')
s+=E('',110,420,390,390,'w:but',inner=grid(50))+T(110,830,'0.5 = <span class="y">0.50</span>',58,'w:050',w=390)
s+=E('',580,420,390,390,'w:but+0.2',inner=grid(25))+T(580,830,'0.25',58,'w:but+0.2',w=390)
s+=T(0,960,'<span class="y">50</span> hundredths beats <span class="y">25</span>',66,'w:beats',fx='pop')
S.append(s)
# s2 grade ladder
s=T(0,240,'A <span class="y">Grade 4</span> topic',84)
for i,g in enumerate([3,4,5,6]):
    h=260+i*110
    s+=E('lad'+(' hot' if g==4 else ''),130+i*210,1180-h,190,h,f'w:{g}' if g in (4,6) else '0.05',inner=f'Grade {g}')
s+=chip(540,1210,'Still wrong in Grade 6','w:wrong')
S.append(s)
# s3 sign 2
s=T(0,240,'Sign <span class="y">2</span>',110)+T(0,380,'The same mistake, again and again',50,'w:same',extra='font-weight:600;color:#D6E2FF')
s+=E('paper',110,520,860,360,'w:1',inner='')
s+=T(110,590,F(1,2)+' + '+F(1,3)+' = <span class="r">'+F(2,5)+'</span> ?',100,'w:1',w=860,extra='color:#122550')
s+=chip(540,950,'Again and again','w:again#2','#E5484D')
S.append(s)
# s4 fraction bars
s=T(0,240,'Tops + tops, bottoms + bottoms',56,'0',extra='font-weight:600;color:#D6E2FF')
s+=T(90,360,F(1,2),64,'w:but',w=150)+E('bk',260,370,720,84,'w:but',fx='up')+bar(260,370,360,'w:but','#5E8BFF')
s+=T(90,520,'<span class="r">'+F(2,5)+'</span>',64,'w:fifths',w=150)+E('bk',260,530,720,84,'w:fifths',fx='up')+bar(260,530,288,'w:fifths','#FF7A6B')
s+=T(0,680,F(2,5)+' is <span class="r">less</span> than '+F(1,2)+'!',70,'w:less',fx='pop')
s+=T(90,900,'<span class="g">'+F(5,6)+'</span>',64,'w:answer',w=150)+E('bk',260,910,720,84,'w:answer',fx='up')+bar(260,910,600,'w:answer','#5EE0A0')
s+=T(0,1060,'Answer: <span class="g">'+F(5,6)+'</span> · a Grade 5 topic',56,'w:sixths',fx='pop')
S.append(s)
# s5 sign 3 counting
s=T(0,240,'Sign <span class="y">3</span>',110)+T(0,380,'Slow on old facts (Grade 3)',50,'w:counts',extra='font-weight:600;color:#D6E2FF')
s+=T(0,500,'7 × 8 = <span class="y">?</span>',120,'w:7')
for k in range(8):
    s+=f'<div class="el dot" data-at="w:fingers+{0.12*k:.2f}" data-fx="pop" style="left:{150+k*100}px;top:740px">{k+1}</div>'
s+=T(0,880,'…counting on fingers',54,'w:fingers+1',extra='font-weight:600;color:#D6E2FF')
s+=chip(540,1020,'Long questions get slow','w:slow','#FFC14D','#122550')
S.append(s)
# s6 what to do
s=T(0,240,'What to do',96)
st=[('1','Find the grade it started'),('2','Fix that topic first'),('3','10 minutes a day')]
for i,(n,txt) in enumerate(st):
    s+=E('step',110,420+i*200,860,160,['w:find','w:fix','w:10'][i],fx='left',inner=f'<div class="num">{n}</div><div>{txt}</div>')
S.append(s)
# s7 end
s=T(0,236,'Try it <span class="y">tonight</span>',72)
s+='<div class="el paper" data-at="0.05" data-fx="pop" style="left:110px;top:360px;width:860px;height:520px"><div class="lab" style="position:absolute;left:50px;top:30px">GRADE 6</div></div>'
s+=T(110,470,'<span style="color:#1F3A6E">0.5</span> or <span style="color:#1F3A6E">0.25</span>?',96,'0.1',w=860,extra='color:#122550')
s+=T(110,620,'Which is bigger,',62,'0.1',w=860,extra='color:#122550')+T(110,710,'and <span class="r">why</span>?',62,'w:why',fx='pop',w=860,extra='color:#122550')
s+=T(0,960,'Comment the answer 👇',56,'w:comment')
s+='<div class="el c" data-at="w:follow" data-fx="pop" style="left:210px;top:1080px;width:660px;padding:26px;border-radius:999px;background:linear-gradient(180deg,#FF7A3D,#EA4B0D);font-weight:700;font-size:44px;box-shadow:0 16px 40px rgba(0,0,0,.4)">+ Follow for more</div>'
S.append(s)
head=open('head.html').read();tail=open('tail.html').read()
open('anim.html','w').write(head+''.join(f'<div class="sc" id="s{i}">{x}</div>\n' for i,x in enumerate(S))+tail)
