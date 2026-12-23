from sculpt import *
fur=lambda sx=1,sy=1,f=20:(lambda p:noise(p*A(sx,sy,1),f,3))
def spots(p,pts,r): return np.max([1-ss(r*k-.008,r*k+.008,norm(p-A(x,y,z))) for x,y,z,k in pts],0)
S_=lambda f,s=(1,-1):[f(k) for k in s]
@art('rubber-duck',rot(y=-14,x=-4))
def _():
    def body(p):
        d=smin(ell(p,(-.10,.42,0),(.72,.40,.46)),ell(p,(.28,.34,0),(.40,.40,.40)),.2); d=smin(d,tube(p,[(-.50,.35,0),(-.78,.12,0),(-.93,-.10,0)],[.30,.17,.05]),.16)
        d=smax(d,p[:,1]-.76,.10); return d
    head=lambda p:ell(p,(.34,-.34,0),(.43,.42,.41))
    bh=lambda p:smin(body(p),head(p),.13)
    y=lambda p,n:grad(p,1,-.8,.8,'#ffd92e','#ffcf1c','#ffbe12')
    out=[M(bh,y,spec=.75,gloss=22,sheen=.10,rim=1.05)]
    for s in(1,-1): out.append(M(lambda p,s=s:smin(ell(p,(-.16,.36,s*.42),(.38,.22,.12),rot(z=14)),ell(p,(-.44,.24,s*.42),(.18,.11,.07),rot(z=30)),.14),y,spec=.6,gloss=18))
    def beak(p):
        up=smin(ell(p,(.76,-.29,0),(.20,.085,.20),rot(z=-10)),ell(p,(.92,-.33,0),(.09,.055,.14),rot(z=-24)),.08); lo=ell(p,(.78,-.19,0),(.15,.060,.15),rot(z=10)); return np.minimum(up,lo)
    out.append(M(beak,'#ff7a12',spec=.6,gloss=18))
    for s in(1,-1): out.append(EYE((.53,-.44,s*.335),.088,rot(y=s*25)))
    return out
