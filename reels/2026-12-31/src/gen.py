def T(x,y,txt,size,at='0',fx='up',w=1080,extra=''):
    return f'<div class="el h c" data-at="{at}" data-fx="{fx}" style="left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;{extra}">{txt}</div>'
def E(cls,x,y,w,h,at,fx='pop',inner='',extra=''):
    return f'<div class="el {cls}" data-at="{at}" data-fx="{fx}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}">{inner}</div>'
def chip(x,y,txt,at,bg='#E5484D',col='#fff',fx='pop'):
    return f'<div class="el chip" data-at="{at}" data-fx="{fx}" style="left:{x}px;top:{y}px;background:{bg};color:{col}">{txt}</div>'
SUB='font-weight:600;color:#C9C3F0'
PERSON='<svg width="120" height="170" viewBox="0 0 120 170"><circle cx="60" cy="30" r="26" fill="#FFD66B"/><path d="M20 170 L28 80 Q60 60 92 80 L100 170 Z" fill="#FFD66B"/></svg>'
S=[]
# s0 hook
s=T(0,215,'Flash, then <span class="y">bang</span>',84)
s+=T(0,320,'<span class="y">3 seconds</span> later?',84)
s+=T(0,425,"You're about <span class=\"y\">1 km</span> away.",72)
s+=E('',70,1110,120,170,'0',inner=PERSON)
s+=E('',200,1188,640,0,'0',extra='border-top:6px dashed #FFD66B')
s+=chip(520,1205,'≈ 1 km','0','#FFD66B','#141246')
s+=chip(180,1010,'⏱ 3 s','0','#7FC8FF','#141246')
s+=chip(850,560,'FLASH','0','#FFFFFF','#141246')
S.append(s)
# s1 light
s=T(0,230,'<span class="y">Light</span> is very fast',80)
s+=E('card',90,400,900,360,'0.2',inner='')
s+=T(90,440,'about',44,'w:about',w=900,extra=SUB)
s+=T(90,500,'<span class="y">300,000 km</span>',100,'w:300000',fx='pop',w=900)
s+=T(90,640,'in 1 second',52,'w:second',w=900)
s+=E('barbox',140,820,800,90,'w:second',fx='up',inner='<div class="fill" style="width:100%;background:linear-gradient(90deg,#FFD66B,#FFF3C4)"></div>')
s+=T(140,830,'⚡ light: there at once',44,'w:second',w=800,extra='color:#141246')
s+=T(0,960,'You see the flash <span class="g">at once ✓</span>',56,'w:flash',fx='pop')
S.append(s)
# s2 sound
s=T(0,230,'<span style="color:#7FC8FF">Sound</span> is much slower',80)
s+=E('card',90,400,900,360,'0.2')
s+=T(90,440,'about',44,'w:about',w=900,extra=SUB)
s+=T(90,500,'<span style="color:#7FC8FF">343 m</span>',100,'w:343',fx='pop',w=900)
s+=T(90,640,'in 1 second',52,'w:second',w=900)
s+=E('barbox',140,820,800,90,'0.3',fx='up',inner='<div class="fill" style="width:100%;background:linear-gradient(90deg,#FFD66B,#FFF3C4)"></div>')
s+=T(140,830,'⚡ light',44,'0.3',w=800,extra='color:#141246')
s+=E('barbox',140,940,800,90,'w:343',fx='up',inner='<div class="fill" style="width:12%;background:#7FC8FF"></div>')
s+=T(270,950,'🔊 sound: slow',44,'w:343',w=500,extra='text-align:left')
S.append(s)
# s3 3 x 343
s=T(0,230,'<span class="y">3 seconds</span> of sound',80)
s+=E('box3',90,400,900,170,'w:3',fx='up',inner='<div>343<small>1st second</small></div><div>343<small>2nd second</small></div><div>343<small>3rd second</small></div>')
s+=T(0,640,'3 × 343 = <span class="y">1,029 m</span>',84,'w:1029',fx='pop')
s+=T(0,780,'≈ <span class="y">1 km</span>',110,'w:kilometre',fx='pop')
S.append(s)
# s4 rule
s=T(0,230,'The rule',84)
s+=E('card',90,370,900,250,'w:count',inner='')
s+=T(90,400,'seconds from flash to bang',46,'w:count',w=900,extra=SUB)
s+=T(90,470,'<span class="y">÷ 3</span> = km away',92,'w:divide',fx='pop',w=900)
s+=E('card rw',140,690,800,130,'w:6',fx='left',inner='<div>3 s</div><div class="y">≈ 1 km</div>')
s+=E('card rw',140,850,800,130,'w:6',fx='left',inner='<div>6 s</div><div class="y">≈ 2 km</div>')
s+=T(0,1020,'Light ≈ at once. Sound ≈ 1 km in 3 s.',44,'w:kilometres#2',extra=SUB)
S.append(s)
# s5 end
s=T(0,226,'Try it <span class="y">tonight</span>',80)
s+='<div class="el card" data-at="0.05" data-fx="pop" style="left:110px;top:360px;width:860px;height:500px"></div>'
s+=chip(540,385,'GRADE 6','0.05','#FFD66B','#141246')
s+=T(110,500,'You count <span class="y">9 seconds</span>',70,'w:count',w=860)
s+=T(110,640,'About how far away?',62,'w:far',fx='pop',w=860)
s+=T(110,740,'___ km',62,'w:far',fx='pop',w=860,extra='color:#7FC8FF')
s+=T(0,920,'Comment your answer 👇',54,'w:comment')
s+='<div class="el c" data-at="w:follow" data-fx="pop" style="left:210px;top:1030px;width:660px;padding:24px;border-radius:999px;background:linear-gradient(180deg,#FF7A3D,#EA4B0D);font-weight:700;font-size:44px;box-shadow:0 16px 40px rgba(0,0,0,.4)">+ Follow for more</div>'
s+=T(0,1160,'Happy New Year! 🎆',52,'w:happy',fx='pop',extra='color:#FFD66B')
S.append(s)
head=open('head.html').read();tail=open('tail.html').read()
open('anim.html','w').write(head+''.join(f'<div class="sc" id="s{i}">{x}</div>\n' for i,x in enumerate(S))+tail)
