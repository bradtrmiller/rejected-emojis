from sculpt import *
ang=lambda x,z:np.arctan2(x,z)
rad=lambda x,z:np.sqrt(x*x+z*z)
T=lambda t:rot(x=t)          # tilt so we look down on the top
DOWN=T(-22)
def polar(p): return rad(p[:,0],p[:,2]),ang(p[:,0],p[:,2])
def cone2(p,r0,r1,y0,y1,rd=.02,mod=0):
    r=rad(p[:,0],p[:,2])-mod; return poly2(r,p[:,1],[(0,y0+rd),(r0-rd,y0+rd),(r1-rd,y1-rd),(0,y1-rd)])*.92-rd
def fib(n): i=np.arange(n)+.5; z=1-2*i/n; a=i*2.399963; q=np.sqrt(1-z*z); return np.stack([q*np.cos(a),z,q*np.sin(a)],1).astype(f32)

@art('blueberry-muffin',DOWN)
def _():
    th=lambda p:ang(p[:,0],p[:,2])
    liner=M(lambda p:cone2(p,.60,.44,.10,.86,.02,.022*np.cos(26*th(p))*ss(1.05,.1,p[:,1])),lambda p,n:mix(flat(p,'#f7edd2'),H('#d9b36a'),(.5-.5*np.cos(26*th(p)))**2*.75),spec=.05,rim=.8)
    def top(p): d=smin(ell(p,(0,.0,0),(.74,.30,.74)),ell(p,(0,-.16,0),(.58,.38,.58)),.12); return d-.035*(noise(p,5,2)-.5)
    def tc(p,n): c=mix(flat(p,'#e6a850'),H('#b46f28'),ss(.40,.75,noise(p,4,3,2))*.75); c=mix(c,H('#f3cd86'),ss(.55,.8,noise(p,11,2,5))*.55); return mix(c,H('#8a4a14'),ss(.02,.2,p[:,1])*.6)
    out=[liner,M(top,tc,spec=.12,gloss=10,bump=lambda p:noise(p,26,3),ba=.022)]
    B=[(-.30,-.36,.33,.105),(.12,-.50,.18,.10),(.42,-.24,.36,.11),(.02,-.20,.58,.12),(-.56,-.08,.38,.10),(-.12,-.52,-.12,.095),(.34,-.02,.62,.10),(-.28,.02,.66,.10),(.60,-.10,.08,.09),(-.44,-.32,-.05,.09)]
    def bc(p,n): return mix(flat(p,'#33458f'),H('#8fa3d8'),ss(.3,.8,noise(p,9,2))*.55)
    for x,y,z,r in B:
        c=np.array([x,y,z]); u=c-np.array([0,.25,0]); u/=np.linalg.norm(u); cr=tuple(c+u*r*.95)
        out.append(M(lambda p,c=tuple(c),r=r,cr=cr:smax(ball(p,c,r),-ball(p,cr,r*.36),.02),lambda p,n,cr=cr,r=r:mix(bc(p,n),H('#141b45'),1-ss(r*.30,r*.52,norm(p-A(*cr)))),spec=.35,gloss=14))
        s=[M(lambda p,x=x+dx,y=y+dy,z=z+dz:ball(p,(x,y,z),.018),'#e5b566') for dx,dy,dz in ((r*1.3,.03,.02),)]
        out+=s
    return out
@art('macaron',T(-13))
def _():
    out=[]
    for y,c,d in((-.46,'#a9d79c','#8ec183'),(.44,'#f59dbb','#e67fa2')):
        sh=lambda p,y=y,s=1:smax(ell(p,(0,y-.09*s,0),(.86,.30,.86)),s*(p[:,1]-(y-.09*s)),.03)
        out+=[M(lambda p,y=y:sh(p,y,1),c,spec=.38,gloss=12),M(lambda p,y=y:sh(p,y,-1),c,spec=.2,gloss=12)]
        for s in(-1,1): out.append(M(lambda p,y=y,s=s:torus(p@rot(x=90),(0,0,-(y-.075*s)) if 0 else (0,0,0),1,1) if 0 else cone2(p-A(0,y-s*.075,0),.86,.86,-.045,.045,.04,.05*(noise(p,17,2)-.5)),lambda p,n,d=d:mix(flat(p,d),H('#fff6ea'),ss(.45,.8,noise(p,24,2))*.35),spec=.1,bump=lambda p:noise(p,30,3),ba=.035))
        out.append(M(lambda p,y=y:cone2(p-A(0,y,0),.80,.80,-.055,.055,.05),'#fff3da',spec=.25))
    return out
