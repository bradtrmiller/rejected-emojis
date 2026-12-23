"""Batch 2 vector symbols: calculator, card, note, codes, database, spinner, maths signs, half heart, infinity, diamonds, awareness ribbon."""
from shapes import *
import segno,random,colorsys as cs_
F.clear()
card=lambda x,y,w,h,r,c1='#ffffff',c2='#e9ebee',d='#8d95a0':f'<g filter="{rim(d,11,.7,.4)}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{lg(c1,c2)}"/></g>'
# calculator
def key(x,y,w,h,t,c1,c2,d,tc='#fff',fs=74): return f'<rect x="{x}" y="{y+9}" width="{w}" height="{h}" rx="26" fill="#000" opacity=".45" filter="{blur(6)}"/>'+panel(x,y,w,h,26,c1,c2,d,8,.7,.5)+f'<rect x="{x+10}" y="{y+7}" width="{w-20}" height="{h*.42:.0f}" rx="19" fill="{lg("#ffffff","#ffffff")}" opacity=".16"/><text x="{x+w/2}" y="{y+h/2+fs*.35}" font-family="Liberation Sans" font-weight="700" font-size="{fs}" fill="{tc}" text-anchor="middle">{t}</text>'
rows=[('AC','±','%','÷'),('7','8','9','×'),('4','5','6','−'),('1','2','3','+'),('0','.','=')]
ks=''
for r,row in enumerate(rows):
    x=196
    for t in row:
        w=300 if t=='0' else 140; op=t in '÷×−+='; top=r==0 and not op
        ks+=key(x,336+r*122,w,104,t,*(('#ffa62b','#f27c00','#a84a00') if op else ('#c3c8cf','#959ca6','#4a515c') if top else ('#5b6069','#3a3e45','#101114')),tc='#1b1c1f' if top else '#fff',fs=56 if t=='AC' else 74); x+=w+16
emo('calculator',panel(150,20,700,960,70,'#3b3e45','#1b1c20','#000',16),bev(150,20,700,960,70,.45),well(196,80,608,206,26,lg('#c9dcb4','#a9c191')),f'<text x="776" y="238" font-family="Liberation Mono" font-weight="700" font-size="150" fill="#1d2a16" text-anchor="end">1234</text><path d="M210 92H560L470 274H210Z" fill="#fff" opacity=".18"/>',ks)
# ace of spades
SP='M0-100C34-52 92-22 92 32C92 70 64 92 36 92C20 92 9 86 4 76C7 104 16 120 32 132H-32C-16 120-7 104-4 76C-9 86-20 92-36 92C-64 92-92 70-92 32C-92-22-34-52 0-100Z'
pip=lambda x,y,s,a=0:f'<path d="{SP}" fill="{lg("#3a3c42","#08080a")}" transform="translate({x} {y}) rotate({a}) scale({s})"/>'
cn=lambda a:G(f'<text x="246" y="170" font-family="Liberation Serif" font-weight="700" font-size="150" fill="#101114" text-anchor="middle">A</text>'+pip(246,236,.42),f'rotate({a} 500 500)')
emo('ace-of-spades',card(160,20,680,960,60),bev(160,20,680,960,60,.9),cn(0),cn(180),pip(500,480,2.0),f'<path d="M404 440C420 400 460 372 490 330C478 392 430 420 420 476C410 486 398 470 404 440Z" fill="#fff" opacity=".28" filter="{blur(5)}"/>')
# sticky note
emo('sticky-note',f'<g filter="{rim("#c98a00",10,.55,.4)}"><path d="M60 60H940V660Q900 860 700 940H60Z" fill="{lg("#ffe45c","#ffd42a","#fbc51a")}"/></g>',f'<path d="M60 60H940V130H60Z" fill="#e0a400" opacity=".22"/>',
 clip('M60 60H940V660Q900 860 700 940H60Z',f'<path d="M640 960Q760 880 740 690Q860 710 960 620V960Z" fill="#8a5a00" opacity=".45" filter="{blur(22)}"/>'),f'<path d="M700 940Q760 850 744 704Q880 716 940 660Q900 860 700 940Z" fill="{lg("#fff3a8","#ffdf55","#e9b010",a=50)}"/><path d="M744 704Q880 716 940 660" fill="none" stroke="#fff" stroke-width="6" opacity=".7"/>',
 *[f'<path d="M170 {y}Q{(170+x)/2} {y-8} {x} {y+3}" fill="none" stroke="#7a5200" stroke-width="24" stroke-linecap="round" opacity=".75"/>' for y,x in((280,800),(410,740),(540,790),(670,520))])
