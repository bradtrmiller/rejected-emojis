"""iOS-style face kit, v3. Colours and proportions measured from real iOS faces (study only, nothing copied).
Canvas 1000x1000, head centre 500,500 r 450. Every facial feature is 'pressed into' the skin by the en-filters."""
import math,os,base64
F={}; HERE=os.path.dirname(os.path.abspath(__file__))
def _g(i,*st,x=(0,0,0,1)): return f'<linearGradient id="{i}" x1="{x[0]}" y1="{x[1]}" x2="{x[2]}" y2="{x[3]}">'+''.join(f'<stop offset="{o}" stop-color="{c}"'+(f' stop-opacity="{a[0]}"' if a else '')+'/>' for o,c,*a in st)+'</linearGradient>'
def _r(i,*st,c=(.5,.5,.5),f=None): return f'<radialGradient id="{i}" cx="{c[0]}" cy="{c[1]}" r="{c[2]}"'+(f' fx="{f[0]}" fy="{f[1]}"' if f else '')+'>'+''.join(f'<stop offset="{o}" stop-color="{k}"'+(f' stop-opacity="{a[0]}"' if a else '')+'/>' for o,k,*a in st)+'</radialGradient>'
_U='filterUnits="userSpaceOnUse" x="-500" y="-500" width="2000" height="2000" color-interpolation-filters="sRGB"'
def en(i,dark,lip,w=9,lo=.85):
    """engraved: dark inner shadow (strongest along the top), bright lip under the bottom edge"""
    return f'''<filter id="{i}" {_U}><feGaussianBlur in="SourceAlpha" stdDeviation="{w}" result="b"/><feOffset in="b" dy="{w*1.25}" result="o"/><feComposite in="SourceAlpha" in2="o" operator="out" result="s"/><feComponentTransfer in="s" result="s1"><feFuncA type="linear" slope="1.5"/></feComponentTransfer><feFlood flood-color="{dark}"/><feComposite in2="s1" operator="in" result="top"/>
<feGaussianBlur in="SourceAlpha" stdDeviation="{w*.7}" result="c"/><feComposite in="SourceAlpha" in2="c" operator="out" result="e"/><feComponentTransfer in="e" result="e1"><feFuncA type="linear" slope="1.25"/></feComponentTransfer><feFlood flood-color="{dark}"/><feComposite in2="e1" operator="in" result="rim"/>
<feGaussianBlur in="SourceAlpha" stdDeviation="4" result="l"/><feOffset in="l" dy="8" result="l1"/><feFlood flood-color="{lip}" flood-opacity="{lo}"/><feComposite in2="l1" operator="in" result="lip"/><feMerge><feMergeNode in="lip"/><feMergeNode in="SourceGraphic"/><feMergeNode in="top"/><feMergeNode in="rim"/></feMerge></filter>'''
def relief(i,dark,w=14,o=.6,lo=.7,shadow=.35,sc='#7a3a00'):
    """raised: dark contour all round, sheen inset from the top edge, small shadow on the skin"""
    return f'''<filter id="{i}" {_U}><feGaussianBlur in="SourceAlpha" stdDeviation="{w*.5}" result="b"/><feComposite in="SourceAlpha" in2="b" operator="out" result="e"/><feComponentTransfer in="e" result="e1"><feFuncA type="linear" slope="{1.6*o}"/></feComponentTransfer><feFlood flood-color="{dark}"/><feComposite in2="e1" operator="in" result="rim"/>
<feGaussianBlur in="SourceAlpha" stdDeviation="{w*1.1}" result="b2"/><feOffset in="b2" dy="{-w*1.1}" result="o2"/><feComposite in="SourceAlpha" in2="o2" operator="out" result="s2"/><feFlood flood-color="{dark}" flood-opacity="{o}"/><feComposite in2="s2" operator="in" result="low"/>
<feMorphology in="SourceAlpha" operator="erode" radius="{w*.45}" result="er"/><feGaussianBlur in="er" stdDeviation="{w*.9}" result="eb"/><feOffset in="eb" dy="{w*1.5}" result="eo"/><feComposite in="er" in2="eo" operator="out" result="sh"/><feGaussianBlur in="sh" stdDeviation="{w*.18}" result="sb"/><feFlood flood-color="#fff" flood-opacity="{lo}"/><feComposite in2="sb" operator="in" result="sheen"/>
<feDropShadow in="SourceGraphic" dx="0" dy="7" stdDeviation="8" flood-color="{sc}" flood-opacity="{shadow}" result="d"/><feMerge><feMergeNode in="d"/><feMergeNode in="low"/><feMergeNode in="rim"/><feMergeNode in="sheen"/></feMerge></filter>'''
SKIN={'f':(('#fffde4','#fffbb8','#fff770','#ffe634','#ffd733','#ffc036','#fdac1b','#ee9a0e'),'#ef8300','#a94f00'),
      'fr':(('#ffe08a','#fed271','#fec05c','#fb9a38','#f9801f','#f96a18','#ee5409','#e23c02'),'#e63a02','#9c1c00'),
      'fg':(('#f3f8c8','#e3f0a2','#cbdc68','#b0c826','#9ab60c','#8cab00','#7c9f00','#6b9200'),'#5f8f00','#2f5a00')}
