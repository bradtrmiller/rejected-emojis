from sculpt import *
from food import cone2,ang,T,label,disc,leafs,sprof
ART.clear(); K='#26272b'
@art('traffic-cone',T(-14))
def _():
    c=lambda p,n:mix(mix(flat(p,'#f2560f'),H('#d8430a'),noise(p,5,2)*.5),H('#f3f3f1'),ss(-.36,-.35,p[:,1])*(1-ss(-.10,-.09,p[:,1]))+ss(.10,.11,p[:,1])*(1-ss(.42,.43,p[:,1])))
    base=M(lambda p:smin(box(p,(0,.80,0),(.80,.055,.80),.05,rot(y=0)),cone2(p,.60,.66,.70,.80,.04),.05),'#ee520e',spec=.3)
    return [M(lambda p:smax(cone2(p,.105,.56,-.92,.80,.02),-cap(p,(0,-1.0,0),(0,-.7,0),.065),.015),c,spec=.38,gloss=12,rim=1.1),base]
@art('watering-can',rot(y=8,x=-14))
def _():
    g=lambda p,n:mix(flat(p,'#2f9a57'),H('#1f7a42'),noise(p,3,2)*.5)
    body=lambda p:np.minimum(smax(cone2(p,.40,.46,-.16,.72,.03),-cone2(p,.36,.40,-.30,.4,.02),.02),np.minimum(torus(p@rot(x=90),(0,0,0),1,1)*0+9,np.minimum(ring(p,-.15,.405,.028),np.minimum(ring(p,.68,.462,.030),ring(p,.16,.432,.016)))))
    def ring(p,y,R,r): return np.hypot(np.hypot(p[:,0],p[:,2])-R,p[:,1]-y)-r
    sp=lambda p:chain(p,*curve([(.34,.46,0),(.62,.24,0),(.80,-.16,0),(.90,-.38,0)],[.105,.080,.058,.055],20))
    Rr=rot(z=28)
    rose=lambda p:cone2(loc(p,(.94,-.47,0),Rr),.185,.060,-.085,.12,.02)
    def rc(p,n):
        q=loc(p,(.94,-.47,0),Rr); r=np.hypot(q[:,0],q[:,2]); a=np.arctan2(q[:,0],q[:,2]); d=np.full(len(p),9.,f32)
        for R_,m in((0,1),(.055,6),(.11,12)):
            for i in range(m): d=np.minimum(d,np.hypot(q[:,0]-R_*np.sin(2*np.pi*i/m),q[:,2]-R_*np.cos(2*np.pi*i/m)))
        return mix(g(p,n),H('#0d3a1e'),ss(.016,.011,d)*(q[:,1]<-.05))
    h=M(lambda p:np.minimum(tube(p,[(-.36,-.10,0),(-.72,-.10,0),(-.80,.24,0),(-.44,.52,0)],[.045]*4),tube(p,[(-.30,-.14,0),(-.24,-.58,0),(.06,-.70,0),(.30,-.52,0),(.33,-.14,0)],[.042]*5)),g,spec=.6,gloss=16)
    drops=M(lambda p:np.min([np.minimum(ball(p,(x,y,0),r*1.2),cap(p,(x,y,0),(x-r*.8,y-r*3,0),r*1.02,r*.15)) for x,y,r in((1.16,-.30,.030),(1.28,-.40,.028),(1.22,-.12,.034),(1.34,-.20,.030),(1.24,.08,.036),(1.37,.02,.032),(1.12,-.10,.026),(1.40,.22,.034),(1.28,.28,.032))],0),lambda p,n:flat(p,'#3fb4f7'),spec=.9,gloss=14,rim=.8)
    return [M(body,g,spec=.65,gloss=18,sheen=.12,rim=1.1),h,M(sp,g,spec=.65,gloss=16),M(rose,rc,spec=.5),drops]
