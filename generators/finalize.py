"""Turn generated SVGs into clean, shareable ones: text -> outlines, unused definitions removed, one element per line, titled.
usage: finalize.py <outdir> <svgdir> [<svgdir>...]"""
import sys,os,re,glob
from fontTools.ttLib import TTFont; from fontTools.pens.svgPathPen import SVGPathPen; from fontTools.pens.transformPen import TransformPen
D='/usr/share/fonts/truetype/liberation/Liberation%s-Bold.ttf'; _f={}
def text(m):
    a=dict(re.findall(r'([\w-]+)="([^"]*)"',m[1])); k=a['font-family'].split()[-1]
    if k not in _f: f=TTFont(D%k); _f[k]=(f.getGlyphSet(),f.getBestCmap(),f['head'].unitsPerEm)
    gs,cm,u=_f[k]; z=float(a['font-size'])/u; G=[gs[cm[ord(c)]] for c in m[2]]; w=sum(g.width for g in G)*z; x=float(a['x'])-w*{'middle':.5,'end':1}.get(a.get('text-anchor'),0); y=float(a['y']); d=''
    for g in G: p=SVGPathPen(gs,ntos=lambda v:'%g'%round(v,2)); g.draw(TransformPen(p,(z,0,0,-z,x,y))); d+=p.getCommands(); x+=g.width*z
    ex=''.join(f' {q}="{a[q]}"' for q in('fill','opacity','filter','transform') if q in a); return f'<path d="{d}"{ex}/>'
def prune(s):
    while 1:
        used=set(re.findall(r'url\(#([^)]+)\)',s))|set(re.findall(r'href="#([^"]+)"',s)); n=s
        for t in('linearGradient','radialGradient','filter','clipPath','mask'): n=re.sub(rf'<{t} id="([^"]+)"[^>]*?(?:/>|>.*?</{t}>)',lambda m:m[0] if m[1] in used else '',n,flags=re.S)
        if n==s: return s
        s=n
def uniq(s):
    n={}
    def f(m): n[m[1]]=n.get(m[1],0)+1; return m[0] if n[m[1]]==1 else f'<g id="{m[1]}-{n[m[1]]}"'
    return re.sub(r'<g id="([^"]+)"',f,s)
def clean(s,name):
    s=re.sub(r'<text ([^>]*)>([^<]*)</text>',text,s); s=prune(s); seen=set(); s=re.sub(r'<filter id="([^"]+)".*?</filter>',lambda m:'' if m[1] in seen else (seen.add(m[1]) or m[0]),s,flags=re.S); s=re.sub(r'(<svg [^>]*>)(?:<title>[^<]*</title>)?',lambda m:m[1]+f'<title>{name}</title>',s,count=1)
    s=re.sub(r'(<g(?: [^>]*)?>)<g data-nofit',r'\1<g data-nofit',s); s=s.replace(' data-nofit="1"','').replace('<defs></defs>','')
    return re.sub(r'>\s*<','>\n<',s)+'\n'
if __name__=='__main__':
    out=sys.argv[1]; os.makedirs(out,exist_ok=True); n=0
    for d in sys.argv[2:]:
        for f in glob.glob(d+'/*.svg'): b=os.path.basename(f); open(f'{out}/{b}','w').write(uniq(clean(open(f).read(),b[:-4].replace('-',' ')))); n+=1
    print(n,'files')