def skin(i):
    s,rim,low=SKIN[i]; off=(0,.1,.28,.47,.6,.76,.89,1)
    return _g(i,*zip(off,s))+_r(i+'_r',(0,rim,0),(.86,rim,0),(.925,rim,.34),(.965,rim,.86),(1,rim,1))+_r(i+'_g',(0,rim,0),(.60,rim,0),(.76,rim,.26),(.97,rim,.62),(1,rim,.7),c=(.5,.28,.73))+_r(i+'_l',(0,low,0),(.82,low,0),(.93,low,.26),(1,low,.82),c=(.5,.38,.63))
TK={'t':('#a66707','#4c1f00'),'r':('#6d2503','#350c00'),'g':('#357205','#143c00')}
DEFS='<defs>'+''.join(skin(k) for k in SKIN)+en('en','#4c1f00','#fff45c')+en('enr','#350c00','#ff9a4a',lo=.7)+en('eng','#143c00','#c8e04a',lo=.7)\
 +relief('rh','#a00006',20,.75,.8)+relief('rw','#5b6470',12,.4,.7)+relief('rk','#000000',14,.6,.6)+relief('rt','#0062c8',16,.62,.75,.22)+relief('rs','#a85400',13,.75,.9,.7)+relief('rp','#b01560',16,.6,.55)+relief('ry','#b85e00',18,.6,.55)+relief('rb','#00379c',16,.6,.6)+relief('rg','#0b5c1a',13,.6,.6)+relief('rn','#4a2400',14,.55,.45)+relief('rv','#3a0f86',14,.6,.6)+relief('rm','#4a5361',18,.5,.8)+relief('rc','#8c1717',26,.55,.35)\
 +_g('sheen',(0,'#fff',.92),(.55,'#fff',.25),(1,'#fff',0))+_g('h',(0,'#ff4338'),(.45,'#fb2420'),(1,'#ff3022'))+_g('w',(0,'#bdf0ff'),(.45,'#4fc0ff'),(1,'#0a8df5'))+_g('ws',(0,'#8ad4ff'),(.35,'#4aa6f2'),(1,'#1b6fdc'))\
 +_g('to',(0,'#e9327f'),(.35,'#ff62a5'),(1,'#ff7db4'))+_g('te',(0,'#dfe1e6'),(.3,'#ffffff'),(1,'#e6e8ec'))+_g('st',(0,'#fffef0'),(.5,'#ffeb86'),(.72,'#ffd23a'),(1,'#ffb01e'))+_g('k',(0,'#5b5f68'),(.45,'#1d1f23'),(1,'#0a0a0c'))+_g('s',(0,'#ffffff'),(.45,'#c3cad3'),(1,'#7f8a98'))\
 +_g('fl',(0,'#ff3b12'),(.55,'#ff7a12'),(1,'#ffd22e'))+_g('gn',(0,'#7be36a'),(1,'#1fae3a'))\
 +_r('ew',(0,'#fdfdfd'),(.62,'#f1f1f2'),(.86,'#dedfe0'),(.95,'#bcbdc0'),(1,'#8a8a8c'),c=(.5,.53,.52))\
 +_r('pu',(0,'#3a3a3d'),(.5,'#101012'),(1,'#000'),c=(.5,.8,.6))+_r('bl',(0,'#ff5a1e',.72),(.45,'#ff6a22',.45),(1,'#ff7a22',0))\
 +_r('gum',(0,'#ffe3ef'),(.4,'#ff9dc6'),(.8,'#f4569a'),(1,'#c92370'),c=(.42,.34,.72))+_r('earth',(0,'#7fc4ff'),(.45,'#2f7fe0'),(.85,'#0f3fa6'),(1,'#061f66'),c=(.42,.34,.72))\
 +'<filter id="b4"><feGaussianBlur stdDeviation="4"/></filter>'+''.join(f'<filter id="b{n}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="{n}"/></filter>' for n in(8,14,20,34))\
 +f'<filter id="sh" {_U}><feDropShadow dx="0" dy="9" stdDeviation="10" flood-color="#7a3a00" flood-opacity=".45"/></filter><filter id="hs" {_U}><feDropShadow dx="0" dy="6" stdDeviation="16" flood-color="#8a4300" flood-opacity=".6"/></filter>'\
 +'<clipPath id="fc"><circle cx="500" cy="500" r="450"/></clipPath><clipPath id="L"><rect x="-500" y="-500" width="1000" height="2000"/></clipPath><clipPath id="R"><rect x="500" y="-500" width="1000" height="2000"/></clipPath></defs>'
