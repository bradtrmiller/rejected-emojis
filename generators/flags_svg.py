"""Editable SVG versions of the waving flags. Every shape is its own named object; folds are separate layers. No filters.
Shapes are lists of parametric pieces in flag space (u 0..1.5, v 0..1), bent along the wave as smooth beziers."""
import numpy as np,os,sys
from math import *
X0,X1=30.,970.; HH=(X1-X0)*.665
wave=lambda t:26*sin(t*2*pi*1.05+.35)
def W(p): t=p[0]/1.5; return np.array([X0+t*(X1-X0),(1000-HH)/2+wave(t)+p[1]*HH])
def bez(f,n,first):
    o=''; e=1e-4
    for i in range(n):
        a,b=i/n,(i+1)/n; p,q=W(f(a)),W(f(b)); d0=(W(f(a+e))-p)/e/n/3; d1=(q-W(f(b-e)))/e/n/3; c,k=p+d0,q-d1
        if first and i==0: o+='M%.1f %.1f'%tuple(p)
        o+='C%.1f %.1f %.1f %.1f %.1f %.1f'%(*c,*k,*q)
    return o
def line(a,b): return (lambda s:(a[0]+(b[0]-a[0])*s,a[1]+(b[1]-a[1])*s)),max(1,ceil(abs(b[0]-a[0])/.26))
def arc(x,y,rx,ry,a,b): return (lambda s:(x+rx*cos(a+(b-a)*s),y+ry*sin(a+(b-a)*s))),max(1,ceil(abs(b-a)/(pi/4)))
def cub(a,b,c,d): a,b,c,d=map(np.array,(a,b,c,d)); return (lambda s:tuple(a*(1-s)**3+3*b*s*(1-s)**2+3*c*s*s*(1-s)+d*s**3)),1
def path(*ps): return ''.join(bez(f,n,i==0) for i,(f,n) in enumerate(ps))+'Z'
def poly(*v): return path(*[line(v[i],v[(i+1)%len(v)]) for i in range(len(v))])
rect=lambda a,b,c,d:poly((a,b),(c,b),(c,d),(a,d))
circle=lambda x,y,r:path(arc(x,y,r,r,0,2*pi))
ring=lambda x,y,r,w:circle(x,y,r+w)+path(arc(x,y,r-w,r-w,2*pi,0))
def sector(x,y,r,w,a,b): p=lambda q,t:(x+q*cos(t),y+q*sin(t)); return path(arc(x,y,r+w,r+w,a,b),line(p(r+w,b),p(r-w,b)),arc(x,y,r-w,r-w,b,a),line(p(r-w,a),p(r+w,a)))
def star(x,y,r,n=5,k=.382): return poly(*[(x+(r if i%2==0 else r*k)*sin(pi*i/n),y-(r if i%2==0 else r*k)*cos(pi*i/n)) for i in range(2*n)])
def stripes(*cs,w=None):
    w=w or [1]*len(cs); e=np.cumsum([0]+list(w))/sum(w); return [('stripe %d'%(i+1),rect(0,e[i],1.5,min(1,e[i+1]+(.004 if i<len(cs)-1 else 0))),c) for i,c in enumerate(cs)][::-1]
bg=lambda c:('background',rect(0,0,1.5,1),c)
def halfplane(P,n,c,s):
    o=[]
    for i in range(len(P)):
        a,b=np.array(P[i]),np.array(P[(i+1)%len(P)]); da,db=s*(a@n-c),s*(b@n-c)
        if da>=0: o.append(tuple(a))
        if da*db<0: o.append(tuple(a+(b-a)*da/(da-db)))
    return o