@art('axolotl')
def _():
    def body(p):
        d=smin(ell(p,(0,-.28,0),(.62,.44,.42)),ell(p,(0,.38,-.02),(.32,.40,.30)),.16)
        for s in(1,-1):
            d=smin(d,tube(p,[(s*.22,.18,.10),(s*.42,.32,.22),(s*.50,.44,.28)],[.11,.085,.07]),.06); d=smin(d,tube(p,[(s*.20,.62,.08),(s*.34,.78,.20),(s*.36,.88,.28)],[.15,.11,.085]),.07)
            for a in(-.09,-.03,.03,.09): d=smin(d,cap(p,(s*.50+a*.3,.44,.28),(s*.56+a*.9,.53+.02*np.cos(a*20),.31),.034,.026),.03); d=smin(d,cap(p,(s*.36+a*.3,.88,.28),(s*.38+a*1.1,.955,.36),.042,.034),.03)
        return smin(d,tube(p,[(.12,.70,-.18),(.42,.80,-.24),(.70,.62,-.24),(.82,.34,-.2)],[.20,.17,.11,.04]),.10)
    fin=M(lambda p:np.maximum(tube(p*A(1,1,2.4),[(.42,.78,-.55),(.70,.62,-.55),(.86,.30,-.5)],[.21,.19,.08]),0*p[:,0]-9)*.45,'#f58fb0',spec=.2)
    bc=lambda p,n:mix(mix(grad(p,1,-.7,.9,'#ffd3df','#ffc0d1','#fba6bf'),H('#fff0f2'),ss(.30,.05,np.hypot(p[:,0]/.9,p[:,1]-.45))*ss(0,.2,p[:,2])*.8),H('#f0799c'),np.max([ss(1.25,.7,np.hypot(p[:,0]-x,(p[:,1]-y)*1.25)/r) for x,y,r in((-.20,-.62,.030),(-.07,-.665,.022),(.09,-.655,.028),(.22,-.61,.022),(.01,-.595,.018),(-.31,-.56,.020),(.33,-.54,.024))],0)*(p[:,2]>0)*.5+np.exp(-((np.abs(p[:,0])-.44)**2/.012+(p[:,1]+.14)**2/.006))*.75)
    out=[fin,M(body,bc,spec=.55,gloss=16,rim=.95)]
    for s in(1,-1):
        for a,b,c in(((s*.46,-.50,-.05),(s*.62,-.76,-.05),(s*.66,-.98,.0)),((s*.55,-.36,-.05),(s*.82,-.52,-.05),(s*1.02,-.70,.0)),((s*.56,-.18,-.05),(s*.86,-.18,-.05),(s*1.08,-.30,.0))):
            stalk=[a,b,c]; P,_r=curve(stalk,[1,1,1],10); P=np.array(P); seg=[]
            for i in range(3,len(P),2):
                t=i/len(P); d=P[min(i+1,len(P)-1)]-P[i-1]; d=d/np.linalg.norm(d); nn=np.array([-d[1],d[0],0]); L=.155*(1.15-t*.75)
                for q in(1,-1): seg.append((P[i],P[i]+nn*q*L+d*L*.55+np.array([0,0,.03])))
            def g(p,st=stalk,seg=seg):
                d=tube(p,st,[.062,.05,.028]); near=d<.25
                if near.any():
                    e=d[near]; pp=p[near]
                    for u,v in seg: e=smin(e,cap(pp,u,v,.024,.014),.008)
                    d[near]=e
                return d
            def gc(p,n,st=stalk): d=tube(p,st,[.062,.05,.028]); return mix(flat(p,'#ff9db9'),H('#d81e5b'),ss(.0,.06,d))
            out.append(M(g,gc,spec=.25,rim=.7,ao=.7))
    for s in(1,-1): out.append(EYE((s*.34,-.29,.335),.098,rot(y=s*38)))
    mouth=lambda p,n:mix(flat(p,'#7d1a3c'),H('#ff7a9a'),ss(-.055,-.035,p[:,1]-1.2*p[:,0]**2))
    out.append(M(lambda p:smax(ell(p,(0,-.155,.385),(.160,.150,.075)),-(p[:,1]+.120+2.6*p[:,0]**2),.012),mouth,spec=0,rim=0,ao=0,flat=1))
    return out
@art('capybara',rot(y=20,x=-4))
def _():
    Bump=lambda p:noise(p@rot(z=20).T*A(1,4.2,2),22,2)
    def body(p):
        d=smin(ell(p,(-.30,.10,0),(.60,.40,.38)),ell(p,(.16,.10,0),(.38,.37,.33)),.2); d=smin(d,ell(p,(.42,-.24,0),(.26,.27,.24),rot(z=-30)),.18)
        d=smin(d,smax(smin(ell(p,(.64,-.30,0),(.28,.205,.19),rot(z=14)),ell(p,(.80,-.23,0),(.155,.175,.165)),.08),-9+0*p[:,0],.1),.08)
        for x,z in((-.62,.20),(-.62,-.20),(.26,.18),(.26,-.18)):
            d=smin(d,tube(p,[(x,.34,z),(x+.02,.62,z),(x-.01,.84,z)],[.165 if x<0 else .125,.095,.075]),.08); d=smin(d,ell(p,(x+.05,.885,z),(.115,.045,.085)),.05)
        return d
    def bc(p,n):
        k=mix(flat(p,'#a8713f'),H('#8a5a30'),ss(.3,.75,noise(p*A(1,3.4,1.5),7,2))*.55); k=mix(k,H('#c99a63'),ss(.5,.8,noise(p*A(1,5,2),20,2,4))*.45); k=mix(k,H('#5a3820'),ss(.70,.86,p[:,0])*ss(-.02,-.25,p[:,1])*.8); return mix(k,H('#4a2e1c'),ss(.60,.86,p[:,1])*.85)
    out=[M(body,bc,spec=.14,gloss=6,bump=Bump,ba=.0055)]
    for z in(.17,-.17): out.append(M(lambda p,z=z:smax(ell(p,(.36,-.52,z),(.075,.10,.05),rot(z=-20,y=0)),-ell(p,(.385,-.52,z*1.22),(.045,.065,.035),rot(z=-20)),.02),lambda p,n:flat(p,'#7a4c28'),spec=.1))
    for z in(1,-1): out.append(EYE((.60,-.405,z*.176),.050,rot(y=z*12))); out.append(M(lambda p,z=z:ell(p,(.935,-.29,z*.065),(.022,.030,.022),rot(z=30)),'#21120a',spec=.2))
    out.append(M(lambda p:tube(p,[(.90,-.125,.085),(.80,-.115,.158),(.68,-.135,.180)],[.010,.012,.008]),'#3a2314',spec=0))
    o=(.36,-.70,0); out.append(M(lambda p:ell(p,o,(.185,.170,.185)),lambda p,n:mix(flat(p,'#ff9416'),H('#f27405'),noise(p,9,2)),spec=.45,gloss=14,bump=lambda p:noise(p,46,1),ba=.012))
    out.append(M(lambda p:slab(p,smooth_poly([(0,0),(.06,-.06),(.17,-.09),(.27,-.06),(.19,.015),(.08,.03)]),.018,(.37,-.865,0),rot(z=-14),.014),'#4f9a2c',spec=.35)); out.append(M(lambda p:cap(p,(.36,-.85,0),(.37,-.90,0),.018,.014),'#5d7a24'))
    return out
