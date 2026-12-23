"""Tiny sculptor for iOS-style emoji: blended shapes -> airbrushed colour (soft light from the top, dark saturated contour,
soft creases, optional gloss and texture). x right, y DOWN, z toward the viewer, picture spans -1..1."""
import numpy as np, sys
from PIL import Image
from numba import njit
J=njit(fastmath=True,cache=True)
f32=np.float32; A=lambda *v:np.array(v,f32)
norm=lambda v:np.sqrt(np.einsum('ij,ij->i',v,v))
def smin(a,b,k):
    if k<=0: return np.minimum(a,b)
    h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*k*.25
smax=lambda a,b,k:-smin(-a,-b,k)
@J
def _chain(p,P,R,k):
    n=len(p); o=np.empty(n,np.float32); m=len(P)-1
    BA=P[1:]-P[:-1]; BB=np.array([1/max(1e-12,BA[i,0]**2+BA[i,1]**2+BA[i,2]**2) for i in range(m)])
    for q in range(n):
        d=1e9; x,y,z=p[q,0],p[q,1],p[q,2]
        for i in range(m):
            ax=x-P[i,0];ay=y-P[i,1];az=z-P[i,2]; h=(ax*BA[i,0]+ay*BA[i,1]+az*BA[i,2])*BB[i]; h=0. if h<0 else (1. if h>1 else h)
            ax-=h*BA[i,0];ay-=h*BA[i,1];az-=h*BA[i,2]; e=np.sqrt(ax*ax+ay*ay+az*az)-(R[i]+(R[i+1]-R[i])*h)
            if k>0:
                t=max(k-abs(d-e),0.)/k; d=min(d,e)-t*t*k*.25
            elif e<d: d=e
        o[q]=d
    return o
def cap(p,a,b,r1,r2=None): return _chain(p,np.array([a,b],float),np.array([r1,r1 if r2 is None else r2],float),0.)
def chain(p,pts,rs,k=0): return _chain(p,np.array(pts,float),np.array([rs]*len(pts) if np.isscalar(rs) else rs,float),float(k))
def curve(ctrl,rs,n=14):
    """catmull-rom through control points -> points, radii"""
    c=[np.array(x,float) for x in ctrl]; c=[2*c[0]-c[1]]+c+[2*c[-1]-c[-2]]; r=[rs[0]]+list(rs)+[rs[-1]]; P=[];Q=[]
    for i in range(1,len(c)-2):
        for j in range(n):
            t=j/n; P.append(tuple(.5*(2*c[i]+(c[i+1]-c[i-1])*t+(2*c[i-1]-5*c[i]+4*c[i+1]-c[i+2])*t*t+(3*c[i]-c[i-1]-3*c[i+1]+c[i+2])*t**3))); Q.append(r[i]+(r[i+1]-r[i])*t)
    return P+[tuple(c[-2])],Q+[r[-2]]
def tube(p,ctrl,rs,n=22): return chain(p,*curve(ctrl,rs,n))
def rot(z=0,x=0,y=0):
    z,x,y=np.radians([z,x,y]);c,s=np.cos,np.sin
    return (np.array([[c(z),-s(z),0],[s(z),c(z),0],[0,0,1]])@np.array([[1,0,0],[0,c(x),-s(x)],[0,s(x),c(x)]])@np.array([[c(y),0,s(y)],[0,1,0],[-s(y),0,c(y)]])).astype(f32)
def loc(p,c=(0,0,0),R=None): q=p-A(*c); return q if R is None else q@R
@J
def _ell(p,c,r,R):
    n=len(p); o=np.empty(n,np.float32)
    for q in range(n):
        x,y,z=p[q,0]-c[0],p[q,1]-c[1],p[q,2]-c[2]; a=(x*R[0,0]+y*R[1,0]+z*R[2,0])/r[0]; b=(x*R[0,1]+y*R[1,1]+z*R[2,1])/r[1]; d=(x*R[0,2]+y*R[1,2]+z*R[2,2])/r[2]
        k0=np.sqrt(a*a+b*b+d*d); a/=r[0];b/=r[1];d/=r[2]; k1=np.sqrt(a*a+b*b+d*d); o[q]=k0*(k0-1)/max(k1,1e-6)
    return o
