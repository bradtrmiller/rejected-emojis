from sculpt import *
from food import cone2
ART.clear()
from goods import ART as _A
_c=_A.get('crown'); ART.clear(); ART['crown']=_c
@art('loaf',rot(x=-16))
def _():
    f=lambda p:smin(box(p,(0,.10,0),(.86,.34,.42),.26),ell(p,(0,-.16,0),(.80,.36,.42)),.12)
    cut=lambda p:sum(np.exp(-((p[:,0]-x-.35*(p[:,2]))/.045)**2) for x in(-.48,-.12,.24,.58))*ss(.1,-.2,p[:,1])
    return [M(f,lambda p,n:mix(mix(flat(p,'#cf8a3a'),H('#8f4e16'),ss(.35,.7,noise(p,5,3))*.7),H('#f3d59a'),cut(p).clip(0,1)*.85),spec=.2,bump=lambda p:noise(p,18,3)-cut(p)*1.6,ba=.02)]
@art('chicken',rot(x=-14))
def _():
    def f(p):
        d=smin(ell(p,(-.08,.02,0),(.62,.42,.42)),ell(p,(.26,-.02,0),(.44,.40,.40)),.15)
        for s in(1,-1): d=smin(d,tube(p,[(-.30,.20,s*.30),(-.66,-.02,s*.34),(-.96,-.10,s*.28)],[.22,.13,.06]),.08); d=smin(d,tube(p,[(.36,.0,s*.38),(.16,.18,s*.46),(.44,.22,s*.46)],[.11,.085,.06]),.05)
        return d
    return [M(f,lambda p,n:mix(mix(flat(p,'#d8882e'),H('#8f440f'),ss(.38,.72,noise(p,4,3))*.8),H('#f4b65a'),ss(.5,.8,noise(p,9,2,3))*.5),spec=.7,gloss=12,bump=lambda p:noise(p,16,3),ba=.014),M(lambda p:np.minimum(ball(p,(-1.0,-.13,.28),.075),ball(p,(-1.0,-.05,.28),.07)),'#f1e6cf',spec=.2)]
if __name__=='__main__': main()