_t='t'
def pen(k):
    """which skin the features are pressed into: 't' yellow, 'r' red, 'g' green"""
    global _t; _t=k
def eng(inner): return f'<g fill="{TK[_t][0]}" filter="url(#{ {"t":"en","r":"enr","g":"eng"}[_t]})">{inner}</g>'
def g(s,t,x=''): return f'<g transform="{t}" {x}>{s}</g>'
def st(d,w=34,c='#5a2e0c',x=''): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
def bez(P,t):
    P=list(P)
    while len(P)>1: P=[(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t) for a,b in zip(P,P[1:])]
    return P[0]
def brush(P,w,e0=.18,e1=.18,p=1.7,bias=.5):
    """calligraphic stroke along a bezier: fat middle, tapered ends (e0,e1 = end thickness share)"""
    N=40; C=[bez(P,i/N) for i in range(N+1)]; up=[];dn=[]
    for i,(x,y) in enumerate(C):
        a,b=C[max(0,i-1)],C[min(N,i+1)]; l=math.hypot(b[0]-a[0],b[1]-a[1]) or 1; nx,ny=-(b[1]-a[1])/l,(b[0]-a[0])/l; t=i/N
        u=t/bias/2 if t<bias else 1-(1-t)/(1-bias)/2; e=e0 if t<bias else e1; k=w/2*(e+(1-e)*(1-abs(2*u-1)**p)); up.append((x+nx*k,y+ny*k)); dn.append((x-nx*k,y-ny*k))
    r0,r1=w/2*e0,w/2*e1; q=lambda L:'L'.join(f'{x:.1f} {y:.1f}' for x,y in L)
    return f'<path d="M{q(up)}A{r1:.1f} {r1:.1f} 0 0 0 {dn[-1][0]:.1f} {dn[-1][1]:.1f}L{q(dn[::-1])}A{r0:.1f} {r0:.1f} 0 0 0 {up[0][0]:.1f} {up[0][1]:.1f}Z"/>'
def mirx(P): return [(1000-x,y) for x,y in P]
def head(k='f'):
    return f'<circle cx="500" cy="500" r="450" fill="url(#{k})"/><g data-nofit="1" clip-path="url(#fc)"><ellipse cx="500" cy="262" rx="330" ry="190" fill="url(#sheen)" opacity=".45" filter="url(#b34)"/></g><circle cx="500" cy="500" r="450" fill="url(#{k}_g)"/><circle cx="500" cy="500" r="450" fill="url(#{k}_r)"/><circle cx="500" cy="500" r="450" fill="url(#{k}_l)"/>'