_I=np.eye(3)
def ell(p,c,r,R=None): return _ell(p,np.array(c,float),np.array(r,float),_I if R is None else np.array(R,float))
def ball(p,c,r): return norm(p-A(*c))-r
def box(p,c,h,r=.03,R=None): q=np.abs(loc(p,c,R))-(A(*h)-r); return norm(np.maximum(q,0))+np.minimum(q.max(1),0)-r
def cyl(p,c,r,h,rd=.02,R=None):
    """axis = y"""
    q=loc(p,c,R); a=np.sqrt(q[:,0]**2+q[:,2]**2)-r+rd; b=np.abs(q[:,1])-h+rd; return np.minimum(np.maximum(a,b),0)+np.sqrt(np.maximum(a,0)**2+np.maximum(b,0)**2)-rd
def lathe(p,prof,c=(0,0,0),R=None,rd=.0):
    """solid of revolution round y; prof = [(radius,y)...] top to bottom"""
    q=loc(p,c,R); r=np.sqrt(q[:,0]**2+q[:,2]**2); return poly2(r,q[:,1],[(0,prof[0][1])]+list(prof)+[(0,prof[-1][1])])-rd
@J
def _poly2(x,y,V):
    n=len(x); m=len(V); o=np.empty(n,np.float32)
    for q in range(n):
        d=1e18; s=1.; X,Y=x[q],y[q]; j=m-1
        for i in range(m):
            ex=V[j,0]-V[i,0];ey=V[j,1]-V[i,1];wx=X-V[i,0];wy=Y-V[i,1]; L=ex*ex+ey*ey
            if L>1e-12:
                h=(wx*ex+wy*ey)/L; h=0. if h<0 else (1. if h>1 else h); bx=wx-ex*h;by=wy-ey*h; e=bx*bx+by*by
                if e<d: d=e
                c1=Y>=V[i,1];c2=Y<V[j,1];c3=ex*wy>ey*wx
                if (c1 and c2 and c3) or not(c1 or c2 or c3): s=-s
            j=i
        o[q]=s*np.sqrt(d)
    return o
def poly2(x,y,V): return _poly2(x,y,np.array(V,float))
def slab(p,V,h,c=(0,0,0),R=None,rd=.02):
    """polygon in x,y, thickness h in z, rounded"""
    q=loc(p,c,R); d=poly2(q[:,0],q[:,1],V)+rd; w=np.abs(q[:,2])-h+rd; return np.minimum(np.maximum(d,w),0)+np.sqrt(np.maximum(d,0)**2+np.maximum(w,0)**2)-rd
def smooth_poly(pts,n=8): P,_=curve([(x,y,0) for x,y in list(pts)+[pts[0]]],[1]*(len(pts)+1),n); return [(a,b) for a,b,_ in P[:-1]]
def torus(p,c,R0,r,R=None): q=loc(p,c,R); return np.sqrt((np.sqrt(q[:,0]**2+q[:,1]**2)-R0)**2+q[:,2]**2)-r
# ---- noise (value noise, smooth) for textures
_rng=np.random.RandomState(7); _T=_rng.rand(32,32,32).astype(f32)
@J
def _noise(p,f,oct,seed,T):
    n=len(p); o=np.zeros(n,np.float32)
    for q in range(n):
        amp=1.;tot=0.;v=0.;F=f
        for k in range(oct):
            X=p[q,0]*F+seed*7.3+k*3.1;Y=p[q,1]*F+seed*7.3+k*3.1;Z=p[q,2]*F+seed*7.3+k*3.1
            i,j,l=np.floor(X),np.floor(Y),np.floor(Z); a,b,c=X-i,Y-j,Z-l; a=a*a*(3-2*a);b=b*b*(3-2*b);c=c*c*(3-2*c); i,j,l=int(i),int(j),int(l); r=0.
            for A_ in(0,1):
                for B_ in(0,1):
                    for C_ in(0,1): r+=T[(i+A_)&31,(j+B_)&31,(l+C_)&31]*(a if A_ else 1-a)*(b if B_ else 1-b)*(c if C_ else 1-c)
            v+=amp*r;tot+=amp;amp*=.5;F*=2
        o[q]=v/tot
    return o
def noise(p,f=8,oct=1,seed=0): return _noise(p,float(f),oct,float(seed),_T)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def H(h): return np.array([int(h[i:i+2],16) for i in(1,3,5)],f32)/255
def mix(a,b,t): t=np.asarray(t,f32); t=t[:,None] if t.ndim==1 else t; return a*(1-t)+b*t
def flat(p,h): return np.tile(H(h),(len(p),1))
def grad(p,ax,a,b,*st):
    t=(p[:,ax]-a)/(b-a); xs=np.linspace(0,1,len(st)); c=np.array([H(s) for s in st]); return np.stack([np.interp(t,xs,c[:,i]) for i in range(3)],1).astype(f32)