A={}
A['asexual-flag']=stripes('#141416','#a5a5a5','#ffffff','#8a1f8f'); A['bisexual-flag']=stripes('#d60a70','#9b4f96','#0038a8',w=(2,1,2)); A['transgender-flag']=stripes('#5bcefa','#f5a9b8','#ffffff','#f5a9b8','#5bcefa'); A['pan-african-flag']=stripes('#e31b23','#161616','#00853f'); A['catalonia-flag']=stripes(*(['#fcdd09','#da121a']*4+['#fcdd09'])); A['red-flag']=[bg('#e3121b')]; A['water-safety-flag']=stripes('#e8141c','#ffd400')
A['aboriginal-flag']=stripes('#161616','#cc142b')+[('sun',circle(.75,.5,.25),'#ffd800')]
k=.043*hypot(1,1.5)
A['basque-flag']=[bg('#d52b1e'),('green diagonal 1',poly((0,0),(k,0),(1.5,1-k/1.5),(1.5,1),(1.5-k,1),(0,k/1.5)),'#009b48'),('green diagonal 2',poly((1.5,0),(1.5,k/1.5),(k,1),(0,1),(0,1-k/1.5),(1.5-k,0)),'#009b48'),('white cross upright',rect(.707,0,.793,1),'#ffffff'),('white cross bar',rect(0,.457,1.5,.543),'#ffffff')]
A['esperanto-flag']=[bg('#009a4e'),('white square',rect(0,0,.5,.5),'#ffffff'),('star',star(.25,.26,.19),'#009a4e')]
g=asin(.034/.205); N=[bg('#004990')]+[('ring part %d'%(i+1),sector(.75,.5,.205,.012,i*pi/2+g,(i+1)*pi/2-g),'#ffffff') for i in range(4)]
for i in range(4):
    c,s=cos(i*pi/2),sin(i*pi/2); R=lambda x,y:(.75+x*c-y*s,.5+x*s+y*c); q=1/(1/.055+1/.26)
    N+=[('line %d'%(i+1),poly(R(.27,-.004),R(.40,-.004),R(.40,.004),R(.27,.004)),'#ffffff'),('star point %d light'%(i+1),poly(R(0,0),R(.26,0),R(q,q)),'#ffffff'),('star point %d shaded'%(i+1),poly(R(0,0),R(q,-q),R(.26,0)),'#8fb4d8')]
A['nato-flag']=N
def ermine(x,y):
    d=lambda a,b:poly((x+a,y+b-.019),(x+a+.013,y+b),(x+a,y+b+.019),(x+a-.013,y+b)); return d(0,-.042)+d(-.024,-.014)+d(.024,-.014)+poly((x-.008,y-.010),(x+.008,y-.010),(x+.008,y),(x+.027,y+.045),(x+.008,y+.045),(x+.008,y+.062),(x-.008,y+.062),(x-.008,y+.045),(x-.027,y+.045),(x-.008,y))
A['brittany-flag']=stripes(*(['#161616','#ffffff']*4+['#161616']))+[('white corner',rect(0,0,.62,5/9+.0045),'#ffffff')]+[('ermine',ermine(x,y),'#161616') for y,xs in((.10,(.10,.24,.38,.52)),(.275,(.17,.31,.45)),(.45,(.10,.24,.38,.52))) for x in xs]
def spoke(a): c,s=cos(a),sin(a); return poly(*[(.75+x*c-y*s,.5+x*s+y*c) for x,y in((0,-.0085),(.26,-.0085),(.26,.0085),(0,.0085))])
A['romani-flag']=stripes('#0a3fa8','#009a3d')+[('wheel spoke %d'%(i+1),spoke(i*pi/8),'#d8141c') for i in range(16)]+[('wheel rim',ring(.75,.5,.27,.024),'#d8141c'),('wheel hub',circle(.75,.5,.05),'#d8141c')]
def glyphs(t,size,cx,cy):
    from fontTools.ttLib import TTFont; from fontTools.pens.recordingPen import DecomposingRecordingPen; from PIL import ImageFont
    fp='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; f=TTFont(fp); gs=f.getGlyphSet(); cm=f.getBestCmap(); z=size/f['head'].unitsPerEm; pf=ImageFont.truetype(fp,size); a,d=pf.getmetrics(); x=cx-pf.getlength(t)/2000; y=cy+(a-d)/2000; o=[]
    for ch in t:
        pen=DecomposingRecordingPen(gs); gs[cm[ord(ch)]].draw(pen); s='';P=[];cur=None; T=lambda p:(x+p[0]*z/1000,y-p[1]*z/1000)
        for op,ar in pen.value:
            if op=='moveTo': cur=st=T(ar[0]); P=[]
            elif op=='lineTo': P.append(line(cur,T(ar[0]))); cur=T(ar[0])
            elif op=='qCurveTo':
                ar=[T(p) for p in ar]
                for i,c in enumerate(ar[:-1]):
                    e=ar[-1] if i==len(ar)-2 else tuple((np.array(c)+np.array(ar[i+1]))/2); c0,c1,c2=map(np.array,(cur,c,e)); P.append(cub(c0,c0+(c1-c0)*2/3,c2+(c1-c2)*2/3,c2)); cur=e
            elif op=='closePath':
                if hypot(cur[0]-st[0],cur[1]-st[1])>1e-6: P.append(line(cur,st))
                s+=path(*P)
        o.append((f'letter {ch}',s,'#ffffff')); x+=pf.getlength(ch)/1000
    return o
