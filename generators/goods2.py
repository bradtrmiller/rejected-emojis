from sculpt import *
from scipy.spatial import cKDTree
_T={}
def near(q,C):
    k=id(C)
    if k not in _T: _T[k]=(cKDTree(np.asarray(C)),C)
    return _T[k][0].query(q)[0].astype(f32)
import food
from food import cone2,ang,T,label,disc,leafs,leafcol,sprof,fib,polar
ART.clear()
_C3={}
def _c3(B): return _C3.setdefault(id(B),(np.array(B,f32),B))[0]
K='#26272b'; STEEL='#c6cbd2'
def two(a,b,f=4,o=2,lo=.35,hi=.7,s=0): return lambda p,n:mix(flat(p,a),H(b),ss(lo,hi,noise(p,f,o,s)))
def tnd(R): return lambda q:q
# ------------------------------------------------ fruit, veg, nuts
@art('acorn',rot(z=18)@T(-10))
def _():
    nut=lambda p:smin(ell(p,(0,.18,0),(.50,.62,.50)),cap(p,(0,.70,0),(0,.88,0),.06,.015),.12)
    F=fib(260); C=np.array([(x*.62,y*.50-.10,z*.62) for x,y,z in F if y<.18],f32)
    def capd(p):
        d=smax(ell(p,(0,-.08,0),(.64,.50,.64)),p[:,1]-.02,.06); e=np.empty(len(p),f32)
        for i in range(0,len(p),60000): q=p[i:i+60000]; e[i:i+60000]=near(q,C)
        return (d-.035*np.maximum(1-e/.085,0)**.7)*.75
    return [M(nut,lambda p,n:mix(two('#c9822f','#9a5516',4)(p,n),H('#eab566'),ss(.45,.75,noise(p*A(6,.5,6),3,2))*.45),spec=.7,gloss=14),M(capd,two('#8a5a2c','#5c3716',9),spec=.12),M(lambda p:tube(p,[(0,-.50,0),(.02,-.70,0),(.10,-.86,0)],[.075,.055,.07]),'#6b4420')]
@art('almond',rot(z=32))
def _():
    f=lambda p:smin(ell(p,(0,.12,0),(.52,.68,.30)),cap(p,(0,-.3,0),(0,-.88,0),.30,.04),.25)
    return [M(f,lambda p,n:mix(two('#c07a3c','#8f5020',3)(p,n),H('#6e3a14'),ss(.62,.8,noise(p*A(9,.6,9)+A(.15*0,0,0),2.2,2))*.6),spec=.22,gloss=9,bump=lambda p:noise(p*A(10,.7,10),2.2,2),ba=.028)]
@art('apricot',T(-8))
def _():
    f=lambda p:smax(ell(p,(0,.06,0),(.80,.74,.76)),-tube(p,[(.02,-.72,.12),(.10,-.40,.70),(.12,.1,.86),(.06,.6,.66)],[.05,.045,.035,.01]),.10)
    c=(.02,-.66,.05); Rr=rot(z=62)
    return [M(f,lambda p,n:mix(two('#ffb03a','#ff9620',3)(p,n),H('#f2542a'),ss(.0,.9,-p[:,0]*.8+p[:,1]*.5+.5*noise(p,3,2)-.2)*.6),spec=.28,gloss=6,sheen=.06),M(lambda p:tube(p,[(.02,-.58,.05),(.04,-.78,.05),(.10,-.92,.05)],[.04,.03,.038]),'#7a4f22'),M(lambda p:leafs(p,c,Rr,.72,.20,.12),leafcol(c,Rr,.72),spec=.35)]
@art('plum',T(-8))
def _():
    f=lambda p:smax(ell(p,(0,.08,0),(.76,.76,.74)),-tube(p,[(.02,-.72,.12),(.08,-.40,.70),(.10,.1,.84),(.06,.6,.66)],[.05,.045,.035,.01]),.10)
    c=(.02,-.62,.05); Rr=rot(z=64)
    return [M(f,lambda p,n:mix(two('#6d2a86','#4a1a68',3)(p,n),H('#b79ad8'),ss(.45,.8,noise(p,3,3,4))*.38*ss(.5,-.6,p[:,1])),spec=.5,gloss=9,sheen=.08),M(lambda p:tube(p,[(.02,-.55,.05),(.03,-.76,.05),(-.05,-.92,.05)],[.035,.026,.034]),'#7a4f22'),M(lambda p:leafs(p,c,Rr,.70,.19,.12),leafcol(c,Rr,.70),spec=.35)]
def citrus(name,rind,rind2,fl,fl2,pith='#fbf3d8',n=10,seedc=None):
    @art(name,rot(y=0))
    def _():
        whole=lambda p:ell(p,(-.30,-.22,-1.0),(.62,.60,.60)); Rr=rot(y=-14,x=-6); c=(.26,.24,.20)
        half=lambda p:(lambda q:smax(norm(q)-.60,q[:,2]-.02,.03))(loc(p,c,Rr))
        def hc(p,nn):
            q=loc(p,c,Rr); r=np.hypot(q[:,0],q[:,1]); a=np.arctan2(q[:,1],q[:,0]); u=np.abs(((a/(2*np.pi)*n)%1)-.5); seg=ss(.475,.445,u+.012/np.maximum(r,.03))*ss(.055,.085,r)*ss(.525,.500,r)
            k=mix(flat(p,pith),H(rind),ss(.565,.585,r)); fc=mix(mix(flat(p,fl),H(fl2),ss(.35,.7,noise(np.stack([r*2.2,np.cos(a)*r*.0+a*7,a*0],1),2.5,2))*.55),np.ones(3,f32),ss(.62,.8,noise(np.stack([r*3,a*9,a*0],1),3,2))*.35); k=mix(k,fc,seg); return np.where((q[:,2]>-.012)[:,None],k,mix(flat(p,rind),H(rind2),noise(p,4,2)))
        return [M(whole,two(rind,rind2,4),spec=.5,gloss=10,bump=lambda p:noise(p,34,1),ba=.010),M(half,hc,spec=.45,gloss=16,ao=.6,bump=lambda p:noise(p,30,1)*(loc(p,c,Rr)[:,2]<-.02),ba=.008)]
citrus('lime','#5fae2a','#2f7d1a','#c3e25e','#9ccb3a','#f4f8d6',9); citrus('grapefruit','#ffb347','#f58a2a','#f4515c','#e0303f','#fff0dc',11)
@art('dragon-fruit',rot(z=20))
def _():
    out=[]; body=lambda p:ell(p,(0,.08,0),(.56,.72,.54)); out.append(M(body,two('#e8297e','#c01263',3),spec=.45,gloss=10))
    P=[]
    for i,(x,y,z) in enumerate(fib(34)):
        if z<-.45: continue
        q=np.array([x*.54,.08+y*.70,z*.52]); u=np.array([x,y*.7,z]); t=u*.55+np.array([0,-.75,0]); t/=np.linalg.norm(t); P.append((q,q+t*(.30 if y>-.7 else .36)))
    def sc(p): 
        d=np.full(len(p),9.,f32)
        for a,b in P: d=np.minimum(d,cap(p,a,b,.085,.012))
        return d
    def cc(p,n):
        t=np.zeros(len(p),f32); d=np.full(len(p),9.,f32)
        for a,b in P: e=cap(p,a,b,.085,.012); k=e<d; d[k]=e[k]; ab=(b-a).astype(f32); t[k]=np.clip(((p[k]-a.astype(f32))@ab)/(ab@ab),0,1)
        return mix(flat(p,'#ea3585'),H('#8cc63a'),ss(.35,.85,t))
    return out+[M(sc,cc,spec=.35,gloss=10)]
@art('lychee',rot(z=-12))
def _():
    F=fib(300)*A(.70,.70,.70)+A(0,.10,0)
    def f(p):
        d=norm(p-A(0,.10,0))-.70; e=np.empty(len(p),f32)
        for i in range(0,len(p),50000): e[i:i+50000]=near(p[i:i+50000],F)
        return (d-.045*np.maximum(1-e/.075,0))*.72
    c=(0,-.60,0); Rr=rot(z=60)
    return [M(f,two('#e0405a','#b81c3c',4),spec=.3,gloss=12),M(lambda p:tube(p,[(0,-.54,0),(.02,-.74,0),(-.06,-.94,0)],[.05,.035,.045]),'#7a4f22'),M(lambda p:leafs(p,c,Rr,.72,.19,.12),leafcol(c,Rr,.72),spec=.35)]
@art('persimmon',T(-26))
def _():
    f=lambda p:smax(ell(p,(0,.10,0),(.86,.66,.86)),p[:,1]*0-9,.01)-.02*np.cos(4*ang(p[:,0],p[:,2]))
    def cal(p):
        r,a=polar(p); L_=.52*np.abs(np.cos(a*2))**.55+.10; y=-.56+.30*r*r-.06*np.abs(np.cos(a*2)); return np.maximum(r-L_,np.abs(p[:,1]-y)-.03)*.55
    return [M(f,two('#ff8a1c','#f2620e',2.5),spec=.65,gloss=12,sheen=.12),M(cal,two('#7da23a','#4f7424',6),spec=.2),M(lambda p:cap(p,(0,-.52,0),(.02,-.74,0),.055,.07),'#7a5a2a')]
@art('fig',rot(z=16))
def _():
    f=lambda p:smin(ell(p,(0,.22,0),(.62,.60,.60)),cap(p,(0,-.2,0),(0,-.74,0),.28,.09),.35)
    return [M(f,lambda p,n:mix(mix(two('#5a2a6b','#3a1848',3)(p,n),H('#8f5fa6'),ss(.55,.8,noise(p*A(8,.7,8),2,2))*.5),H('#9ab04a'),ss(-.35,-.75,p[:,1])*.85),spec=.32,gloss=8,bump=lambda p:np.cos(ang(p[:,0],p[:,2])*22),ba=.004),M(lambda p:cap(p,(0,-.74,0),(.04,-.92,0),.075,.06),'#8a9a3f')]