HEART='M0 86C-30 62-104 6-104-46C-104-86-76-108-48-108C-24-108-8-94 0-74C8-94 24-108 48-108C76-108 104-86 104-46C104 6 30 62 0 86Z'
HIN='M-90-44C-92-78-72-96-48-96C-22-96-6-78 0-52C6-78 22-96 48-96C72-96 92-78 90-44C60-26-60-26-90-44Z'
def hrt(x,y,s=1,r=0): return g(f'<g filter="url(#rh)"><path d="{HEART}" transform="scale({s})" fill="url(#h)"/></g><path d="{HIN}" transform="scale({s})" fill="url(#sheen)" opacity=".5"/>',f'translate({x} {y}) rotate({r})')
def star(x,y,r=90,k=.52,rot=0,fil='rs'):
    p=[(r if i%2==0 else r*k,math.pi*i/5+rot) for i in range(10)]; pts=' '.join(f'{x+a*math.sin(b):.1f},{y-a*math.cos(b):.1f}' for a,b in p)
    return f'<g filter="url(#{fil})"><polygon points="{pts}" fill="url(#st)" stroke="url(#st)" stroke-width="{r*.2}" stroke-linejoin="round"/></g>'
def flame(x,y,s=1): return g('<g filter="url(#sh)"><path d="M0 108C-66 108-92 58-80 10C-74-16-60-30-58-58C-40-46-30-28-28-8C-14-34-22-84 16-140C22-100 40-84 58-54C72-60 72-78 70-94C100-52 98-6 90 28C82 76 48 108 0 108Z" fill="url(#fl)"/></g><path d="M4 106C-38 106-52 74-42 42C-36 24-24 16-20-6C0 2 6 14 8 30C20 18 24 4 22-14C52 14 58 44 52 66C46 92 28 106 4 106Z" fill="#ffd43a"/><path d="M6 106C-16 106-26 88-20 70C-14 54-4 50 0 34C18 46 34 62 32 82C30 96 20 106 6 106Z" fill="#fffbd0"/>',f'translate({x} {y}) scale({s})')
DROP='M0-120C30-62 66-14 66 34A66 66 0 0 1-66 34C-66-14-30-62 0-120Z'
def tear(x,y,s=1,r=0): return g(f'<g filter="url(#rt)"><path d="{DROP}" transform="scale({s})" fill="url(#w)"/></g><g transform="scale({s})"><ellipse cx="2" cy="52" rx="40" ry="32" fill="#8fe6ff" opacity=".75" filter="url(#b14)"/><path d="M-10-72C-30-34-46-6-46 28C-46 38-32 38-31 26C-30 0-16-30-6-64C-4-74-6-80-10-72Z" fill="#fff" opacity=".85"/></g>',f'translate({x} {y}) rotate({r})')
def note(x,y,s=1,r=0,two=False,fil='rk',c='url(#k)'):
    a='<ellipse cx="-42" cy="74" rx="50" ry="37" transform="rotate(-22 -42 74)"/><path d="M-14-100H8V72H-14Z"/>'
    a+='<ellipse cx="92" cy="48" rx="50" ry="37" transform="rotate(-22 92 48)"/><path d="M120-126H142V46H120Z"/><path d="M-14-104L142-132V-78L-14-50Z"/>' if two else '<path d="M-14-108H8C12-64 88-52 70 34C62-6 34-22 8-26Z"/>'
    return g(f'<g filter="url(#{fil})"><g transform="scale({s})" fill="{c}">{a}</g></g>',f'translate({x} {y}) rotate({r})')