A['peace-flag']=stripes('#7b3fa0','#1f4fc0','#35a5e8','#2fa84a','#ffd91e','#ff8a1a','#e8242c')+glyphs('PACE',330,.75,.5)
A['sami-flag']=[('red band',rect(0,0,.604,1),'#d5202a'),('green band',rect(.60,0,.684,1),'#007a3d'),('yellow band',rect(.68,0,.764,1),'#ffc91e'),('blue band',rect(.76,0,1.5,1),'#1f3fa8'),('ring left',sector(.68,.5,.275,.034,pi/2,3*pi/2),'#1f3fa8'),('ring right',sector(.68,.5,.275,.034,-pi/2,pi/2),'#d5202a')]
def fleur(x,y):
    S=lambda p,m=1:(x+m*p[0]*.145,y+p[1]*.155)
    def sym(*c):  # right-hand side curves, mirrored to close
        r=[cub(*map(S,q)) for q in c]; l=[cub(*[S(p,-1) for p in q[::-1]]) for q in c[::-1]]; return path(*r,*l)
    mid=sym(((0,-1),(.10,-.78),(.30,-.62),(.30,-.36)),((.30,-.36),(.30,-.12),(.13,0),(.12,.24)),((.12,.24),(.08,.24),(.04,.24),(0,.24)))
    def side(m): return path(*[cub(*[S(p,m) for p in q]) for q in(((.18,.24),(.17,-.02),(.26,-.50),(.62,-.52)),((.62,-.52),(.88,-.52),(1.0,-.30),(.95,-.08)),((.95,-.08),(.91,.10),(.70,.14),(.64,.0)),((.64,.0),(.82,-.02),(.78,-.26),(.62,-.22)),((.62,-.22),(.46,-.18),(.42,.06),(.42,.24)),((.42,.24),(.34,.24),(.26,.24),(.18,.24)))])
    band=poly(*map(S,((-.52,.30),(.52,.30),(.52,.42),(-.52,.42)))); foot=sym(((0,.48),(.05,.48),(.08,.48),(.11,.48)),((.11,.48),(.12,.62),(.22,.72),(.26,.72)),((.26,.72),(.18,.84),(.08,.86),(0,1.0)))
    def leg(m): return path(*[cub(*[S(p,m) for p in q]) for q in(((.18,.48),(.26,.48),(.34,.48),(.42,.48)),((.42,.48),(.44,.60),(.56,.62),(.60,.54)),((.60,.54),(.64,.74),(.42,.84),(.30,.70)),((.30,.70),(.24,.63),(.20,.56),(.18,.48)))])
    return mid+side(1)+side(-1)+band+foot+leg(1)+leg(-1)