@art('seahorse',rot(z=0))
def _():
    sp=[(.10,-.62,0),(-.10,-.52,0),(-.16,-.30,0),(-.02,-.06,0),(.06,.18,0),(.0,.42,0),(-.12,.62,0),(-.16,.80,0),(-.02,.92,0),(.12,.82,0),(.09,.70,0),(.0,.72,0)]
    rs=[.17,.165,.165,.225,.235,.165,.115,.09,.072,.055,.04,.028]
    P,Rr=curve(sp,rs,16); P=np.array(P)
    def arc(p):
        best=np.full(len(p),9.,f32); s=np.zeros(len(p),f32)
        for i in range(len(P)): d=norm(p-P[i].astype(f32))-Rr[i]*.6; k=d<best; best[k]=d[k]; s[k]=i
        return s
    acc=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))])
    def rib(p):
        # smooth arclength: weighted average round the nearest centres
        o=np.empty(len(p),f32); C=P.astype(f32)
        for i in range(0,len(p),50000): q=p[i:i+50000]; d2=((q[:,None]-C[None])**2).sum(2); w=np.exp(-(d2-d2.min(1,keepdims=True))/.0016); o[i:i+50000]=(w*acc[None]).sum(1)/w.sum(1)
        return o
    body=lambda p:smin(smin(chain(p,P,Rr),ell(p,(.16,-.68,0),(.20,.165,.15)),.06),tube(p,[(.28,-.64,0),(.42,-.62,0),(.53,-.60,0),(.585,-.60,0)],[.085,.058,.054,.075]),.06)
    ridge=lambda p:np.cos(rib(p)*2*np.pi/.112)*ss(-.42,-.30,p[:,1])
    def bc(p,n):
        r=ridge(p); k=mix(flat(p,'#f59a22'),H('#d9640c'),ss(.2,-.9,r)*.8); k=mix(k,H('#ffd873'),ss(.0,.16,p[:,0]-np.interp(p[:,1],[-.4,-.1,.18,.42,.6],[-.12,.0,.10,.03,-.08]))*ss(-.42,-.2,p[:,1])*ss(.62,.4,p[:,1])*.85); return mix(k,H('#ffc04a'),ss(.6,.75,noise(p,12,2))*.5)
    crest=[M(lambda p,a=a,b=b,r=r:cap(p,a,b,r,.012),'#e2700f',spec=.2) for a,b,r in(((.10,-.78,0),(.06,-.99,0),.055),((.20,-.80,0),(.24,-.98,0),.05),((.0,-.74,0),(-.12,-.90,0),.055),((-.16,-.60,0),(-.33,-.68,0),.055),((-.26,-.42,0),(-.42,-.44,0),.055),((-.27,-.24,0),(-.42,-.20,0),.055))]
    def fin(p):
        q=loc(p,(-.18,.10,0)); a=np.arctan2(q[:,1],-q[:,0]); r=np.hypot(q[:,0],q[:,1]); return np.maximum(np.maximum(r-.34-.02*np.cos(a*16),np.abs(a)-.95),np.abs(q[:,2]-.012*np.cos(a*16))-.02)*.6
    out=[M(fin,lambda p,n:(lambda a:mix(flat(p,'#ffd877'),H('#ee9426'),ss(-.2,-1,np.cos(a*16))*.9))(np.arctan2(p[:,1]-.10,-(p[:,0]+.18))),spec=.2,rim=.8)]
    return out+crest+[M(body,bc,spec=.4,gloss=14,bump=ridge,ba=.013),EYE((.19,-.70,.135),.062),M(lambda p:ell(p,(.645,-.60,0),(.016,.035,.035)),'#6d2c05',spec=0)]