@art('cinnamon-roll',T(-48))
def _():
    w=.205
    def spiral(p): r,t=polar(p); return (r/w-t/(2*np.pi))%1
    def body(p):
        r,t=polar(p); e=np.sqrt(np.maximum((r/1),0)); s=np.abs(spiral(p)-.5)*2; g=ss(.72,1,s)*ss(.02,.14,r)
        return cone2(p,.84,.88,-.30,.34,.20)*.8+.050*g*ss(.1,-.25,p[:,1])*ss(.80,.70,r)
    def bc(p,n):
        s=np.abs(spiral(p)-.5)*2; c=mix(flat(p,'#eebf78'),H('#c07a34'),ss(.35,.8,noise(p,5,3))*.6); top=ss(.0,-.18,p[:,1]); c=mix(c,H('#87481c'),ss(.66,.95,s)*top); return mix(c,H('#a35c1f'),ss(.0,.35,p[:,1])*.5)
    def ice(p):
        r,t=polar(p); lim=.66+.12*np.sin(t*5+.6)+.07*np.sin(t*9+2)+.05*np.sin(t*3); g=ss(.70,1,np.abs(spiral(p)-.5)*2)*ss(.04,.18,r); d=cone2(p,.84,.88,-.30,.34,.20)*.8-.040+.020*g
        drip=lim+.02; return smax(d,(r-drip)*.7,.07)*.75 if 0 else smax(smax(d,(r+np.maximum(p[:,1]+.28,0)*.9-lim)*.62,.06),(p[:,1]-.12),.05)
    return [M(body,bc,spec=.15,bump=lambda p:noise(p,22,3),ba=.012),M(ice,'#fdf8ec',spec=.55,gloss=16,ao=1.0,rim=.9)]
@art('candy-corn')
def _():
    V=smooth_poly([(0,-.90),(.10,-.86),(.36,-.30),(.60,.20),(.80,.62),(.70,.82),(.35,.88),(0,.89),(-.35,.88),(-.70,.82),(-.80,.62),(-.60,.20),(-.36,-.30),(-.10,-.86)],6)
    def s(p): return slab(p,V,.26,rd=.24)
    def c(p,n):
        y=p[:,1]+.05*np.cos(p[:,0]*2.4)-.05; k=flat(p,'#fffaf0'); k=mix(k,H('#ff8a17'),ss(-.36,-.29,y)); return mix(k,H('#ffcb1c'),ss(.27,.34,y))
    return [M(s,c,spec=.75,gloss=9,rim=1.05,sheen=.26)]
@art('candy-cane',rot(z=8))
def _():
    R0,yc,xs,r=.36,-.48,.36,.150
    pts=[(xs,.88,0)]+[(xs,yc+(.88-yc)*(1-i/6),0) for i in range(1,6)]+[(R0*np.cos(a),yc-R0*np.sin(a),0) for a in np.linspace(0,np.pi,40)]+[(-R0,yc+.12,0),(-R0,yc+.2,0)]
    def c(p,n):
        st=(p[:,1]>yc)&(p[:,0]>0); lf=(p[:,1]>yc)&(p[:,0]<=0); a=np.arctan2(-(p[:,1]-yc),p[:,0]); s=np.where(st,-(p[:,1]-yc),np.where(lf,np.pi*R0+(p[:,1]-yc),a*R0)); ro=np.where(st,p[:,0]-R0,np.where(lf,-R0-p[:,0],np.hypot(p[:,0],p[:,1]-yc)-R0)); f=np.arctan2(ro,p[:,2])
        u=(s/.30+f/(2*np.pi))%1; red=ss(.0,.03,u)*(1-ss(.40,.43,u)); thin=ss(.60,.62,u)*(1-ss(.66,.68,u))+ss(.78,.80,u)*(1-ss(.84,.86,u)); return mix(flat(p,'#fbfaf7'),H('#e0121f'),np.clip(red+thin,0,1))
    return [M(lambda p:chain(p,pts,r),c,spec=.6,gloss=16,rim=1.1,sheen=.18)]