A['quebec-flag']=[bg('#003da5'),('white cross upright',rect(.65,0,.85,1),'#ffffff'),('white cross bar',rect(0,.40,1.5,.60),'#ffffff')]+[('fleur-de-lis',fleur(a,b),'#ffffff') for b in(.20,.80) for a in(.325,1.175)]
def fris():
    w=.2429; n=np.array([-.6,.8]); off=lambda k:(k-3)*w+n@np.array([.75,.5]); o=[bg('#ffffff')]
    for k in(0,2,4,6): P=[(0,0),(1.5,0),(1.5,1),(0,1)]; P=halfplane(halfplane(P,n,off(k)-w/2,1),n,off(k)+w/2,-1); o.append(('blue stripe',poly(*P),'#21468b'))
    # leaf = circle with an elliptical notch; meet angles found numerically
    L=np.linspace(0,pi/2,20001); q=np.hypot(np.cos(L)/.24,(1.05-np.sin(L))/.75); i=np.argmin(abs(q-1)); a=L[i]; ca,sa=cos(a),sin(a); e=atan2((1.05-sa)/.75,ca/.24); r=.088
    for k,ts in((1,(.08,.42)),(3,(-.40,0,.40)),(5,(-.08,-.42))):
        for t in ts: c=(k-3)*w; x,y=.75+t*.8-c*.6,.5+t*.6+c*.8; o.append(('red leaf',path(arc(x,y,r,r,-a,pi+a),arc(x,y-1.05*r,.24*r,.75*r,pi-e,e)),'#d52b1e'))
    return o
A['frisian-flag']=fris()
def ring_moon(x,y,r,k,o): return path(arc(x,y,r,r,-.0+0.62,2*pi-.62),arc(x+o,y,k,k,2*pi-.80,.80))
A['northern-cyprus-flag']=[bg('#ffffff'),('red stripe top',rect(0,.09,1.5,.19),'#e30a17'),('red stripe bottom',rect(0,.81,1.5,.91),'#e30a17'),('crescent',path(arc(.52,.5,.2,.2,.66,2*pi-.66),arc(.565,.5,.158,.158,2*pi-.885,.885)),'#e30a17'),('star',star(.80,.5,.115),'#e30a17')]
def yaz(): 
    w=.032; o=[('yaz stem',rect(.75-w,.12,.75+w,.88),'#d8141e')]
    for sg,n in((1,'lower'),(-1,'upper')):
        y=.5+sg*.33; o.append((f'yaz {n} fork',path(arc(.75,y,.235,.235,0,pi*-sg),line((.515,y),(.585,y)),arc(.75,y,.165,.165,pi*-sg,0),line((.915,y),(.985,y))),'#d8141e'))
    return o
A['berber-flag']=stripes('#0a78d8','#5ab52e','#ffd81a')+yaz()
# Karen: red, white, blue stripes; blue corner with a red rising sun, nine rays and a golden frog drum (drum simplified)
def ray(a,w=.075): c=lambda t,r:(.3+r*cos(t),.44-r*sin(t)); return poly(c(a-w*.5,.13),c(a-w,.27),c(a+w,.27),c(a+w*.5,.13))
A['karen-flag']=stripes('#d8141e','#ffffff','#1a3fa0')+[('blue corner',rect(0,0,.6,.69),'#1a3fa0')]+[('sun ray %d'%(i+1),ray(pi*(i+.5)/9),'#e8202a') for i in range(9)]+[('rising sun',path(arc(.3,.44,.12,.12,pi,2*pi),line((.42,.44),(.18,.44))),'#e8202a'),('drum body',poly((.225,.42),(.375,.42),(.35,.50),(.375,.60),(.225,.60),(.25,.50)),'#f0b81e'),('drum top',path(arc(.3,.42,.095,.028,0,2*pi)),'#ffd84a'),('drum band',rect(.247,.49,.353,.51),'#a8700a')]
# Assyrian: wavy red-white-blue rivers from the centre to each corner, blue four-pointed star, golden sun (version without the figure of Ashur)
def river(sx,sy,k):
    a=np.array([.75,.5]); b=np.array([.75+sx*.80,.5+sy*.535]); d=b-a; n=np.array([-d[1],d[0]])/hypot(*d)*sx*sy
    f=lambda q:(lambda t:tuple(a+d*t+n*((q*(.016+.085*t))+.035*sin(t*2*pi*1.5)*t**.6)))
    lo,hi=k-1.5,k-.5; return path((f(lo),6),line(f(lo)(1),f(hi)(1)),((lambda t:f(hi)(1-t)),6),line(f(hi)(0),f(lo)(0)))