@art('sea-turtle',rot(x=-30,y=0)@rot(z=0))
def _():
    sk1,sk2='#8fbf5a','#3f7a35'
    def net(p,f,seed=0):
        # cell pattern: distance to the nearest two jittered points
        q=p*f; i=np.floor(q[:,[0,2]]); b1=np.full(len(p),9.,f32); b2=b1.copy()
        for a in(-1,0,1):
            for b in(-1,0,1):
                c0=i[:,0]+a;c1=i[:,1]+b; h=np.sin(c0*127.1+c1*311.7+seed)*43758.5; h2=np.sin(c0*269.5+c1*183.3+seed)*43758.5; d=np.hypot(c0+.5+.42*((h%1)-.5)*2*.7-q[:,0],c1+.5+.42*((h2%1)-.5)*2*.7-q[:,2]); m=d<b1; b2=np.where(m,b1,np.minimum(b2,d)); b1=np.where(m,d,b1)
        return b2-b1
    skin=lambda p,n:mix(mix(flat(p,'#f1edc0'),H('#4c8a3c'),ss(.05,.22,net(p,9.5))),H('#2f6630'),ss(.3,.75,noise(p,5,2))*.45)
    def flip(p,s): # front flipper s=side(z)
        return smin(tube(p*A(1,1,1),[(.42,.12,s*.34),(.46,.12,s*.72),(.20,.20,s*1.12),(-.20,.30,s*1.32)],[.14,.185,.155,.04]),9+0*p[:,0],.01)
    fl=lambda p:np.minimum(flip(p*A(1,1,1),1),flip(p,-1))
    def flatten(f,k=2.6): return lambda p:f((p-A(0,.16,0))*A(1,k,1)+A(0,.16,0))/k
    back=lambda p:np.minimum(tube(p,[(-.62,.16,.22),(-.86,.20,.42),(-1.02,.22,.50)],[.10,.11,.03]),tube(p,[(-.62,.16,-.22),(-.86,.20,-.42),(-1.02,.22,-.50)],[.10,.11,.03]))
    head=lambda p:smin(ell(p,(.90,.02,0),(.20,.155,.155)),cap(p,(.52,.12,0),(.80,.06,0),.13,.125),.08)
    shell=lambda p:smax(ell(p,(0,.10,0),(.76,.36,.60)),p[:,1]-.16,.05)
    # scutes: centre row + side rows
    C=np.array([(x,0) for x in(-.56,-.28,.0,.28,.54)]+[(x,s*.36) for s in(1,-1) for x in(-.42,-.14,.14,.40)]+[(.74*np.cos(a),.62*np.sin(a)) for a in np.linspace(0,2*np.pi,19)[:-1]],f32)
    def cells(p): d=np.sort(np.sqrt(((p[:,None,[0,2]]-C[None])**2).sum(2)),1); return d[:,1]-d[:,0],d[:,0]
    def sc(p,n):
        e,c=cells(p); k=mix(flat(p,'#a5682c'),H('#6b3c16'),ss(.06,.22,c)); k=mix(k,H('#d9a14e'),ss(.55,.85,noise(p,16,2))*.5); return mix(k,H('#ecd08c'),1-ss(.012,.034,e))
    return [M(flatten(fl,2.4),skin,spec=.25),M(flatten(back,2),skin,spec=.25),M(head,lambda p,n:mix(skin(p,n),H('#e9e6b4'),ss(.05,.12,p[:,1])),spec=.3),M(shell,sc,spec=.5,gloss=14,bump=lambda p:ss(.0,.06,cells(p)[0]),ba=.018),EYE((.965,-.035,.125),.044,rot(y=24)),EYE((.965,-.035,-.125),.044,rot(y=-24))]