@art('peppermint-candy',rot(z=-24))
def _():
    def c(p,n): r=np.hypot(p[:,0],p[:,1]); a=np.arctan2(p[:,1],p[:,0])+r*2.1; u=np.cos(a*6); return mix(flat(p,'#fcfbf9'),H('#dd1020'),ss(-.10,.10,u)*ss(.0,.05,r))
    disc=M(lambda p:ell(p,(0,0,0),(.50,.50,.27)),c,spec=.62,gloss=12,sheen=.25,rim=1.1)
    out=[disc]
    for s in(-1,1):
        def fan(p,s=s):
            x=(p[:,0]*s-.44); t=np.clip(x/.5,0,1); a=p[:,1]/np.maximum(.09+.62*t,.05); z=.05*np.sin(a*11)*t; h=.07+.29*t**.85; e=.03*np.sin(a*11+1); d=np.maximum(np.abs(p[:,1])-h,np.maximum(np.abs(p[:,2]-z)-.018-.05*(1-t),np.maximum(-x-.02,x-.46-e))); return d*.55
        out.append(M(fan,lambda p,n,s=s:mix(flat(p,'#fdeef0'),H('#e8475a'),ss(.75,1,np.cos(p[:,1]/np.maximum(.09+.62*np.clip((p[:,0]*s-.44)/.5,0,1),.05)*5.5)**2)*.55),spec=.5,gloss=10,rim=.8,ao=.6))
    return out
@art('gelato-with-three-scoops')
def _():
    def cone(p): return cone2(p,.36,.045,.05,.98,.03)
    def cb(p): a=ang(p[:,0],p[:,2]); r=.36-.33*(p[:,1]-.05)/.93; u=a*r*0+a*3.2; v=p[:,1]*9; return -np.maximum(np.abs(np.sin(u*1.0+v))**10,np.abs(np.sin(u*1.0-v))**10)
    out=[M(cone,lambda p,n:mix(mix(flat(p,'#e3ab5d'),H('#c07d2f'),noise(p,6,2)*.6),H('#8a4c14'),-cb(p)*.75),spec=.1,bump=cb,ba=.018)]
    def sc(x,y,z,c1,c2,seed,r=.345):
        def f(p): 
            q=p-A(x,y,z); a=ang(q[:,0],q[:,2]); d=norm(q)-r-.03*(noise(p,7,2,seed)-.5); sk=torus(q@rot(x=90),(0,0,0),r*.93,.075) if 0 else np.hypot(np.hypot(q[:,0],q[:,2])-r*.92,q[:,1]-r*.55-.03*np.sin(a*7+seed))-.078-.03*(noise(p,9,1,seed+2)-.5)
            return smin(d,sk,.05)
        return M(f,lambda p,n:mix(flat(p,c1),H(c2),ss(.45,.75,noise(p*A(1,2.2,1),7,3,seed))*.7),spec=.25,gloss=12,bump=lambda p:noise(p*A(1,2.4,1),13,3,seed),ba=.026)
    return out+[sc(-.31,-.20,.03,'#f58fb0','#e2688f',1),sc(.31,-.20,.03,'#a8d991','#7fbb68',4),sc(0,-.62,.10,'#fbeac4','#ecca8a',8),M(lambda p:chain(p,[(.28,-.60,-.1),(.52,-1.12,-.1)],.065),lambda p,n:mix(flat(p,'#e0a656'),H('#8a4c14'),ss(.3,.6,np.sin(p[:,1]*34+p[:,0]*60))*.7),spec=.15)]