@art('stapler',rot(z=-3)@rot(y=-22,x=-14))
def _():
    red=lambda p,n:mix(flat(p,'#cf1420'),H('#a80c18'),noise(p,3,2)*.4)
    V=smooth_poly([(-.88,.02),(-.86,-.22),(-.70,-.34),(-.30,-.36),(.30,-.30),(.72,-.18),(.92,-.02),(.95,.10),(.85,.12),(.0,.12),(-.80,.12)],5)
    Rr=rot(z=-9)
    top=lambda p:slab(p,V,.17,(.0,-.20,0),Rr,.06)
    mag=lambda p:box(p,(.02,.005,0),(.86,.055,.12),.015,Rr)
    base=lambda p:smin(box(p,(0,.50,0),(.98,.05,.21),.045),box(p,(-.72,.40,0),(.20,.12,.17),.06),.05)
    arm=lambda p:slab(p,smooth_poly([(-.96,.44),(-.92,-.10),(-.70,-.16),(-.46,.02),(-.44,.30),(-.50,.44)],4),.195,rd=.03)
    pl=lambda p:box(p,(.78,.445,0),(.12,.018,.13),.01)
    pin=lambda p:ell(p,(-.70,.08,.20),(.065,.065,.03))
    return [M(top,red,spec=.7,gloss=20,sheen=.12),M(mag,'#b9bfc7',metal=.8,spec=.5),M(base,K,spec=.35),M(arm,'#2d2e33',spec=.35),M(pl,'#c9ced4',metal=.7,spec=.5),M(pin,'#c9ced4',metal=.6,spec=.6)]
@art('highlighter',rot(z=38))
def _():
    q=lambda p:p@rot(y=18)
    body=lambda p:smin(cone2(p,.185,.185,-.30,.86,.05),cone2(p,.12,.18,-.46,-.26,.04),.03)
    neon=lambda p,n:mix(flat(p,'#dcf015'),H('#b9d600'),ss(.1,.8,noise(p,3,2))*.4)
    grip=lambda p:cone2(p,.095,.125,-.66,-.42,.02,.006*np.cos(p[:,1]*150))
    tip=lambda p:smax(cone2(p,.062,.070,-.90,-.60,.012),(p[:,0]*.8-p[:,1]*1-.80)*.72,.01)
    band=lambda p:cone2(p,.192,.192,-.16,-.10,.02)
    L=lambda p,n:mix(neon(p,n),H('#20211f'),((label(-.055,.055,.10,.66,.05)(p)-label(-.045,.045,.11,.65,.045)(p))+0)*(p[:,2]>0)*.85)
    clip_=lambda p:box(p,(0,.60,.21),(.045,.27,.022),.02)
    return [M(body,L,spec=.7,gloss=18,sheen=.12,rim=1.1),M(grip,'#2b2c30',spec=.4),M(tip,lambda p,n:mix(flat(p,'#e6f531'),H('#c6da10'),noise(p*A(4,1,4),10,2)*.6),spec=.05,rim=.8),M(band,K,spec=.5),M(lambda p:cone2(p,.19,.19,.80,.92,.04),K,spec=.5)]
@art('webcam',rot(x=-6))
def _():
    dark=lambda p,n:mix(flat(p,'#303136'),H('#222327'),noise(p,4,2)*.5)
    head=lambda p:smax(ball(p,(0,-.24,0),.62),p[:,2]-.46,.06)
    ringm=lambda p:np.hypot(np.hypot(p[:,0],p[:,1]+.24)-.355,p[:,2]-.455)-.045
    def lens(p): return ell(p,(0,-.24,.40),(.325,.325,.17))
    def lc(p,n):
        x,y=p[:,0],p[:,1]+.24; r=np.hypot(x,y); k=mix(flat(p,'#0a0b10'),H('#2a2c33'),ss(.24,.30,r)); k=mix(k,H('#141b33'),ss(.235,.225,r)); k=mix(k,H('#3356b0'),np.exp(-((r-.17)/.045)**2)*(.35+.65*ss(-.15,.2,y))); k=mix(k,H('#7a3fb0'),np.exp(-((r-.115)/.03)**2)*ss(-.1,.12,x)*.7); k=mix(k,H('#040408'),ss(.095,.08,r)); return mix(mix(k,np.ones(3,f32),ss(1.15,.75,np.hypot((x+.09)/.085,(y+.115)/.06))*.9),np.ones(3,f32),ss(1.1,.7,np.hypot((x-.10)/.04,(y-.11)/.026))*.55)
    neck=lambda p:smin(cap(p,(0,.30,0),(0,.62,0),.085,.085),ell(p,(0,.74,0),(.46,.10,.34)),.10)
    foot=lambda p:smax(neck(p),p[:,1]-.80,.02)
    led=M(lambda p:ball(p,(0,-.73,.375),.024),'#3dff7c',spec=0,ao=0,rim=0,flat=1)
    glow=lambda p,n:mix(dark(p,n),H('#2fae5c'),np.exp(-(norm(p-A(0,-.73,.375))/.055)**2)*.8)
    return [M(head,glow,spec=.35,gloss=9,rim=1.1),M(ringm,'#a9aeb6',metal=.75,spec=.6),M(lens,lc,spec=.12,rim=.3,ao=.4,flat=.7),M(foot,dark,spec=.4),led]