@art('passion-fruit')
def _():
    Rr=rot(y=-10,x=-8); c=(.24,.20,.22); whole=lambda p:ell(p,(-.34,-.22,-.95),(.60,.58,.58)); half=lambda p:(lambda q:smax(smax(norm(q)-.60,q[:,2]-.02,.02),-ell(q,(0,0,.02),(.50,.50,.22)),.03))(loc(p,c,Rr))
    def hc(p,n): q=loc(p,c,Rr); r=np.hypot(q[:,0],q[:,1]); k=mix(flat(p,'#5a2350'),H('#f6e3cf'),(q[:,2]>-.012)*ss(.585,.56,r)); return mix(k,H('#f3a53a'),ss(.50,.44,r)*(q[:,2]>-.3))
    S=[(r*np.cos(a),r*np.sin(a),-.06-.10*(1-r/.4)) for r,a in((.415*np.sqrt((i+.35)/22),i*2.39996+.25*np.sin(i*5.)) for i in range(22))]; W=[tuple(Rr@np.array(s)+np.array(c)) for s in S]
    pulp=lambda p:np.min([ball(p,w,.082) for w in W],0); 
    seeds=lambda p,n:mix(flat(p,'#ffb020'),H('#2a1a14'),ss(1.1,.8,np.min([np.hypot((p[:,0]-w[0]),(p[:,1]-w[1]))/.045 for w in W],0)))
    return [M(whole,two('#6d2c62','#421840',4),spec=.45,gloss=10,bump=lambda p:noise(p,12,2),ba=.012),M(half,hc,spec=.3),M(pulp,seeds,spec=.95,gloss=20,ao=.6)]
@art('pumpkin',T(-14))
def _():
    f=lambda p:(lambda a:ell(p,(0,.12,0),(.88,.66,.88))-.055*np.abs(np.cos(a*5))**.7*ss(.0,.3,np.hypot(p[:,0],p[:,2])))(ang(p[:,0],p[:,2]))
    return [M(lambda p:f(p)*.85,lambda p,n:mix(two('#ff8d1a','#ee6a08',3)(p,n),H('#c44c04'),(1-np.abs(np.cos(ang(p[:,0],p[:,2])*5)))**3*.6),spec=.45,gloss=9),M(lambda p:tube(p,[(0,-.42,0),(.0,-.62,0),(.10,-.80,0),(.24,-.86,0)],[.16,.095,.085,.10])-.012*np.cos(ang(p[:,0],p[:,2])*6),two('#7f8f3a','#55631f',8),spec=.12)]
@art('pickle',rot(z=38))
def _():
    F=[tuple(v) for v in fib(120)*A(.30,.86,.30)]
    f=lambda p:smin(tube(p,[(-.06,-.66,0),(.05,-.2,0),(.06,.25,0),(-.06,.66,0)],[.26,.31,.31,.25]),9+0*p[:,0],.01)
    pts=np.array(F,f32)
    def g(p):
        e=np.empty(len(p),f32)
        for i in range(0,len(p),60000): e[i:i+60000]=near(p[i:i+60000],pts)
        return (f(p)-.035*np.maximum(1-e/.09,0)**1.5)*.8
    return [M(g,lambda p,n:mix(two('#7a9a2a','#52741a',4)(p,n),H('#b4c65a'),ss(.55,.8,noise(p*A(6,.5,6),2,2))*.5),spec=.7,gloss=14)]
@art('raspberry',rot(z=-10))
def _():
    B=[]
    for r in range(8):
        y=-.42+r*.17; R_=.60*np.sqrt(max(.03,1-((y+.20)/.98)**2)) if y>-.2 else .52+.35*(y+.42)*.6; n=max(1,int(R_*2*np.pi/.225))
        for i in range(n): a=2*np.pi*(i+.5*(r%2))/n; B.append((R_*np.sin(a),y,R_*np.cos(a)))
    B.append((0,.86,0)); 
    dr=lambda p:np.minimum(chainb(p,B,.142),ell(p,(0,.08,0),(.50,.72,.50)))
    def chainb(p,B,r):
        C=_c3(B); e=np.empty(len(p),f32)
        for i in range(0,len(p),60000): e[i:i+60000]=near(p[i:i+60000],C)
        return e-r
    L_=[((0,-.50,0),rot(y=0)@rot(z=z,x=x)) for z,x in((-95,20),(95,20),(-55,-30),(55,-30),(-20,-50),(25,-50),(180,60))]
    return [M(dr,two('#e8274a','#c00f36',4),spec=.85,gloss=13,ao=1.1),M(lambda p:np.min([leafs(p,c,R,.42,.10,.06) for c,R in L_],0),two('#6aa83a','#3f7a22',7),spec=.2),M(lambda p:tube(p,[(0,-.5,0),(.02,-.72,0),(.08,-.90,0)],[.04,.032,.04]),'#5f9434')]
@art('brussels-sprout',rot(z=-14))
def _():
    f=lambda p:smin(ell(p,(0,-.06,0),(.74,.74,.72)),cone2(p,.24,.20,.55,.84,.04),.12)
    def lay(p):
        a=ang(p[:,0],p[:,2]); y=p[:,1]; d=np.full(len(p),9.,f32); lines=[]
        for k,(a0,w,h) in enumerate(((-.75,1.15,.55),(.85,1.10,.40),(.05,.95,.05))): t=np.clip((.70-y)/(.70+h),0,1.4); lines.append((np.abs(((a-a0+np.pi)%(2*np.pi))-np.pi)-w*np.sqrt(np.clip(1-t**3,0,1))))
        return lines
    def bump(p): return sum(ss(.03,-.03,l)*1.0 for l in lay(p))
    def c(p,n):
        L_=lay(p); k=two('#a5c85a','#7fae3c',3)(p,n); 
        for i,(l,c2) in enumerate(zip(L_,('#8fbf4a','#79ad38','#98c653'))): k=mix(k,H(c2),ss(.02,-.02,l)); k=mix(k,H('#dcebaa'),np.exp(-(l/.035)**2)*.8)
        a=ang(p[:,0],p[:,2]); v=np.abs(np.sin(a*4+p[:,1]*np.sign(a)*1.8)); k=mix(k,H('#e3efb8'),ss(.14,.02,v)*.6*ss(-.7,.1,p[:,1])); return mix(k,H('#e6e3b8'),ss(.52,.70,p[:,1]))
    return [M(f,c,spec=.3,gloss=9,bump=bump,ba=.03)]
@art('jellybean',rot(z=-24))
def _():
    f=lambda p:tube(p,[(-.56,.16,0),(-.22,-.10,0),(.22,-.10,0),(.56,.16,0)],[.36,.38,.38,.36])
    return [M(f,lambda p,n:grad(p,1,-.5,.55,'#ff4f8f','#f02374','#cf0f5a'),spec=1.0,gloss=14,sheen=.32)]
crease=lambda p:np.maximum(np.abs(p[:,0]-.075*np.sin(p[:,1]*4.2))-.050-.02*(1-p[:,1]**2),.20-p[:,2])*.8
@art('coffee-bean',rot(z=32)@rot(y=-10))
def _():
    f=lambda p:smax(ell(p,(0,0,0),(.60,.84,.42)),-crease(p),.05)
    return [M(f,lambda p,n:mix(two('#7a4320','#4f2710',3)(p,n),H('#2a1206'),ss(.03,-.01,crease(p)-.012)),spec=.6,gloss=9,bump=lambda p:noise(p,16,2),ba=.006)]
@art('peanut-butter-jar',T(-8)) if 0 else (lambda f:f)
def _(): pass
@art('pinecone',T(6))
def _():
    P=[]
    for row in range(9):
        y=.62-row*.155; R_=.56*np.sqrt(max(.05,1-((y-.18)/.95)**2)); n=max(4,int(R_*17))
        for i in range(n):
            a=2*np.pi*(i+.5*(row%2))/n
            if np.cos(a)<-.35: continue
            P.append((np.array([np.sin(a)*R_*.80,y,np.cos(a)*R_*.80]),(rot(y=np.degrees(a))@rot(x=52-row*2)).astype(f32),.125+.05*R_))
    def sc(p):
        d=smin(ell(p,(0,.10,0),(.42,.66,.42)),9+0*p[:,0],.01)
        for c,R,s in P:
            m=norm(p-A(*c))-.30; k=m<d
            if k.any(): q=loc(p[k],c,R); d[k]=np.minimum(d[k],smin(ell(q,(0,-.02,.10),(s,.036,.17)),ell(q,(0,-.035,.24),(s*.55,.035,.05)),.03))
        return d*.9
    def cc(p,n):
        t=np.zeros(len(p),f32); d=np.full(len(p),9.,f32)
        for c,R,s in P: q=loc(p,c,R); e=ell(q,(0,-.02,.10),(s,.036,.17)); k=e<d; d[k]=e[k]; t[k]=q[k,2]
        return mix(two('#8a5328','#5f3414',6)(p,n),H('#d3a064'),ss(.16,.27,t)*.85)
    return [M(sc,cc,spec=.12,ao=1.1),M(lambda p:cap(p,(0,.68,0),(0,.92,0),.075,.06),'#6b4420')]
# ------------------------------------------------ food
def eggs(p,c,R): return 0
@art('egg-tart',DOWN:=T(-30))
def _():
    cr=lambda p:smax(cone2(p,.84,.56,-.06,.50,.04,.030*np.cos(ang(p[:,0],p[:,2])*18)),-cone2(p,.72,.60,-.30,.16,.02),.03)
    fl=lambda p:cone2(p,.755,.70,.02,.2,.03)-.02*ss(.7,.0,polar(p)[0])
    return [M(cr,two('#e9b765','#c08032',6),spec=.12,bump=lambda p:noise(p*A(1,4,1),9,2),ba=.02),M(fl,lambda p,n:mix(mix(flat(p,'#ffd23a'),H('#ffbf1e'),noise(p,3,2)),H('#a8540f'),ss(.50,.80,noise(p,5.5,3,5))*.6*ss(.72,.55,polar(p)[0])),spec=.8,gloss=16)]