@art('cheesecake',rot(x=-28)@rot(y=0))
def _():
    V=[(-.86,.42),(-.80,.50),(.52,.70),(.78,.38),(.86,-.08),(.80,-.50),(.62,-.62)]; V=[(-.88,.52),(.36,.78),(.70,.40),(.84,-.05),(.78,-.46),(.62,-.66)]
    out=[M(lambda p:prism(p,V,.30,.46,.03),lambda p,n:mix(flat(p,'#b87333'),H('#6f3c12'),ss(.4,.7,noise(p,20,2))*.85),spec=.05,bump=lambda p:noise(p,26,3),ba=.05),
         M(lambda p:prism(p,V,-.20,.31,.035),lambda p,n:mix(flat(p,'#fbeeca'),H('#efd9a0'),noise(p,10,3)*.7),spec=.10,gloss=8,bump=lambda p:noise(p,34,3),ba=.012)]
    def gl(p):
        d=prism(p,V,-.265,-.17,.045)-.012
        for x,z,l,r in((-.72,.545,.16,.055),(-.50,.60,.26,.06),(-.25,.65,.13,.055),(.0,.70,.33,.066),(.22,.745,.18,.055),(.44,.70,.22,.06),(.62,.50,.12,.05),(.74,.30,.25,.058),(.83,.02,.14,.05)): d=smin(d,cap(p,(x,-.19,z),(x,-.19+l,z+.005),r*.92,r*1.08),.07)
        return d
    red=lambda p,n:mix(flat(p,'#c40f22'),H('#8d0616'),ss(.4,.7,noise(p,7,2))*.6)
    out.append(M(gl,red,spec=.85,gloss=26,rim=1.1,sheen=.12))
    for x,z,r,s in((.42,-.12,.19,0),(.12,.20,.185,1),(.50,.28,.18,2)): out.append(M(lambda p,x=x,z=z,r=r:smax(ball(p,(x,-.26-r*.72,z),r),-ball(p,(x,-.26-r*1.78,z),r*.24),.05),lambda p,n:mix(flat(p,'#d0142a'),H('#8a0618'),noise(p,5,2)*.6),spec=.9,gloss=30,sheen=.12))
    out.append(M(lambda p:tube(p,[(.42,-.55,-.12),(.46,-.76,-.12),(.60,-.92,-.12)],[.018,.016,.022]),'#6f8a2a'))
    for a,x,y,l in((-26,.60,-.93,.30),(150+20,.60,-.92,.26)): 
        Rr=rot(z=a); out.append(M(lambda p,Rr=Rr,x=x,y=y,l=l:slab(p,smooth_poly([(0,0),(l*.35,-.085),(l*.75,-.07),(l*1.1,0),(l*.7,.075),(l*.3,.07)]),.02,(x,y,-.1),Rr,.015),'#5c9a2c',spec=.3))
    return out