def _both(f): return f(-1)+f(1)
def eyes(k='dot',dx=145,y=408,s=1,look=(0,0),sides=(-1,1),ry=1):
    o=''
    for sd in sides:
        x=500+sd*dx
        if k=='dot': o+=eng(f'<ellipse cx="{x}" cy="{y}" rx="{50*s}" ry="{80*s*ry}"/>')
        if k=='happy': o+=eng(f'<path d="M{x-88*s} {y+48*s}C{x-84*s} {y-50*s} {x-46*s} {y-88*s} {x} {y-88*s}S{x+84*s} {y-50*s} {x+88*s} {y+48*s}C{x+86*s} {y+74*s} {x+56*s} {y+70*s} {x+52*s} {y+46*s}C{x+44*s} {y+4*s} {x+24*s} {y-14*s} {x} {y-14*s}S{x-44*s} {y+4*s} {x-52*s} {y+46*s}C{x-56*s} {y+70*s} {x-86*s} {y+74*s} {x-88*s} {y+48*s}Z"/>')
        if k=='closed': o+=eng(brush([(x-100*s,y-16*s),(x-54*s,y+66*s),(x+54*s,y+66*s),(x+100*s,y-16*s)],50*s,.35,.35))
        if k=='x': o+=eng(st(f'M{x-58*s} {y-58*s}L{x+58*s} {y+58*s}M{x+58*s} {y-58*s}L{x-58*s} {y+58*s}',44*s,TK[_t][0]))
        if k=='squint':
            q=lambda px,py:f'{x-sd*px*s:.1f} {y+py*s:.1f}'
            o+=eng(f'<path d="M{q(-92,-88)}C{q(-50,-74)} {q(30,-34)} {q(86,-14)}Q{q(104,0)} {q(86,14)}C{q(30,34)} {q(-50,74)} {q(-92,88)}Q{q(-108,88)} {q(-98,70)}C{q(-70,40)} {q(-34,16)} {q(-10,0)}C{q(-34,-16)} {q(-70,-40)} {q(-98,-70)}Q{q(-108,-88)} {q(-92,-88)}Z"/>')
        if k in('wide','cross','up','half'):
            r=142*s; lx,ly=look
            if k=='cross': lx,ly=-sd*62,10
            if k=='up': ly=-66
            o+=ball(x,y,r,lx*s,ly*s,56*s)
            if k=='half':
                i=f'lid{int(x)}_{int(y)}_{int(r)}'
                o+=f'<clipPath id="{i}"><circle cx="{x}" cy="{y}" r="{r+9}"/></clipPath><g data-nofit="1" clip-path="url(#{i})"><rect x="{x-r-20}" y="{y-r-30}" width="{2*r+40}" height="{r+30}" fill="url(#lid)"/><rect x="{x-r-20}" y="{y}" width="{2*r+40}" height="26" fill="#5c5f66" opacity=".35" filter="url(#b8)"/></g>'+eng(brush([(x-r-10,y+4),(x-r*.4,y-10),(x+r*.4,y-10),(x+r+10,y+4)],30*s,.5,.5))
        if k=='side': # smirk-type lidded eye: flat lid, pupil slid sideways
            d=look[0] or 1; q=lambda px,py:f'{x+d*px*s:.1f} {y+py*s:.1f}'
            o+=eng(f'<path d="M{q(-104,-26)}C{q(-40,-46)} {q(50,-46)} {q(98,-32)}C{q(112,-28)} {q(110,-10)} {q(98,-8)}C{q(100,44)} {q(66,60)} {q(38,58)}C{q(8,56)} {q(-10,34)} {q(-8,0)}C{q(-40,-4)} {q(-72,0)} {q(-100,2)}C{q(-118,0)} {q(-120,-22)} {q(-104,-26)}Z"/>')
        if k=='heart': o+=hrt(x+sd*42,y-6,1.38*s,sd*11)
        if k=='star': o+=star(x+sd*78,y-20,205*s,rot=sd*.2)
        if k=='flame': o+=flame(x+sd*20,y,1.3*s)
        if k=='shine': o+=shine(x,y,122*s)
    return o
def ball(x,y,r,lx=0,ly=0,pr=56,iris='url(#pu)'):
    return f'<circle cx="{x}" cy="{y}" r="{r+7}" fill="#a65d00" opacity=".55" filter="url(#b4)"/><circle cx="{x}" cy="{y+9}" r="{r+4}" fill="#fff36a" opacity=".6"  filter="url(#b4)"/><circle cx="{x}" cy="{y}" r="{r}" fill="url(#ew)"/><ellipse cx="{x}" cy="{y-r*.62}" rx="{r*.7}" ry="{r*.26}" fill="#77787c" opacity=".16" filter="url(#b8)"/><circle cx="{x+lx}" cy="{y+ly}" r="{pr}" fill="{iris}"/><circle cx="{x+lx+pr*.18}" cy="{y+ly-pr*.12}" r="{pr*.27}" fill="#fff"/>'
