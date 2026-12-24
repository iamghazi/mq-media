import math,random
def T(x,y,txt,size,at='0',fx='up',w=1080,extra=''):
    return f'<div class="el h c" data-at="{at}" data-fx="{fx}" style="left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;{extra}">{txt}</div>'
def chip(x,y,txt,at,bg='#EA4B0D',col='#fff'):
    return f'<div class="el chip" data-at="{at}" data-fx="pop" style="left:{x}px;top:{y}px;background:{bg};color:{col}">{txt}</div>'
def moon(cx,cy,d,at='0',fx='pop'):
    cr=''.join(f'<i style="left:{d*a:.0f}px;top:{d*b:.0f}px;width:{d*c:.0f}px;height:{d*c:.0f}px"></i>' for a,b,c in [(.22,.3,.16),(.55,.2,.1),(.6,.55,.2),(.3,.65,.09)])
    return f'<div class="el moon" data-at="{at}" data-fx="{fx}" style="left:{cx-d/2:.0f}px;top:{cy-d/2:.0f}px;width:{d}px;height:{d}px">{cr}</div>'
def earth(cx,cy,d,at='0'):
    return f'<div class="el earth" data-at="{at}" data-fx="pop" style="left:{cx-d/2:.0f}px;top:{cy-d/2:.0f}px;width:{d}px;height:{d}px"></div>'
def stack(x,ybot,w,h,at,fx='grow',extra=''):
    return f'<div class="el stack grow" data-at="{at}" data-fx="{fx}" style="left:{x}px;top:{ybot-h}px;width:{w}px;height:{h}px;{extra}"></div>'
def bar(x,y,w,at,bg):
    return f'<div class="el bar" data-at="{at}" data-fx="hl" data-w="{w}" style="left:{x}px;top:{y}px;width:0;background:{bg}"></div>'
S=[]
# s0 hook: full text + Moon + paper stack (frame 0)
s=T(0,226,'Fold paper <span class="y">42 times</span>.',92)+T(0,346,'It reaches the <span class="b2">Moon</span>.',92)
s+=moon(780,640,300)
s+=f'<div class="el" data-at="0" style="left:260px;top:560px;width:12px;height:560px;border-radius:6px;background:linear-gradient(180deg,rgba(255,255,255,0),#FFFFFF);opacity:1"></div>'
s+=stack(196,1180,140,150,'0',fx='up')
s+=T(60,1200,'0.1 mm sheet',40,'0',w=420,extra='font-weight:600;color:#C9D7F5')
S.append(s)
# s1 doubling
s=T(0,250,'Each fold <span class="y">doubles</span> it',84)
for i,(n,k) in enumerate([(2,'w:2'),(4,'w:4'),(8,'w:8'),(16,'w:16')]):
    x=120+i*230; h=n*36
    s+=stack(x,1050,170,h,k)+T(x-30,1080,f'<span class="y">{n}</span>',72,k,fx='pop',w=230)+T(x-30,1170,f'{i+1} fold{"s" if i else ""}',36,k,w=230,extra='font-weight:600;color:#C9D7F5')