@art('smores',rot(z=-6)@rot(x=-16)@rot(y=22))
def _():
    def cr(y): 
        def dots(p): return -sum(np.exp(-(((p[:,0]-x)**2+(p[:,1]-0)**2*0+(p[:,2]-z)**2)/.0007)) for x in np.linspace(-.6,.6,5) for z in(-.4,0,.4))
        return M(lambda p:box(p,(0,y,0),(.80,.085,.62),.05)+.014*np.cos(p[:,0]*52)*ss(.70,.80,np.abs(p[:,0]))*0,lambda p,n:mix(mix(flat(p,'#d9a052'),H('#a9682a'),ss(.35,.75,noise(p,7,3))*.8),H('#6e3c10'),-dots(p)),spec=.06,bump=lambda p:noise(p,24,3)*.8+dots(p)*1.4,ba=.03)
    ch=lambda p:smin(smin(box(p,(0,.27,0),(.80,.075,.62),.04),smin(cap(p,(-.45,.30,.62),(-.45,.47,.64),.07,.075),cap(p,(.18,.30,.62),(.18,.56,.64),.075,.085),.02),.06),cap(p,(.60,.3,.62),(.60,.43,.64),.06,.065),.06)
    def mm(p):
        d=box(p,(0,-.06,0),(.80,.21,.60),.19)-.05*(noise(p,3.2,2)-.4)
        for x,l in((-.62,.36),(-.12,.44),(.42,.34),(.72,.22)): d=smin(d,cap(p,(x,.05,.60),(x+.01,l*.82,.68),.10,.10),.10)
        return d
    mc=lambda p,n:mix(mix(flat(p,'#fffaf0'),H('#d9954a'),ss(.52,.72,noise(p,3.6,3,3))*.85*ss(.25,-.15,p[:,1])),H('#7a3f12'),ss(.68,.8,noise(p,3.6,3,3))*.6*ss(.2,-.1,p[:,1]))
    return [cr(.46),M(ch,'#4b2411',spec=.7,gloss=20),M(mm,mc,spec=.28,gloss=9,bump=lambda p:noise(p,9,2),ba=.02),cr(-.35)]
_F=fib(230)
@art('durian',rot(z=-10))
def _():
    def dd(p):
        q=(p-A(0,.10,0))/A(.78,.84,.78); u=q/np.maximum(norm(q),1e-5)[:,None]; o=np.empty(len(p),f32)
        for i in range(0,len(p),60000): o[i:i+60000]=(u[i:i+60000]@_F.T).max(1)
        return np.arccos(np.clip(o,-1,1))
    H_=lambda a:np.clip(1-a/.165,0,1)**1.15
    body=lambda p:(ell(p,(0,.10,0),(.70,.76,.70))-.135*H_(dd(p)))*.55
    stem=M(lambda p:tube(p,[(.0,-.60,0),(.02,-.84,.0),(.12,-1.0,0)],[.10,.085,.10]),lambda p,n:mix(flat(p,'#8a6a34'),H('#574018'),noise(p*A(1,.3,1),16,2)),spec=.1,bump=lambda p:noise(p*A(1,.25,1),24,2),ba=.03)
    return [M(body,lambda p,n:(lambda h:mix(mix(flat(p,'#5e6e1c'),H('#a4b43c'),h**.6),H('#e6df8e'),ss(.62,1,h)*.75))(H_(dd(p))),spec=.12,rim=.8,ao=1.1),stem]
@art('pomegranate')
def _():
    def whole(p):
        q=loc(p,(-.20,-.02,-.25)); d=norm(q)-.66-.02*np.cos(np.arctan2(q[:,0],q[:,2])*6)*ss(.1,.6,norm(q)); return d
    def crown(p):
        q=loc(p,(-.30,-.66,-.25),rot(z=-10)); a=ang(q[:,0],q[:,2]); r=rad(q[:,0],q[:,2]); h=-.17-.10*np.cos(a*6); R_=.15+(-q[:,1])*.42; return np.maximum(np.maximum(np.abs(r-R_)-.028,h-q[:,1]),q[:,1]-.12)*.6
    skin=lambda p,n:mix(mix(flat(p,'#c2243a'),H('#8f0f28'),ss(.35,.7,noise(p,3,3))*.7),H('#e0764a'),ss(.58,.8,noise(p,4,3,5))*.5)
    c0=(.36,.34,.24); R0=.56; view=rot(x=-14,y=-14)
    cut=lambda p:smax(ball(p,c0,R0),(loc(p,c0,view)[:,2]-.10),.02)
    def cutc(p,n):
        q=loc(p,c0,view); r=np.hypot(q[:,0],q[:,1]); f=ss(.05,.09,q[:,2]); k=mix(flat(p,'#fbe9bd'),H('#f2cf8c'),noise(p,12,2)*.6); return mix(skin(p,n),k,f*(1-ss(.515,.53,r)))
    out=[M(whole,skin,spec=.45,gloss=14,bump=lambda p:noise(p,8,3),ba=.012),M(crown,skin,spec=.2),M(cut,cutc,spec=.2)]
    rng=np.random.RandomState(2); C=[]
    for t in range(5000):
        r=rng.uniform(.05,.45);a=rng.uniform(0,2*np.pi)
        if min(abs((a-k*2*np.pi/6-.3+np.pi)%(2*np.pi)-np.pi)*r for k in range(6))<.040: continue
        if r<.09: continue
        q=(r*np.cos(a),r*np.sin(a))
        if all(np.hypot(q[0]-x,q[1]-y)>.078 for x,y in C): C.append(q)
    C=np.array([(x,y,.105) for x,y in C],f32)
    def ar(p):
        q=loc(p,c0,view); d=np.empty(len(p),f32)
        for i in range(0,len(p),60000): u=q[i:i+60000,None,:]-C[None]; d[i:i+60000]=np.sqrt((u**2).sum(2)).min(1)-.054
        return smax(d,np.hypot(q[:,0],q[:,1])-.50,.01)
    return out+[M(ar,lambda p,n:mix(flat(p,'#c30f2c'),H('#ff5a5a'),ss(.3,1,noise(p,18,1))*.45),spec=.95,gloss=24,ao=.75)]