def shine(x,y,r):
    return f'<circle cx="{x}" cy="{y+12}" r="{r+6}" fill="#fff37a" opacity=".8" filter="url(#b8)"/><circle cx="{x}" cy="{y+7}" r="{r}" fill="#e8eaee"/><circle cx="{x}" cy="{y+7}" r="{r}" fill="none" stroke="#9aa0aa" stroke-width="5" opacity=".7"/><circle cx="{x}" cy="{y-4}" r="{r}" fill="#050506"/><ellipse cx="{x}" cy="{y+r*.62}" rx="{r*.62}" ry="{r*.24}" fill="#6d6d72" opacity=".75" filter="url(#b14)"/><ellipse cx="{x-r*.27}" cy="{y-r*.42}" rx="{r*.57}" ry="{r*.42}" fill="#fff" transform="rotate(-32 {x-r*.27} {y-r*.42})"/><ellipse cx="{x+r*.26}" cy="{y+r*.36}" rx="{r*.25}" ry="{r*.17}" fill="#fff" transform="rotate(-30 {x+r*.26} {y+r*.36})"/>'
def eye1(k,sd,**a): return eyes(k,sides=(sd,),**a)
def teeth(d,c,y0,y1,lines=()):
    """white bar with grey ends, clipped to outline d"""
    return f'<clipPath id="{c}"><path d="{d}"/></clipPath><g data-nofit="1" clip-path="url(#{c})"><path d="{d}" fill="url(#te)"/><g filter="url(#b8)"><path d="{d}" fill="none" stroke="#747a86" stroke-width="26" opacity=".75"/></g>{"".join(lines)}</g>'
_n=0
def grin(y=640,w=300,h=290,th=.42,fill=None):
    """big open iOS grin: top edge sags, brown inside, curved tooth bar"""
    global _n; _n+=1; a,b=500-w,500+w; sag=h*.15; f=fill or TK[_t][0]
    m=f'M{a} {y-6}C{a+w*.5} {y+sag} {b-w*.5} {y+sag} {b} {y-6}Q{b+22} {y-12} {b+18} {y+22}C{b-10} {y+h*.72} 500 {y+h*1.0} 500 {y+h*1.0}'
    m=f'M{a} {y-8}C{a+w*.55} {y+sag} {b-w*.55} {y+sag} {b} {y-8}Q{b+22} {y-10} {b+17} {y+26}C{b-6} {y+h*.66} {500+w*.52} {y+h} 500 {y+h}S{a+6} {y+h*.66} {a-17} {y+26}Q{a-22} {y-10} {a} {y-8}Z'
    k=w*.955; x0,x1=500-k,500+k; t=h*th
    te=f'M{x0} {y+8}C{x0+k*.55} {y+sag+14} {x1-k*.55} {y+sag+14} {x1} {y+8}Q{x1+4} {y+t*.55} {x1-w*.13} {y+t*.86}C{500+w*.4} {y+t+sag*.55} {500-w*.4} {y+t+sag*.55} {x0+w*.13} {y+t*.86}Q{x0-4} {y+t*.55} {x0} {y+8}Z'
    return eng(f'<path d="{m}" fill="{f}"/>'),te,f'tb{_n}'
def Grin(y=600,w=290,h=300,th=.42,lines=()): m,te,c=grin(y,w,h,th); return m+teeth(te,c,0,0,lines)
def Open(y=600,w=260,h=260): return grin(y,w,h)[0]
def wavy(y,w,n=3,amp=26,t=46):
    N=90; C=[(500-w+2*w*i/N,y-amp*math.sin(i/N*math.pi*2*n)) for i in range(N+1)]; return eng(st('M'+'L'.join(f'{x:.1f} {yy:.1f}' for x,yy in C),t,TK[_t][0]))
