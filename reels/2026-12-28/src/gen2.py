def T(x,y,txt,size,at='0',fx='up',w=1080,extra=''):
    return f'<div class="el h c" data-at="{at}" data-fx="{fx}" style="left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;{extra}">{txt}</div>'
def E(cls,x,y,w,h,at,fx='pop',inner='',extra=''):
    return f'<div class="el {cls}" data-at="{at}" data-fx="{fx}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}">{inner}</div>'
def chip(x,y,txt,at,bg='#E5484D',col='#fff'):
    return f'<div class="el chip" data-at="{at}" data-fx="pop" style="left:{x}px;top:{y}px;background:{bg};color:{col}">{txt}</div>'
SUB='font-weight:600;color:#BFE9DF'
def weeks():
    c='<b class="w1">W1</b>'+''.join(f'<b class="wt">W{i}</b>' for i in range(2,8))+'<b class="wm">W8</b><b class="wm">W9</b><b class="wf">5<small>days</small></b>'
    return f'<div class="wk">{c}</div>'
S=[]
# s0 hook: full text + date card + 10-block plan at frame 0
s=T(0,230,'SAT on <span class="y">6 March</span>.',88)
s+=T(0,345,'<span class="m">68 days</span>. Here’s the plan.',72)
s+=E('date',330,500,420,330,'0',inner='<div class="top">SAT · SATURDAY</div><div class="big">6 MAR</div><div class="sm">2027 · 68 days away</div>')
s+=E('',60,900,960,150,'0',inner=weeks())
s+=T(0,1075,'28 Dec → 6 Mar · 9 weeks + 5 days',40,'0',extra=SUB)
S.append(s)
# s1 test facts
s=T(0,240,'Know the <span class="m">maths</span> part',76)
s+=E('card',90,400,430,330,'w:44',inner='<div class="v y">44</div><div class="l">questions</div>')
s+=E('card',560,400,430,330,'w:70',inner='<div class="v y">70</div><div class="l">minutes</div>')
s+=E('ring',340,790,400,400,'w:95',inner='<div style="font-size:110px;line-height:1" class="m">95 s</div><div style="font-size:38px;color:#BFE9DF">each question</div>',extra='border-color:#3DDBB5')
S.append(s)
# s2 week 1 practice test sheet
s=T(0,230,'<span class="y">Week 1</span>: 1 full test',80)
s+=T(0,340,'Bluebook · free College Board app',44,'0.3',extra=SUB)
q=[('Q7 ✗','Linear equations'),('Q15 ✗','Percent'),('Q31 ✗','Circles')]
inner=''.join(f'<div class="q"><span style="color:#E5484D">{a}</span><span class="tg">{b}</span></div>' for a,b in q)
s+=E('sheet',130,470,820,380,'0.5',fx='up',inner='<div class="lab" style="padding-bottom:6px">WRONG QUESTIONS → TOPIC</div>'+inner,extra='height:auto')
s+=T(0,960,'Write the topic next to each one.',50,'w:wrong',fx='pop')
S.append(s)
# s3 weeks 2-7 topics
s=T(0,230,'<span class="y">Weeks 2–7</span>: 1 topic a week',72)
tp=['Linear equations','Percent','Circles','Quadratics','Ratios','Data + graphs']
for i,t_ in enumerate(tp):
    hl='background:rgba(255,122,61,.25);border-color:#FF7A3D' if i==0 else ''
    s+=E('tpc',150,360+i*112,780,96,'w:topic' if i<3 else 'w:weakest',fx='left',inner=f'<i>W{i+2}</i>{t_}',extra=hl)
s+=chip(540,1050,'Weakest first','w:weakest','#FF7A3D')
s+=chip(540,1150,'10 questions a day','w:10','#3DDBB5','#06141B')
S.append(s)
# s4 weeks 8-9 timed
s=T(0,230,'<span class="m">Weeks 8–9</span>: timed sets',76)
s+=E('ring',290,380,500,500,'0.3',inner='<div style="font-size:120px;line-height:1">22</div><div style="font-size:42px;color:#BFE9DF">questions</div><div style="font-size:84px;line-height:1.1" class="y">35 min</div>',extra='border-color:#3DDBB5')
s+=T(0,960,'= 1 real module',62,'w:module',fx='pop')
S.append(s)
# s5 last 5 days
s=T(0,230,'<span class="y">Last 5 days</span>',84)
s+=E('card',140,400,800,220,'0.3',fx='left',inner='<div style="font-size:64px;padding-top:40px">1 more full test</div><div class="l">in Bluebook</div>')
s+=E('card',140,670,800,220,'w:rest',fx='left',inner='<div style="font-size:64px;padding-top:40px">Then rest 🌙</div><div class="l">the night before</div>',extra='border-color:#FFC14D')
S.append(s)
# s6 register
s=T(0,230,'Don’t miss the <span class="r">deadline</span>',72)
s+=E('date',240,360,600,330,'w:register',inner='<div class="top">REGISTER BY</div><div class="big">20 FEB</div><div class="sm">8:59 am UAE time</div>')
s+=T(0,720,'(19 Feb, 11:59 pm US Eastern)',38,'w:859',extra=SUB)
s+=E('card',240,880,600,140,'w:scores',inner='<div style="font-size:54px;padding-top:24px">Scores: <span class="m">19 March</span></div>')
S.append(s)
# s7 CTA
s=T(0,230,'Not sure what to fix first?',66)
s+=E('card',110,360,860,330,'w:book',inner='<div style="font-size:70px;padding-top:26px;line-height:1.15" class="y">Free Maths Assessment</div><div class="l" style="padding-top:8px">BMI: Bureau of Math Investigation</div>',extra='border-color:#FFC14D')
s+=T(0,730,'One-on-one · Dubai centre or online',46,'w:one',extra=SUB)
s+='<div class="el c" data-at="w:whatsapp" data-fx="pop" style="left:170px;top:840px;width:740px;padding:24px;border-radius:999px;background:#25D366;color:#06141B;font-weight:700;font-size:50px">WhatsApp +971 58 579 1397</div>'
s+='<div class="el c" data-at="w:follow" data-fx="pop" style="left:240px;top:1000px;width:600px;padding:24px;border-radius:999px;background:linear-gradient(180deg,#FF7A3D,#EA4B0D);font-weight:700;font-size:44px;box-shadow:0 16px 40px rgba(0,0,0,.4)">+ Follow for more</div>'
s+=T(0,1150,'Math Quotient · Math is easy, Now!',36,'w:follow',extra=SUB)
S.append(s)
head=open('head2.html').read();tail=open('tail.html').read()
open('anim.html','w').write(head+''.join(f'<div class="sc" id="s{i}">{x}</div>\n' for i,x in enumerate(S))+tail)
