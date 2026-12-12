import json
ch=[[1.13,2.14],[2.83,3.96],[4.54,5.17],[5.67,6.51],[6.84,7.89],[8.16,8.89],[9.47,11.06],[11.67,12.45],[12.98,15.89],[16.33,19.70],[20.36,22.74],[23.11,24.25],[24.78,27.01],[27.52,29.04],[29.63,30.30],[30.57,32.05],[32.83,33.96],[34.84,36.93],[37.51,38.85],[39.25,40.9]]
tx=["Your child got this wrong.","But they knew how to solve it.","Here's the question.","Three school bags,","48 dirhams each.","How much in total?","Your child wrote 252.","Let's investigate.","252 divided by 3 is 84.","So the method was right. The child just copied 48 as 84.","In our BMI check, we call this CWV:","Copied a Wrong Value.","BMI means Bureau of Math Investigation.","The fix is one small habit.","Before you solve,","point at each number in the question.","Then check it on your page.","Want to know which of the 6 mistakes your child makes?","Book a Free Maths Assessment.","Message us on WhatsApp."]
assert len(ch)==len(tx)
def ts(x):
    h=int(x//3600);m=int(x%3600//60);s=x%60;return f"{h}:{m:02d}:{s:05.2f}"
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Poppins,70,&H0066D6FF,&H00FFFFFF,&H00261012,&H80000000,-1,0,0,0,100,100,0,0,1,6,2,2,60,60,380,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev=[]
for (a,b),s in zip(ch,tx):
    words=s.split(); W=[len(w.strip('.,:?'))+2 for w in words]; tot=sum(W)
    # groups of up to 3 words, split after punctuation
    groups=[];g=[]
    for i,w in enumerate(words):
        g.append(i)
        if len(g)==3 or w[-1] in '.,:?' and len(g)>=2: groups.append(g);g=[]
    if g: groups.append(g)
    t=a
    wt=[(b-a)*x/tot for x in W]
    for g in groups:
        g0=t; parts=[]
        for i in g:
            parts.append("{\\k%d}%s"%(round(wt[i]*100),words[i]))
        g1=g0+sum(wt[i] for i in g)
        ev.append(f"Dialogue: 0,{ts(g0)},{ts(g1+0.08)},Cap,,0,0,0,,"+" ".join(parts))
        t=g1
open('caps.ass','w').write(hdr+"\n".join(ev)+"\n");print(len(ev),'caption groups')