@art('toaster',rot(y=-20,x=-16))
def _():
    chrome=lambda p,n:mix(flat(p,'#cfd3d8'),H('#b9bec5'),.5+.5*np.sin(p[:,1]*3))
    body=lambda p:smax(smax(box(p,(0,.16,0),(.80,.46,.42),.19),-box(p,(0,-.30,.15),(.58,.24,.070),.02),.02),-box(p,(0,-.30,-.15),(.58,.24,.070),.02),.02)
    base=lambda p:box(p,(0,.62,0),(.79,.055,.41),.05)
    def bread(p,z,y): 
        V=smooth_poly([(-.44,.6),(-.45,-.02),(-.52,-.16),(-.44,-.30),(-.2,-.34),(.2,-.34),(.44,-.30),(.52,-.16),(.45,-.02),(.44,.6)],5); return slab(p,V,.050,(0,y,z),rd=.03)
    def bc(z,y):
        V=smooth_poly([(-.44,.6),(-.45,-.02),(-.52,-.16),(-.44,-.30),(-.2,-.34),(.2,-.34),(.44,-.30),(.52,-.16),(.45,-.02),(.44,.6)],5)
        def f(p,n):
            e=-poly2(p[:,0],p[:,1]-y,V); k=mix(flat(p,'#edbd74'),H('#c98638'),ss(.40,.75,noise(p,6,3))*.7); return mix(k,H('#8f4d18'),np.maximum(ss(.065,.030,e),1-ss(.3,.6,np.abs(n[:,2])))*.9)
        return f
    lev=lambda p:np.minimum(box(p,(.84,.02,.10),(.075,.045,.10),.03),box(p,(.81,.16,.10),(.012,.24,.022),.01))
    knob=lambda p:cyl(p,(.36,.36,.43),.085,.035,.02,rot(x=90))
    kc=lambda p,n:mix(flat(p,'#2b2c30'),H('#fafafa'),(p[:,1]<.36)*ss(.014,.008,np.abs(p[:,0]-.36))*(p[:,1]>.29))
    return [M(body,chrome,metal=.55,spec=.65,gloss=20,rim=1.1,sheen=.2),M(base,K,spec=.3)]+[M(lambda p,z=z,y=y:bread(p,z,y),bc(z,y),spec=.04,bump=lambda p:noise(p,34,3),ba=.018) for z,y in((.15,-.36),(-.15,-.42))]+[M(lev,K,spec=.4),M(knob,kc,spec=.4)]+[M(lambda p,x=x:cyl(p,(x,.36,.43),.036,.02,.012,rot(x=90)),'#c33' if x<-.5 else '#8d939b',spec=.4) for x in(-.42,-.28)]
@art('sewing-machine',rot(y=-14,x=-12))
def _():
    pk=lambda p,n:mix(flat(p,'#f07a9c'),H('#dd5b82'),noise(p,2.5,2)*.5)
    V=smooth_poly([(-.76,-.30),(-.74,-.50),(-.60,-.60),(-.1,-.60),(.40,-.62),(.66,-.56),(.74,-.36),(.74,.56),(.34,.56),(.34,.04),(.26,-.08),(.10,-.12),(-.34,-.12),(-.38,.02),(-.44,.08),(-.68,.08),(-.76,.0)],4)
    def deco(p,n):
        k=pk(p,n); q=ss(.016,.010,np.abs(p[:,1]+.22))+ss(.007,.003,np.abs(p[:,1]+.255)); return mix(k,H('#f6d48a'),np.clip(q,0,1)*(p[:,2]>.05)*(np.abs(p[:,0]+.18)<.46))
    out=[M(lambda p:slab(p,V,.17,rd=.075),deco,spec=.6,gloss=18,sheen=.10),M(lambda p:box(p,(0,.66,0),(.98,.115,.32),.06),lambda p,n:mix(flat(p,'#f3f2f0'),H('#c9ccd1'),ss(.012,.006,np.abs(p[:,1]-.69))*.8),spec=.35)]
    st='#c6cbd2'
    out+=[M(lambda p:np.minimum(cap(p,(-.56,.05,0),(-.56,.40,0),.026),box(p,(-.56,.44,.02),(.085,.016,.075),.012)),st,metal=.7,spec=.5),M(lambda p:cap(p,(-.56,.38,.03),(-.56,.54,.03),.009),st,metal=.5),M(lambda p:box(p,(-.52,.548,.0),(.20,.012,.17),.01),st,metal=.6,spec=.4)]
    out+=[M(lambda p:cyl(p,(.80,-.36,0),.19,.055,.03,rot(z=90)),'#eceded',spec=.5),M(lambda p:cyl(p,(.87,-.36,0),.07,.04,.02,rot(z=90)),st,metal=.6)]
    out+=[M(lambda p,x=x:cyl(p,(x,-.32,.17),.110,.045,.02,rot(x=90)),lambda p,n,x=x:mix(flat(p,'#f6f5f3'),H('#4a4d55'),ss(.010,.005,np.abs(p[:,0]-x))*(p[:,1]<-.33)),spec=.4) for x in(.50,)]
    out+=[M(lambda p:cyl(p,(.12,-.80,0),.10,.115,.01),'#2a7fe0',spec=.3,bump=lambda p:np.sin(p[:,1]*190),ba=.006),M(lambda p:np.minimum(cyl(p,(.12,-.925,0),.12,.016,.01),cyl(p,(.12,-.675,0),.125,.016,.01)),'#e9dcc0',spec=.3),M(lambda p:cap(p,(.12,-.9,0),(.12,-.98,0),.022),st,metal=.5)]
    out+=[M(lambda p:tube(p,[(.02,-.82,.06),(-.25,-.70,.06),(-.54,-.63,.05),(-.60,-.50,.19),(-.58,.0,.185),(-.56,.38,.06)],[.0085]*6),'#2a7fe0',spec=0,ao=0)]
    def cloth(p): return (np.maximum(np.abs(p[:,1]-(.515+.018*np.sin(p[:,0]*11+p[:,2]*6)+.10*ss(.30,.42,p[:,2])))-.013,np.maximum(np.abs(p[:,0]+.52)-.40,np.abs(p[:,2]-.10)-.32)))*.6
    return out+[M(cloth,lambda p,n:mix(flat(p,'#3fb8c4'),H('#fdfdfb'),ss(.032,.026,np.hypot((p[:,0]+.02*0)%.13-.065,p[:,2]%.13-.065))),spec=.1)]