S.append(s)
# s2 0.1 mm, 10 folds, 10 cm
s=T(0,250,'1 sheet ≈ <span class="y">0.1 mm</span>',88,'w:01',fx='pop')
s+='<div class="el box" data-at="w:10" data-fx="pop" style="left:90px;top:420px;width:900px;height:250px"></div>'
s+=T(90,455,'10 folds',60,'w:10',w=900,extra='color:#C9D7F5')+T(90,545,'<span class="y">1,024</span> layers',96,'w:1024',fx='pop',w=900)
s+=stack(460,1180,160,330,'w:about#2')
s+=f'<div class="el" data-at="w:about#2" data-fx="up" style="left:660px;top:850px;width:26px;height:330px;border-radius:6px;background:repeating-linear-gradient(180deg,#FFD66B 0 4px,transparent 4px 33px);border-left:6px solid #FFD66B"></div>'
s+=T(700,960,'≈ <span class="y">10 cm</span>',72,'w:10#2',fx='pop',w=360,extra='text-align:left')
S.append(s)
# s3 Burj Khalifa
s=T(0,250,'<span class="y">23 folds</span> ≈ 839 m',92)
s+=f'<div class="el tower grow" data-at="0.1" data-fx="grow" style="left:520px;top:470px;width:340px;height:760px"></div>'
s+=stack(270,1230,90,770,'w:839')
s+=T(60,380,'839 m',58,'w:839',fx='pop',w=410)
s+=T(560,1240,'Burj Khalifa 828 m',40,'0.1',w=420,extra='font-weight:600;color:#C9D7F5')
s+=chip(760,380,'Taller!','w:taller','#EA4B0D')
S.append(s)
# s4 Moon vs 42 folds
s=T(0,250,'<span class="y">42 folds</span>',96)
s+=T(90,420,'Paper stack',44,'0.1',w=600,extra='text-align:left')+bar(90,480,900,'w:440000','linear-gradient(90deg,#FFD66B,#FF8A4C)')
s+=T(90,570,'≈ <span class="y">440,000 km</span>',64,'w:440000',fx='pop',w=900,extra='text-align:left')
s+=T(90,720,'Earth → Moon',44,'w:moon',w=600,extra='text-align:left')+bar(90,780,777,'w:moon','#9FD8FF')
s+=T(90,870,'≈ <span class="b2">380,000 km</span>',64,'w:380000',fx='pop',w=900,extra='text-align:left')
s+=earth(200,1110,130,'w:moon')+moon(880,1080,150,'w:moon')
s+=f'<div class="el" data-at="w:away" data-fx="hl" data-w="570" style="left:270px;top:1104px;width:0;height:10px;border-radius:5px;background:linear-gradient(90deg,#FFD66B,#FFFFFF)"></div>'
S.append(s)
# s5 41 folds
s=T(0,250,'<span class="y">41 folds</span>?',96)
s+=T(90,440,'41 folds ≈ 220,000 km',48,'0.1',w=900,extra='text-align:left')+bar(90,510,450,'w:half','linear-gradient(90deg,#FFD66B,#FF8A4C)')
s+=T(90,640,'Moon ≈ 380,000 km',48,'0.1',w=900,extra='text-align:left')+bar(90,710,777,'0.1','#9FD8FF')
s+=T(0,900,'Only <span class="y">half</span>',110,'w:half',fx='pop')
s+=chip(540,1070,'Not enough','w:enough','#C8102E')
S.append(s)
# s6 record
s=T(0,250,'Can you really?',88)
s+=T(0,400,'No.',150,'w:no',fx='stamp',extra='color:#FF8A8A')
s+='<div class="el box" data-at="w:record" data-fx="pop" style="left:90px;top:640px;width:900px;height:470px"></div>'
s+=T(90,680,'World record',48,'w:record',w=900,extra='color:#C9D7F5')
s+=T(90,750,'<span class="y">12 folds</span>',120,'w:12',fx='pop',w=900)
s+=T(90,910,'2002 · tissue paper',52,'w:2002',w=900)+T(90,990,'<span class="b2">1.2 km</span> long',60,'w:12#2',fx='pop',w=900)
S.append(s)
# s7 end card
s=T(0,236,'Try it <span class="y">tonight</span>',72)
s+='<div class="el paper" data-at="0.05" data-fx="pop" style="left:90px;top:360px;width:900px;height:560px"><div class="lab" style="position:absolute;left:50px;top:30px">GRADE 6</div></div>'
s+=T(90,460,'10 folds = 1,024 layers',62,'0.1',w=900,extra='color:#0C1A44')+T(90,570,'13 folds = how many?',62,'w:13',w=900,extra='color:#0C1A44')
s+=T(90,700,'= ?',100,'w:13+0.6',fx='pop',w=900,extra='color:#C8102E')
s+=T(0,970,'Comment the answer 👇',56,'w:comment')
s+='<div class="el c" data-at="w:follow" data-fx="pop" style="left:210px;top:1090px;width:660px;padding:26px;border-radius:999px;background:linear-gradient(180deg,#FF7A3D,#EA4B0D);font-weight:700;font-size:44px;box-shadow:0 16px 40px rgba(0,0,0,.4)">+ Follow for more</div>'
S.append(s)
head=open('head.html').read();tail=open('tail.html').read()
open('anim.html','w').write(head+''.join(f'<div class="sc" id="s{i}">{x}</div>\n' for i,x in enumerate(S))+tail)