@art('pigeon',rot(y=10))
def _():
    bodyf=lambda p:smin(smin(ell(p,(-.06,.12,0),(.50,.35,.32),rot(z=-24)),ell(p,(.20,-.08,0),(.28,.36,.25),rot(z=16)),.14),smin(cap(p,(.22,-.28,0),(.30,-.58,0),.19,.155),ell(p,(.33,-.64,0),(.185,.17,.16)),.08),.12)
    def bc(p,n):
        k=mix(flat(p,'#a9b3c2'),H('#8793a6'),noise(p*A(1,2,1),7,2)); nk=ss(-.02,-.16,p[:,1]+.1*noise(p,6,2))*ss(-.60,-.48,p[:,1]); ir=mix(flat(p,'#2f9a74'),H('#8a4fae'),ss(-.36,-.18,p[:,1]+p[:,0]*.3+.05*noise(p,12,2))); k=mix(k,ir,nk*.85); return mix(k,H('#5c6a80'),ss(-.42,-.56,p[:,1])*.95)
    def wing(p,s): return smin(ell(p,(-.16,.12,s*.235),(.48,.235,.12),rot(z=-28)),ell(p,(-.56,.40,s*.15),(.30,.085,.07),rot(z=-32)),.08)
    def wc(p,n):
        q=loc(p,(-.16,.12,0),rot(z=-28)); k=mix(flat(p,'#bcc5d2'),H('#98a4b5'),ss(.3,.7,np.sin(q[:,0]*22+np.abs(np.sin(q[:,1]*20))*2.2)*.5+.5)*.28); b=ss(.0,.03,.055-np.abs(q[:,0]+.12+.35*q[:,1]**2*4*0-.12*np.cos(q[:,1]*6)))+ss(.0,.03,.05-np.abs(q[:,0]+.34-.10*np.cos(q[:,1]*6))); k=mix(k,H('#39424f'),np.clip(b,0,1)*.92); return mix(k,H('#4a5564'),ss(-.42,-.60,q[:,0])*.9)
    out=[M(lambda p:ell(p,(-.70,.50,0),(.34,.055,.13),rot(z=-34)),lambda p,n:mix(flat(p,'#7e8a9c'),H('#39424f'),ss(-.72,-.86,p[:,0])),spec=.1),M(bodyf,bc,spec=.28,gloss=10,bump=lambda p:noise(p*A(2,.9,1),18,2),ba=.010)]
    for s in(1,-1): out.append(M(lambda p,s=s:wing(p,s),wc,spec=.2,bump=lambda p:(lambda q:np.sin(q[:,0]*22+np.abs(np.sin(q[:,1]*20))*2.2))(loc(p,(-.16,.12,0),rot(z=-28))),ba=.005))
    out.append(M(lambda p:smin(cap(p,(.47,-.62,0),(.655,-.565,0),.048,.018),cap(p,(.62,-.578,0),(.665,-.54,0),.022,.010),.02),'#343a44',spec=.4)); out.append(M(lambda p:smin(ell(p,(.505,-.665,.02),(.05,.028,.035),rot(z=20)),ell(p,(.505,-.665,-.02),(.05,.028,.035),rot(z=20)),.01),'#f4f3f0',spec=.2))
    out.append(M(lambda p:ell(p,(.385,-.675,.135),(.052,.055,.035)),lambda p,n:mix(mix(flat(p,'#0b0a0b'),H('#f0701a'),ss(.024,.030,np.hypot(p[:,0]-.388,p[:,1]+.677))),np.ones(3,f32),1-ss(.007,.011,np.hypot(p[:,0]-.375,p[:,1]+.692))),spec=.1,rim=.3,ao=0,flat=.8))
    leg=[]
    for x,z in((-.02,.11),(.12,-.09)):
        leg+=[((x,.40,z),(x+.02,.80,z),.034,.030)]+[((x+.02,.80,z),(x+.02+a,.86,z+b),.030,.018) for a,b in((.17,0),(.13,.10),(.13,-.09),(-.13,0))]
    def lg(p):
        d=None
        for a,b,r1,r2 in leg: c=cap(p,a,b,r1,r2); d=c if d is None else smin(d,c,.02)
        return d
    return out+[M(lg,'#d9503f',spec=.25,bump=lambda p:np.sin(p[:,1]*150),ba=.004)]
