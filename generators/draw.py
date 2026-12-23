"""Vector drawing kit for objects: same soft-gradient look as the faces. Canvas ~1000x1000 (auto-framed on export)."""
import math,os,colorsys
_d=[];_c={};F={}
def rgb(h): h=h.lstrip('#'); h=''.join(x*2 for x in h) if len(h)==3 else h; return [int(h[i:i+2],16) for i in(0,2,4)]
def hx(c): return '#%02x%02x%02x'%tuple(max(0,min(255,round(x))) for x in c)
def shade(h,k):
    """k>0 lighter & warmer, k<0 deeper & richer (not greyer)"""
    r,g,b=[x/255 for x in rgb(h)]; H,L,s=colorsys.rgb_to_hls(r,g,b)
    L=L+(1-L)*k if k>0 else L*(1+k); s=min(1,s*(1+abs(k)*.35)) if s>.08 else s
    return hx([x*255 for x in colorsys.hls_to_rgb(H,L,s)])
def _def(key,mk):
    if key not in _c: _c[key]='i%d'%len(_c); _d.append(mk(_c[key]))
    return _c[key]
def lg(*st,a=90):
    """linear gradient; stops are colours; a=angle (90 = top to bottom)"""
    t=math.radians(a); x,y=math.cos(t)/2,math.sin(t)/2; n=len(st)-1
    return 'url(#%s)'%_def(('l',st,a),lambda i:f'<linearGradient id="{i}" x1="{.5-x:.3f}" y1="{.5-y:.3f}" x2="{.5+x:.3f}" y2="{.5+y:.3f}">'+''.join(f'<stop offset="{(k/n if isinstance(s,str) else s[0]):.3f}" stop-color="{s if isinstance(s,str) else s[1]}"/>' for k,s in enumerate(st))+'</linearGradient>')
def rg(*st,cx=.4,cy=.32,r=.75):
    n=len(st)-1
    return 'url(#%s)'%_def(('r',st,cx,cy,r),lambda i:f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}">'+''.join(f'<stop offset="{(k/n if isinstance(s,str) else s[0]):.3f}" stop-color="{s if isinstance(s,str) else s[1]}"/>' for k,s in enumerate(st))+'</radialGradient>')
def vol(dark,w=22,o=.55,lo=.6):
    """soft inner shading: tinted shadow along the lower edge, light along the upper edge"""
    return 'url(#%s)'%_def(('v',dark,w,o,lo),lambda i:f'<filter id="{i}" x="-10%" y="-10%" width="120%" height="120%" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceAlpha" stdDeviation="{w*.8}" result="b"/><feOffset in="b" dx="{-w*.35}" dy="{-w}" result="o"/><feComposite in="SourceAlpha" in2="o" operator="out" result="s"/><feFlood flood-color="{dark}" flood-opacity="{o}"/><feComposite in2="s" operator="in" result="sh"/><feGaussianBlur in="SourceAlpha" stdDeviation="{w*.4}" result="b2"/><feOffset in="b2" dx="{w*.2}" dy="{w*.55}" result="o2"/><feComposite in="SourceAlpha" in2="o2" operator="out" result="s2"/><feFlood flood-color="#fff" flood-opacity="{lo}"/><feComposite in2="s2" operator="in" result="li"/><feGaussianBlur in="SourceAlpha" stdDeviation="{w*2.3}" result="b3"/><feOffset in="b3" dx="{-w*.9}" dy="{-w*1.9}" result="o3"/><feComposite in="SourceAlpha" in2="o3" operator="out" result="s3"/><feFlood flood-color="{dark}" flood-opacity="{o*.5}"/><feComposite in2="s3" operator="in" result="wide"/><feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="wide"/><feMergeNode in="sh"/><feMergeNode in="li"/></feMerge></filter>')
