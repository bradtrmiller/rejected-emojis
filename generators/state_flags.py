"""Extras, part 3: US state and territory flags. Takes flat public-domain flag SVGs and bends every shape along the same
waving cloth as flags_svg.py, so the result is still made of editable shapes.
usage: state_flags.py <folder of flat SVGs + credits.json> <outdir> [CODE ...]"""
import sys,os,re,json
from math import *
import flags_svg as fs
from lxml import etree
from picosvg.svg import SVG
from picosvg.svg_types import SVGPath
X0,X1=fs.X0,fs.X1; WD_=X1-X0
def inline_css(t):
    """turn <style> classes into plain attributes"""
    t=re.sub(r'(\d)pt\b',lambda m:m[1],t)   # stray print units
    r=etree.fromstring(t.encode(),etree.XMLParser(huge_tree=True)); css={}
    for st in list(r.iter('{*}style')):
        for sel,b in re.findall(r'([^{}]+)\{([^}]*)\}',re.sub(r'/\*.*?\*/','',''.join(st.itertext()),flags=re.S)):
            for s in sel.split(','): css.setdefault(s.strip(),{}).update({k.strip():v.strip() for k,v in(p.split(':',1) for p in b.split(';') if ':' in p)})
        st.getparent().remove(st)
    for e in list(r.iter()):
        if not isinstance(e.tag,str): 
            if e.getparent() is not None: e.getparent().remove(e)
            continue
        q=etree.QName(e)
        if q.namespace!='http://www.w3.org/2000/svg' or q.localname in('metadata','marker'): 
            if e.getparent() is not None: e.getparent().remove(e)
            continue
        a={}
        for s in[q.localname]+['.'+c for c in e.get('class','').split()]+['#'+e.get('id','')]: a.update(css.get(s,{}))
        a.update({k.strip():v.strip() for k,v in(p.split(':',1) for p in e.get('style','').split(';') if ':' in p)})
        if 'style' in e.attrib: del e.attrib['style']
        if 'class' in e.attrib: del e.attrib['class']
        for k,v in a.items():
            if k in('fill','stroke','stroke-width','stroke-linecap','stroke-linejoin','stroke-miterlimit','fill-rule','clip-rule','opacity','fill-opacity','stroke-opacity','clip-path','stroke-dasharray','display','stop-color','stop-opacity'): e.set(k,v.replace('!important','').strip())
        for k in('fill','stroke'):   # browsers skip colours that are not valid, so skip them too
            if re.fullmatch(r'#[0-9a-fA-F]*',e.get(k,'x')) and len(e.get(k)) not in(4,5,7,9): del e.attrib[k]
        if e.get('stroke-width')=='2.029' and len(e.get('d',''))>20000: e.set('stroke','none')   # Idaho: hairline round the seal lettering
        for k in('d','points','transform'):
            if k in e.attrib: e.set(k,re.sub(r'\s+',' ',e.get(k)).strip())
        for k in('stroke-width',):
            if k in e.attrib: e.set(k,re.sub('px$','',e.get(k)))
        for k in list(e.attrib):
            if k.startswith('{') and 'xlink' not in k or k in('filter','font-family','marker-end','marker-start','marker-mid','paint-order','mask'): del e.attrib[k]
        if e.get('display')=='none': e.getparent().remove(e)
    for e in r.iter('{*}path','{*}polygon','{*}use'):   # hand down fill-rule from parent groups
        if 'fill-rule' not in e.attrib:
            v=next((p.get('fill-rule') for p in e.iterancestors() if p.get('fill-rule')),None)
            if v and not e.tag.endswith('use'): e.set('fill-rule',v)
    for e in r.iter('{*}svg','{*}g'): e.attrib.pop('fill-rule',None)
    return etree.tostring(r).decode()