def headfur(p): 
    a=np.arctan2(p[:,1]-.30,p[:,0]); r=np.hypot(p[:,0],p[:,1]-.30); return .5+(noise(np.stack([np.cos(a)*7,np.sin(a)*7,r*3.2],1),2.3,3)-.5)*ss(.10,.42,r)
@art('red-panda')
def _():
    hd=lambda p:smin(smin(ell(p,(0,.06,0),(.80,.62,.55)),ell(p,(.42,.28,.02),(.42,.34,.42)),.12),ell(p,(-.42,.28,.02),(.42,.34,.42)),.12)
    muz=lambda p:ell(p,(0,.36,.42),(.30,.23,.24))
    f=lambda p:smin(hd(p),muz(p),.10)
    def c(p,n):
        x,y=np.abs(p[:,0]),p[:,1]; nz=.05*(headfur(p)-.5)*2; k=mix(flat(p,'#e2702f'),H('#b84717'),ss(.35,.7,headfur(p))*.55); k=mix(k,H('#8f2f10'),ss(.3,-.1,np.hypot((x-.30-(y-.1)*.25)/.17,(y-.28)/.42)-1+nz*3)*.92)
        w=lambda q:H('#fdf4e6'); k=mix(k,H('#fdf3e4'),ss(.10,-.10,np.hypot((x-.28)/.17,(y+.20)/.105)-1+nz*3)); k=mix(k,H('#fdf1df'),ss(.12,-.12,np.hypot((x-.70)/.17,(y-.22)/.30)-1+nz*3)); return mix(k,H('#fffaf2'),ss(.10,-.10,np.hypot(x/.31,(y-.42)/.25)-1+nz*2))
    ear=lambda p,s:smax(ell(p,(s*.60,-.50,-.10),(.27,.32,.16),rot(z=s*32)),-ell(p,(s*.61,-.48,.06),(.17,.22,.10),rot(z=s*32)),.05)
    def ec(p,n): x,y=np.abs(p[:,0])-.61,p[:,1]+.48; i=np.hypot(x/.19,y/.24)-1+.3*(noise(p,18,2)-.5); return mix(flat(p,'#fdf3e6'),H('#4a1f12'),ss(.12,-.08,i))
    out=[M(lambda p,s=s:ear(p,s),ec,spec=.08,bump=lambda p:noise(p,22,2),ba=.012) for s in(1,-1)]
    out.append(M(f,c,spec=.10,gloss=7,bump=headfur,ba=.030))
    nose=lambda p:smin(ell(p,(0,.27,.645),(.115,.070,.06)),ell(p,(0,.315,.650),(.055,.055,.045)),.05)
    out+=[M(nose,'#1d1413',spec=.55,gloss=14),M(lambda p:np.minimum(cap(p,(0,.33,.665),(0,.43,.655),.012),np.minimum(tube(p,[(0,.43,.655),(.085,.495,.63),(.175,.435,.585)],[.013,.014,.008]),tube(p,[(0,.43,.655),(-.085,.495,.63),(-.175,.435,.585)],[.013,.014,.008]))),'#3a1c12',spec=0,ao=0)]
    return out+[EYE((s*.31,.045,.515),.090,rot(y=s*22)) for s in(1,-1)]