@art('cotton-candy',rot(z=10))
def _():
    B=[(0,-.38,0,.42),(-.32,-.20,.08,.30),(.34,-.24,.05,.31),(-.18,-.62,.02,.28),(.22,-.64,0,.27),(0,.02,.12,.32),(-.22,.08,0,.22),(.24,.06,0,.23)]
    f=lambda p:_f(p)-.09*(noise(p,4.5,3)-.5)
    def _f(p):
        d=ball(p,B[0][:3],B[0][3])
        for x,y,z,r in B[1:]: d=smin(d,ball(p,(x,y,z),r),.10)
        return d
    return [M(f,lambda p,n:mix(two('#ff9ccb','#f77ab8',3)(p,n),H('#ffd3e8'),ss(.5,.8,noise(p*A(1,3,1),7,3))*.8),spec=.03,rim=.7,ao=.8,bump=lambda p:noise(p*A(1,3.4,1),9,3),ba=.05),M(lambda p:cone2(p,.115,.03,.15,1.02,.01),lambda p,n:mix(flat(p,'#f8f6f2'),H('#dcd5c8'),ss(.4,.6,np.abs(((p[:,1]*5+p[:,0]*4)%1)-.5)*2)*.7),spec=.1)]
@art('milkshake',T(-8))
def _():
    gl=lambda p:lathe(p,sprof([(.46,-.30),(.44,.0),(.36,.40),(.24,.66),(.12,.76)])+[(.12,.80),(.34,.90),(.36,.96)],rd=.02)*.85
    def gc(p,n):
        y=p[:,1]; r=np.abs(p[:,0]); k=mix(flat(p,'#ff9dbd'),H('#f27ea6'),ss(-.2,.6,y)); k=mix(k,H('#ffd9e6'),ss(.40,.65,noise(p*A(3,.7,3),2.5,2))*.5); k=mix(k,H('#dfe6ec'),ss(.66,.70,y)); return mix(k,H('#eef3f6'),ss(.93,1,r/np.interp(y,[-.3,0,.4,.66],[.48,.46,.38,.26]))*(y<.68)*.8)
    def cream(p):
        q=p-A(0,-.38,0); a=ang(q[:,0],q[:,2]); R_=np.interp(p[:,1],[-.86,-.80,-.55,-.30,-.24],[.01,.07,.30,.44,.42]); r=np.hypot(q[:,0],q[:,2]); return np.maximum(r-R_*(1+.12*np.cos(a*5+p[:,1]*13)),np.maximum(-.88-p[:,1],p[:,1]+.24))*.55
    return [M(gl,gc,spec=.95,gloss=26,rim=.9,sheen=.18),M(cream,'#fff8ea',spec=.3,gloss=9,ao=.9),M(lambda p:ball(p,(-.02,-.93,.03),.135),'#d8101f',spec=.95,gloss=18),M(lambda p:tube(p,[(-.02,-1.03,.03),(.03,-1.16,.03),(.12,-1.24,.03)],[.014,.012,.014]),'#5f8a2a'),M(lambda p:cap(p,(.16,-.30,-.05),(.42,-1.18,-.10),.050),lambda p,n:mix(flat(p,'#fbfbfa'),H('#e0182a'),ss(.45,.55,np.abs(((p[:,1]*4.2+p[:,0]*3)%1)-.5)*2)),spec=.4)]
def bottle(name,prof,col,capd=None,capc='#d0202a',lab=None,labc=None,spec=.95,view=T(-6),extra=(),rd=.03):
    @art(name,view)
    def _():
        L_=label(*lab) if lab else None
        def c(p,n):
            k=col(p,n) if callable(col) else flat(p,col); return mix(k,labc(p),L_(p)*(p[:,2]>0)) if L_ else k
        o=[M(lambda p:lathe(p,sprof(prof[:-1])+prof[-1:],rd=rd)*.9,c,spec=spec,gloss=26,rim=1.05,sheen=.12)]
        if capd: o.append(M(capd,capc,spec=.55,gloss=18))
        return o+list(extra)
def hsl(p):
    w=flat(p,'#fdf3d8'); w=mix(w,H('#d1161a'),label(-.24,.24,.16,.24,0)(p)+label(-.24,.24,.72,.80,0)(p)); a,b=p[:,0]/.10,(p[:,1]-.50)/.17; g_=np.clip((b+1.05)/1.35,.03,1); fl=ss(1.08,.92,np.hypot(a/g_**.8,np.where(b>.2,(b-.2)/.8,0)))*(b>-1.05); w=mix(w,H('#e8281a'),fl); return mix(w,H('#ffb52a'),ss(1.1,.85,np.hypot(a*2.1,(b-.42)*2.0)))
bottle('hot-sauce',[(.11,-.66),(.12,-.44),(.20,-.24),(.30,-.06),(.31,.2),(.31,.60),(.31,.90),(.28,.95)],lambda p,n:mix(two('#d8230f','#b01208',3)(p,n),H('#f4f0ec'),ss(-.42,-.46,p[:,1])*.7),lambda p:cone2(p,.135,.14,-.96,-.62,.03,.008*np.cos(ang(p[:,0],p[:,2])*26)),'#2f8f3a',(-.24,.24,.16,.80,.02),hsl)
def wl(p):
    w=flat(p,'#f8f1de'); w=mix(w,H('#7a1024'),label(-.20,.20,.30,.36,0)(p)+label(-.20,.20,.76,.82,0)(p)); w=mix(w,H('#b98a2a'),disc(p,0,.50,.075)); w=mix(w,H('#f8f1de'),disc(p,0,.50,.055)); w=mix(w,H('#7a1024'),disc(p,0,.50,.035)); return mix(w,H('#5a5048'),sum(ss(.012,.006,np.abs(p[:,1]-y))*(np.abs(p[:,0])<q) for y,q in((.63,.13),(.68,.09))))
bottle('wine-bottle',[(.105,-.90),(.105,-.62),(.115,-.42),(.20,-.22),(.29,-.04),(.30,.2),(.30,.6),(.30,.90),(.26,.96)],lambda p,n:mix(two('#1e4a26','#12301a',3)(p,n),H('#4d8a4a'),ss(.0,.28,np.abs(p[:,0])-.02)*.35),lambda p:cone2(p,.125,.122,-.98,-.50,.02),'#7a1024',(-.23,.23,.26,.86,.02),wl)
def mayl(p):
    w=flat(p,'#1f5fc4'); w=mix(w,H('#ffd23a'),ss(1.06,.98,np.hypot(p[:,0]/.25,(p[:,1]-.34)/.17))); w=mix(w,H('#ffffff'),ss(1.08,.98,np.hypot(p[:,0]/.19,(p[:,1]-.34)/.12))); return mix(w,H('#1f5fc4'),label(-.09,.09,.30,.325,.01)(p)+label(-.07,.07,.355,.375,.01)(p))
bottle('mayonnaise-jar',[(.36,-.46),(.42,-.34),(.50,-.14),(.52,.1),(.52,.5),(.51,.82),(.46,.90)],lambda p,n:mix(flat(p,'#fdf7e3'),H('#eee2bd'),noise(p,3,2)*.7),lambda p:cone2(p,.42,.42,-.78,-.46,.04,.008*np.cos(ang(p[:,0],p[:,2])*40)),'#1f5fc4',(-.34,.34,.04,.64,.03),mayl,spec=.8)
bottle('water-bottle',[(.13,-.70),(.14,-.62),(.26,-.44),(.33,-.26),(.33,-.05),(.29,.12),(.33,.30),(.33,.6),(.33,.90),(.28,.96)],lambda p,n:mix(mix(flat(p,'#bfe6fa'),H('#7cc4ee'),ss(.05,.32,np.abs(p[:,0]))*.75),H('#eef8fd'),ss(-.42,-.46,p[:,1])*.8+ss(.5,.6,np.abs(((p[:,1]*6)%1)-.5)*2)*ss(.24,.30,p[:,1])*.35),lambda p:cone2(p,.15,.155,-.92,-.68,.03,.006*np.cos(ang(p[:,0],p[:,2])*28)),'#1f7fe0',(-.34,.34,-.24,.10,.0),lambda p:mix(mix(flat(p,'#1f7fe0'),H('#ffffff'),ss(.01,-.01,p[:,1]+.02-.05*np.sin(p[:,0]*14))),H('#0b4fae'),label(-.4,.4,-.24,-.21,0)(p)))
bottle('glue',[(.10,-.44),(.30,-.36),(.38,-.22),(.38,.1),(.38,.5),(.38,.84),(.34,.92)],'#fbfbf8',lambda p:smin(cone2(p,.17,.24,-.60,-.38,.02,.008*np.cos(ang(p[:,0],p[:,2])*22)),cone2(p,.035,.13,-.98,-.56,.02),.03),'#f26a1e',(-.29,.29,-.06,.62,.03),lambda p:mix(mix(flat(p,'#1f6fe0'),H('#ffffff'),label(-.24,.24,.14,.42,.04)(p)),H('#e0282a'),label(-.17,.17,.24,.32,.03)(p)),spec=.6)
@art('party-cup',T(-16))
def _():
    f=lambda p:smax(cone2(p,.60,.42,-.72,.86,.02,.010*ss(.5,.9,np.cos(p[:,1]*16))),-cone2(p,.565,.40,-1.0,.78,.01),.01); rim=lambda p:np.hypot(np.hypot(p[:,0],p[:,2])-.600,p[:,1]+.72)-.036
    ins=lambda p,n:mix(flat(p,'#df1f26'),H('#f6f4f2'),(np.hypot(p[:,0],p[:,2])<np.interp(p[:,1],[-.72,.86],[.578,.405]))*1.0)
    return [M(f,ins,spec=.6,gloss=16,sheen=.10),M(rim,'#e2262c',spec=.6)]