def leafs(p,c,R,l,w,b=.12,rf=0):
    """curved leaf along -y from c"""
    q=loc(p,c,R); t=np.clip(-q[:,1]/l,0,1); h=w*np.maximum(np.sin(np.pi*np.clip(t,0,1)**.75),0)**.8*(1+rf*np.sin(t*38)) +.012; z=q[:,2]-b*np.sin(t*np.pi)-.10*np.abs(q[:,0])
    return np.maximum(np.maximum(np.abs(q[:,0])-h,np.abs(z)-.018),np.maximum(q[:,1]-.02,-q[:,1]-l))*.62
def leafcol(c,R,l,a='#5fa02c',b='#2f6b17',v='#c6de8a'):
    def f(p,n): q=loc(p,c,R); t=-q[:,1]/l; ve=np.maximum(1-ss(.006,.022,np.abs(q[:,0])),(1-ss(.0,.16,np.abs(((t*9-np.abs(q[:,0])*7)%1)-.5)))*.5); return mix(mix(flat(p,a),H(b),noise(p,7,2)*.8),H(v),ve*.75)
    return f
@art('radish',rot(z=14))
def _():
    def body(p):
        d=smin(ell(p,(0,.12,0),(.50,.46,.50)),cap(p,(0,.45,0),(0,.72,0),.20,.06),.28); return smin(d,tube(p,[(0,.68,0),(.01,.86,0),(.05,1.04,.0)],[.055,.028,.012]),.10)
    bc=lambda p,n:mix(mix(flat(p,'#d81848'),H('#a80a38'),ss(.4,.75,noise(p,4,3))*.6),H('#fdf0ee'),ss(.44,.64,p[:,1]+.06*noise(p*A(1,.2,1),14,2)))
    out=[M(body,bc,spec=.6,gloss=14,sheen=.08,bump=lambda p:noise(p*A(.6,3,.6),7,2),ba=.005)]
    for z,x,l,w,zz in((-40,-.10,.66,.17,-.05),(36,.10,.70,.18,-.08),(-14,-.03,.86,.20,.04),(14,.05,.80,.18,.10)):
        c=(x,-.24,zz); R=rot(z=z); u=R@np.array([0,-1,0]); k=tuple(np.array(c)+u*.16); out+=[M(lambda p,c=c,k=k:chain(p,[c,k],[.045,.030]),'#b8cf74'),M(lambda p,k=k,R=R,l=l,w=w:leafs(p,k,R,l,w,.10,.10),leafcol(k,R,l),spec=.3,gloss=10)]
    return out