class M:
    """a shape with a surface. col: hex or f(p,n)->rgb; spec/gloss: highlight; metal: studio reflections; bump f(p)->height"""
    def __init__(s,sdf,col,spec=.22,gloss=22,metal=0,bump=None,ba=.01,ao=1,rim=1,sheen=0,flat=0): s.__dict__.update(sdf=sdf,col=col,spec=spec,gloss=gloss,metal=metal,bump=bump,ba=ba,ao=ao,rim=rim,sheen=sheen,flat=flat)
def prism(p,V,y0,y1,rd=.02):
    """polygon in x,z extruded along y"""
    d=poly2(p[:,0],p[:,2],V)+rd; w=np.abs(p[:,1]-(y0+y1)/2)-(y1-y0)/2+rd; return np.minimum(np.maximum(d,w),0)+np.sqrt(np.maximum(d,0)**2+np.maximum(w,0)**2)-rd
ART={}
def art(name,view=None,**k):
    def d(f): ART[name]=(f,view,k); return f
    return d
def _job(a):
    import time; n,N,S,out=a; f,v,k=ART[n]; t=time.time(); 
    try: im,_=render(f(),N=N,S=S,view=v,**k); im.save(f'{out}/{n}.png'); return f'{n} {time.time()-t:.0f}s'
    except Exception as e:
        import traceback; return f'\nFAILED {n}: {e!r} {traceback.format_exc().splitlines()[-3:-1]}\n'
def main():
    from multiprocessing import Pool; import os
    a=sys.argv[1:]; prev='-p' in a; a=[x for x in a if x!='-p']; out=a[0]; os.makedirs(out,exist_ok=True); names=a[1:] or list(ART)
    with Pool(4) as P: print(' | '.join(P.imap_unordered(_job,[(n,330 if prev else 1024,1 if prev else 2,out) for n in names])))
def eyeball(p,c,r,col='#0b0a0b'): return ell(p,c,(r*.86,r,r*.5))
def EYE(c,r,R=None):
    """iOS animal eye: glossy black oval, grey glow low, one white glint high"""
    c=np.array(c,float)
    def col(p,n):
        q=(p-A(*c))/r; k=flat(p,'#0a090a'); k=mix(k,H('#5b5a60'),np.exp(-((q[:,0])**2/.16+(q[:,1]-.56)**2/.05))*.8); g=(q[:,0]+.24)**2/.075+(q[:,1]+.44)**2/.075; return mix(k,np.ones(3,f32),1-ss(.7,1.2,g))
    return M(lambda p:ell(p,c,(r*.88,r,r*.55),R),col,spec=0,rim=0,ao=0,flat=1)