@art('snow-leopard')
def _():
    hd=lambda p:smin(smin(ell(p,(0,.0,0),(.74,.66,.55)),ell(p,(.36,.26,.05),(.40,.36,.42)),.14),ell(p,(-.36,.26,.05),(.40,.36,.42)),.14)
    muz=lambda p:smin(smin(ell(p,(.135,.36,.46),(.20,.165,.19)),ell(p,(-.135,.36,.46),(.20,.165,.19)),.03),ell(p,(0,.52,.36),(.18,.14,.18)),.06)
    f=lambda p:smin(hd(p),muz(p),.08)
    R_=[(0,-.50,.075),(.17,-.44,.075),(.34,-.36,.08),(.11,-.32,.062),(.26,-.24,.060),(.50,-.24,.08),(0,-.18,.045),(.62,-.04,.075),(.66,.16,.075),(.61,.35,.07),(.50,.52,.065),(.34,.62,.055),(.47,.02,.045),(.50,.18,.04)]
    def ro(p):
        k=np.zeros(len(p),f32); X=np.abs(p[:,0])
        for i,(x,y,r) in enumerate(R_): d=np.hypot(X-x,p[:,1]-y); a=np.arctan2(p[:,1]-y,X-x); w=ss(.030,.012,np.abs(d-r*(.78+.10*np.sin(a*3+i))))*ss(-.75,-.35,np.sin(a*2.5+i*1.7)) if r>.05 else ss(r,r*.6,d); k=np.maximum(k,w)
        return k*(p[:,2]>-.2)
    def c(p,n):
        k=mix(flat(p,'#f4f2ee'),H('#c9c8c6'),ss(.4,.72,headfur(p))*.7); X=np.abs(p[:,0]); k=mix(k,H('#d8d3cb'),ss(.0,.25,np.hypot(X,p[:,1]+.4)-.35)*ss(.2,-.2,p[:,1])*.35); k=mix(k,H('#3c3b40'),np.clip(ro(p)*(.75+.5*headfur(p)),0,1)*.93); k=mix(k,H('#fdfcfa'),ss(.12,-.12,np.hypot(X/.36,(p[:,1]-.44)/.26)-1)); k=mix(k,H('#4a484c'),ss(.018,.008,np.abs(np.hypot((X-.30)/1.15,p[:,1]+.01)-.112))*ss(-.2,.2,0*X+1)*.0)
        return mix(k,H('#6b6a70'),np.max([ss(.013,.006,np.hypot(X-x,p[:,1]-y)) for x,y in((.13,.35),(.18,.355),(.23,.35),(.12,.39),(.17,.40),(.22,.40))],0)*.85)
    ear=lambda p,s:smax(ell(p,(s*.55,-.53,-.08),(.235,.25,.15),rot(z=s*30)),-ell(p,(s*.545,-.505,.06),(.145,.16,.10),rot(z=s*30)),.05)
    def ec(p,n): x,y=np.abs(p[:,0])-.545,p[:,1]+.505; i=np.hypot(x/.165,y/.18)-1+.3*(noise(p,18,2)-.5); return mix(mix(flat(p,'#d5d3d0'),H('#4b4a4f'),ss(.25,.45,i)*.75),H('#e8b7b0'),ss(.10,-.10,i))
    out=[M(lambda p,s=s:ear(p,s),ec,spec=.08,bump=lambda p:noise(p,22,2),ba=.012) for s in(1,-1)]+[M(f,c,spec=.10,gloss=7,bump=headfur,ba=.022)]
    nose=lambda p:smin(ell(p,(0,.255,.620),(.100,.050,.05)),ell(p,(0,.300,.630),(.040,.045,.035)),.04)
    out+=[M(nose,'#c9747a',spec=.45,gloss=12),M(lambda p:np.minimum(cap(p,(0,.33,.63),(0,.40,.625),.011),np.minimum(tube(p,[(0,.40,.625),(.085,.475,.60),(.19,.465,.55)],[.013,.014,.008]),tube(p,[(0,.40,.625),(-.085,.475,.60),(-.19,.465,.55)],[.013,.014,.008]))),'#3a3436',spec=0,ao=0)]
    def ew(s):
        c0=(s*.29,.0,.485); Rr=rot(z=s*-12,y=s*24)
        def col(p,n):
            q=loc(p,c0,Rr); r=np.hypot(q[:,0]*1.0,q[:,1]); k=mix(flat(p,'#8fd0d8'),H('#3f8fa8'),ss(.02,.09,r)); k=mix(k,H('#050506'),ss(.052,.046,r)); k=mix(k,H('#101014'),ss(-.20,.10,(np.hypot(q[:,0]/.128,q[:,1]/.098)-1)*4)); return mix(k,np.ones(3,f32),ss(.026,.018,np.hypot(q[:,0]+.03,q[:,1]+.035)))
        return M(lambda p:ell(p,c0,(.135,.102,.05),Rr),col,spec=0,rim=0,ao=0,flat=1)
    out+=[ew(1),ew(-1)]
    wh=[]
    for s in(1,-1):
        for a,b,c0 in(((.22,.34,.60),(.52,.28,.62),(.86,.30,.50)),((.23,.38,.60),(.54,.38,.62),(.88,.46,.50)),((.21,.42,.59),(.50,.48,.60),(.80,.62,.48))): wh.append([tuple(np.array(t)*np.array([s,1,1])) for t in(a,b,c0)])
    return out+[M(lambda p:np.min([tube(p,w,[.007,.006,.003],8) for w in wh],0),'#fbfbfb',spec=0,ao=0,rim=.5)]