import os
AR=eval(os.environ.get('AR','((84,3,.27),(62,6,.32),(40,8,.37),(18,10,.39),(-4,11,.38),(-26,11,.34),(-46,9,.28))')); AT=eval(os.environ.get('AT','(.8,-23,0)'))
@art('artichoke')
def _():
    P=[]
    for row,(ph,n,s) in enumerate(AR):
        for i in range(n):
            a=2*np.pi*(i+.5*(row%2))/n; f_=np.radians(ph); r=(.50+AT[2]*(1-ph/90))*np.cos(f_); y=-.02-.50*np.sin(f_)
            if np.cos(a)<-.3 and ph<60: continue
            P.append((np.array([np.sin(a)*r,y,np.cos(a)*r],f32),(rot(y=np.degrees(a))@rot(x=ph*AT[0]+AT[1])).astype(f32),s))
    def petal(p,c,R,s):
        q=loc(p,c,R); t=q[:,1]/s; w=.62*s*np.where(t<0,np.clip(1-np.abs(t)**1.9,0,1)**.95,np.sqrt(np.clip(1-t*t,.0005,1))); x=np.abs(q[:,0]); z=q[:,2]+.75*q[:,0]**2/s-.05*s; th=.075*s*np.clip(1.5+t,.6,1.6)
        a=np.maximum(np.maximum(x-w,np.abs(t)*s-s),0); b=np.maximum(np.abs(z)-th*np.sqrt(np.clip(1-(x/np.maximum(w,.01))**2*.8,.05,1)),0)
        return (np.hypot(a,b)-.012)*.7
    def all_(p):
        d=ell(p,(0,-.02,0),(.45,.46,.45))
        for c,R,s in P:
            m=norm(p-c)-s*1.05; k=m<d
            if k.any(): d[k]=np.minimum(d[k],petal(p[k],c,R,s))
        return d
    def col(p,n):
        b=np.full(len(p),9.,f32); t=np.zeros(len(p),f32); e=np.zeros(len(p),f32)
        for c,R,s in P:
            q=loc(p,c,R); d=petal(p,c,R,s); k=d<b; b[k]=d[k]; t[k]=(-q[k,1]/s); e[k]=np.abs(q[k,0])/s
        k=mix(flat(p,'#b3cb7e'),H('#7f9f52'),ss(.2,.8,t)); k=mix(k,H('#8a5a80'),ss(.66,1.0,t)*.8); return mix(k,H('#d9e6b0'),(1-ss(.0,.05,e))*.35+ss(.5,.8,noise(p*A(3,.5,3),9,2))*.25)
    stem=M(lambda p:cone2(p,.15,.17,.40,.86,.03),lambda p,n:mix(flat(p,'#a9c274'),H('#dfe3b0'),ss(.825,.845,p[:,1])),spec=.1,bump=lambda p:noise(p*A(1,.15,1),16,2),ba=.03)
    return [M(all_,col,spec=.2,gloss=9,ao=.95,rim=.8),stem]
# ---- bottles
def label(x0,x1,y0,y1,r=.05):
    def f(p): a=np.abs(p[:,0]-(x0+x1)/2)-(x1-x0)/2+r; b=np.abs(p[:,1]-(y0+y1)/2)-(y1-y0)/2+r; return 1-ss(-.004,.004,np.hypot(np.maximum(a,0),np.maximum(b,0))+np.minimum(np.maximum(a,b),0)-r)
    return f