# codes
def dots(M,x,y,s,c='#141416'): return f'<path fill="{c}" shape-rendering="crispEdges" d="'+''.join(f'M{x+i*s:.2f} {y+j*s:.2f}h{s:.2f}v{s:.2f}h-{s:.2f}Z' for j,row in enumerate(M) for i,v in enumerate(row) if v)+'"/>'
q=[list(r) for r in segno.make('HELLO',error='m',micro=False).matrix]; n=len(q)
emo('qr-code',card(30,30,940,940,90),bev(30,30,940,940,90,.9),dots(q,125,125,750/n))
rd=random.Random(7); m=22; D=[[1 if i==0 or j==m-1 else (j+1)%2 if i==m-1 else (i+1)%2 if j==0 else int(rd.random()<.5) for i in range(m)] for j in range(m)]
emo('2d-barcode',card(30,30,940,940,90),bev(30,30,940,940,90,.9),dots(D,125,125,750/m))
# database
def drum(y): return f'<g filter="{rim("#2f3947",13,.75,.45)}"><path d="M110 {y}V{y+190}C110 {y+262} 890 {y+262} 890 {y+190}V{y}Z" fill="{lg("#8b97a6","#eef2f6","#c3ccd6","#7a8695",a=0)}"/><ellipse cx="500" cy="{y}" rx="390" ry="92" fill="{lg("#ffffff","#c4ccd6")}"/></g>'+f'<ellipse cx="500" cy="{y+4}" rx="350" ry="74" fill="{lg("#aab4c0","#dfe5eb")}" opacity=".7"/>'+''.join(f'<circle cx="{x}" cy="{y+168+dy}" r="21" fill="{lg(a,b)}" stroke="#2f3947" stroke-width="5" stroke-opacity=".5"/><circle cx="{x-6}" cy="{y+161+dy}" r="6" fill="#fff" opacity=".8"/>' for x,dy,a,b in((250,-9,'#7dff8e','#1fae3a'),(320,0,'#7ec8ff','#1f7fe0')))
emo('database',drum(690),drum(410),drum(130))
# spinner
emo('loading-spinner',*[f'<g transform="rotate({k*30} 500 500)" opacity="{1-.072*k if k<11 else .2:.3f}"><g filter="{rim("#2f343c",9,.6,.4)}"><rect x="450" y="40" width="100" height="270" rx="50" fill="{lg("#9aa1ab","#6b727d")}"/></g></g>' for k in range(0,-12,-1) for k in[-k]][::-1])
F['loading-spinner']=''.join(f'<g transform="rotate({-k*30} 500 500)" opacity="{max(.18,1-.085*k):.3f}"><g filter="{rim("#2f343c",9,.6,.4)}"><rect x="450" y="40" width="100" height="270" rx="50" fill="{lg("#8d949e","#5f6670")}"/></g></g>' for k in range(12))
# maths signs, plain charcoal like the iOS + and x
ink=lambda d:gem(d,'#3f4248','#0c0d0f','#55585f',o=.42,y0=120,y1=620,w=14,bot=.35,ro=.7)
emo('not-equal-sign',ink('M112 270H560L640 96Q660 56 704 74L760 98Q802 118 784 160L734 270H888Q930 270 930 312V368Q930 410 888 410H670L588 590H888Q930 590 930 632V688Q930 730 888 730H524L440 914Q420 956 376 936L322 912Q280 892 298 850L354 730H112Q70 730 70 688V632Q70 590 112 590H418L500 410H112Q70 410 70 368V312Q70 270 112 270Z'))
emo('heavy-greater-than-sign',ink('M196 96L848 424Q900 450 900 500Q900 550 848 576L196 904Q150 926 126 880L98 826Q76 780 120 756L616 500L120 244Q76 220 98 174L126 120Q150 74 196 96Z'))
emo('left-half-heart',gem('M500 925C455 885 60 640 60 345C60 185 170 85 300 85C400 85 470 145 500 225Z',ug('#fb2019','#ff3b28',200,900),'#a10408',o=.82))
# rainbow infinity
N=360; pt=lambda t:(500+470*math.cos(t)/(1+math.sin(t)**2)*.86,500+470*1.22*math.sin(t)*math.cos(t)/(1+math.sin(t)**2)*.86)
def inf(w,f,t0=0,t1=2*math.pi,n=N):
    o=''
    for i in range(n):
        a,b=t0+(t1-t0)*i/n,t0+(t1-t0)*(i+1.7)/n; (x,y),(X,Y)=pt(a),pt(b); o+=f'<path d="M{x:.1f} {y:.1f}L{X:.1f} {Y:.1f}" stroke="{f(a)}" stroke-width="{w}" stroke-linecap="butt"/>'
    return o