def render(parts,N=1024,S=2,fit=True,aos=.12,z0=1.3,pad=.045,view=None):
    if view is not None:
        w=lambda f:(lambda *a:f(*[x@view for x in a]))
        parts=[M(w(m.sdf),m.col if isinstance(m.col,str) else w(m.col),m.spec,m.gloss,m.metal,w(m.bump) if m.bump else None,m.ba,m.ao,m.rim,m.sheen,m.flat) for m in parts]
    scene=lambda p:np.min([m.sdf(p) for m in parts],0) if len(parts)>1 else parts[0].sdf(p)
    def march(X,Y,Z,steps,eps):
        P=np.stack([X,Y,Z],1).astype(f32); n=len(X); alive=np.arange(n); hit=np.zeros(n,bool); mind=np.full(n,9.,f32)
        for _ in range(steps):
            d=scene(P[alive]); mind[alive]=np.minimum(mind[alive],d); h=d<eps; hit[alive[h]]=True; P[alive,2]-=np.where(h,0,np.maximum(d,eps)*.85); alive=alive[~h&(P[alive,2]>-z0)]
            if not len(alive): break
        return P,hit,mind
    n0=160; g=(np.arange(n0)+.5)/n0*3-1.5; X,Y=np.meshgrid(g,g); P,hit,mind=march(X.ravel(),Y.ravel(),np.full(n0*n0,z0),90,.004)
    if fit:
        m=mind<.014; x0,x1,y0,y1=P[m,0].min(),P[m,0].max(),P[m,1].min(),P[m,1].max(); s=max(x1-x0,y1-y0)/2+.014; cx,cy=(x0+x1)/2,(y0+y1)/2; s*=1+pad
    else: s,cx,cy=1,0,0
    # dense pass, starting just in front of the coarse surface
    n=N*S; g=((np.arange(n)+.5)/n*2-1)*s; X,Y=np.meshgrid(g+cx,g+cy); X=X.ravel();Y=Y.ravel()
    near=(mind<.05).reshape(n0,n0); zc=np.where(hit,P[:,2],np.where(mind<.05,z0*0+P[:,2],-9)).reshape(n0,n0)
    zc=np.where(hit.reshape(n0,n0),zc,-9)
    Zm=zc.copy()
    for dy in(-2,-1,0,1,2):
        for dx in(-2,-1,0,1,2): Zm=np.maximum(Zm,np.roll(zc,(dy,dx),(0,1)))
    ix=np.clip(((X+1.5)/3*n0).astype(int),0,n0-1); iy=np.clip(((Y+1.5)/3*n0).astype(int),0,n0-1); z=Zm[iy,ix]; act=np.nonzero(z>-8)[0]
    p,h,_=march(X[act],Y[act],np.minimum(z[act]+.10,z0),260,.0009); idx=act[h]; p=p[h]
    out=np.zeros((n*n,3),f32); a=np.zeros(n*n,f32); a[idx]=1
    ds=np.stack([m.sdf(p) for m in parts]); who=ds.argmin(0); col=np.zeros((len(p),3),f32); yy0,yy1=p[:,1].min(),p[:,1].max()
    e=.0028; ks=np.array([[1,-1,-1],[-1,-1,1],[-1,1,-1],[1,1,1]],f32)
    for i,m in enumerate(parts):
        w=who==i
        if not w.any(): continue
        q=p[w]; f=(lambda u:m.sdf(u)-m.ba*m.bump(u)) if m.bump else m.sdf
        nn=sum(k*f(q+k*e)[:,None] for k in ks); nn/=np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-6)
        c=np.clip(flat(q,m.col) if isinstance(m.col,str) else m.col(q,nn),0,1); c=np.minimum(c,.965+.035*np.clip((c.max(1)-c.min(1))*4,0,1)[:,None])
        up=-nn[:,1]; fz=np.clip(nn[:,2],0,1); lum=.55*up+.26*(fz-.62)-.06*nn[:,0]
        if m.flat: lum=lum*(1-m.flat)
        gs=np.clip(scene(q+nn*.012)/.012,.25,1); o=np.clip(scene(q+nn*aos)/aos/gs,0,1)*.55+np.clip(scene(q+nn*aos*.35)/(aos*.35)/gs,0,1)*.45
        k=np.maximum(-lum-.02,0)*1.5+np.maximum(.93-o,0)*1.75*m.ao+(1-fz)**2.6*m.rim*1.5*np.clip(1.1-.45*up,.5,1.2)+.16*((q[:,1]-yy0)/(yy1-yy0)-.35)
        k=np.maximum(k,0)[:,None]; mx=c.max(1,keepdims=True); w1=1-.72*np.clip((c/np.maximum(mx,.01)-.86)/.14,0,1)*np.clip((mx-c.min(1,keepdims=True))*2.2,0,1)*(.5+.5*ss(.80,.97,mx)); c=c**(1+k*w1)*np.exp(-(.06+.16*w1)*k-.16*np.maximum(k-.9,0))                 # darken by saturating, never by greying
        li=np.clip(lum,0,1); c=mix(c,c*.4+.6,np.clip(li**1.1*.72*o,0,1))
        if m.metal:
            rx,ry=2*nn[:,2]*nn[:,0],2*nn[:,2]*nn[:,1]; e1=.5+.5*np.sin(ry*5.2+rx*1.4+.6); r=np.clip(.25+.85*ss(.25,.8,e1),0,1.1); c=mix(c,c*r[:,None]+.16*r[:,None],m.metal)
        hv=A(-.30,-.66,.69); hv/=np.linalg.norm(hv); sp=np.clip(nn@hv,0,1); c=mix(c,np.ones(3,f32),np.clip(sp**m.gloss*m.spec+sp**(m.gloss*6)*m.spec*.9,0,1)*np.clip(o*1.3,0,1))
        if m.sheen: c=mix(c,np.ones(3,f32),ss(.25,.55,up)*(1-ss(.72,.9,up))*m.sheen*ss(.12,.4,fz))
        col[w]=c
    out[idx]=np.nan_to_num(col); im=np.concatenate([out*a[:,None],a[:,None]],1).reshape(n,n,4).reshape(N,S,N,S,4).mean((1,3)); al=im[...,3:]; rgb=im[...,:3]/np.maximum(al,1e-4)
    return Image.fromarray((np.clip(np.concatenate([rgb,al],-1),0,1)*255+.5).astype(np.uint8)),(s,cx,cy)
