def gift(x,y,s,c='#E5304A',at='0',fx='pop'):
    return f'<div class="el gf" data-at="{at}" data-fx="{fx}" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;background:{c}"></div>'
def tri(cx,top,rows,s,g,at='0',fx='fade',cols=None):
    out=[];cols=cols or ['#E5304A','#F2B53A','#2FB37A','#4C8DF0','#C661E0']
    for r in range(rows):
        n=r+1;w=n*s+(n-1)*g;x0=cx-w/2
        for i in range(n):
            a=at if isinstance(at,str) else at(r,i)
            out.append(gift(round(x0+i*(s+g)),round(top+r*(s+g)),s,cols[(r+i)%len(cols)],a,fx))
    return ''.join(out)
def T(x,y,txt,size,at='0',fx='up',w=1080,extra=''):
    return f'<div class="el h c" data-at="{at}" data-fx="{fx}" style="left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;{extra}">{txt}</div>'
S=[]
# s0 hook
S.append(T(0,226,'<span class="y">12 days</span> of Christmas',92)+T(0,340,'How many gifts in <span class="y">total</span>?',74)+tri(540,500,12,50,7)+
 '<div class="el qb" data-at="0" data-fx="pop" style="left:800px;top:560px">?</div>')
# s1 day 1, day 2
s='';s+=T(0,250,'Day by day',76)
s+=f'<div class="el lab2" data-at="w:day" style="left:120px;top:470px">DAY 1</div>'+gift(560,440,120,'#E5304A','w:day')
s+=f'<div class="el lab2" data-at="w:day#2" style="left:120px;top:720px">DAY 2</div>'
s+=gift(420,690,120,'#2FB37A','w:new')+gift(560,690,120,'#2FB37A','w:new')+gift(740,690,120,'#E5304A','w:again')
s+='<div class="el chip" data-at="w:new" data-fx="pop" style="left:560px;top:850px;background:#2FB37A">2 new</div>'
s+='<div class="el chip" data-at="w:again" data-fx="pop" style="left:800px;top:850px;background:#E5304A">1 again</div>'
s+=T(0,1010,'Day 2 = 2 + 1 = <span class="y">3</span>',84,'w:3')
S.append(s)
# s2 day 3
s=T(0,250,'Day 3 = 1 + 2 + 3',80)+tri(540,420,3,120,14,at=lambda r,i:['w:1','w:2','w:3'][r])
s+=T(0,850,'= <span class="y">6</span>',130,'w:6',fx='pop')
s+=T(0,1050,'Each day adds the <span class="y">next number</span>',54,'w:each')
S.append(s)
# s3 day 12 pairs
s=T(0,240,'Day 12 = 1 + 2 + … + 12',72)
for i in range(12):
    s+=f'<div class="el num" data-at="0.1" data-fx="up" style="left:{60+i*82}px;top:380px">{i+1}</div>'
pairs=[(1,12),(2,11),(3,10),(4,9),(5,8),(6,7)]
for k,(a,b) in enumerate(pairs):
    col,row=k%2,k//2;at='w:pair' if k==0 else ('w:2#2' if k==1 else 'w:13')
    s+=f'<div class="el pr" data-at="{at}" data-fx="pop" style="left:{110+col*450}px;top:{520+row*130}px">{a} + {b} = <span class="y">13</span></div>'
s+=T(0,950,'6 × 13 = <span class="y">78</span>',120,'w:78',fx='pop')
S.append(s)
# s4 all 12 days grid
tn=[n*(n+1)//2 for n in range(1,13)];s=T(0,240,'All <span class="y">12 days</span>',76)
for i,v in enumerate(tn):
    c,r=i%4,i//4;at=('0.1' if i==11 else f'w:add+{0.12*i:.2f}')
    s+=f'<div class="el card" data-at="{at}" data-fx="pop" style="left:{80+c*235}px;top:{380+r*200}px"><small>DAY {i+1}</small>{v}</div>'
s+=T(0,1000,'Total = <span class="y">364</span> gifts',100,'w:364',fx='pop')
S.append(s)
# s5 triangle numbers
s=T(0,250,'364 = 365 − 1',110)+T(0,400,'1 less than the days in a year',48,'0.3',extra='font-weight:600;color:#CFE8DA')
xs=[150,330,560,850];s+=''.join(tri(xs[k],620+(3-k)*0,k+1,58,8,at='w:triangle') for k in range(4))
for k,v in enumerate([1,3,6,10]): s+=T(xs[k]-100,920,str(v),64,'w:triangle',w=200)
s+=T(0,1060,'<span class="y">Triangle</span> numbers',80,'w:numbers',fx='pop')
S.append(s)
# s6 end
s=T(0,236,'Try it <span class="y">tonight</span>',72)
s+='<div class="el paper" data-at="0.05" data-fx="pop" style="left:90px;top:360px;width:900px;height:560px"><div class="lab" style="position:absolute;left:50px;top:30px">GRADE 5</div></div>'
s+=T(90,450,'Day 5:',70,'0.1',w=900,extra='color:#123B2A')+T(90,550,'how many gifts',70,'0.1',w=900,extra='color:#123B2A')+T(90,640,'come that day?',70,'0.1',w=900,extra='color:#123B2A')
s+=T(90,760,'= ?',90,'w:day',fx='pop',w=900,extra='color:#C8102E')
s+=T(0,970,'Comment the answer 👇',56,'w:comment')
s+='<div class="el c" data-at="w:follow" data-fx="pop" style="left:210px;top:1090px;width:660px;padding:26px;border-radius:999px;background:linear-gradient(180deg,#FF7A3D,#EA4B0D);font-weight:700;font-size:44px;box-shadow:0 16px 40px rgba(0,0,0,.4)">+ Follow for more</div>'
S.append(s)
head=open('head.html').read();tail=open('tail.html').read()
open('anim.html','w').write(head+''.join(f'<div class="sc" id="s{i}">{x}</div>\n' for i,x in enumerate(S))+tail)