@art('typewriter',rot(x=-30))
def _():
    tl=lambda p,n:mix(flat(p,'#1f9a92'),H('#137770'),noise(p,3,2)*.5)
    V=[(-.42,.16),(-.40,-.18),(-.30,-.30),(.02,-.30),(.30,.02),(.72,.12),(.80,.22),(.80,.34),(-.42,.34)]
    def side(p,x,hw): q=np.stack([p[:,2],p[:,1],p[:,0]-x],1); return slab(q,V,hw,rd=.07)
    def body(p):
        d=side(p,0,.84); d=smax(d,-box(p,(0,-.02,.50),(.70,.24,.36),.05,rot(x=-14)),.03); return smax(d,-box(p,(0,-.36,-.02),(.42,.16,.13),.05),.03)
    out=[M(body,tl,spec=.6,gloss=18,sheen=.08)]
    roll=lambda p:cyl(p,(0,-.40,-.22),.105,.82,.02,rot(z=90)); out+=[M(roll,'#2d2e32',spec=.4),M(lambda p:np.minimum(cyl(p,(.89,-.40,-.22),.125,.055,.03,rot(z=90)),cyl(p,(-.89,-.40,-.22),.125,.055,.03,rot(z=90))),'#b9bec6',metal=.65,spec=.6,bump=lambda p:np.sin(np.arctan2(p[:,1]+.40,p[:,2]+.22)*30),ba=.005),M(lambda p:tube(p,[(-.86,-.44,-.12),(-.98,-.56,.0),(-1.04,-.66,.04)],[.026,.026,.036]),'#c4c9d0',metal=.6,spec=.6)]
    def paper(p): return np.maximum(np.abs(p[:,2]+.33-.10*((p[:,1]+.45))**2)-.008,np.maximum(np.abs(p[:,0])-.50,np.maximum(p[:,1]+.38,-1.18-p[:,1])))*.7
    pl=lambda p,n:mix(flat(p,'#f6f1e4'),H('#5a5a60'),sum((ss(.010,.006,np.abs(p[:,1]-y))*(np.abs(p[:,0]+.36-w/2)<w/2)*(noise(p*A(1,0,0),34,1)>.36)) for y,w in((-1.04,.72),(-.95,.72),(-.86,.66),(-.77,.72),(-.68,.44))).clip(0,1)*.8)
    out.append(M(paper,pl,spec=.03,rim=.5))
    keys=[]
    for r in range(4):
        n=(10,9,9,8)[r]; z=.20+.15*r; y=-.055+.062*r
        for i in range(n): keys.append(((i-(n-1)/2)*.142,y,z))
    C=np.array(keys,f32)
    def kd(p): 
        d=np.empty(len(p),f32)
        for i in range(0,len(p),50000): q=p[i:i+50000,None]-C[None]; d[i:i+50000]=(np.maximum(np.hypot(q[...,0],q[...,2])-.052,np.abs(q[...,1])-.022)).min(1)
        return d-.006
    kc=lambda p,n:(lambda q:mix(mix(flat(p,'#f7f2e2'),H('#a3a7ad'),ss(.040,.046,q)),H('#34353a'),ss(.017,.012,np.abs(q-.0))*.0+ss(.016,.010,q)*.9))(np.sqrt(((p[:,None,[0,2]]-C[None][:,:,[0,2]])**2).sum(2)).min(1))
    out+=[M(kd,kc,spec=.35,ao=1.2),M(lambda p:box(p,(0,.17,.80),(.36,.024,.045),.02),'#f7f2e2',spec=.3)]
    arms=lambda p:np.min([cap(p,(x*.95,-.16,.14),(x*.35,-.33,-.03),.010) for x in np.linspace(-.38,.38,15)],0)
    return out+[M(arms,'#9aa0a8',metal=.5,spec=.4)]