def sprof(pr,n=16): P,_=curve([(a,b,0) for a,b in pr],[1]*len(pr),n); return [(a,b) for a,b,_ in P]
def disc(p,x,y,r): return 1-ss(r-.006,r+.006,np.hypot(p[:,0]-x,p[:,1]-y))
@art('ketchup-bottle',T(-6))
def _():
    prof=[(.10,-.60),(.17,-.56),(.24,-.38),(.34,-.18),(.37,.05),(.35,.30),(.37,.60),(.37,.86),(.33,.93)]
    pr=sprof(prof[:-1])+prof[-1:]
    L=label(-.25,.25,.10,.70)
    def c(p,n):
        k=flat(p,'#cf1512'); l=L(p)*(p[:,2]>0); w=flat(p,'#fdf6e6'); w=mix(w,H('#c8102e'),label(-.25,.25,.10,.20,.0)(p)*1.0); w=mix(w,H('#c8102e'),label(-.25,.25,.62,.70,.0)(p))
        t=disc(p,0,.43,.125); w=mix(w,H('#de2418'),t); w=mix(w,H('#ff8a70'),disc(p,-.045,.385,.028)*.9); a=np.arctan2(p[:,0],-(p[:,1]-.315)); rr=np.hypot(p[:,0],p[:,1]-.325); w=mix(w,H('#3e8a22'),(1-ss(-.01,.01,rr-.075*np.abs(np.cos(a*2.5))**.6))); return mix(k,w,l)
    body=M(lambda p:lathe(p,pr,rd=.03)*.9,c,spec=.7,gloss=26,sheen=.05,rim=1.15); cap_=M(lambda p:np.minimum(cone2(p,.115,.20,-.80,-.565,.02,.006*np.cos(30*ang(p[:,0],p[:,2]))),cone2(p,.028,.07,-1.0,-.78,.015)),'#f4f4f2',spec=.4)
    return [body,cap_]
@art('mustard-bottle',T(-6))
def _():
    L=label(-.27,.27,.02,.62)
    def c(p,n):
        k=flat(p,'#fbbf0e'); w=flat(p,'#fffaf0'); a=np.arctan2(p[:,1]-.32,p[:,0]); r=np.hypot(p[:,0],p[:,1]-.32); w=mix(w,H('#f4a70c'),1-ss(-.008,.008,r-.17*(.62+.38*np.abs(np.cos(a*5))**.7))); w=mix(w,H('#6b3a10'),1-ss(.058,.07,r)); w=mix(w,H('#c23a16'),np.clip(label(-.27,.27,.02,.07,0)(p)+label(-.27,.27,.57,.62,0)(p),0,1)); return mix(k,w,L(p)*(p[:,2]>0))
    return [M(lambda p:cone2(p,.40,.42,-.40,.92,.10),c,spec=.7,gloss=26,rim=1.15,sheen=.05),M(lambda p:smin(cone2(p,.30,.33,-.56,-.40,.03,.006*np.cos(34*ang(p[:,0],p[:,2]))),cone2(p,.025,.17,-1.0,-.52,.02),.05),'#f4ab08',spec=.5)]
@art('soy-sauce',T(-8))
def _():
    L=label(-.24,.24,.18,.66)
    def c(p,n):
        k=mix(flat(p,'#30110a'),H('#7a3313'),ss(.18,.5,np.abs(p[:,0])/.6)*.55+ss(.75,.92,p[:,1])*.35); lvl=ss(-.10,-.09,p[:,1]); k=mix(mix(flat(p,'#e8ddd2'),H('#b9a89a'),ss(.0,.3,np.abs(p[:,0]))),k,lvl); w=flat(p,'#fdf6e8'); w=mix(w,H('#cf1a1d'),disc(p,0,.42,.13)); return mix(k,w,L(p)*(p[:,2]>0))
    prof=[(.17,-.52),(.16,-.36),(.19,-.20),(.32,.10),(.44,.45),(.50,.72),(.50,.86),(.44,.92)]
    cap_=lambda p:smin(smin(cone2(p,.15,.21,-.80,-.50,.05),cap(p,(-.10,-.66,0),(-.36,-.80,0),.085,.055),.05),cap(p,(.10,-.66,0),(.36,-.80,0),.085,.055),.05)
    return [M(lambda p:lathe(p,sprof(prof[:-1])+prof[-1:],rd=.03)*.9,c,spec=.95,gloss=30,rim=1.0,sheen=.14),M(cap_,'#d3171b',spec=.6,gloss=20)]
if __name__=='__main__': main()
