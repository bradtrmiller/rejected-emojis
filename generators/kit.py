"""Short helpers for drawing objects as clean vectors. Everything is plain SVG shapes with a soft darker edge."""
import shapes,draw,math
from shapes import *
F.clear()
def rr(x,y,w,h,r=20): return f'M{x+r} {y}H{x+w-r}Q{x+w} {y} {x+w} {y+r}V{y+h-r}Q{x+w} {y+h} {x+w-r} {y+h}H{x+r}Q{x} {y+h} {x} {y+h-r}V{y+r}Q{x} {y} {x+r} {y}Z'
def el(x,y,a,b=None): b=b or a; return f'M{x-a} {y}A{a} {b} 0 1 1 {x+a} {y}A{a} {b} 0 1 1 {x-a} {y}Z'
def pg(*p): return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in p)+'Z'
def bd(d,*c,dk=None,a=90,w=12,o=.75,bot=.45,x=''):
    if len(c)==1 and not c[0].startswith('url'): c=(shade(c[0],.18),c[0],shade(c[0],-.16))
    f=c[0] if len(c)==1 else lg(*c,a=a); base=c[-1] if c[-1].startswith('#') else '#555555'
    return f'<g filter="{rim(dk or shade(base,-.5),w,o,bot)}"><path d="{d}" fill="{f}" {x}/></g>'
def flat(d,c,o=1,b=0): return f'<path d="{d}" fill="{c}"'+(f' opacity="{o}"' if o!=1 else '')+(f' filter="{blur(b)}"' if b else '')+'/>'
def ln(d,w,c,o=1,b=0): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'+(f' opacity="{o}"' if o!=1 else '')+(f' filter="{blur(b)}"' if b else '')+'/>'
def hl(d,w=16,o=.7,b=4): return ln(d,w,'#ffffff',o,b)
def lnb(d,w,c,dk=None,x=''): return f'<g filter="{rim(dk or shade(c,-.5),max(4,w*.2),.75,.4)}"><path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/></g>'
def txt(t,x,y,s,c,f='Sans',x_=''): return f'<text x="{x}" y="{y}" font-family="Liberation {f}" font-weight="700" font-size="{s}" fill="{c}" text-anchor="middle" {x_}>{t}</text>'
def lab(l,*p): return f'<g id="{l}">'+''.join(p)+'</g>'
def rot(*A): s=''.join(q for q in A if isinstance(q,str)); n=[q for q in A if not isinstance(q,str)]; x,y=(n+[500,500])[1:3] if len(n)>1 else (500,500); return G(s,f'rotate({n[0]} {x} {y})')
def at(s,x,y,k=1,a=0): return G(s,f'translate({x} {y}) rotate({a}) scale({k})')
def pol(x,y,r,a): t=math.radians(a); return x+r*math.sin(t),y-r*math.cos(t)
def starp(x,y,r,n=5,k=.4,a0=0): return pg(*[pol(x,y,r if i%2==0 else r*k,a0+180*i/n) for i in range(2*n)])
SV=('#f4f6f8','#cdd3da','#949ca7'); GD=('#fff0a0','#f7c52e','#cf8a0a'); WD=('#d79a5a','#b87636','#8d5422'); BK=('#4a4d54','#2a2c31','#131416')
def un(c,*els,dk=None,w=12,o=.75,bot=.45,y=(0,1000),k=.16):
    """several shapes shaded as ONE body. Each item is a path, or (path, width) for a thick rounded limb"""
    f=ug(shade(c,k),shade(c,-k),*y); s=''.join(f'<path d="{e}" fill="{f}"/>' if isinstance(e,str) else f'<path d="{e[0]}" fill="none" stroke="{f}" stroke-width="{e[1]}" stroke-linecap="round" stroke-linejoin="round"/>' for e in els)
    return f'<g filter="{rim(dk or shade(c,-.52),w,o,bot)}">{s}</g>'
def spots(c,n,x,y,a,b,s,seed=1,ry=.7,o=1):
    """n small dots scattered inside an oval"""
    import random; r=random.Random(seed); q=''
    for i in range(n): t=r.uniform(0,6.283); d=math.sqrt(r.random()); z=r.uniform(.6,1.2)*s; q+=el(round(x+a*d*math.cos(t)),round(y+b*d*math.sin(t)),round(z,1),round(z*ry,1))
    return flat(q,c,o)
def flip(s,x=500): return G(s,f'translate({2*x} 0) scale(-1 1)')