@art('moka-pot',T(-10))
def _():
    oc=lambda p,r0,r1,y0,y1,rd=.02:(lambda a,r:poly2(r*np.cos(((a+np.pi/8)%(np.pi/4))-np.pi/8),p[:,1],[(0,y0+rd),(r0-rd,y0+rd),(r1-rd,y1-rd),(0,y1-rd)])*.9-rd)(ang(p[:,0],p[:,2]),np.hypot(p[:,0],p[:,2]))
    st_=M(lambda p:np.minimum(oc(p,.44,.28,.22,.90),smin(oc(p,.50,.30,-.52,.12),cap(p,(-.40,-.44,0),(-.62,-.56,0),.09,.03),.05)),STEEL,metal=.8,spec=.6)
    return [st_,M(lambda p:cone2(p,.35,.35,.10,.24,.03),'#aab0b8',metal=.8,spec=.5),M(lambda p:oc(p,.10,.50,-.70,-.52),STEEL,metal=.75,spec=.6),M(lambda p:smin(cone2(p,.05,.05,-.80,-.70,.01),ball(p,(0,-.86,0),.085),.03),K,spec=.6),M(lambda p:tube(p,[(.44,-.44,0),(.74,-.50,0),(.86,-.38,0),(.82,.10,0),(.80,.24,0)],[.05,.07,.085,.07,.045]),K,spec=.55,gloss=14),M(lambda p:ball(p,(-.10,.36,.36),.045),'#d8b04a',metal=.4,spec=.6)]
@art('honey-dipper',rot(z=30)) if 0 else (lambda f:f)
def _(): pass
@art('rolling-pin',rot(z=42))
def _():
    w=lambda p,n:mix(two('#e2b071','#c98f4a',3)(p*A(4,.5,4),n),H('#a86a2c'),ss(.55,.75,noise(p*A(9,.5,9),2,2))*.35)
    b=lambda p:cone2(p,.215,.215,-.58,.58,.05); h=lambda p:np.minimum(lathe(p,[(.05,-1.02),(.095,-.98),(.10,-.88),(.06,-.70),(.07,-.56)],rd=.01),lathe(p*A(1,-1,1),[(.05,-1.02),(.095,-.98),(.10,-.88),(.06,-.70),(.07,-.56)],rd=.01))
    return [M(b,w,spec=.35,gloss=10,sheen=.06),M(h,'#b5722e',spec=.45,gloss=12)]
@art('whisk',rot(z=36))
def _():
    out=[]; W=[]
    for k in range(5):
        a=np.pi*k/5; W.append([(np.cos(a)*r,y,np.sin(a)*r) for r,y in((.05,.02),(.20,-.28),(.33,-.62),(.24,-.92),(0,-1.04),(-.24,-.92),(-.33,-.62),(-.20,-.28),(-.05,.02))])
    return [M(lambda p:np.min([tube(p,w,[.020]*9,8) for w in W],0),STEEL,metal=.75,spec=.7),M(lambda p:lathe(p,[(.05,-.02),(.08,.0),(.075,.20),(.10,.45),(.105,.78),(.07,.90)],rd=.01),K,spec=.55,gloss=14),M(lambda p:cone2(p,.075,.085,-.05,.10,.02),STEEL,metal=.8,spec=.6),M(lambda p:torus(p@rot(y=0),(0,.96,0),.05,.018),STEEL,metal=.7)]
@art('black-pepper',T(-18)) if 0 else (lambda f:f)
def _(): pass
# ------------------------------------------------ sport and toys
seamc=np.array([(np.cos(t)*np.sqrt(1-(.5*np.cos(2*t))**2)*1.0,.0,0) for t in [0]],f32)
def seam_pts():
    t=np.linspace(0,2*np.pi,161); a=.42; x=np.cos(t)*(1-a)+a*np.cos(3*t)*1.0; y=np.sin(t)*(1-a)-a*np.sin(3*t)*1.0; z=2*np.sqrt(a*(1-a))*np.sin(2*t); return np.stack([x,y,z],1)
@art('softball')
def _():
    Rr=rot(y=40,x=30,z=20); S=(seam_pts()@Rr.T*.86).astype(f32); tg=np.roll(S,-1,0)-S
    Q=seam_pts()@Rr.T*.88; i0=np.arange(0,160,3); t_=np.roll(Q,-1,0)-np.roll(Q,1,0); t_/=np.linalg.norm(t_,axis=1)[:,None]; b_=np.cross(t_,Q/.88); sg=[(Q[i]+s*b_[i]*.012,Q[i]+s*b_[i]*.075+t_[i]*.035) for i in i0 for s in(1,-1)]; sg=[(a/np.linalg.norm(a)*.88,b/np.linalg.norm(b)*.88) for a,b in sg if a[2]>-.1]
    F_=lambda p:ss(.013,.008,np.min([cap(p,a,b,.0) for a,b in sg],0))
    def c(p,n):
        d=np.empty(len(p),f32); idx=np.empty(len(p),int)
        for i in range(0,len(p),80000): e=((p[i:i+80000,None]-S[None])**2).sum(2); idx[i:i+80000]=e.argmin(1); d[i:i+80000]=np.sqrt(e.min(1))
        k=two('#e6f23a','#cfe01c',3)(p,n); k=mix(k,H('#a8b80e'),ss(.028,.012,d)*.8); st=ss(.085,.070,d)*F_(p); return mix(k,H('#d5161c'),st)
    return [M(lambda p:norm(p)-.88,c,spec=.25,gloss=7,bump=lambda p:noise(p,38,1),ba=.003)]
@art('beach-ball',rot(z=24,x=-24))
def _():
    cs=['#e8262c','#ffffff','#1f7fe0','#ffffff','#ffcf1e','#ffffff']
    def c(p,n):
        a=(ang(p[:,0],p[:,2])/(2*np.pi)*6)%6; k=flat(p,'#ffffff')
        for i,h in enumerate(cs): k=mix(k,H(h),(ss(i-.012,i+.012,a)*(1-ss(i+.988,i+1.012,a))))
        return mix(k,H('#f7f7f7'),ss(.17,.155,np.hypot(p[:,0],p[:,2])))
    return [M(lambda p:norm(p)-.90,c,spec=.9,gloss=16,sheen=.16)]
@art('golf-ball',T(-6))
def _():
    F=(fib(330)*.86).astype(f32)+A(0,-.02,0)
    def f(p):
        d=norm(p-A(0,-.02,0))-.86; k=np.abs(d)<.12; e=np.full(len(p),1.,f32); q=p[k]; r=np.empty(len(q),f32)
        for i in range(0,len(q),50000): r[i:i+50000]=near(q[i:i+50000],F)**2
        e[k]=np.sqrt(r); return (d+.022*np.maximum(1-(e/.070)**2,0))*.85
    return [M(f,'#f8f8f7',spec=.4,gloss=12,ao=.8)]
@art('baseball-bat',rot(z=40))
def _():
    w=lambda p,n:mix(two('#e3b26e','#cc9145',3)(p*A(4,.4,4),n),H('#b07a34'),ss(.55,.75,noise(p*A(9,.4,9),2,2))*.4)
    b=lambda p:lathe(p,sprof([(.10,-1.10),(.165,-1.02),(.175,-.7),(.155,-.3),(.09,.15),(.060,.55),(.060,.98)])+[(.10,1.02),(.10,1.08),(.05,1.10)],rd=.01)*.9
    return [M(b,lambda p,n:mix(w(p,n),H('#2b2c30'),ss(.50,.52,p[:,1])*ss(.97,.95,p[:,1])),spec=.5,gloss=12,bump=lambda p:np.sin((p[:,1]+p[:,0]*.4)*70)*(p[:,1]>.52)*(p[:,1]<.95),ba=.005)]
@art('barbell',rot(z=-20)@rot(y=-24))
def _():
    X=rot(z=90); out=[M(lambda p:cap(p,(-1.02,0,0),(1.02,0,0),.045),STEEL,metal=.8,spec=.6)]
    pl=lambda p:np.min([cyl(p,(s*x,0,0),r,h,.03,X) for s in(1,-1) for x,r,h in((.56,.48,.06),(.70,.38,.055),(.82,.28,.05))],0)
    return out+[M(pl,lambda p,n:mix(flat(p,'#33353a'),H('#d8232a'),(np.abs(np.abs(p[:,0])-.56)<.075)*1.),spec=.5,gloss=14),M(lambda p:np.min([cyl(p,(s*.93,0,0),.085,.05,.02,X) for s in(1,-1)],0),STEEL,metal=.75,spec=.6)]
@art('puzzle-cube',rot(y=-32)@rot(x=0)) if 0 else (lambda f:f)
def _(): pass
VC=rot(x=-24)@rot(y=36)
@art('colored-puzzle-cube',VC)
def _():
    cs=dict(x='#f4f5f6',X='#d8232a',y='#ffd21e',z='#1f9d3c',Z='#1f6fe0',Y='#ff7a14'); rs=np.random.RandomState(3); pal=[H(c) for c in('#d8232a','#ffd21e','#1f9d3c','#1f6fe0','#ff7a14','#f4f5f6')]; idx=rs.randint(0,6,(3,3,3))
    g=.44
    def f(p): q=(p/g); i=np.clip(np.round(q),-1,1); l=np.abs(p-i*g)-(g/2-.012-.045); return norm(np.maximum(l,0))+np.minimum(l.max(1),0)-.045
    def c(p,n):
        i=(np.clip(np.round(p/g),-1,1)+1).astype(int); ax=np.abs(n).argmax(1); u=p-(i-1)*g; o=np.array([[1,2],[0,2],[0,1]])[ax]; a=np.abs(np.take_along_axis(u,o,1)); r=np.maximum(a-(.165-.05),0); s=ss(.055,.048,np.hypot(r[:,0],r[:,1])); k=np.array(pal)[idx[ax,np.take_along_axis(i,o[:,:1],1)[:,0],np.take_along_axis(i,o[:,1:],1)[:,0]]]
        return mix(flat(p,'#1b1c1f'),k,s)
    return [M(f,c,spec=.55,gloss=16,ao=.7,rim=.8)]