def blur(n): return 'url(#%s)'%_def(('b',n),lambda i:f'<filter id="{i}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="{n}"/></filter>')
def drop(o=.3,dy=10,b=10,c='#000'): return 'url(#%s)'%_def(('d',o,dy,b,c),lambda i:f'<filter id="{i}" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="{dy}" stdDeviation="{b}" flood-color="{c}" flood-opacity="{o}"/></filter>')
def ug(c1,c2,y1,y2): return 'url(#%s)'%_def(('u',c1,c2,y1,y2),lambda i:f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="0" y1="{y1}" x2="0" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>')
def fuse(ds,f,dark,w=24,o=.55,lo=.45):
    """several outlines shaded as ONE body, so limbs grow out of it with no seams"""
    return f'<g filter="{vol(dark,w,o,lo)}">'+''.join(f'<path d="{p}" fill="{f}"/>' for p in ds)+'</g>'
def fillv(c,c2,a):
    if c.startswith('url') or c=='none': return c
    return lg(shade(c,.16) if c2 is None else c, shade(c,-.14) if c2 is None else c2,a=a)
def _sh(tag,c,c2,w,o,lo,a,x):
    f=fillv(c,c2,a); base=(c2 or c) if not c.startswith('url') else (c2 or '#333333')
    fl=f' filter="{vol(shade(base,-.45),w,o,lo)}"' if w else ''
    return f'<{tag} fill="{f}"{fl} {x}/>'
def P(d,c,c2=None,w=20,o=.55,lo=.5,a=90,x=''): return _sh(f'path d="{d}"',c,c2,w,o,lo,a,x)
def E(cx,cy,rx,ry,c,c2=None,w=20,o=.55,lo=.5,a=90,r=0,x=''): return _sh(f'ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"'+(f' transform="rotate({r} {cx} {cy})"' if r else ''),c,c2,w,o,lo,a,x)
def R(X,Y,W,H,r,c,c2=None,w=18,o=.5,lo=.5,a=90,x=''): return _sh(f'rect x="{X}" y="{Y}" width="{W}" height="{H}" rx="{r}"',c,c2,w,o,lo,a,x)
def L(d,w,c,x='',cap='round'): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="{cap}" stroke-linejoin="round" {x}/>'
def T(d,w,c,c2=None):
    """rounded tube: base stroke + soft light core + lower shade"""
    return L(d,w,c2 or shade(c,-.18))+L(d,w*.78,c,f'transform="translate({-w*.03} {-w*.05})"')+L(d,w*.22,shade(c,.5),f'transform="translate({-w*.14} {-w*.2})" opacity=".55" filter="{blur(max(2,w*.05))}"')
def G(s,t='',x=''): return f'<g transform="{t}" {x}>{s}</g>'
def hi(cx,cy,rx,ry,r=0,o=.7,b=6): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#fff" opacity="{o}" transform="rotate({r} {cx} {cy})" filter="{blur(b)}"/>'
def sh(cx,cy,rx,ry,c='#000',o=.3,b=14,r=0): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{c}" opacity="{o}" transform="rotate({r} {cx} {cy})" filter="{blur(b)}"/>'
def clip(d,s): i=_def(('c',d),lambda i:f'<clipPath id="{i}"><path d="{d}"/></clipPath>'); return f'<g data-nofit="1" clip-path="url(#{i})">{s}</g>'
def eye(x,y,r=34,c='#2a1608'): return f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*1.12}" fill="{lg(shade(c,-.4),shade(c,.18))}"/><circle cx="{x-r*.32}" cy="{y-r*.42}" r="{r*.3}" fill="#fff"/><circle cx="{x+r*.32}" cy="{y+r*.42}" r="{r*.14}" fill="#fff" opacity=".6"/>'
def blob(pts,k=.5):
    """closed smooth outline through points"""
    n=len(pts); d=f'M{pts[0][0]:.1f} {pts[0][1]:.1f}'
    for i in range(n):
        a,b,c,e=pts[i-1],pts[i],pts[(i+1)%n],pts[(i+2)%n]
        d+=f'C{b[0]+(c[0]-a[0])*k/3:.1f} {b[1]+(c[1]-a[1])*k/3:.1f} {c[0]-(e[0]-b[0])*k/3:.1f} {c[1]-(e[1]-b[1])*k/3:.1f} {c[0]:.1f} {c[1]:.1f}'
    return d+'Z'
def mir(s): return s+G(s,'translate(1000 0) scale(-1 1)')
HEART='M500 900C440 850 80 640 80 370C80 200 200 100 325 100C410 100 470 145 500 205C530 145 590 100 675 100C800 100 920 200 920 370C920 640 560 850 500 900Z'
def emo(name,*parts): F[name]=''.join(f'<g id="part-{i+1}">{p}</g>' for i,p in enumerate(parts)) if len(parts)>1 else ''.join(parts)
def save(where):
    os.makedirs(where,exist_ok=True)
    for n,s in F.items(): open(f'{where}/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="1024" height="1024"><defs>{"".join(_d)}</defs><g>{s}</g></svg>')
    print(len(F),'svgs')