def zig(y,w,n=4,amp=30,t=44): return eng(st('M'+'L'.join(f'{500-w+2*w*i/(2*n):.1f} {y+(amp if i%2==0 else -amp)}' for i in range(2*n+1)),t,TK[_t][0]))
def mouth(k,y=700,w=200,t=None):
    a,b=500-w,500+w; T=t
    if k=='smile': return eng(brush([(a,y-46),(a+w*.42,y+66),(b-w*.42,y+66),(b,y-46)],T or 54,.34,.34))
    if k=='frown': return eng(brush([(a,y+56),(a+w*.42,y-56),(b-w*.42,y-56),(b,y+56)],T or 56,.34,.34))
    if k=='pout_o': return eng(f'<path d="M{a} {y+34}C{a} {y-50} {b} {y-50} {b} {y+34}C{b} {y+56} {b-w*.5} {y+30} 500 {y+30}S{a} {y+56} {a} {y+34}Z"/>')
    if k=='flat': return eng(f'<rect x="{a}" y="{y-(T or 50)/2}" width="{2*w}" height="{T or 50}" rx="{(T or 50)/2}"/>')
    if k=='skew': return eng(brush([(a,y+44),(500,y+20),(b,y-40)],T or 48,.6,.6))
    if k=='smirk': return eng(f'<path d="M{a} {y+52}C{500+w*.1} {y+58} {b-46} {y+30} {b-34} {y-44}Q{b-18} {y-70} {b} {y-40}C{b+6} {y+70} {500+w*.3} {y+104} {a} {y+100}Q{a-26} {y+76} {a} {y+52}Z"/>')
    if k=='o': return eng(f'<ellipse cx="500" cy="{y}" rx="{w}" ry="{w*1.28}"/>')
    if k=='teeth':
        global _n; _n+=1; h=T or 160; d=f'M{a+h*.42} {y-h/2}H{b-h*.42}Q{b} {y-h/2} {b} {y}T{b-h*.42} {y+h/2}H{a+h*.42}Q{a} {y+h/2} {a} {y}T{a+h*.42} {y-h/2}Z'; s=24
        D=f'M{a+h*.42} {y-h/2-s}H{b-h*.42}Q{b+s} {y-h/2-s} {b+s} {y}T{b-h*.42} {y+h/2+s}H{a+h*.42}Q{a-s} {y+h/2+s} {a-s} {y}T{a+h*.42} {y-h/2-s}Z'
        return eng(f'<path d="{D}"/>')+teeth(d,f'tt{_n}',0,0,[st(f'M{a} {y}H{b}'+''.join(f'M{500+w*q:.0f} {y-h}V{y+h}' for q in(-.62,-.22,.22,.62)),7,'#8f949e')])
    if k=='shout': return eng(f'<path d="M500 {y-150}C{b-10} {y-150} {b+4} {y-20} {b-4} {y+90}Q{b-14} {y+150} 500 {y+150}T{a+4} {y+90}C{a-4} {y-20} {a+10} {y-150} 500 {y-150}Z"/>')+teeth(f'M{a+42} {y-68}Q{a+60} {y-128} 500 {y-128}T{b-42} {y-68}Q500 {y-44} {a+42} {y-68}Z',_id(),0,0)
def _id(): global _n; _n+=1; return f'q{_n}'
def tongue(x,y,w=150,h=190,r=0): return g(f'<g filter="url(#rp)"><path d="M{-w/2} 0H{w/2}V{h-w*.52}C{w/2} {h+w*.06} {-w/2} {h+w*.06} {-w/2} {h-w*.52}Z" fill="url(#to)"/></g><path d="M0 6V{h*.62}" stroke="#c21c66" stroke-width="9" stroke-linecap="round" opacity=".7"/><path d="M{-w/2} 0H{w/2}V22H{-w/2}Z" fill="#7a0f3c" opacity=".55" filter="url(#b8)"/>',f'translate({x} {y}) rotate({r})')
def brows(k,y=250,s=1,sides=(-1,1),t=44):
    o=''
    P={'up':[(-120,34),(-70,-42),(40,-58),(104,2)],'sad':[(-122,52),(-30,40),(44,8),(80,-66)],'angry':[(-112,-22),(-46,-50),(40,-26),(92,66)],'flat':[(-112,6),(-40,-14),(40,-14),(112,2)]}
    for sd in sides:
        kk=k if isinstance(k,str) else k[0 if sd<0 else 1]
        # points are written for the LEFT brow (outer end first), then mirrored
        pts=[(500-190+px*s,y+py*s) for px,py in P[kk]]
        if sd>0: pts=mirx(pts)[::-1]
        o+=brush(pts,t*s,.28,.5) if sd<0 else brush(pts,t*s,.5,.28)
    return eng(o)
