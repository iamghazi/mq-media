# Christmas art as inline SVG strings (shared by the Reel and the carousel cover)
import random
def tree_svg(w=420, seed=3):
    h=int(w*1.45); r=random.Random(seed); cx=w/2
    tiers=[(0.10,0.42,0.30),(0.28,0.62,0.40),(0.46,0.84,0.50)]  # top y, bottom y, half width (fractions)
    g=''
    for k,(t,b,hw) in enumerate(tiers):
        g+=f'<path d="M{cx:.0f} {t*h:.0f} Q{cx+hw*w*0.35:.0f} {(t+b)/2*h:.0f} {cx+hw*w:.0f} {b*h:.0f} Q{cx:.0f} {(b+0.04)*h:.0f} {cx-hw*w:.0f} {b*h:.0f} Q{cx-hw*w*0.35:.0f} {(t+b)/2*h:.0f} {cx:.0f} {t*h:.0f}Z" fill="url(#tg{seed})"/>'
        g+=f'<path d="M{cx-hw*w*0.8:.0f} {(b-0.03)*h:.0f} Q{cx:.0f} {(b+0.03)*h:.0f} {cx+hw*w*0.8:.0f} {(b-0.07)*h:.0f}" stroke="#FFD66B" stroke-width="{w*0.012:.1f}" fill="none" stroke-dasharray="{w*0.02:.0f} {w*0.018:.0f}"/>'
    trunk=f'<rect x="{cx-w*0.07:.0f}" y="{0.86*h:.0f}" width="{w*0.14:.0f}" height="{0.12*h:.0f}" rx="6" fill="#7A4A26"/>'
    balls=''
    cols=['#E5484D','#FFD66B','#5AB0FF','#FFFFFF','#FF8A4C']
    for k,(t,b,hw) in enumerate(tiers):
        for j in range(3+k):
            yy=(t+(b-t)*r.uniform(0.45,0.92)); spread=hw*(yy-t)/(b-t)*0.9
            xx=cx+r.uniform(-spread,spread)*w; rr=w*r.uniform(0.028,0.04)
            balls+=f'<circle cx="{xx:.0f}" cy="{yy*h:.0f}" r="{rr:.1f}" fill="{cols[(j+k)%5]}"/><circle cx="{xx-rr*0.35:.0f}" cy="{yy*h-rr*0.35:.0f}" r="{rr*0.3:.1f}" fill="#fff" opacity=".6"/>'
    s=w*0.085; star=' '.join(f'{cx+(s if i%2==0 else s*0.45)*__import__("math").sin(i*3.14159/5):.1f},{0.10*h-s*0.2-(s if i%2==0 else s*0.45)*__import__("math").cos(i*3.14159/5):.1f}' for i in range(10))
    star=f'<polygon points="{star}" fill="#FFD66B" style="filter:drop-shadow(0 0 {w*0.04:.0f}px #FFD66B)"/>'
    defs=f'<defs><linearGradient id="tg{seed}" x1="0" x2="1"><stop offset="0" stop-color="#1F7A45"/><stop offset=".55" stop-color="#2FA35C"/><stop offset="1" stop-color="#16603A"/></linearGradient></defs>'
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="overflow:visible;filter:drop-shadow(0 20px 30px rgba(0,0,0,.45))">{defs}{trunk}{g}{balls}{star}</svg>', h
def gift_svg(w=200, h=None, box='#E5484D', rib='#FFD66B', tag=None, dark=None):
    h=h or int(w*0.9); lid=h*0.24; bw=w*0.16
    dark=dark or 'rgba(0,0,0,.18)'
    s=f'<rect x="{w*0.04:.0f}" y="{lid:.0f}" width="{w*0.92:.0f}" height="{h-lid:.0f}" rx="10" fill="{box}"/>'
    s+=f'<rect x="{w*0.04:.0f}" y="{lid:.0f}" width="{w*0.92:.0f}" height="{(h-lid)*0.14:.0f}" fill="{dark}"/>'
    s+=f'<rect x="0" y="{lid*0.25:.0f}" width="{w}" height="{lid*0.9:.0f}" rx="10" fill="{box}" stroke="{dark}" stroke-width="3"/>'
    s+=f'<rect x="{w/2-bw/2:.0f}" y="{lid*0.25:.0f}" width="{bw:.0f}" height="{h-lid*0.25:.0f}" fill="{rib}"/>'
    # bow
    s+=f'<path d="M{w/2:.0f} {lid*0.3:.0f} C{w*0.10:.0f} {-lid*2.0:.0f} {-w*0.02:.0f} {lid*0.1:.0f} {w/2:.0f} {lid*0.3:.0f}Z" fill="{rib}" stroke="{dark}" stroke-width="3"/>'
    s+=f'<path d="M{w/2:.0f} {lid*0.3:.0f} C{w*0.90:.0f} {-lid*2.0:.0f} {w*1.02:.0f} {lid*0.1:.0f} {w/2:.0f} {lid*0.3:.0f}Z" fill="{rib}" stroke="{dark}" stroke-width="3"/>'
    s+=f'<path d="M{w/2-6:.0f} {lid*0.35:.0f} L{w*0.30:.0f} {lid*1.15:.0f} L{w*0.38:.0f} {lid*1.05:.0f}Z M{w/2+6:.0f} {lid*0.35:.0f} L{w*0.70:.0f} {lid*1.15:.0f} L{w*0.62:.0f} {lid*1.05:.0f}Z" fill="{rib}" stroke="{dark}" stroke-width="2"/>'
    s+=f'<circle cx="{w/2:.0f}" cy="{lid*0.3:.0f}" r="{w*0.06:.0f}" fill="{rib}" stroke="{dark}" stroke-width="3"/>'
    if tag:
        tw=max(w*0.7,len(tag)*w*0.14+34); tx=w*0.58-tw/2; ty=lid+(h-lid)*0.38
        s+=f'<line x1="{w/2+bw/2:.0f}" y1="{lid:.0f}" x2="{tx+18:.0f}" y2="{ty+18:.0f}" stroke="#FFF8EC" stroke-width="3"/>'
        s+=f'<g transform="rotate(-6 {tx+tw/2:.0f} {ty:.0f})"><rect x="{tx:.0f}" y="{ty:.0f}" width="{tw:.0f}" height="{w*0.32:.0f}" rx="10" fill="#FFF8EC"/><circle cx="{tx+18:.0f}" cy="{ty+18:.0f}" r="6" fill="{box}"/>'
        s+=f'<text x="{tx+tw/2+12:.0f}" y="{ty+w*0.23:.0f}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="{w*0.19:.0f}" fill="#1B3D2B">{tag}</text></g>'
    return f'<svg width="{w}" height="{h}" viewBox="0 {-lid*1.3:.0f} {w} {h+lid*1.3:.0f}" style="overflow:visible;filter:drop-shadow(0 16px 24px rgba(0,0,0,.45))">{s}</svg>'