A['assyrian-flag']=[bg('#ffffff')]+[(f'{c} river {i+1}',river(x,y,k),h) for i,(x,y) in enumerate(((-1,-1),(1,-1),(1,1),(-1,1))) for k,(c,h) in enumerate((('red','#d8202c'),('white','#ffffff'),('blue','#1c3f94')))]+[('star',star(.75,.5,.25,4,.36),'#4a9be0'),('sun ring',circle(.75,.5,.088),'#ffffff'),('sun',circle(.75,.5,.074),'#e0a91c')]
# Extras: Black American Heritage Flag (1967): black diagonal between red, blunted sword inside a wreath of fig leaves
def rt(p,a,x,y): return [(x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a)) for u,v in p]
def leaf(a,r=.235): x,y=.75+r*cos(a),.5+r*sin(a); return poly(*rt([(-.05,0),(-.03,-.026),(-.008,-.018),(.008,-.036),(.022,-.016),(.052,0),(.022,.016),(.008,.036),(-.008,.018),(-.03,.026)],a+pi/2+(.35 if cos(a)<0 else pi-.35),x,y))
DG=-atan2(1,1.5)
X_={}
X_['black-american-heritage-flag']=[bg('#c8102e'),('black diagonal',poly((0,1),(0,.62),(.93,0),(1.5,0),(1.5,.38),(.57,1)),'#141416')]+[('fig leaf %d'%(i+1),leaf(pi/2+(i+1.0)*2*pi/16),'#e8b422') for i in range(15)]+[('sword blade',poly(*rt([(-.10,-.017),(.17,-.026),(.19,-.014),(.19,.016),(-.10,.017)],DG,.75,.5)),'#f0c437'),('sword guard',poly(*rt([(-.118,-.05),(-.096,-.05),(-.096,.05),(-.118,.05)],DG,.75,.5)),'#d49a12'),('sword grip',poly(*rt([(-.19,-.012),(-.118,-.012),(-.118,.012),(-.19,.012)],DG,.75,.5)),'#d49a12')]
# Extras: the Ulster Banner, used for Northern Ireland by the government of 1953-1972 and still by some sports teams (hand and crown simplified)
def hexa(x,y,r): return star(x,y,r,6,.577)
def hand(x,y,k): 
    P=lambda q:[(x+u*k,y+v*k) for u,v in q]; o=poly(*P([(-.30,.06),(.32,.02),(.30,.36),(.18,.58),(.18,.86),(-.16,.86),(-.16,.60),(-.30,.38)]))
    for a,b,h in((-.30,-.16,-.50),(-.13,.01,-.62),(.04,.18,-.58),(.21,.34,-.40)): o+=path(line((x+a*k,y+.12*k),(x+a*k,y+h*k)),arc(x+(a+b)/2*k,y+h*k,(b-a)/2*k,(b-a)/2*k,pi,2*pi),line((x+b*k,y+h*k),(x+b*k,y+.12*k)),line((x+b*k,y+.12*k),(x+a*k,y+.12*k)))
    return o+poly(*P([(-.28,.40),(-.62,.02),(-.58,-.14),(-.44,-.12),(-.22,.14)]))