class Cloth:
    def __init__(s,w,h,x0=0,y0=0):
        s.r=max(1.2,min(2.0,w/h)); s.H=WD_/s.r*.9975; s.w,s.h,s.x0,s.y0=w,h,x0,y0; s.sx=WD_/w; s.sy=s.H/h
    def P(s,x,y): u=(x-s.x0)*s.sx; return X0+u,(1000-s.H)/2+fs.wave(u/WD_)+(y-s.y0)*s.sy
    def J(s,x,dx,dy): u=(x-s.x0)*s.sx/WD_; k=26*cos(u*2*pi*1.05+.35)*2*pi*1.05/WD_; return dx*s.sx,dy*s.sy+dx*s.sx*k
    def path(s,d):
        o=[]; q=lambda v:('%.1f'%v).rstrip('0').rstrip('.') if '.' in '%.1f'%v else '%.1f'%v
        cur=st=(0,0); pen=[0,0]
        def pt(p): return round(p[0],1),round(p[1],1)
        def emit(c,*ps):
            z=[]
            for p in ps: p=pt(p); z+=[q(p[0]-pen[0]),q(p[1]-pen[1])]
            o.append(c+','.join(z).replace(',-','-')); pen[:]=pt(ps[-1])
        def curve(a,b,c,e):
            n=max(1,ceil(max(abs(p[0]-a[0]) for p in(b,c,e))*s.sx/70))
            for i in range(n):
                t0,t1=i/n,(i+1)/n; B=lambda t:tuple((1-t)**3*a[k]+3*t*(1-t)**2*b[k]+3*t*t*(1-t)*c[k]+t**3*e[k] for k in(0,1)); D=lambda t:tuple(3*(1-t)**2*(b[k]-a[k])+6*t*(1-t)*(c[k]-b[k])+3*t*t*(e[k]-c[k]) for k in(0,1))
                p,r=B(t0),B(t1); h=(t1-t0)/3; d0,d1=s.J(p[0],*D(t0)),s.J(r[0],*D(t1)); W0,W1=s.P(*p),s.P(*r); emit('c',(W0[0]+d0[0]*h,W0[1]+d0[1]*h),(W1[0]-d1[0]*h,W1[1]-d1[1]*h),W1)
        for c,a in SVGPath(d=d).absolute().expand_shorthand().explicit_lines().arcs_to_cubics():
            if c=='M': cur=st=a[:2]; W0=pt(s.P(*cur)); o.append('M%s,%s'%(q(W0[0]),q(W0[1]))); pen[:]=W0
            elif c=='L':
                e=a[:2]
                if abs(e[0]-cur[0])*s.sx>26: curve(cur,tuple(cur[k]+(e[k]-cur[k])/3 for k in(0,1)),tuple(cur[k]+(e[k]-cur[k])*2/3 for k in(0,1)),e)
                elif pt(s.P(*e))!=tuple(pen): emit('l',s.P(*e))
                cur=e
            elif c=='C': curve(cur,a[:2],a[2:4],a[4:6]); cur=a[4:6]
            elif c=='Q': curve(cur,tuple(cur[k]+2/3*(a[k]-cur[k]) for k in(0,1)),tuple(a[k+2]+2/3*(a[k]-a[k+2]) for k in(0,1)),a[2:4]); cur=a[2:4]
            elif c=='Z':
                if abs(cur[0]-st[0])*s.sx>26: curve(cur,tuple(cur[k]+(st[k]-cur[k])/3 for k in(0,1)),tuple(cur[k]+(st[k]-cur[k])*2/3 for k in(0,1)),st)
                o.append('z'); cur=st; pen[:]=pt(s.P(*st))
        return ''.join(o)
