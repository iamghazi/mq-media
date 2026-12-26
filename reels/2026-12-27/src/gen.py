def T(x,y,txt,size,at='0',fx='up',w=1080,extra=''):
    return f'<div class="el h c" data-at="{at}" data-fx="{fx}" style="left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;{extra}">{txt}</div>'
def E(cls,x,y,w,h,at,fx='pop',inner='',extra=''):
    return f'<div class="el {cls}" data-at="{at}" data-fx="{fx}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}">{inner}</div>'
def chip(x,y,txt,at,bg='#E5484D',col='#fff'):
    return f'<div class="el chip" data-at="{at}" data-fx="pop" style="left:{x}px;top:{y}px;background:{bg};color:{col}">{txt}</div>'
def flip(s): return '<div class="flip">'+''.join('<div class="fc">,</div>' if c==',' else f'<div class="fd">{c}</div>' for c in s)+'</div>'
SUB='font-weight:600;color:#F3DCC0'
S=[]
# s0 hook: full text + flip counter + calendar at frame 0
s=T(0,226,'Born before <span class="y">April 1995</span>?',80)
s+=T(0,340,"You're over <span class=\"y\">1 billion</span>",80)+T(0,440,'seconds old.',80)
s+=E('',40,620,1000,140,'0',inner=flip('1,000,000,000'))
s+=T(0,775,'SECONDS',40,'0',extra='letter-spacing:.3em;color:#FFC14D')
s+=E('cal',340,880,400,330,'0',inner='<div class="top">APRIL</div><div class="big">1995</div><div style="font-size:34px;font-weight:600;color:#8A6A4A">+ 31.7 years = now</div>')
S.append(s)
# s1 guess vs real
s=T(0,240,'1 billion seconds =',76)
s+=E('stp',140,400,800,150,'0.3',fx='left',inner='<div>a few months?</div><div class="el r" data-at="w:about" data-fx="stamp" style="position:relative;font-size:64px">✗</div>')
s+=E('stp',140,600,800,150,'w:about',fx='left',inner='<div>about <span class="y">31.7 years</span></div><div class="g" style="font-size:64px">✓</div>',extra='border-color:#5EE0A0')
s+=T(0,820,'Not months. <span class="y">Decades.</span>',64,'w:317',fx='pop')
S.append(s)
# s2 one million seconds: day boxes
s=T(0,240,'<span class="y">1 million</span> seconds',84)
d=''.join('<b class="on">%d</b>'%(i+1) for i in range(11))+'<b class="half">½</b>'
s+=E('',120,420,840,280,'w:bit',fx='up',inner=f'<div class="days">{d}</div>')
s+=T(0,760,'= a bit more than <span class="y">11½ days</span>',62,'w:half',fx='pop')
s+=T(0,880,'(11.57 days)',44,'w:days',extra=SUB)
S.append(s)
# s3 x1000 dots
s=T(0,240,'1 billion = <span class="y">1,000</span> × 1 million',66)
dots=''.join('<b></b>' for _ in range(1000))
s+=E('',140,380,800,520,'w:1000#2',fx='up',inner=f'<div class="dg">{dots}</div>')
s+=T(0,930,'1,000 dots = 1,000 × 11½ days',48,'w:times',extra=SUB)
s+=T(0,1030,'≈ <span class="y">11,574 days</span>',80,'w:11574',fx='pop')
S.append(s)
# s4 divide + timeline
s=T(0,240,'Days → years',84)
s+=E('cal',140,390,800,260,'w:divide',inner='<div class="big" style="font-size:78px;padding-top:40px">11,574 ÷ 365¼</div><div style="font-size:40px;font-weight:600;color:#8A6A4A">days in a year</div>')
s+=T(0,700,'= <span class="y">31.7 years</span>',96,'w:get',fx='pop')
s+=E('tln',140,900,800,14,'w:back',fx='up')
s+=T(60,940,'Apr 1995',48,'w:back',w=300)+T(720,940,'Dec 2026',48,'w:back',w=300)
s+=E('',148,888,38,38,'w:back',extra='border-radius:50%;background:#FFC14D')+E('',894,888,38,38,'w:back',extra='border-radius:50%;background:#FFC14D')
S.append(s)
# s5 ladder million/billion/trillion
s=T(0,240,'Each step: <span class="y">× 1,000</span>',80)
rows=[('1 million s','11.6 days','w:and'),('1 billion s','31.7 years','w:and'),('1 trillion s','31,700 years','w:31700')]
for i,(a,b,at) in enumerate(rows):
    s+=E('stp',110,400+i*230,860,150,at,fx='left',inner=f'<div>{a}</div><div class="y">{b}</div>')
    if i<2: s+=T(0,560+i*230,'× 1,000 ↓',40,'w:step',extra='color:#FF7A3D')
s+=chip(540,1110,'Older than the pyramids!','w:bigger','#FFC14D','#2A170A') if False else ''
S.append(s)
# s6 end
s=T(0,236,'Ask <span class="y">tonight</span>',72)
s+='<div class="el cal" data-at="0.05" data-fx="pop" style="left:110px;top:360px;width:860px;height:520px"><div class="top">GRADE 5</div></div>'
s+=T(110,500,'1,000 seconds',90,'0.1',w=860,extra='color:#2A170A')
s+=T(110,640,'≈ how many <span class="r">minutes</span>?',62,'w:minutes',fx='pop',w=860,extra='color:#2A170A')
s+=T(0,960,'Comment the answer 👇',56,'w:comment')
s+='<div class="el c" data-at="w:follow" data-fx="pop" style="left:210px;top:1080px;width:660px;padding:26px;border-radius:999px;background:linear-gradient(180deg,#FF7A3D,#EA4B0D);font-weight:700;font-size:44px;box-shadow:0 16px 40px rgba(0,0,0,.4)">+ Follow for more</div>'
S.append(s)
head=open('head.html').read();tail=open('tail.html').read()
open('anim.html','w').write(head+''.join(f'<div class="sc" id="s{i}">{x}</div>\n' for i,x in enumerate(S))+tail)