def blush(y=575,o=1,x=285,s=1): return f'<g data-nofit="1" clip-path="url(#fc)" opacity="{o}"><ellipse cx="{500-x}" cy="{y}" rx="{165*s}" ry="{125*s}" fill="url(#bl)"/><ellipse cx="{500+x}" cy="{y}" rx="{165*s}" ry="{125*s}" fill="url(#bl)"/></g>'
def streams(top,xs=((255,372),),bot=920):
    """crying streams falling from the eyes, clipped to the head"""
    o=''
    for x0,x1 in xs:
        for a,b in((x0,x1),(1000-x1,1000-x0)): o+=f'<rect x="{a}" y="{top}" width="{b-a}" height="{bot-top}" fill="url(#ws)"/><rect x="{a}" y="{top}" width="16" height="{bot-top}" fill="#0f5cc4" opacity=".7" filter="url(#b4)"/><rect x="{b-16}" y="{top}" width="16" height="{bot-top}" fill="#0f5cc4" opacity=".7" filter="url(#b4)"/><rect x="{(a+b)/2-8}" y="{top}" width="18" height="{bot-top}" fill="#d5f1ff" opacity=".6" filter="url(#b8)"/>'
    return f'<g data-nofit="1" clip-path="url(#fc)">{o}</g>'
_h={}
def hand(n,t,w=560):
    if n not in _h: _h[n]=base64.b64encode(open(f'{HERE}/hands/{n}.png','rb').read()).decode()
    return f'<g transform="{t}" filter="url(#hs)"><image href="data:image/png;base64,{_h[n]}" x="{-w/2}" y="{-w/2}" width="{w}" height="{w}"/></g>'
DEFS=DEFS.replace('</defs>',_g('lid',(0,'#fff27a'),(.5,'#ffe03a'),(1,'#f3b524'))+'</defs>')
# ---- layer names: each part remembers what it is, so the finished file has named layers
class Lab(str): lab='detail'
def lab(s,l): s=Lab(s); s.lab=l; return s
def _named(fn,l): return lambda *a,**k:lab(fn(*a,**k),l)
for _f,_l in dict(eyes='eyes',eye1='eye',mouth='mouth',grin='mouth',Grin='mouth',Open='mouth',wavy='mouth',zig='mouth',brows='eyebrows',blush='blush',tongue='tongue',tear='tear',streams='tears',hand='hand',hrt='heart',star='star',flame='flame',note='music-note').items():
    if _l=='mouth' and _f=='grin': continue
    globals()[_f]=_named(globals()[_f],_l)
_g0=g
def g(s,t,x=''): return lab(_g0(s,t,x),getattr(s,'lab','detail'))
def layers(parts):
    out=[]
    for p in parts:
        if not p: continue
        l=getattr(p,'lab','detail'); l='extras' if l=='detail' else l
        if out and out[-1][0]==l=='extras': out[-1][1]+=p
        else: out.append([l,str(p)])
    n={}; o=''
    for l,p in out: n[l]=n.get(l,0)+1; o+=f'<g id="{l}{"" if n[l]==1 else "-%d"%n[l]}">{p}</g>'
    return o
def face(name,*parts,head_='f',under='',scale=1,ty=0,tx=0):
    F[name]=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="1024" height="1024">{DEFS}<g transform="translate({500*(1-scale)+tx} {500*(1-scale)+ty}) scale({scale})">{layers([lab(under,"behind"),lab(head(head_),"head") if head_ else "",*parts])}</g></svg>'
def save(d='build/faces1'):
    os.makedirs(d,exist_ok=True)
    for n,s in F.items(): open(f'{d}/{n}.svg','w').write(s)
    print(len(F))