def hue(t):
    k=['#ff3b30','#ff9500','#ffd60a','#34c759','#12b8c4','#0a84ff','#8944d8','#ff3b8a']; u=(t/(2*math.pi)%1)*len(k); i=int(u); f=u-i; a,b=rgb(k[i%len(k)]),rgb(k[(i+1)%len(k)]); return hx([p+(q-p)*f for p,q in zip(a,b)])
path='M'+'L'.join('%.1f %.1f'%pt(2*math.pi*i/N) for i in range(N))+'Z'; over='M'+'L'.join('%.1f %.1f'%pt(math.pi/2-.42+.84*i/60) for i in range(61))
sheen=f'<path d="{path}" fill="none" stroke="#fff" stroke-width="30" opacity=".42" transform="translate(-10 -24)" filter="{blur(9)}"/>'
emo('rainbow-infinity',f'<g filter="{rim("#3b1a5a",17,.55,.35)}">{inf(132,hue)}</g>'+sheen+f'<path d="{over}" fill="none" stroke="#000" stroke-width="140" opacity=".34" filter="{blur(13)}"/><g mask="url(#om)"><g filter="{rim("#3b1a5a",17,.55,.35)}">{inf(132,hue,math.pi/2-.95,math.pi/2+.95,130)}</g></g><mask id="om" maskUnits="userSpaceOnUse" x="0" y="0" width="1000" height="1000"><path d="{over}" fill="none" stroke="#fff" stroke-width="190" filter="{blur(9)}"/></mask><path d="{over}" fill="none" stroke="#fff" stroke-width="30" opacity=".42" transform="translate(-10 -24)" filter="{blur(9)}"/>')
# black + white diamond pair
dia='M488 32Q500 22 512 32L968 488Q978 500 968 512L512 968Q500 978 488 968L32 512Q22 500 32 488Z'
bd=gem(dia,ug('#1f2023','#060607',30,970),'#000000',o=.62,y0=80,y1=520,ins='insq',w=12,bot=.2,ro=.7); wd=gem(dia,ug('#ffffff','#d9dbdf',30,970),'#7d828b','#e9eaed',.9,y0=80,y1=520,ins='insq',w=16,bot=.4,ro=.75)
emo('large-black-and-white-diamonds',G(bd,'translate(0 260) scale(.48)'),G(wd,'translate(520 260) scale(.48)'))
# awareness ribbon
rb=lambda a,b,d:f'<g filter="{rim("#7a0008",15,.75,.45)}"><path d="{d}" fill="{lg(a,b)}"/></g>'
b1='M380 60C300 140 330 270 400 400L690 930Q700 948 720 938L828 880Q846 868 836 850L560 380C490 260 500 170 500 60Q440 20 380 60Z'; b2='M620 60C700 140 670 270 600 400L310 930Q300 948 280 938L172 880Q154 868 164 850L440 380C510 260 500 170 500 60Q560 20 620 60Z'
emo('red-awareness-ribbon',rb('#c3000e','#ec1c24',b1),clip(b1,f'<path d="M560 330L330 800" stroke="#4a0006" stroke-width="150" opacity=".4" filter="{blur(20)}"/>'),rb('#ff3b3f','#dc0f1c',b2),clip(b2,f'<path d="M618 110C660 190 620 290 560 400L280 900" fill="none" stroke="#fff" stroke-width="26" opacity=".45" filter="{blur(9)}"/>'),f'<path d="M386 66Q440 30 500 62Q560 30 614 66Q560 96 500 88Q440 96 386 66Z" fill="#8a0008" opacity=".55" filter="{blur(6)}"/>')
save('build/shapes2')
