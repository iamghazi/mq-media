import math,random
def T(x,y,txt,size,at='0',fx='up',w=1080,extra=''):
    return f'<div class="el h c" data-at="{at}" data-fx="{fx}" style="left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;{extra}">{txt}</div>'
def pizza(cx,cy,d,at='0',fx='pop',seed=1,label=None,ly=None):
    r=random.Random(seed);inner=''
    n=max(5,int(d/45));
    for k in range(n):
        a=2*math.pi*k/n+r.uniform(-.2,.2);rr=r.uniform(.15,.36)*d;s=d*.13
        inner+=f'<i style="left:{d/2+rr*math.cos(a)-s/2:.0f}px;top:{d/2+rr*math.sin(a)-s/2:.0f}px;width:{s:.0f}px;height:{s:.0f}px"></i>'
    for k in range(n//2):
        a=r.uniform(0,6.28);rr=r.uniform(.1,.38)*d;s=d*.05
        inner+=f'<b style="left:{d/2+rr*math.cos(a):.0f}px;top:{d/2+rr*math.sin(a):.0f}px;width:{s:.0f}px;height:{s*.6:.0f}px"></b>'
    out=f'<div class="el pz" data-at="{at}" data-fx="{fx}" style="left:{cx-d/2:.0f}px;top:{cy-d/2:.0f}px;width:{d}px;height:{d}px">{inner}</div>'
    if label: out+=f'<div class="el pl" data-at="{at}" data-fx="up" style="left:{cx-200:.0f}px;top:{(ly or cy+d/2+16):.0f}px;width:400px">{label}</div>'
    return out
def line(x,y,w,at,ang=0,col='#fff'):
    return f'<div class="el ln" data-at="{at}" data-fx="hl" data-w="{w}" style="left:{x}px;top:{y}px;width:0px;background:{col};transform-origin:left center"></div>'
def chip(x,y,txt,at,bg='#EA4B0D',col='#fff'):
    return f'<div class="el chip" data-at="{at}" data-fx="pop" style="left:{x}px;top:{y}px;background:{bg};color:{col}">{txt}</div>'
S=[]
# s0 hook: full text + pizzas at frame 0
s=T(0,226,'One <span class="y">16-inch</span> pizza',88)+T(0,336,'or two <span class="y">12-inch</span>?',88)+T(0,450,'Which is more pizza?',56,extra='font-weight:600;color:#FFE1C2')
s+=pizza(300,830,440,seed=3,label='16 inch')+pizza(800,700,300,seed=5,label='2 × 12 inch',ly=1180)+pizza(800,1010,300,seed=7)
S.append(s)
# s1 the 24 > 16 belief
s=T(0,250,'12 + 12 = <span class="y">24</span>',110,'w:12')
s+=T(90,470,'Two 12-inch',44,'w:12',w=400,extra='text-align:left')+f'<div class="el bar" data-at="w:24" data-fx="hl" data-w="720" style="left:90px;top:530px;width:0;background:linear-gradient(90deg,#FFC93C,#FF8A4C)"></div>'
s+=T(90,650,'One 16-inch',44,'w:24',w=400,extra='text-align:left')+f'<div class="el bar" data-at="w:24+0.3" data-fx="hl" data-w="480" style="left:90px;top:710px;width:0;background:#FFE9C7"></div>'
s+=T(830,525,'24',64,'w:24',w=160,extra='text-align:left')+T(590,705,'16',64,'w:24+0.3',w=160,extra='text-align:left')
s+=T(0,880,'So two pizzas win <span class="y">easily</span>?',62,'w:two')
s+=chip(540,1040,'Not so fast',"w:easily",'#EA4B0D')
S.append(s)
# s2 across vs area
s=T(0,250,'Inches go <span class="y">across</span>',88)
s+=pizza(540,700,560,at='0.05',seed=3)
s+=line(260,696,560,'w:across',col='#FFFFFF')+T(0,600,'16 inches',52,'w:across',extra='text-shadow:0 4px 14px rgba(0,0,0,.8)')
s+=f'<div class="el" data-at="w:area" data-fx="ring" style="left:254px;top:414px;width:572px;height:572px;border-radius:50%;border:12px solid #FFC93C;box-shadow:0 0 50px #FFC93C"></div>'
s+=T(0,1050,'We eat the <span class="y">area</span>',84,'w:area',fx='pop')
S.append(s)
# s3 formula
s=T(0,250,'Area of a circle',76)
s+='<div class="el box" data-at="0.05" data-fx="pop" style="left:90px;top:400px;width:900px;height:260px"></div>'
s+=T(90,470,'π × <span class="y">r</span> × <span class="y">r</span>',120,'w:pi',w=900)
s+=T(0,740,'π is the same for both',60,'w:same',extra='font-weight:600;color:#FFE1C2')
s+=T(0,880,'Compare <span class="y">r × r</span>',96,'w:compare',fx='pop')
s+=T(0,1040,'r = radius = half the width',46,'w:compare+0.4',extra='font-weight:600;color:#FFE1C2')
S.append(s)
# s4 compare 64 vs 72
s=pizza(280,560,380,at='0.05',seed=3)+line(280,556,190,'w:radius')+T(80,470,'r = 8',52,'w:8',w=400,extra='text-shadow:0 4px 14px rgba(0,0,0,.8)')
s+=T(80,790,'16-inch',48,'0.05',w=400)+T(80,880,'8 × 8 = <span class="y">64</span>',68,'w:64',fx='pop',w=400)
s+=pizza(800,470,240,at='w:12inch',seed=5)+pizza(800,740,240,at='w:12inch+0.15',seed=7)+line(800,466,120,'w:radius#2')+T(680,400,'r = 6',44,'w:6',w=240,extra='text-shadow:0 4px 14px rgba(0,0,0,.8)')
s+=T(600,880,'6 × 6 = <span class="y">36</span>',60,'w:36',fx='pop',w=400)
s+=T(0,1060,'Two 12-inch: 36 × 2 = <span class="y">72</span>',68,'w:72',fx='pop')
S.append(s)
# s5 bars 72 vs 64
s=T(0,250,'<span class="y">72</span> against 64',96)
s+=T(90,450,'Two 12-inch',44,'0.1',w=500,extra='text-align:left')+f'<div class="el bar" data-at="w:72" data-fx="hl" data-w="810" style="left:90px;top:510px;width:0;background:linear-gradient(90deg,#FFC93C,#FF8A4C)"></div>'
s+=T(90,630,'One 16-inch',44,'0.1',w=500,extra='text-align:left')+f'<div class="el bar" data-at="w:64" data-fx="hl" data-w="720" style="left:90px;top:690px;width:0;background:#FFE9C7"></div>'
s+=T(0,850,'Only <span class="y">+12.5%</span>',110,'w:125',fx='pop')
s+=T(0,1030,'not +50%',80,'w:not',extra='color:#FFB4A8;text-decoration:line-through;text-decoration-thickness:8px')
S.append(s)
# s6 18-inch twist
s=T(0,250,'One <span class="y">18-inch</span>?',96)
s+=pizza(300,700,500,at='w:18inch',seed=11)+T(60,410,'r = 9',48,'w:9',w=480)
s+=pizza(820,600,300,at='0.1',seed=5)+pizza(820,920,300,at='0.15',seed=7)
s+=T(40,1010,'9 × 9 = <span class="y">81</span>',70,'w:81',fx='pop',w=520)+T(640,1100,'72',70,'0.15',w=360)
s+=chip(540,1160,'1 big beats 2!','w:beats','#FFC93C','#3E120B')
S.append(s)
# s7 end
s=T(0,236,'Try it <span class="y">tonight</span>',72)
s+='<div class="el paper" data-at="0.05" data-fx="pop" style="left:90px;top:360px;width:900px;height:560px"><div class="lab" style="position:absolute;left:50px;top:30px">GRADE 7</div></div>'
s+=T(90,450,'One 14-inch pizza',66,'0.1',w=900,extra='color:#3E120B')+T(90,550,'or two 10-inch?',66,'0.1',w=900,extra='color:#3E120B')+T(90,650,'Which is more?',66,'0.1',w=900,extra='color:#3E120B')
s+=T(90,770,'= ?',90,'w:10inch',fx='pop',w=900,extra='color:#C8102E')
s+=T(0,970,'Comment the answer 👇',56,'w:comment')
s+='<div class="el c" data-at="w:follow" data-fx="pop" style="left:210px;top:1090px;width:660px;padding:26px;border-radius:999px;background:linear-gradient(180deg,#FF7A3D,#EA4B0D);font-weight:700;font-size:44px;box-shadow:0 16px 40px rgba(0,0,0,.4)">+ Follow for more</div>'
S.append(s)
head=open('head.html').read();tail=open('tail.html').read()
open('anim.html','w').write(head+''.join(f'<div class="sc" id="s{i}">{x}</div>\n' for i,x in enumerate(S))+tail)