def build(src,title,out,credit):
    t=inline_css(open(src).read()); t=t.replace('viewBox="0 0 1000 600"','viewBox="0 0 240 144"') if 'Tennessee' in title else t; svg=SVG.fromstring(t).topicosvg(allow_text=True,drop_unsupported=True); x0,y0,w,h=svg.view_box(); C=Cloth(w,h,x0,y0); defs=''; b=''; n=0
    for g in svg.xpath('//svg:defs/svg:linearGradient')+svg.xpath('//svg:defs/svg:radialGradient'):
        stops=''.join(f'<stop offset="{s.get("offset","0")}" stop-color="{s.get("stop-color","#000")}"'+(f' stop-opacity="{s.get("stop-opacity")}"' if s.get('stop-opacity') else '')+'/>' for s in g)
        if etree.QName(g).localname=='linearGradient' and g.get('gradientUnits')=='userSpaceOnUse':
            f=lambda k:float(g.get(k,0)); m=[float(v) for v in re.findall(r'[-\d.e]+',g.get('gradientTransform','matrix(1 0 0 1 0 0)').replace('matrix',''))]; T=lambda x,y:(m[0]*x+m[2]*y+m[4],m[1]*x+m[3]*y+m[5]); p,q=C.P(*T(f('x1'),f('y1'))),C.P(*T(f('x2'),f('y2'))); defs+=f'<linearGradient id="{g.get("id")}" gradientUnits="userSpaceOnUse" x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}">{stops}</linearGradient>'
        else: print('  gradient flattened',title); defs+=f'<linearGradient id="{g.get("id")}">{stops}</linearGradient>'
    groups=0
    def walk(e):
        nonlocal n; o=''
        for c in e:
            if not isinstance(c.tag,str): continue
            l=etree.QName(c).localname
            if l=='g': o+='<g'+''.join(f' {k}="{c.get(k)}"' for k in('opacity',) if c.get(k))+'>'+walk(c)+'</g>\n'
            elif l=='path' and c.get('d'):
                d=C.path(c.get('d'))
                if len(d)<14: continue
                n+=1; o+=f'<path id="shape-{n}" d="{d}" fill="{c.get("fill","#000")}"'+''.join(f' {k}="{c.get(k)}"' for k in('opacity','fill-opacity','fill-rule') if c.get(k) and c.get(k)!='nonzero')+'/>\n'
        return o
    b=walk(svg.svg_root)
    HH0=fs.HH; fs.HH=C.H; fs.X0=X0
    if 'Ohio' in title:
        pts=((0,0),(1.5,.193),(1.166,.5),(1.5,.807),(0,1)); E=fs.poly(*pts)
    else: E=fs.edge()
    l0=fs.bez((lambda s_:(.03+1.44*s_,(.193*(.03+1.44*s_)/1.5 if 'Ohio' in title else 0)+13/C.H)),6,True)
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="1024" height="1024"><title>{title}</title><desc>{credit}</desc><defs>{defs}{fs.grad("light","#fff",lambda t:.24*max(0,min(1,fs.fold(t))))}{fs.grad("dark","#000",lambda t:.31*max(0,min(1,-fs.fold(t))))}<clipPath id="cloth"><path d="{E}"/></clipPath></defs>'
    s+='<g clip-path="url(#cloth)">\n<g id="design">\n'+b+'</g>\n'+f'<g id="fold-highlights"><path d="{E}" fill="url(#light)"/></g>\n<g id="fold-shadows"><path d="{E}" fill="url(#dark)"/></g>\n<g id="edge-shading">'+''.join(f'<path d="{E}" fill="none" stroke="#000" stroke-opacity=".09" stroke-width="{k}"/>' for k in(19,12,6))+f'<path d="{l0}" fill="none" stroke="#fff" stroke-opacity=".2" stroke-width="7" stroke-linecap="round"/></g>\n</g></svg>\n'
    fs.HH=HH0; open(out,'w').write(s); return n,len(s)
if __name__=='__main__':
    src,out,*only=sys.argv[1:]; os.makedirs(out,exist_ok=True); cr=json.load(open(src+'/credits.json')); cr=cr if isinstance(cr,list) else list(cr.values())
    for c in cr:
        if only and c['code'] not in only: continue
        n=c['name'].lower().replace('u.s. ','us-').replace('.','').replace(' ','-'); lic=c.get('license')
        try: r=build(f'{src}/{c["code"]}.svg',c['name']+' flag',f'{out}/{n}-flag.svg','Flat flag drawing from Wikimedia Commons ('+str(lic)+')'); print(c['code'],r)
        except Exception as e: print(c['code'],'FAILED',type(e).__name__,str(e)[:160])