@art('twenty-sided-die',rot(x=0))
def _():
    g=(1+5**.5)/2; N=[(s1,s2,s3) for s1 in(1,-1) for s2 in(1,-1) for s3 in(1,-1)]+[v for a in(1,-1) for b in(1,-1) for v in((0,a/g,b*g),(a/g,b*g,0),(a*g,0,b/g))]; N=np.array(N,float); N/=np.linalg.norm(N,axis=1)[:,None]
    z=np.array([1,1,1])/3**.5; 
    def al(a,b): v=np.cross(a,b); c=a@b; K_=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); return np.eye(3)+K_+K_@K_/(1+c)
    R0=al(z,np.array([0,-.10,1])/np.hypot(1,.1)); N=(R0@N.T).T; i0=(N@np.array([0,-.1,1])).argmax(); best=None
    # spin so the front triangle points up
    for d in range(0,120,2):
        Rz=rot(z=d); M_=(Rz@N.T).T; nb=[v for v in M_ if .70<v@np.array([0,-.1,1])/np.hypot(1,.1)<.80]
        if nb: sc=max(v[1] for v in nb); best=max(best or (-9,0),(sc,d))
    N=(rot(z=best[1])@N.T).T.astype(f32)
    from PIL import ImageDraw,ImageFont; t=Image.new('L',(256,256),0); ImageDraw.Draw(t).text((128,128),'20',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',120),fill=255,anchor='mm'); t=np.array(t)/255
    def c(p,n):
        k=two('#d0202c','#a00f1e',2.5)(p,n); u=np.clip(((p[:,0]/.62+.5)*256).astype(int),0,255); v=np.clip(((p[:,1]-.02)/.62*256+128).astype(int),0,255); return mix(k,H('#fff8e8'),t[v,u]*(p[:,2]>.6)*(np.abs(p[:,0])<.3))
    return [M(lambda p:(p@N.T).max(1)*1.0-.76+0*smax(p[:,0],p[:,0],.01) if 0 else np.log(np.exp((p@N.T-.76)*60).sum(1))/60,c,spec=.6,gloss=10,sheen=.05)]
@art('spinning-top',rot(z=14)@T(-12))
def _():
    pr=sprof([(.05,-.52),(.20,-.46),(.62,-.22),(.80,.02),(.56,.30),(.22,.62),(.06,.86)])+[(.015,.98)]
    def c(p,n): y=p[:,1]; k=flat(p,'#e2262c'); 
    def col(p,n):
        k=flat(p,'#e2262c'); y=p[:,1]
        for a,b,h in((-.30,-.17,'#ffd21e'),(-.05,.10,'#1f7fe0'),(.22,.34,'#ffd21e'),(.60,2,'#c6cbd2')): k=mix(k,H(h),ss(a-.006,a+.006,y)*(1-ss(b-.006,b+.006,y)))
        return k
    return [M(lambda p:lathe(p,pr,rd=.015)*.9,col,spec=.8,gloss=18,sheen=.12),M(lambda p:smin(cap(p,(0,-.52,0),(0,-.88,0),.05),ball(p,(0,-.94,0),.085),.04),'#e3b26e',spec=.45)]
@art('steelpan',T(-1)) if 0 else (lambda f:f)
def _(): pass
@art('xylophone',rot(z=-8)@rot(x=-58))
def _():
    cs=['#e8262c','#ff7a14','#ffd21e','#5fc23a','#1f9d8c','#1f7fe0','#5a4ad8','#a83fd0']; out=[M(lambda p:np.minimum(cap(p,(-.98,0,-.36),(.98,0,-.20),.055),cap(p,(-.98,0,.40),(.98,0,.22),.055)),two('#c98f4a','#a86a2c',4),spec=.3)]
    for i,h in enumerate(cs):
        x=-.84+i*.24; L_=.62-.040*i; out.append(M(lambda p,x=x,L_=L_:box(p,(x,-.09,.02),(.098,.035,L_),.03),lambda p,n,x=x,L_=L_,h=h:mix(flat(p,h),H('#e9edf1'),ss(.032,.024,np.hypot(p[:,0]-x,np.abs(p[:,2]-.02)-L_*.62))),spec=.5,gloss=18,flat=.8))
    for a,b in(((-.70,-.24,.72),(.20,-.26,.10)),((.86,-.24,.72),(.34,-.26,-.28))): out+=[M(lambda p,a=a,b=b:cap(p,a,b,.024),'#e3b26e',spec=.3),M(lambda p,b=b:ball(p,b,.085),'#e2262c',spec=.8)]
    return out
# ------------------------------------------------ things
@art('anvil',rot(y=-22,x=-14))
def _():
    f=lambda p:smin(smin(box(p,(.14,-.30,0),(.50,.18,.24),.04),cap(p,(-.30,-.34,0),(-.92,-.42,0),.17,.02),.06),smin(box(p,(.06,.10,0),(.22,.30,.16),.05),box(p,(.06,.50,0),(.56,.13,.32),.05),.22),.18)
    return [M(f,two('#5a6069','#3c4047',4),spec=.5,gloss=9,metal=.25,bump=lambda p:noise(p,22,2),ba=.005)]
@art('barrel',T(-14))
def _():
    f=lambda p:smax(ell(p,(0,0,0),(.70,1.30,.70)),np.abs(p[:,1])-.80,.03)-.0
    def c(p,n):
        a=ang(p[:,0],p[:,2]); u=np.abs(((a/(2*np.pi)*18)%1)-.5); i=np.floor(a/(2*np.pi)*18); k=mix(flat(p,'#b8733a'),H('#8f5222'),(np.sin(i*12.9)*43758.5%1)*.7); k=mix(k,H('#6b3a14'),ss(.5,.75,noise(p*A(9,.6,9),2,2))*.4); return mix(k,H('#3a1c08'),ss(.465,.495,u)*.9*(np.abs(p[:,1])<.79))
    hoop=lambda p:np.min([np.maximum(np.abs(np.hypot(p[:,0],p[:,2])-R_)-.022,np.abs(p[:,1]-y)-.065)-.008 for y,R_ in((-.62,.625),(-.28,.690),(.28,.690),(.62,.625))],0)
    top=M(lambda p:cone2(p,.52,.52,-.815,-.78,.005),lambda p,n:mix(two('#a5652f','#8a4f22',3)(p*A(1,1,5),n),H('#3a1c08'),ss(.46,.49,np.abs(((p[:,0]*5)%1)-.5))*.8),spec=.1)
    return [M(f,c,spec=.25,gloss=8),M(hoop,'#6f757e',metal=.6,spec=.5),top]
@art('gold-bar',rot(x=-28)@rot(y=32))
def _():
    f=lambda p:(lambda k:np.maximum(np.maximum(np.abs(p[:,0])-(.94-.18*k),np.abs(p[:,2])-(.46-.18*k)),np.abs(p[:,1]-.0)-.26))(np.clip((.26-p[:,1])/.52,0,1))*.85-.02
    ins=lambda p:np.maximum(np.maximum(np.abs(p[:,0])-.60,np.abs(p[:,2])-.17),np.abs(p[:,1]+.28)-.03)-.01
    return [M(lambda p:smax(f(p),-ins(p),.02),lambda p,n:mix(flat(p,'#ffcf3a'),H('#e8a31a'),noise(p,2.5,2)),spec=.8,gloss=10,metal=.28,sheen=.15)]
@art('horseshoe',rot(z=0)@rot(x=-8))
def _():
    P=[(.40,.78),(.62,.35),(.66,-.10),(.46,-.56),(0,-.76),(-.46,-.56),(-.66,-.10),(-.62,.35),(-.40,.78)]
    c3=[(x,y,0) for x,y in P]; cv,_r=curve(c3,[1]*9,14)
    f=lambda p:(lambda d,z:np.maximum(d-.175,np.abs(z)-.07))(chain(np.stack([p[:,0],p[:,1],0*p[:,2]],1),cv,0.),p[:,2])-.02
    hs=[cv[i] for i in(14,28,42,70,84,98)]; H_=lambda p:np.min([np.hypot(p[:,0]-x,p[:,1]-y) for x,y,_ in hs],0)
    return [M(lambda p:smax(f(p),-(np.maximum(H_(p)-.035,-p[:,2]-.02)),.015),two('#8a929c','#6a717b',4),metal=.55,spec=.6,gloss=12,bump=lambda p:ss(.05,.03,np.abs(chain(np.stack([p[:,0],p[:,1],0*p[:,2]],1),cv,0.)))*-1.,ba=.02)]
@art('gavel',rot(z=-34)@rot(y=0))
def _():
    w=two('#9a4f22','#6b3010',3); X=rot(z=90)
    hd=lambda p:lathe(p,[(.20,-.44),(.25,-.42),(.25,-.32),(.20,-.30),(.215,-.0),(.20,.30),(.25,.32),(.25,.42),(.20,.44)],(0,-.44,0),X,rd=.015)
    return [M(hd,w,spec=.65,gloss=14,sheen=.08),M(lambda p:np.min([cone2((p-A(0,-.44,0))@X-A(0,y,0),.225,.225,-.03,.03,.01) for y in(-.20,.20)],0),'#e8b83a',metal=.3,spec=.7),M(lambda p:lathe(p,sprof([(.05,-.30),(.05,.1),(.075,.5),(.085,.86)])+[(.05,.94)],rd=.01),w,spec=.6,gloss=14)]
@art('hair-dryer',rot(y=-14,z=-6))
def _():
    X=rot(z=90); c=two('#e8408a','#cf2470',2.5)
    b=lambda p:smin(lathe(p,sprof([(.20,-.52),(.30,-.44),(.33,-.2),(.27,.12)])+[(.22,.34)],(.24,-.30,0),X,rd=.02),tube(p,[(.36,-.16,0),(.36,.30,0),(.26,.80,0)],[.14,.115,.12]),.10)
    return [M(b,c,spec=.75,gloss=18,sheen=.12),M(lambda p:lathe(p,[(.215,-.16),(.20,.16),(.17,.17)],(-.24,-.30,0),X,rd=.01),K,spec=.5),M(lambda p:cyl(p,(.79,-.30,0),.20,.03,.02,X),K,spec=.4,bump=lambda p:np.sin((p[:,1]+.3)*90),ba=.01),M(lambda p:np.min([box(p,(.33,y,.115),(.035,.05,.025),.015) for y in(.12,.26)],0),'#f4f5f6',spec=.4),M(lambda p:tube(p,[(.26,.88,0),(.24,.98,0),(.36,1.06,0),(.60,1.02,0)],[.045,.035,.03,.03]),K,spec=.3)]
@art('paint-roller',rot(z=24))
def _():
    X=rot(z=90)
    return [M(lambda p:cyl(p,(0,-.62,0),.24,.62,.05,X),lambda p,n:mix(two('#2f8fff','#1a6fe0',5)(p,n),H('#ffffff'),0*p[:,0]),spec=.35,gloss=9,bump=lambda p:noise(p,26,2),ba=.03),M(lambda p:tube(p,[(.64,-.62,0),(.80,-.62,0),(.82,-.50,0),(.80,-.20,0),(.40,-.14,0),(.02,-.12,0),(0,-.02,0),(0,.20,0)],[.030]*8),STEEL,metal=.8,spec=.6),M(lambda p:lathe(p,sprof([(.07,.12),(.095,.20),(.085,.40),(.11,.65),(.10,.92)])+[(.06,1.0)],rd=.015),'#e8262c',spec=.7,gloss=16),M(lambda p:cyl(p,(.655,-.62,0),.13,.02,.01,X),'#33353a')]
@art('paper-airplane',rot(z=-14)@rot(y=-36,x=-30)) if 0 else (lambda f:f)
def _(): pass
@art('pillow',rot(z=-10)@rot(x=-50))
def _():
    def f(p):
        x,z=np.abs(p[:,0]),np.abs(p[:,2]); X=.96-.11*(1-np.clip(z/.70,0,1)**2); Z=.70-.10*(1-np.clip(x/.96,0,1)**2); u,v=np.clip(x/X,0,1),np.clip(z/Z,0,1)
        t=.42*(1-u**2.2)**.62*(1-v**2.2)**.62; out=np.maximum(np.maximum(x-X,z-Z),0); return np.maximum(np.abs(p[:,1])-t-.022,out-.012)*.38
    def fold(p):
        x,z=p[:,0],p[:,2]; o=0
        for sx in(1,-1):
            for sz in(1,-1):
                dx,dz=.94*sx-x,.68*sz-z; r=np.hypot(dx,dz); a=np.arctan2(dz*sz,dx*sx); o=o+np.sin(a*9+.6*sx)*np.exp(-((r-.26)/.17)**2)
        return .55*o+.9*noise(p*A(1,.3,1.2),1.9,1,7)
    return [M(f,lambda p,n:mix(flat(p,'#ffffff'),H('#dfe9f6'),ss(.35,.7,noise(p,2.2,2))*.6),spec=.03,rim=.75,ao=.6,bump=fold,ba=.035)]
@art('remote-control',rot(z=24)@rot(x=-22))
def _():
    bt=[]; 
    for r in range(4):
        for i in range(3): bt.append(((i-1)*.15,.02+r*.155,'#5b6069'))
    out=[M(lambda p:box(p,(0,0,0),(.32,.94,.10),.09),two('#2f3136','#1d1e22',3),spec=.5,gloss=12,sheen=.06),M(lambda p:cyl(p,(-.17,-.74,.10),.060,.03,.02,rot(x=90)),'#e8262c',spec=.6),M(lambda p:np.hypot(np.hypot(p[:,0],p[:,1]+.32)-.17,p[:,2]-.10)-.045,'#4b4f57',spec=.5),M(lambda p:cyl(p,(0,-.32,.10),.075,.035,.02,rot(x=90)),'#8a919b',spec=.6)]
    return out+[M(lambda p:np.min([box(p,(x,y,.105),(.052,.048,.025),.022) for x,y,_ in bt],0),'#6b717b',spec=.5),M(lambda p:np.min([box(p,(x,.70,.105),(.052,.040,.025),.022) for x in(-.15,0,.15)],0),lambda p,n:np.where((p[:,0]<-.07)[:,None],H('#2fae4c'),np.where((p[:,0]<.07)[:,None],H('#ffc21e'),H('#2f8fff'))).astype(f32),spec=.5)]
@art('rubber-stamp',T(-16))
def _():
    w=two('#b8733a','#8f5222',3)
    return [M(lambda p:lathe(p,sprof([(.10,-.96),(.24,-.86),(.27,-.68),(.16,-.42),(.10,-.10),(.13,.16)])+[(.30,.28)],rd=.015),w,spec=.6,gloss=14),M(lambda p:box(p,(0,.42,0),(.62,.15,.36),.04),w,spec=.45),M(lambda p:box(p,(0,.62,0),(.58,.06,.32),.01),'#d8232a',spec=.2)]
@art('metal-spring',rot(z=18)@T(-10))
def _():
    P=[(.38*np.cos(t),-.84+1.68*t/(2*np.pi*7),.38*np.sin(t)) for t in np.linspace(0,2*np.pi*7,260)]
    return [M(lambda p:chain(p,P,.066),'#b4bbc4',metal=.7,spec=.7,gloss=14)]
GR=lambda p:ss(.50,.66,noise(p,2.1,4,11))
@art('dirty-sponge',rot(x=-30)@rot(y=30))
def _():
    por=lambda p:np.maximum(noise(p,7,2)-.60,0)+np.maximum(noise(p,15,1,5)-.68,0)
    return [M(lambda p:box(p,(0,.08,0),(.84,.26,.52),.07)+.16*por(p),lambda p,n:mix(mix(two('#f0cd4a','#dcab2c',4)(p,n),H('#5f4318'),GR(p)*.80),H('#7a5210'),ss(.0,.10,por(p))*.8),spec=.06,ao=.8),M(lambda p:box(p,(0,-.24,0),(.84,.085,.52),.05),lambda p,n:mix(two('#3f9a4a','#256e33',12,3)(p,n),H('#4a3a1c'),GR(p)*.75),spec=.04,bump=lambda p:noise(p,30,3),ba=.05)]
@art('starfish',rot(z=8)@rot(x=-14))
def _():
    A5=[(.86*np.sin(2*np.pi*i/5),-.86*np.cos(2*np.pi*i/5),0) for i in range(5)]
    def f(p):
        d=ell(p,(0,0,0),(.36,.36,.20))
        for a in A5: d=smin(d,cap(p,(0,0,0),a,.235,.085),.14)
        return np.maximum(d,np.abs(p[:,2])-.30)
    pts=np.array([(np.sin(a+o)*r,-np.cos(a+o)*r) for a in [2*np.pi*i/5 for i in range(5)] for r in np.linspace(.1,.86,9) for o in((0,) if r>.75 else (0,.16/r**.6 if r>.15 else .3,-.16/r**.6 if r>.15 else -.3))],f32)
    dd=lambda p:near(p[:,:2],pts)
    def D(p):
        o=np.empty(len(p),f32)
        for i in range(0,len(p),60000): o[i:i+60000]=dd(p[i:i+60000])
        return o
    return [M(f,lambda p,n:mix(two('#ff8a3a','#f0621a',4)(p,n),H('#ffd9a0'),ss(.034,.022,D(p))*(p[:,2]>0)),spec=.3,gloss=9,bump=lambda p:np.maximum(1-D(p)/.045,0)+.3*noise(p,20,2),ba=.03)]
@art('sea-urchin')
def _():
    F=fib(210); 
    def sp(p):
        d=norm(p)-.42; u=p/np.maximum(norm(p)[:,None],1e-6)
        for i in range(0,len(F),1): pass
        o=np.empty(len(p),f32); f=F.astype(f32)
        for i in range(0,len(p),60000):
            q=p[i:i+60000]; dt=q@f.T; j=dt.argmax(1); a=dt[np.arange(len(q)),j]; e=np.sqrt(np.maximum((q*q).sum(1)-a*a,0)); L_=.80+.16*((j*7919)%13)/13; o[i:i+60000]=np.maximum(e-.034*np.clip(1.05-a/L_,0.02,1),a-L_)
        return smin(d,o,.04)*.6
    return [M(sp,lambda p,n:mix(flat(p,'#3a1f5c'),H('#9a6fd0'),ss(.45,.95,norm(p))*.7),spec=.4,gloss=10,ao=.6)]
@art('steering-wheel',rot(x=-10))
def _():
    sp=lambda p:smin(smin(box(p,(0,.04,-.02),(.72,.075,.05),.04),box(p,(0,.42,-.02),(.10,.40,.05),.04),.10),cyl(p,(0,.06,.02),.27,.075,.05,rot(x=90)),.08)
    return [M(sp,two('#3a3c42','#26272b',3),spec=.4),M(lambda p:torus(p,(0,0,0),.80,.105)-.006*np.cos(np.arctan2(p[:,1],p[:,0])*0),two('#2c2d32','#17181b',3),spec=.5,gloss=10,sheen=.08),M(lambda p:np.hypot(np.hypot(p[:,0],p[:,1]-.06)-.14,p[:,2]-.095)-.014,STEEL,metal=.7),M(lambda p:np.min([box(p,(s*.45,.04,.035),(.10,.035,.02),.02) for s in(1,-1)],0),'#8a919b',spec=.5)]
@art('treasure-chest',rot(x=-24)@rot(y=-26))
def _():
    w=lambda p,n:mix(two('#a5602a','#7f431a',3)(p*A(.6,4,1.2),n),H('#3a1c08'),ss(.44,.49,np.abs(((p[:,1]*4.6+.1)%1)-.5))*.8)
    LR=rot(x=52); c0=np.array([0,-.02,-.50])-LR@np.array([0,0,-.50])
    if (c0+LR@np.array([0,0,.5]))[1]>0: LR=rot(x=-52); c0=np.array([0,-.02,-.50])-LR@np.array([0,0,-.50])
    hole=lambda p:box(p,(0,.20,0),(.72,.44,.40),.02); lq=lambda p:loc(p,tuple(c0),LR)
    body=lambda p:smax(box(p,(0,.38,0),(.82,.36,.50),.03),-hole(p),.01)
    shell=lambda q,R_,X:np.maximum(np.maximum(np.hypot(q[:,1],q[:,2])-R_,q[:,1]),np.abs(q[:,0])-X)
    lid=lambda p:(lambda q:smax(shell(q,.485,.80)-.015,-np.maximum(np.hypot(q[:,1],q[:,2])-.40,np.abs(q[:,0])-.72),.01))(lq(p))
    lidb=lambda p:(lambda q:np.maximum(np.min([np.maximum(np.maximum(np.hypot(q[:,1],q[:,2])-.535,np.abs(q[:,0]-x)-.07),q[:,1]-.01)-.01 for x in(-.70,0,.70)]+[box(q,(0,.0,0),(.835,.045,.52),.012)],0),-np.maximum(np.hypot(q[:,1],q[:,2])-.42,np.abs(q[:,0])-.72)))(lq(p))
    bands=lambda p:np.maximum(np.min([box(p,(x,.38,0),(.07,.375,.525),.015) for x in(-.70,.70)]+[box(p,(0,.05,0),(.845,.045,.525),.015),box(p,(0,.70,0),(.845,.05,.525),.015)],0),-hole(p))
    rs=np.random.RandomState(5); C=[]
    for a in range(400):
        x,z=rs.uniform(-.62,.62),rs.uniform(-.30,.34); y=.03-.17*(1-(x/.75)**2)*(1-(z/.50)**2)-rs.uniform(0,.03)
        if all((x-a_)**2+(z-b_)**2>.125**2 for a_,_,b_,_ in C): C.append((x,y,z,rot(y=rs.uniform(0,360))@rot(x=rs.uniform(-38,38))))
    pile=lambda p:box(p-A(0,1,0)*(.17*(1-(p[:,0]/.75)**2)*(1-(p[:,2]/.50)**2))[:,None]*-1,(0,.24,0),(.71,.19,.39),.03)*.8
    def cd(p):
        d=np.full(len(p),9.,f32)
        for x,y,z,R in C:
            m=norm(p-A(x,y,z))-.15; k=m<np.minimum(d,.12); d=np.where(k,d,np.minimum(d,np.maximum(m,.02)))
            if k.any(): q=loc(p[k],(x,y,z),R); r=np.hypot(q[:,0],q[:,2]); e=np.maximum(r-.122,np.abs(q[:,1])-.020+.010*ss(.100,.086,r))-.006; d[k]=np.minimum(d[k],e)
        return d*.9
    gold=lambda p,n:mix(flat(p,'#ffd040'),H('#eda41a'),noise(p,5,2)); g2=dict(metal=.25,spec=.6)
    return [M(body,w,spec=.25),M(lid,w,spec=.25),M(bands,'#e0a82e',**g2),M(lidb,'#e0a82e',**g2),M(pile,'#c9820f',spec=.2),M(cd,gold,spec=.4,gloss=12,metal=.12,ao=.9),M(lambda p:box(p,(0,.20,.53),(.12,.14,.03),.03),lambda p,n:mix(gold(p,n),H('#3a1c08'),np.maximum(disc(p,0,.17,.035),label(-.014,.014,.17,.26,0)(p))),spec=.6),M(lambda p:np.minimum(ball(p,(.36,-.10,.27),.085),ball(p,(-.33,-.13,.22),.08)),lambda p,n:np.where((p[:,0]>0)[:,None],H('#e0142c'),H('#1f7fe0')).astype(f32),spec=.95)]
@art('flaming-torch',rot(z=14))
def _():
    h=lambda p:cone2(p,.17,.075,-.06,1.0,.03)
    return [M(h,two('#a5602a','#7f431a',3),spec=.25,bump=lambda p:noise(p*A(8,.7,8),2,2),ba=.02),M(lambda p:np.min([cone2(p,r,r-.012,y,y+.10,.02) for y,r in((-.08,.20),(.14,.175))],0),'#d8a02a',metal=.3,spec=.6),M(lambda p:_fl(p,1),lambda p,n:_flc(p),spec=.12,gloss=6,ao=0,rim=.25,flat=.75)]
def _fl(p,s):
    q=p-A(0,-.10,0); d=ell(q,(0,-.20,0),(.36,.34,.30))
    for pts,rs in((((0,-.3,0),(.05,-.62,0),(-.06,-.90,0),(.03,-1.12,0)),(.27,.20,.10,.01)),(((.14,-.25,0),(.32,-.48,0),(.27,-.70,0)),(.19,.10,.01)),(((-.15,-.25,0),(-.33,-.42,0),(-.33,-.60,0)),(.18,.10,.01))): d=smin(d,tube(q,pts,rs),.10)
    return d
def _flc(p):
    x,y=p[:,0],p[:,1]+.10; k=grad(p,1,-1.2,.1,'#ff3a12','#ff6a12','#ff9a1a'); a=ss(1.05,.75,np.hypot(x/.25,(y+.20)/np.where(y<-.2,.50,.25))); b=ss(1.05,.7,np.hypot(x/.15,(y+.12)/np.where(y<-.12,.30,.17))); return mix(mix(k,H('#ffd23a'),a),H('#fff8d0'),b)
@art('campfire',T(-10))
def _():
    lg_=[((-.80,.62,.10),(.62,.80,.30)),((.80,.62,.10),(-.62,.80,.30)),((-.50,.86,-.2),(.55,.62,.46))]
    def lc(p,n):
        k=two('#8a4f22','#5f3010',5)(p*A(1,4,4),n)
        for a,b in lg_:
            a,b=np.array(a),np.array(b); u=(b-a)/np.linalg.norm(b-a)
            for e,s in((a,-1),(b,1)): q=p-A(*e); t=(q@u.astype(f32))*s; r=norm(q-t[:,None]*u.astype(f32)*s); k=mix(k,mix(flat(p,'#e8c48a'),H('#a8743a'),np.sin(r*90)*.5+.5),(t>-.012)*(r<.125))
        return k
    logs=lambda p:np.min([(lambda q,L_:np.maximum(np.hypot(q[:,0],q[:,2])-.135,np.abs(q[:,1])-L_))(*_al(p,a,b)) for a,b in lg_],0)-.012
    big=lambda p:_fl((p-A(0,.60,.12))/1.25,1)*1.12
    st_=lambda p:np.min([ell(p,(.98*np.sin(a),.90,.50*np.cos(a)+.05),(.17,.11,.13)) for a in np.linspace(-1.6,1.6,9)],0)
    return [M(st_,two('#a4aab2','#7a8089',5),spec=.15),M(logs,lc,spec=.1,bump=lambda p:noise(p*A(1,4,4),9,2),ba=.015),M(big,lambda p,n:_flc((p-A(0,.60,.12))/1.25),spec=.12,gloss=6,ao=0,rim=.25,flat=.75)]
def _al(p,a,b):
    a,b=np.array(a,float),np.array(b,float); u=(b-a)/np.linalg.norm(b-a); v=np.cross(u,[0,0,1.]); v/=np.linalg.norm(v); w=np.cross(u,v); R=np.stack([v,u,w],1).astype(f32); return (p-((a+b)/2).astype(f32))@R,np.linalg.norm(b-a)/2
@art('lantern',T(-10))
def _():
    glass=lambda p:lathe(p,sprof([(.22,-.34),(.36,-.10),(.38,.12),(.28,.36)]),rd=.01)
    gc=lambda p,n:mix(mix(flat(p,'#ffe9a0'),H('#ffc23a'),ss(.05,.36,np.abs(p[:,0]))),H('#fffbe8'),np.exp(-((p[:,0]/.10)**2+((p[:,1]-.14)/.20)**2)))
    m='#c2342a'; fr=lambda p:np.min([lathe(p,[(.10,-.62),(.16,-.60),(.18,-.48),(.30,-.40),(.30,-.34),(.2,-.32)],rd=.015),lathe(p,[(.28,.34),(.36,.38),(.38,.44),(.50,.52),(.52,.80),(.48,.86)],rd=.015)],0)
    cage=lambda p:np.min([tube(p,[(.30*np.sin(a),-.36,.30*np.cos(a)),(.42*np.sin(a),.02,.42*np.cos(a)),(.36*np.sin(a),.40,.36*np.cos(a))],[.016]*3,8) for a in np.arange(4)*np.pi/2+.55],0)
    return [M(glass,gc,spec=.8,gloss=20,rim=.5,ao=.2,flat=.6),M(fr,m,spec=.6,gloss=14),M(cage,m,spec=.5),M(lambda p:tube(p,[(-.50,.46,0),(-.60,.0,0),(-.52,-.56,0),(0,-.96,0),(.52,-.56,0),(.60,.0,0),(.50,.46,0)],[.022]*7),STEEL,metal=.6),M(lambda p:cyl(p,(.52,.62,.14),.055,.03,.01,rot(z=90)),'#e0a32a',spec=.6)]
@art('vinyl-record',rot(x=-6))
def _():
    def c(p,n):
        r=np.hypot(p[:,0],p[:,1]); a=np.arctan2(p[:,1],p[:,0]); k=mix(flat(p,'#17181b'),H('#2c2e33'),(.5+.5*np.sin(r*190))*.6); g=np.abs(np.cos(a+.75))**14*ss(.36,.5,r)*ss(.93,.85,r); k=mix(k,H('#aab2bf'),g*.65); k=mix(k,H('#e2262c'),ss(.345,.335,r)); k=mix(k,H('#ffd9a0'),ss(.012,.006,np.abs(r-.29))); k=mix(k,H('#fff3df'),label(-.17,.17,-.20,-.15,.02)(p)+label(-.10,.10,.13,.16,.01)(p)); return mix(k,H('#0a0a0b'),ss(.045,.035,r))
    return [M(lambda p:cyl(p,(0,0,0),.94,.03,.02,rot(x=90)),c,spec=.15,rim=.8)]
@art('cylinder-shape',T(-20)) if 0 else (lambda f:f)
def _(): pass
@art('disco',0) if 0 else (lambda f:f)
def _(): pass
# ------------------------------------------------ planets
def planet(name,col,view=rot(z=-16),bump=None,ba=0,ring=None):
    @art(name,view)
    def _():
        def c(p,n): return col(p)
        o=[M(lambda p:norm(p)-.90,c,spec=.12,gloss=4,rim=1.25,bump=bump,ba=ba)]
        return o+(ring or [])
def bands(p,cs,w=.10,f=2.2):
    y=p[:,1]+w*(noise(p*A(1.0,3.5,1.0),f,4)-.5); t=(y+.95)/1.9*(len(cs)-1); i=np.clip(np.floor(t).astype(int),0,len(cs)-2); C=np.array([H(c) for c in cs]); u=ss(.2,.8,t-i); return mix(C[i],C[i+1],u)
def jup(p):
    k=bands(p,['#a98a6c','#c9ad8a','#efe3cd','#c98d5a','#f4e8d2','#fbf3e2','#b8683c','#e2bd90','#f2e4ca','#c79468','#dcc29c','#a98a6c'],.16,2.6); e=np.hypot((p[:,0]-.30)/.21,(p[:,1]-.30)/.115); return mix(mix(k,H('#fbeedb'),ss(1.35,1.1,e)*(p[:,2]>0)*.8),H('#c8452a'),ss(1.05,.75,e)*(p[:,2]>0)*.95)
planet('jupiter',jup)
crat=lambda s,n,r0,r1:(lambda rs:[(v/np.linalg.norm(v)*.90,rs.uniform(r0,r1)) for v in rs.randn(n,3)])(np.random.RandomState(s))
def crb(C):
    def b(p):
        o=np.zeros(len(p),f32)
        for c,r in C: d=norm(p-A(*c))/r; o+=np.where(d<1,-.9*(1-d**2)*r*8,0)+np.exp(-((d-1.05)/.14)**2)*r*3
        return o
    return b
Cm=crat(3,60,.04,.17); Cr=crat(8,26,.03,.11)
planet('mars',lambda p:(lambda k:mix(k,H('#fbf4ee'),ss(-.76,-.84,p[:,1]+.06*noise(p,6,3))))(mix(mix(flat(p,'#e0703a'),H('#a83e1c'),ss(.42,.66,noise(p,2.4,5,3))*.85),H('#f3a468'),ss(.56,.75,noise(p,3.2,4,9))*.6)),bump=crb(Cr),ba=.012)
planet('mercury',lambda p:mix(mix(flat(p,'#a8a29c'),H('#7a736d'),ss(.4,.65,noise(p,2.6,5,3))),H('#d6d0c9'),ss(.58,.75,noise(p,5,3,9))*.6),bump=crb(Cm),ba=.045)
planet('venus',lambda p:(lambda q:mix(mix(flat(p,'#f2c878'),H('#cf8a34'),ss(.38,.66,noise(q,2.2,5,3))*.8),H('#fff0c8'),ss(.52,.74,noise(q,2.8,4,8))*.75))(p*A(.9,2.6,.9)+.25*noise(p,2,2)[:,None]))
planet('neptune',lambda p:(lambda k:mix(mix(k,H('#e8f3ff'),ss(.60,.72,noise(p*A(1,7,1),2.4,3,6))*.7),H('#173a9c'),ss(1.05,.7,np.hypot((p[:,0]+.22)/.20,(p[:,1]-.12)/.10))*(p[:,2]>0)*.75))(bands(p,['#2f5fd8','#3f7bec','#4a90f5','#3a72e6','#5a9cf8','#3b74e6','#2f5fd8'],.14,2)))
planet('uranus',lambda p:bands(p,['#d9f6f6','#b8ecee','#9fe0e6','#93dae3','#8fd3df','#86cbd9'],.03,2),rot(z=-24),ring=[M(lambda p:(lambda q:np.minimum(np.maximum(np.abs(np.hypot(q[:,0],q[:,2])-1.28)-.016,np.abs(q[:,1])-.008),np.maximum(np.abs(np.hypot(q[:,0],q[:,2])-1.36)-.006,np.abs(q[:,1])-.006)))(p@rot(x=16,z=62)),'#b9c6cf',spec=.2,ao=0)])
# ------------------------------------------------ poo family + animals
def poo(name,mood):
    @art(name,T(-6))
    def _():
        def f(p):
            q=p-A(0,.52,0); d=smin(torus(q@rot(x=90),(0,0,0),.50,.27),ell(p,(0,.52,0),(.62,.24,.60)),.05); d=smin(d,smin(torus((p-A(0,.12,0))@rot(x=86),(0,0,0),.34,.235),ell(p,(0,.12,0),(.44,.22,.42)),.05),.05); d=smin(d,ell(p,(0,-.24,0),(.40,.24,.38)),.05); return smin(d,tube(p,[(0,-.38,0),(.10,-.60,0),(.02,-.82,0),(-.14,-.94,0)],[.22,.14,.07,.015]),.07)
        c=two('#8a5530','#6b3c1c',3); z=.60
        eyb=[M(lambda p,s=s:ell(p,(s*.225,.06,.50),(.155,.195,.10)),'#ffffff',spec=.2,rim=.7,ao=.5) for s in(1,-1)]+[M(lambda p,s=s:ell(p,(s*.205,.075,.575),(.078,.105,.05)),'#0d0a08',spec=0,ao=0,rim=0) for s in(1,-1)]+[M(lambda p,s=s:ball(p,(s*.205+.022,.035,.615),.022),'#ffffff',ao=0,rim=0,flat=1,spec=0) for s in(1,-1)]
        if mood=='angry':
            br=lambda p:np.minimum(cap(p,(-.40,-.20,.44),(-.08,-.055,.60),.045,.055),cap(p,(.40,-.20,.44),(.08,-.055,.60),.045,.055)); mo=lambda p:tube(p,[(-.24,.60,.70),(-.12,.49,.775),(.12,.49,.775),(.24,.60,.70)],[.03,.05,.05,.03])
        else:
            br=lambda p:np.minimum(cap(p,(-.40,-.10,.44),(-.14,-.21,.50),.028,.04),cap(p,(.40,-.10,.44),(.14,-.21,.50),.028,.04)); mo=lambda p:tube(p,[(-.24,.62,.70),(-.12,.49,.775),(.12,.49,.775),(.24,.62,.70)],[.03,.048,.048,.03])
        return [M(f,c,spec=.6,gloss=10,sheen=.10),*eyb,M(br,'#3a1c0a',spec=.2,ao=.3),M(mo,'#33180a',spec=.1,ao=.3)]
poo('angry-poo','angry'); poo('frowning-pile-of-poo','sad')
@art('goldfish',rot(z=-6)@rot(y=-14))
def _():
    b=lambda p:smin(ell(p,(-.20,.02,0),(.58,.42,.34)),cap(p,(.2,.0,0),(.52,-.02,0),.22,.11),.15)
    fin=lambda p,V,z=.0,h=.03:slab(p,smooth_poly(V,5),h,(0,0,z),rd=.02)
    tail=lambda p:np.minimum(fin(p,[(.46,-.04),(.70,-.34),(1.02,-.50),(1.06,-.30),(.90,-.06),(1.08,.22),(1.02,.46),(.70,.30)]),9+0*p[:,0])
    dor=lambda p:fin(p,[(-.42,-.34),(-.24,-.70),(.06,-.72),(.36,-.44),(.40,-.18),(-.1,-.25)]); an=lambda p:fin(p,[(.0,.36),(.10,.66),(.32,.60),(.40,.18)])
    fc=lambda p,n:mix(mix(flat(p,'#ff9a2a'),H('#ffc46a'),ss(.0,.9,np.abs(p[:,0]-.4)+np.abs(p[:,1]))*.7),H('#e8560e'),ss(.6,.95,np.sin(np.arctan2(p[:,1],p[:,0]-.35)*26)*.5+.5)*.5)
    def sc(p): x,y=p[:,0]*8.5,p[:,1]*8.5; r=np.floor(y); u=(x+.5*(r%2))%1-.5; v=y-r-.5; return np.hypot(u,v-.0)
    bc=lambda p,n:mix(mix(grad(p,1,-.4,.45,'#f7680e','#ff8a1c','#ffc35a'),H('#d84a08'),ss(.42,.60,sc(p))*.5*ss(-.52,-.36,p[:,0])),H('#ffb347'),ss(-.44,-.52,p[:,0])*.35)
    pf=lambda p:leafs(p,(-.16,.12,.33),rot(z=118,y=20),.36,.13,.05)
    return [M(b,bc,spec=.65,gloss=12,sheen=.08),M(tail,fc,spec=.3),M(dor,fc,spec=.3),M(an,fc,spec=.3),M(pf,fc,spec=.3),EYE((-.56,-.09,.245),.072,rot(y=-34)),M(lambda p:tube(p,[(-.775,.06,.06),(-.72,.10,.14),(-.66,.10,.20)],[.012,.016,.008]),'#a83a06',spec=0)]
@art('stingray',rot(x=-52)@rot(y=-30))
def _():
    f=lambda p:(lambda x,z:np.maximum(np.abs(p[:,1]+.10*np.sin(x*2.6)**2)-(.20*np.exp(-(x/.30)**2-((z+.05)/.42)**2)+.045*np.maximum(1-(x/.98)**2,0)+.004),(np.abs(x)/.98)**1.35+np.abs(z+.02-.10*np.abs(x))/.62-1)*.42)(p[:,0],p[:,2])
    t=lambda p:tube(p,[(0,-.02,-.48),(.05,-.02,-.86),(-.06,-.04,-1.26),(.10,-.02,-1.62)],[.06,.035,.02,.008])
    c=lambda p,n:mix(mix(two('#7d93a8','#5a7086',3)(p,n),H('#4fb3e8'),ss(.036,.028,np.min([np.hypot(p[:,0]-s*x,p[:,2]-z) for s in(1,-1) for x,z in((.12,-.2),(.30,-.05),(.32,.22),(.50,-.12),(.52,.12),(.70,-.02),(.18,.02),(.40,-.26),(.06,.45))],0))),H('#eef3f6'),ss(.0,.03,p[:,1])*0)
    return [M(lambda p:smin(f(p),t(p),.05),c,spec=.5,gloss=10,sheen=.08),EYE((.17,-.19,.34),.066,rot(x=-40)),EYE((-.17,-.19,.34),.066,rot(x=-40))]
def _flb(p):
    x,y=p[:,0],p[:,1]+.10; k=grad(p,1,-1.2,.1,'#1a3df0','#1f6bff','#2f9bff'); a=ss(1.05,.75,np.hypot(x/.25,(y+.20)/np.where(y<-.2,.50,.25))); b=ss(1.05,.7,np.hypot(x/.15,(y+.12)/np.where(y<-.12,.30,.17))); return mix(mix(k,H('#5fd8ff'),a),H('#f0fcff'),b)
@art('blue-fire')
def _(): return [M(lambda p:_fl(p,1),lambda p,n:_flb(p),spec=.12,gloss=6,ao=0,rim=.3,flat=.75)]
if __name__=='__main__': main()