@art('dragonfly',rot(z=24))
def _():
    seg=[(0,-.24,0),(0,.05,0),(0,.50,0),(0,.93,0)]
    ab=lambda p:tube(p,seg,[.095,.070,.050,.045])
    rg=lambda p:np.cos(p[:,1]*2*np.pi/.135)
    th=lambda p:smin(ell(p,(0,-.36,0),(.145,.19,.14)),ell(p,(0,-.54,0),(.10,.08,.10)),.05)
    ac=lambda p,n:mix(mix(flat(p,'#1fa7d6'),H('#0b5f9e'),ss(.2,.9,rg(p))*.9),H('#12222c'),ss(.93,1,rg(p))*.9)
    out=[]
    def wing(p,s,k):
        c0,R,l,w=(((s*.08,-.40,0),rot(z=s*(-8)),.98,.155) if k else ((s*.08,-.28,.0),rot(z=s*14),.90,.20)); q=loc(p,c0,R); t=np.clip(q[:,0]*s/l,0,1); h=w*np.maximum(np.sin(np.pi*np.clip(t*.93+.05,0,1)**.62),.0)**.6; e=q[:,1]-(.02 if k else .05)*t; return np.maximum(np.maximum(np.abs(e)-h,np.abs(q[:,2])-.010),np.maximum(-q[:,0]*s,q[:,0]*s-l))*.7
    def wc(s,k):
        c0,R,l=(((s*.08,-.40,0),rot(z=s*(-8)),.98) if k else ((s*.08,-.28,.0),rot(z=s*14),.90))
        def f(p,n):
            q=loc(p,c0,R); x=q[:,0]*s; y=q[:,1]; v=np.maximum(ss(.10,.02,np.abs((y*17+np.sin(x*6)*.3)%1-.5)),ss(.08,.02,np.abs((x*15+y*4)%1-.5))); k_=mix(grad(p*A(s,1,1),0,0,1,'#bfeaf6','#d9f4fb','#a6d9ee'),H('#4f93b3'),v*.55); return mix(k_,H('#14252f'),ss(.06,.04,np.abs(x-l*.86))*ss(-.02,-.05,y)*.95)
        return f
    for s in(1,-1):
        for k in(1,0): out.append(M(lambda p,s=s,k=k:wing(p,s,k),wc(s,k),spec=.35,rim=.35,ao=.4))
    out+=[M(ab,ac,spec=.65,gloss=16,bump=rg,ba=-.010),M(th,lambda p,n:mix(flat(p,'#22b0da'),H('#0f3f5c'),ss(.3,.9,np.sin(p[:,1]*30+np.abs(p[:,0])*30))*.6),spec=.6,gloss=14,bump=lambda p:noise(p,30,2),ba=.01),M(lambda p:ell(p,(0,-.68,.02),(.09,.07,.09)),'#1a86b0',spec=.4)]
    return out+[M(lambda p,s=s:ell(p,(s*.085,-.70,.06),(.090,.100,.095)),lambda p,n:mix(flat(p,'#c4261a'),H('#5a0b08'),noise(p,60,1)*.5),spec=.9,gloss=18) for s in(1,-1)]
if __name__=='__main__': main()