def bauble_svg(d, col, label='', string=60):
    return (f'<svg width="{d}" height="{d+string+20}" viewBox="0 0 {d} {d+string+20}" style="overflow:visible;filter:drop-shadow(0 14px 20px rgba(0,0,0,.45))">'
      f'<line x1="{d/2}" y1="0" x2="{d/2}" y2="{string}" stroke="#FFD66B" stroke-width="3"/>'
      f'<rect x="{d/2-d*0.1}" y="{string}" width="{d*0.2}" height="22" rx="4" fill="#C9A227"/>'
      f'<circle cx="{d/2}" cy="{string+20+d/2}" r="{d/2}" fill="{col}"/><circle cx="{d*0.27}" cy="{string+20+d*0.24}" r="{d*0.07}" fill="#fff" opacity=".55"/>'
      f'<text x="{d/2}" y="{string+20+d/2+d*0.09}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="{d*0.24}" fill="#fff">{label}</text></svg>')
def garland(x0=280,x1=800,seed=2):
    r=random.Random(seed); s=''
    cols=['#E5484D','#FFD66B','#5AB0FF','#FFFFFF']
    n=8
    for i in range(n):
        x=x0+(x1-x0)*i/(n-1); L=r.randint(14,70); d=r.randint(30,42)
        s+=f'<div style="position:absolute;left:{x-d/2:.0f}px;top:0">{bauble_svg(d,cols[i%4],"",L)}</div>'
    return s