def crown(x,y,k):
    P=lambda q:[(x+u*k,y+v*k) for u,v in q]; g_='#e8b422'
    return [('crown cap',path(arc(x,y,.44*k,.42*k,pi,2*pi),line((x+.44*k,y),(x-.44*k,y))),'#b0142a'),('crown arches',poly(*P([(-.50,.04),(-.62,-.30),(-.34,-.46),(-.06,-.34),(0,-.30),(.06,-.34),(.34,-.46),(.62,-.30),(.50,.04),(.38,.04),(.46,-.24),(.32,-.32),(.08,-.20),(.06,.04),(-.06,.04),(-.08,-.20),(-.32,-.32),(-.46,-.24),(-.38,.04)])),g_),('crown band',rect(x-.52*k,y+.02*k,x+.52*k,y+.22*k),g_),('crown fur',rect(x-.54*k,y+.20*k,x+.54*k,y+.32*k),'#ffffff'),('crown cross',rect(x-.035*k,y-.62*k,x+.035*k,y-.30*k)+rect(x-.12*k,y-.52*k,x+.12*k,y-.45*k),g_)]
X_['northern-ireland-flag']=[bg('#ffffff'),('red cross upright',rect(.65,0,.85,1),'#cc1126'),('red cross bar',rect(0,.4,1.5,.6),'#cc1126'),('white star',hexa(.75,.54,.215),'#ffffff'),('red hand',hand(.75,.52,.125),'#cc1126')]+crown(.75,.285,.17)
def grad(i,c,f): return f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="{X0}" y1="0" x2="{X1}" y2="0">'+''.join(f'<stop offset="{t:.3f}" stop-color="{c}" stop-opacity="{f(t):.3f}"/>' for t in np.linspace(0,1,33))+'</linearGradient>'
fold=lambda t:-.75*cos(t*2*pi*1.05+.35)+.35*sin(t*2*pi*2.1+1.1+.3)
def edge():
    ru,rv=16/(X1-X0)*1.5,16/HH; return path(line((ru,0),(1.5-ru,0)),arc(1.5-ru,rv,ru,rv,-pi/2,0),line((1.5,rv),(1.5,1-rv)),arc(1.5-ru,1-rv,ru,rv,0,pi/2),line((1.5-ru,1),(ru,1)),arc(ru,1-rv,ru,rv,pi/2,pi),line((0,1-rv),(0,rv)),arc(ru,rv,ru,rv,pi,1.5*pi))
def svg(n):
    E_=edge(); s=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" viewBox="0 0 1000 1000" width="1024" height="1024"><title>{n}</title><defs>{grad("light","#fff",lambda t:.24*max(0,min(1,fold(t))))}{grad("dark","#000",lambda t:.31*max(0,min(1,-fold(t))))}<clipPath id="cloth"><path d="{E_}"/></clipPath></defs>'
    seen={}; lay=lambda i,b:f'<g id="{i}" inkscape:groupmode="layer" inkscape:label="{i}">{b}</g>'; b=''
    for nm,d,c in A[n]:
        seen[nm]=seen.get(nm,0)+1; i=nm if sum(x[0]==nm for x in A[n])==1 else f'{nm} {seen[nm]}'; b+=f'<path id="{i.replace(" ","-")}" inkscape:label="{i}" d="{d}" fill="{c}"/>\n'
    l0=bez(lambda s:(.03+1.44*s,13/HH),6,True)
    return s+'<g clip-path="url(#cloth)">\n'+lay('design','\n'+b)+'\n'+lay('fold-highlights',f'<path d="{E_}" fill="url(#light)"/>')+'\n'+lay('fold-shadows',f'<path d="{E_}" fill="url(#dark)"/>')+'\n'+lay('edge-shading',''.join(f'<path d="{E_}" fill="none" stroke="#000" stroke-opacity=".09" stroke-width="{w}"/>' for w in(19,12,6))+f'<path d="{l0}" fill="none" stroke="#fff" stroke-opacity=".2" stroke-width="7" stroke-linecap="round"/>')+'\n</g></svg>'
if __name__=='__main__':
    os.makedirs(sys.argv[1],exist_ok=True)
    if len(sys.argv)>2: A=X_
    for n in A: open(f'{sys.argv[1]}/{n}.svg','w').write(svg(n))
    print(len(A),'flags')