@art('melting-heart')
def _():
    HV=[(0,-.50),(.10,-.66),(.30,-.78),(.52,-.74),(.68,-.56),(.70,-.32),(.60,-.06),(.42,.18),(.20,.40),(0,.56)]; V=smooth_poly(HV+[(-x,y) for x,y in HV[1:-1][::-1]],16)
    V=[v for v in V]
    def f(p):
        d2=poly2(p[:,0],p[:,1],V); u=np.clip(-d2/.40,0,1); d=np.where(d2>0,np.hypot(np.maximum(d2,0),np.maximum(np.abs(p[:,2])-.02,0)),(np.abs(p[:,2])-.02-.33*np.sqrt(1-(1-u)**2+1e-5))*.42)
        for pts,rs in(([(-.36,.06,.08),(-.37,.36,.12),(-.37,.54,.13)],[.12,.060,.082]),([(0,.36,.08),(0,.66,.10),(0,.86,.10)],[.17,.105,.115]),([(.32,.10,.08),(.33,.44,.12),(.33,.68,.13)],[.12,.060,.086]),([(.55,-.10,.04),(.56,.10,.06),(.56,.22,.06)],[.09,.046,.064]),([(-.56,-.10,.04),(-.57,.04,.06),(-.57,.13,.06)],[.08,.042,.058])): d=smin(d,tube(p,pts,rs),.05)
        W=rot(x=-24); q=loc(p,(0,.93,.02),W); a=np.arctan2(q[:,2],q[:,0]); wob=1+.07*np.sin(a*3+.6)+.05*np.sin(a*5+2)
        return smin(d,ell(q/wob[:,None],(0,0,0),(.70,.085,.44))*.9,.09)
    return [M(f,lambda p,n:grad(p,1,-.8,1,'#f8262a','#ee1420','#d80c1a'),spec=.95,gloss=20,sheen=.22,rim=1.2)]
@art('crown')
def _():
    def f(p):
        a=np.arctan2(p[:,0],p[:,2]); r=np.hypot(p[:,0],p[:,2]); u=(a/(2*np.pi)*8+.0)%1; h=-.02-.62*np.abs(1-2*u)**1.2*0-.60*(1-np.minimum(u,1-u)*2)**1.15; R_=.62-.26*p[:,1]*.55; return np.maximum(np.maximum(np.abs(r-R_)-.022,h-p[:,1]),p[:,1]-.42)*.55
    g=lambda p,n:mix(flat(p,'#f0b429'),H('#c9861a'),noise(p,4,2)*.5)
    tips=lambda p:np.min([ball(p,((.62+.26*.62*.55+.02)*np.sin(a),-.66,(.62+.26*.62*.55+.02)*np.cos(a)),.072) for a in np.arange(8)*np.pi/4],0)
    rg=lambda p:np.minimum(np.hypot(np.hypot(p[:,0],p[:,2])-.56,p[:,1]-.40)-.05,np.hypot(np.hypot(p[:,0],p[:,2])-.61,p[:,1]-.08)-.026)
    J=[(a,c) for a,c in zip((0,-.62,.62,-1.2,1.2),('#e0142c','#1f6fe0','#1f6fe0','#16a05a','#16a05a'))]
    return [M(f,g,spec=.6,gloss=14,metal=.25),M(rg,g,spec=.7,metal=.25),M(tips,g,spec=.8,metal=.2)]+[M(lambda p,a=a:ell(p,(.60*np.sin(a),.24,.60*np.cos(a)),(.095,.095,.095)),c,spec=.95,gloss=16) for a,c in J]
if __name__=='__main__': main()
